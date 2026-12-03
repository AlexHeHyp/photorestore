"""Prepare visual review inputs; merge explicit annotations; validate preservation.

No visual labels are inferred by this script. Source images are always read-only.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import zipfile

from PIL import Image, ImageDraw, ImageOps
from jsonschema import Draft202012Validator

REFERENCES = Path(__file__).resolve().parent.parent / 'references'
EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tif', '.tiff'}
STATUSES = {'observed', 'not_observed', 'uncertain', 'not_assessable', 'not_applicable'}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'), object_pairs_hook=unique_object)


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def atomic_write(path, data):
    path = Path(path)
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name + '.', suffix='.tmp', delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(data)
    try:
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def contained(root, relative):
    relative = Path(relative)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError(f'Expected contained relative path: {relative}')
    target = (root / relative).resolve()
    if not target.is_relative_to(root.resolve()):
        raise ValueError(f'Path escapes intended directory: {relative}')
    return target


def image_info(path):
    with Image.open(path) as raw:
        if getattr(raw, 'n_frames', 1) != 1:
            raise ValueError(f'Multiframe input requires a separate frame-aware workflow: {path}')
        im = ImageOps.exif_transpose(raw)
        has_alpha = 'A' in raw.getbands() or 'transparency' in raw.info
        alpha = list(im.convert('RGBA').getchannel('A').getextrema()) if has_alpha else None
        metadata = {
            'file_format': raw.format, 'file_bytes': path.stat().st_size,
            'encoded_width': raw.width, 'encoded_height': raw.height,
            'display_width': im.width, 'display_height': im.height,
            'megapixels': round(im.width * im.height / 1e6, 3),
            'encoded_color_mode': raw.mode, 'exif_orientation': raw.getexif().get(274, 1),
            'embedded_icc_profile': bool(raw.info.get('icc_profile')),
            'has_alpha_channel': has_alpha, 'alpha_extrema': alpha,
            'has_nonopaque_pixels': bool(has_alpha and alpha[0] < 255),
            'sha256': digest(path),
        }
        return im.copy(), metadata


def preview_rgb(im):
    rgba = im.convert('RGBA')
    background = Image.new('RGBA', rgba.size, (225, 225, 225, 255))
    return Image.alpha_composite(background, rgba).convert('RGB')


def board(im, output, crop_size):
    im = preview_rgb(im)
    canvas = Image.new('RGB', (900, 800 + crop_size), '#e1e1e1')
    draw = ImageDraw.Draw(canvas)
    thumb = im.copy()
    thumb.thumbnail((890, 700))
    canvas.paste(thumb, ((900 - thumb.width) // 2, 30 + (700 - thumb.height) // 2))
    draw.text((10, 8), f'Whole image (scaled): {im.width} x {im.height}', fill='black')
    boxes = []
    for index, (cx, cy) in enumerate(((0.5, 0.5), (0.5, 0.75))):
        w, h = min(crop_size, im.width), min(crop_size, im.height)
        left = max(0, min(im.width - w, round(cx * im.width - w / 2)))
        top = max(0, min(im.height - h, round(cy * im.height - h / 2)))
        boxes.append([left, top, w, h])
        x = 10 + index * 450
        draw.text((x, 745), f'Native pixels: ({left},{top},{w},{h})', fill='black')
        canvas.paste(im.crop((left, top, left + w, top + h)), (x, 770))
    canvas.save(output, format='PNG')
    return boxes


def resources():
    catalog = read_json(REFERENCES / 'quality_catalog.json')
    schema = read_json(REFERENCES / 'quality.schema.json')
    Draft202012Validator.check_schema(schema)
    return catalog, Draft202012Validator(schema)


def prepare(args):
    root, session = args.root.resolve(), args.session.resolve()
    if not root.is_dir():
        raise ValueError(f'Image root is not a directory: {root}')
    if session.exists():
        raise ValueError(f'Use a new session directory; existing work is preserved: {session}')
    if session.is_relative_to(root) and '_benchmark' not in session.relative_to(root).parts:
        raise ValueError('Place dataset-local sessions under _benchmark, or use a directory outside the image root')
    date.fromisoformat(args.date)
    if args.only:
        images = sorted({contained(root, item) for item in args.only})
    else:
        images = sorted(p.resolve() for p in root.rglob('*') if p.is_file()
                        and p.suffix.lower() in EXTENSIONS
                        and not any(part == '_benchmark' or part.startswith('.')
                                    for part in p.relative_to(root).parts))
    if not images:
        raise ValueError('No supported static images found')
    catalog, _ = resources()
    records, sidecars, targets = [], {}, set()
    # Preflight every image and sidecar before creating the session.
    for image in images:
        if not image.is_relative_to(root) or image.suffix.lower() not in EXTENSIONS:
            raise ValueError(f'Unsupported image or out-of-root symlink: {image}')
        target = image.with_suffix('.json')
        contained(root, target.relative_to(root))
        target_key = str(target).casefold()
        if target_key in targets:
            raise ValueError(f'Multiple image extensions share one JSON target: {target}')
        targets.add(target_key)
        if target.exists():
            existing = read_json(target)
            if not isinstance(existing, dict):
                raise ValueError(f'Existing JSON must contain an object: {target}')
            sidecars[target.relative_to(root).as_posix()] = target.read_bytes()
        im, metadata = image_info(image)
        im.close()
        records.append({
            'image_file': image.relative_to(root).as_posix(),
            'json_file': target.relative_to(root).as_posix(),
            'technical_metadata': metadata,
            'original_sidecar_sha256': digest(target) if target.exists() else None,
            'extra_views': [],
        })
    session.mkdir(parents=True)
    (session / 'views').mkdir()
    with zipfile.ZipFile(session / 'sidecars_before.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for name, data in sidecars.items():
            archive.writestr(name, data)
    reviews = []
    for index, entry in enumerate(records, 1):
        im, metadata = image_info(contained(root, entry['image_file']))
        if metadata != entry['technical_metadata']:
            raise ValueError(f'Image changed during preparation: {entry["image_file"]}')
        entry['board'] = f'views/{index:06d}.png'
        entry['crop_boxes'] = board(im, session / entry['board'], args.crop_size)
        im.close()
        reviews.append({
            'image_file': entry['image_file'], 'summary_zh': '', 'overall_grade': '',
            'visual_color_type': '', 'source_appearance': '', 'reviewed_views': [],
            'checks': {d['key']: 'unreviewed' for g in catalog['groups'] for d in g['dimensions']},
            'preservation_constraints_zh': [], 'suggested_tasks': [],
        })
    manifest = {'session_version': '1.0', 'root': str(root), 'assessment_date': args.date,
                'crop_size': args.crop_size, 'images': records}
    atomic_write(session / 'manifest.json', encoded(manifest))
    atomic_write(session / 'reviews.json', encoded({'images': reviews}))
    return {'prepared': len(records), 'session': str(session), 'review_status': 'unreviewed'}


def crop(args):
    session = args.session.resolve()
    manifest = read_json(session / 'manifest.json')
    matches = [r for r in manifest['images'] if r['image_file'] == Path(args.image).as_posix()]
    if len(matches) != 1:
        raise ValueError('Image must match one manifest image_file exactly')
    entry = matches[0]
    image = contained(Path(manifest['root']), entry['image_file'])
    im, metadata = image_info(image)
    if metadata['sha256'] != entry['technical_metadata']['sha256']:
        raise ValueError('Image changed; prepare a fresh session')
    x, y, w, h = args.box
    if min(x, y) < 0 or min(w, h) < 1 or x + w > im.width or y + h > im.height:
        raise ValueError('Crop must lie within the EXIF-oriented image')
    index = manifest['images'].index(entry) + 1
    relative = f'views/{index:06d}_extra_{len(entry["extra_views"]) + 1:03d}.png'
    output = contained(session, relative)
    if output.exists():
        raise ValueError(f'Extra view already exists: {output}')
    preview_rgb(im).crop((x, y, x + w, y + h)).save(output, format='PNG')
    im.close()
    entry['extra_views'].append({'path': relative, 'box': [x, y, w, h]})
    atomic_write(session / 'manifest.json', encoded(manifest))
    return {'generated_view': relative, 'note': 'Add to reviewed_views only after viewing it'}


def normalize_checks(checks, catalog):
    definitions = {d['key']: d for g in catalog['groups'] for d in g['dimensions']}
    if not isinstance(checks, dict) or set(checks) != set(definitions):
        raise ValueError('checks must contain exactly all 80 canonical keys')
    normalized = {}
    for key, definition in definitions.items():
        value = checks[key]
        if value == 'not_observed':
            value = {'status': 'not_observed', 'severity': 0}
        if not isinstance(value, dict) or value.get('status') not in STATUSES:
            raise ValueError(f'Unreviewed or invalid status: {key}')
        status = value['status']
        item = {'name_zh': definition['name_zh'], **value}
        item['name_zh'] = definition['name_zh']
        if status == 'not_observed':
            item.setdefault('severity', 0)
        elif status in {'uncertain', 'not_assessable', 'not_applicable'}:
            item.setdefault('severity', None)
        if status == 'observed' and (type(item.get('severity')) is not int or not 1 <= item['severity'] <= 4):
            raise ValueError(f'Observed severity must be an integer 1-4: {key}')
        if status in {'observed', 'uncertain'}:
            if not isinstance(item.get('evidence_zh'), str) or not item['evidence_zh'].strip():
                raise ValueError(f'Visual evidence required: {key}')
        elif status in {'not_assessable', 'not_applicable'}:
            if not isinstance(item.get('reason_zh'), str) or not item['reason_zh'].strip():
                raise ValueError(f'Reason required: {key}')
        normalized[key] = item
    return {g['key']: {d['key']: normalized[d['key']] for d in g['dimensions']} for g in catalog['groups']}


def build_quality(review, entry, manifest, catalog, session):
    dimensions = normalize_checks(review.get('checks'), catalog)
    seen = review.get('reviewed_views', [])
    known = {entry['board']} | {v['path'] for v in entry['extra_views']}
    if not isinstance(seen, list) or len(seen) != len(set(seen)) or not set(seen) <= known or entry['board'] not in seen:
        raise ValueError('reviewed_views must include the inspected board and only registered views')
    for view in seen:
        if not contained(session, view).is_file():
            raise ValueError(f'Reviewed view missing: {view}')
    leaves = {k: v for g in dimensions.values() for k, v in g.items()}
    observed = [k for k, v in leaves.items() if v['status'] == 'observed']
    observed.sort(key=lambda k: -leaves[k]['severity'])
    tasks = review.get('suggested_tasks', [])
    if not isinstance(tasks, list):
        raise ValueError('suggested_tasks must be an array')
    for task in tasks:
        if not isinstance(task, dict):
            raise ValueError('Each suggested task must be an object')
        basis = task.get('basis', [])
        if not basis or not set(basis) <= set(observed) | {'native_pixel_dimensions', 'visual_color_type'}:
            raise ValueError('Suggested task needs observed evidence or an explicit optional metadata basis')
        if set(basis) & {'native_pixel_dimensions', 'visual_color_type'} and task.get('priority') != 'optional':
            raise ValueError('Resolution/color-type suggestions must remain optional')
    constraints = review.get('preservation_constraints_zh')
    if not isinstance(constraints, list) or not constraints or not all(isinstance(x, str) and x.strip() for x in constraints):
        raise ValueError('Record at least one specific preservation constraint')
    width = entry['technical_metadata']['display_width']
    height = entry['technical_metadata']['display_height']
    boxes = list(entry['crop_boxes']) + [v['box'] for v in entry['extra_views'] if v['path'] in seen]
    return {
        'annotation_version': '1.1', 'catalog_version': catalog['catalog_version'],
        'assessment_method': 'no_reference_visual', 'assessment_date': manifest['assessment_date'],
        'review_protocol': {
            'whole_image_review': True, 'native_crop_review': True,
            'native_crop_count': len(boxes), 'crop_size_pixels': manifest['crop_size'],
            'crop_centers_normalized': [[round((x + w / 2) / width, 6), round((y + h / 2) / height, 6)] for x, y, w, h in boxes],
            'coverage_note_zh': '整图与记录中的原生像素裁片已视觉复查；非逐像素遍历，未运行客观IQA模型。',
            'reviewed_views': seen,
        },
        'summary_zh': review.get('summary_zh', ''), 'overall_grade': review.get('overall_grade', ''),
        'overall_grade_note_zh': '主观视觉初标，用于筛选；不是MOS或算法客观分数。',
        'visual_color_type': review.get('visual_color_type', ''),
        'source_appearance': review.get('source_appearance', ''),
        'source_appearance_note_zh': '按可见外观描述，不证明真实采集或处理历史。',
        'technical_metadata': entry['technical_metadata'], 'primary_issues': observed,
        'requires_review_before_strong_restoration': review.get('overall_grade') in {'poor', 'very_poor'} or any(v['status'] == 'uncertain' for v in leaves.values()),
        'dimensions': dimensions, 'suggested_tasks': tasks,
        'preservation_constraints_zh': constraints,
    }


def planned_outputs(session):
    manifest = read_json(session / 'manifest.json')
    root = Path(manifest['root']).resolve()
    catalog, validator = resources()
    reviews = read_json(session / 'reviews.json')['images']
    by_file = {r['image_file']: r for r in reviews}
    entries = manifest['images']
    if len(by_file) != len(reviews) or set(by_file) != {e['image_file'] for e in entries}:
        raise ValueError('Review coverage must exactly match the manifest')
    outputs = []
    with zipfile.ZipFile(session / 'sidecars_before.zip') as archive:
        for entry in entries:
            image = contained(root, entry['image_file'])
            target = contained(root, entry['json_file'])
            if target != image.with_suffix('.json'):
                raise ValueError('Sidecar target must match the image stem')
            if digest(image) != entry['technical_metadata']['sha256']:
                raise ValueError(f'Image changed; prepare a fresh session: {image}')
            if entry['original_sidecar_sha256'] is not None:
                before = archive.read(entry['json_file'])
                if hashlib.sha256(before).hexdigest() != entry['original_sidecar_sha256']:
                    raise ValueError('Baseline sidecar backup does not match manifest')
                obj = json.loads(before.decode('utf-8-sig'), object_pairs_hook=unique_object)
            else:
                obj = {'schema_version': '1.1', 'image_file': image.name,
                       'category': image.parent.relative_to(root).as_posix() if image.parent != root else root.name}
            obj['image_quality'] = build_quality(by_file[entry['image_file']], entry, manifest, catalog, session)
            validator.validate(obj)
            outputs.append((entry, target, obj, encoded(obj)))
    return manifest, outputs


def report(outputs):
    grades, issues, statuses = Counter(), Counter(), Counter()
    images = []
    for entry, _, obj, _ in outputs:
        q = obj['image_quality']
        grades[q['overall_grade']] += 1
        issues.update(q['primary_issues'])
        statuses.update(v['status'] for g in q['dimensions'].values() for v in g.values())
        images.append({'image_file': entry['image_file'], 'json_file': entry['json_file'],
                       'summary_zh': q['summary_zh'], 'overall_grade': q['overall_grade'], 'primary_issues': q['primary_issues']})
    return {'image_count': len(outputs), 'dimensions_per_image': 80,
            'overall_grade_distribution': dict(grades), 'observed_issue_counts': dict(issues),
            'status_counts': dict(statuses), 'images': images}


def apply(args):
    session = args.session.resolve()
    _, outputs = planned_outputs(session)
    # Complete every preflight before the first sidecar write.
    for entry, target, _, data in outputs:
        current = digest(target) if target.exists() else None
        if current not in {entry['original_sidecar_sha256'], hashlib.sha256(data).hexdigest()}:
            raise ValueError(f'Existing JSON changed since preparation: {target}')
    written = 0
    try:
        for entry, target, _, data in outputs:
            current = digest(target) if target.exists() else None
            if current not in {entry['original_sidecar_sha256'], hashlib.sha256(data).hexdigest()}:
                raise ValueError(f'JSON changed during write: {target}')
            atomic_write(target, data)
            written += 1
    except Exception as exc:
        raise RuntimeError(f'Partial write: {written}/{len(outputs)} sidecars; backup at {session / "sidecars_before.zip"}; {exc}') from exc
    atomic_write(session / 'quality_summary.json', encoded(report(outputs)))
    return {'updated': written, 'backup': str(session / 'sidecars_before.zip')}


def validate(args):
    session = args.session.resolve()
    _, outputs = planned_outputs(session)
    errors = []
    for _, target, expected, _ in outputs:
        if not target.is_file():
            errors.append(f'Missing sidecar: {target}')
        elif target.read_bytes().startswith(b'\xef\xbb\xbf') or read_json(target) != expected:
            errors.append(f'Output differs from reviewed annotation/baseline or has BOM: {target}')
    result = {'validated_sidecars': len(outputs), 'dimensions_per_image': 80,
              'original_images_unchanged': True, 'original_nonquality_fields_preserved': not errors,
              'errors': errors}
    atomic_write(session / 'quality_validation.json', encoded(result))
    if errors:
        raise ValueError(json.dumps(result, ensure_ascii=False))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('prepare')
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--session', type=Path, required=True)
    p.add_argument('--date', required=True, help='Assessment date in the user timezone: YYYY-MM-DD')
    p.add_argument('--only', action='append', help='Optional image path relative to root; repeat as needed')
    p.add_argument('--crop-size', type=int, default=280, choices=range(32, 401))
    p = sub.add_parser('crop')
    p.add_argument('--session', type=Path, required=True)
    p.add_argument('--image', required=True, help='Exact relative image_file from manifest')
    p.add_argument('--box', type=int, nargs=4, required=True, metavar=('X', 'Y', 'WIDTH', 'HEIGHT'))
    for name in ('apply', 'validate'):
        p = sub.add_parser(name)
        p.add_argument('--session', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = globals()[args.command](args)
    except Exception as exc:
        print(json.dumps({'error': str(exc)}, ensure_ascii=True), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
