"""Integration checks on synthetic fixtures in an isolated temporary directory."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

SCRIPT = Path(__file__).with_name('quality_benchmark.py')


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='image_quality_skill_test_')
        self.addCleanup(self.temp.cleanup)
        self.workspace = Path(self.temp.name)
        self.root = self.workspace / '照片'
        self.root.mkdir()
        self.session = self.workspace / 'session'

    def run_cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def prepare(self):
        return self.run_cli('prepare', '--root', self.root, '--session', self.session, '--date', '2030-02-03')

    def complete_reviews(self):
        reviews = read(self.session / 'reviews.json')
        manifest = read(self.session / 'manifest.json')
        for review, entry in zip(reviews['images'], manifest['images']):
            review.update({
                'summary_zh': '合成测试样本，用于校验输入输出协议，标签不代表真实照片的视觉结论。',
                'overall_grade': 'fair', 'visual_color_type': 'color',
                'source_appearance': 'illustration_or_render', 'reviewed_views': [entry['board']],
                'preservation_constraints_zh': ['保留测试色块与透明区域。'],
                'checks': {key: 'not_observed' for key in review['checks']},
            })
        write(self.session / 'reviews.json', reviews)
        return reviews

    def test_roundtrip_preserves_sources_and_existing_fields(self):
        group = self.root / '分组'
        group.mkdir()
        picture = group / '样本.jpg'
        exif = Image.Exif()
        exif[274] = 6
        Image.new('RGB', (480, 640), '#a06040').save(picture, exif=exif)
        sidecar = picture.with_suffix('.json')
        original = {'schema_version': 'custom-v9', 'image_file': picture.name,
                    'description_zh': '已有中文描述', 'prompt': 'Existing caption',
                    'custom': {'preserve': [1, 2, 3]}, 'image_quality': {'old': True}}
        write(sidecar, original)
        original_bytes = sidecar.read_bytes()
        # Indexed transparency must be recognized, despite the absence of an A band.
        paletted = Image.new('P', (160, 120), 0)
        paletted.putpalette([0, 0, 0, 255, 100, 0] + [0] * 762)
        paletted.paste(1, (20, 20, 100, 80))
        alpha_path = self.root / '透明.png'
        paletted.save(alpha_path, transparency=0)
        hashes = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in [picture, alpha_path]}
        self.prepare()
        self.run_cli('apply', '--session', self.session, ok=False)
        self.assertEqual(sidecar.read_bytes(), original_bytes)
        manifest = read(self.session / 'manifest.json')
        by_image = {r['image_file']: r for r in manifest['images']}
        oriented = by_image[picture.relative_to(self.root).as_posix()]['technical_metadata']
        self.assertEqual((oriented['display_width'], oriented['display_height']), (640, 480))
        alpha = by_image[alpha_path.name]['technical_metadata']
        self.assertTrue(alpha['has_nonopaque_pixels'])
        self.assertEqual(alpha['alpha_extrema'], [0, 255])
        reviews = self.complete_reviews()
        review = next(r for r in reviews['images'] if r['image_file'].endswith('样本.jpg'))
        review['checks']['global_softness'] = {'status': 'observed', 'severity': 1,
            'confidence': 'high', 'scope': 'localized_or_detail', 'evidence_zh': '合成标注，验证置信度不由严重程度推断。'}
        review['checks']['motion_blur'] = {'status': 'uncertain', 'severity': None,
            'confidence': 'low', 'scope': 'localized_or_detail', 'evidence_zh': '合成疑似项目，不能作为确定去模糊依据。'}
        review['checks']['defocus_blur'] = {'status': 'not_assessable', 'reason_zh': '合成样本没有对焦来源资料。'}
        review['suggested_tasks'] = [{'task': 'detail_enhancement', 'name_zh': '测试建议',
            'priority': 'optional', 'basis': ['global_softness']}]
        self.run_cli('crop', '--session', self.session, '--image', review['image_file'], '--box', 20, 20, 120, 90)
        manifest = read(self.session / 'manifest.json')
        entry = next(e for e in manifest['images'] if e['image_file'] == review['image_file'])
        review['reviewed_views'].append(entry['extra_views'][0]['path'])
        write(self.session / 'reviews.json', reviews)
        self.run_cli('apply', '--session', self.session)
        self.run_cli('validate', '--session', self.session)
        result = read(sidecar)
        for key, value in original.items():
            if key != 'image_quality':
                self.assertEqual(result[key], value)
        q = result['image_quality']
        self.assertEqual(q['dimensions']['sharpness_detail']['global_softness']['confidence'], 'high')
        self.assertIsNone(q['dimensions']['sharpness_detail']['motion_blur']['severity'])
        self.assertNotIn('motion_blur', q['primary_issues'])
        self.assertEqual(q['review_protocol']['native_crop_count'], 3)
        self.assertEqual(sum(len(g) for g in q['dimensions'].values()), 80)
        before_retry = sidecar.read_bytes()
        self.run_cli('apply', '--session', self.session)
        self.assertEqual(sidecar.read_bytes(), before_retry)
        for path, old_hash in hashes.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), old_hash)
        with_new = read(alpha_path.with_suffix('.json'))
        self.assertNotIn('description_zh', with_new)
        self.assertNotIn('prompt', with_new)

    def test_all_records_preflight_and_external_edit_protection(self):
        for name in ['a.jpg', 'b.jpg']:
            Image.new('RGB', (320, 240), 'gray').save(self.root / name)
        self.prepare()
        reviews = self.complete_reviews()
        reviews['images'][1]['checks']['global_softness'] = 'unreviewed'
        write(self.session / 'reviews.json', reviews)
        self.run_cli('apply', '--session', self.session, ok=False)
        self.assertFalse((self.root / 'a.json').exists())
        self.complete_reviews()
        external = self.root / 'b.json'
        write(external, {'external_edit': True})
        before = external.read_bytes()
        self.run_cli('apply', '--session', self.session, ok=False)
        self.assertFalse((self.root / 'a.json').exists())
        self.assertEqual(external.read_bytes(), before)
        external.unlink()
        Image.new('RGB', (320, 240), 'red').save(self.root / 'a.jpg')
        self.run_cli('apply', '--session', self.session, ok=False)
        self.assertFalse((self.root / 'a.json').exists())

    def test_collision_and_multiframe_inputs_are_not_silently_written(self):
        Image.new('RGB', (60, 60), 'red').save(self.root / 'same.jpg')
        Image.new('RGB', (60, 60), 'blue').save(self.root / 'same.png')
        self.run_cli('prepare', '--root', self.root, '--session', self.session, '--date', '2030-02-03', ok=False)
        self.assertFalse(self.session.exists())
        self.assertFalse((self.root / 'same.json').exists())
        (self.root / 'same.png').unlink()
        Image.new('RGB', (40, 40)).save(self.root / 'frames.tif', save_all=True,
            append_images=[Image.new('RGB', (40, 40), 'white')])
        self.run_cli('prepare', '--root', self.root, '--session', self.session, '--date', '2030-02-03', ok=False)
        self.assertFalse(self.session.exists())


if __name__ == '__main__':
    unittest.main()
