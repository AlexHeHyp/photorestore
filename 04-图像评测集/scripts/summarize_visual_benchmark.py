"""Audit delivered direct-vision sidecars and write a compact benchmark index."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import re
from pathlib import Path
import zipfile


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--session", type=Path, required=True)
    args = parser.parse_args()
    session = args.session.resolve()
    manifest = read(session / "manifest.json")
    root = Path(manifest["root"])
    validation = read(session / "quality_validation.json")
    entries = manifest["images"]
    if validation.get("errors") or validation.get("validated_sidecars") != len(entries):
        raise ValueError("Full skill validation must pass before the delivery report")
    levels = {e["image_file"].split("/")[0] for e in entries}
    extensions = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}
    actual = {p.relative_to(root).as_posix() for level in levels for p in (root / level).rglob("*") if p.is_file() and p.suffix.lower() in extensions}
    if actual != {e["image_file"] for e in entries}:
        raise ValueError("Actual image scope differs from the frozen manifest")
    categories, grades, statuses, annotators = Counter(), Counter(), Counter(), Counter()
    index = []
    sample_reviewed = 0
    recorded_extra_views = 0
    for entry in entries:
        image = root / entry["image_file"]
        if hashlib.sha256(image.read_bytes()).hexdigest() != entry["technical_metadata"]["sha256"]:
            raise ValueError(f"Original changed: {image}")
        obj = read(root / entry["json_file"])
        if not obj.get("description_zh") or not obj.get("prompt"):
            raise ValueError(f"Missing description: {image}")
        if len(re.findall('[\u3400-\u9fff]', obj['description_zh'])) < 40 or '???' in json.dumps(obj, ensure_ascii=False) or '\ufffd' in json.dumps(obj, ensure_ascii=False):
            raise ValueError(f"Chinese encoding is invalid: {image}")
        quality = obj["image_quality"]
        checks = {k: v for group in quality["dimensions"].values() for k, v in group.items()}
        if len(checks) != 80 or any(v["status"] == "unreviewed" for v in checks.values()):
            raise ValueError(f"Incomplete quality annotation: {image}")
        statuses.update(v["status"] for v in checks.values())
        grades[quality["overall_grade"]] += 1
        categories[entry["image_file"].split("/")[0]] += 1
        annotators[obj["annotation_provenance"]["annotator"]] += 1
        sample_reviewed += bool(quality["review_protocol"]["assistant_sample_review"])
        recorded_extra_views += len(quality['review_protocol']['reviewed_views']) - 1
        index.append({"image_file": entry["image_file"], "json_file": entry["json_file"],
                      "overall_grade": quality["overall_grade"],
                      "primary_issues": quality["primary_issues"],
                      "independent_assistant_sample_review": quality["review_protocol"]["assistant_sample_review"]})
    preserved = 0
    with zipfile.ZipFile(session / "parallel_start_sidecars.zip") as archive:
        for name in archive.namelist():
            if name.endswith("/"):
                continue
            before = json.loads(archive.read(name).decode("utf-8-sig"))
            after = read(root / name)
            before.pop("image_quality", None)
            after.pop("image_quality", None)
            if before != after:
                raise ValueError(f"Preexisting nonquality fields changed: {name}")
            preserved += 1
    qa = read(session / "sample_review_overrides.json")["images"]
    report = {
        "assessment_date": manifest["assessment_date"], "image_count": len(entries),
        "by_level": dict(categories), "by_annotator": dict(annotators),
        "dimensions_per_image": 80, "total_dimension_records": len(entries) * 80,
        "status_counts": dict(statuses), "overall_grade_distribution": dict(grades),
        "assistant_sample_review_flags": sample_reviewed,
        "independent_assistant_sample_reviews": len(qa),
        "prior_root_direct_reviews": 6,
        "sample_corrections": [r["index"] for r in qa if r["qa_status"] == "corrected"],
        "registered_extra_native_crops": sum(len(e["extra_views"]) for e in entries),
        "recorded_extra_native_views": recorded_extra_views,
        "original_images_unchanged": True,
        "preexisting_sidecars_nonquality_fields_preserved": preserved,
        "method_zh": "3 个获授权的并行视觉助手逐图初标，主助手独立抽样复核。查看整图和原生像素局部；不是逐像素遍历或人工专家标注，也未计算客观 IQA 真值。",
        "known_category_mismatches": [{"index": 1566, "note_zh": "C/13 内该图实际为带文字的砖墙照片，按可见内容描述，未移动原文件。"}],
        "validation": "quality_validation.json",
        "backup": "parallel_start_sidecars.zip",
        "independent_review_details": "sample_review_overrides.json",
    }
    write(session / "benchmark_delivery_report.json", report)
    write(session / "benchmark_index.json", {"image_count": len(index), "images": index})
    progress = {"scope": len(entries), "sidecars_written": len(entries),
                "visual_annotations_prepared": len(entries), "by_annotator": dict(annotators),
                "parallel_assistants_authorized": True, "all_complete": True,
                "current_stage": "all sidecars delivered and validated"}
    for name in ("progress.json", "run_status.json"):
        write(session / name, progress)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
