"""Collect explicitly listed web image assets without modifying their bytes.

Usage: python -X utf8 collect_public_images.py ROOT --discover|--download|--verify
Dependencies: requests, Pillow. No image restoration, recompression or resizing.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import csv
import hashlib
import html
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import re
from datetime import datetime, timezone
from urllib.parse import urljoin, urlsplit

import requests
from PIL import Image, ImageOps, ImageDraw, ImageFont

HEADERS = {"User-Agent": "PhotoRestoreEvaluationResearch/1.0 (small-scale public image collection)"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.images, self.links, self.title = [], [], ""
        self.in_title = False
        self.anchor = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img":
            self.images.append(a)
        if tag == "title":
            self.in_title = True
        if tag == "a":
            self.anchor = {"url": a.get("href", ""), "text": ""}
            self.links.append(self.anchor)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "a":
            self.anchor = None

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.anchor is not None:
            self.anchor["text"] += data


def get_page(url, ajax=False):
    headers = dict(HEADERS)
    if ajax:
        headers.update({"X-Requested-With": "XMLHttpRequest", "Referer": "https://www.dpm.org.cn/ancients.html"})
    r = requests.get(url, headers=headers, timeout=(6, 20))
    r.raise_for_status()
    encoding = re.search(br'charset=["\s]*([a-zA-Z0-9_-]+)', r.content[:5000])
    codec = encoding.group(1).decode() if encoding else "utf-8"
    content = r.content.decode(codec, errors="replace")
    p = Page()
    p.feed(content)
    return p, content, r.url


def json_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def discover(root):
    sources = json.loads((root / "sources.json").read_text(encoding="utf-8"))
    candidates, errors = [], []
    for spec in sources:
        try:
            p, content, resolved = get_page(spec["page_url"])
            if spec.get("extract_mode") == "links":
                p.images = [{"src": a["url"], "alt": a["text"].strip()} for a in p.links]
            elif spec.get("extract_mode") == "embedded_urls":
                urls = re.findall(r'https://[^\s"<>\\]+\.(?:jpg|jpeg|png)[^\s"<>\\]*', content)
                p.images = [{"src": u, "alt": ""} for u in dict.fromkeys(urls)]
            if spec.get("content_start"):
                marker = content.find(spec["content_start"])
                if marker < 0:
                    raise ValueError("Content marker not found")
                p = Page()
                p.feed(content[marker:])
            count, seen = 0, set()
            for img in p.images:
                label = img.get("data-option") or img.get("alt") or img.get("title") or ""
                url = ""
                if spec.get("required_attr") and spec["required_attr"] not in img:
                    continue
                for attr in ["data-original", "data-img", "data-src", "data-lazy", "src"]:
                    val = img.get(attr, "")
                    if val and not val.startswith("data:"):
                        url = urljoin(resolved, html.unescape(val))
                        break
                if not re.match(r"^https?://", url) or url in seen:
                    continue
                if spec.get("url_pattern") and not re.search(spec["url_pattern"], url, re.I):
                    continue
                if spec.get("label_pattern") and not re.search(spec["label_pattern"], label):
                    continue
                if spec.get("exclude_pattern") and re.search(spec["exclude_pattern"], url + " " + label, re.I):
                    continue
                if spec.get("unique_product"):
                    key = url.split("/")[-1].split("__")[0]
                    if key in seen:
                        continue
                    seen.add(key)
                seen.add(url)
                candidates.append({**spec, "image_url": url, "image_title": label.strip(),
                                   "page_title": re.sub(r"\s+", " ", p.title or spec.get("title", "")).strip(),
                                   "observed_image_attributes": img, "page_resolved_url": resolved,
                                   "candidate_rank": count + 1})
                count += 1
                if count >= spec.get("candidate_limit", 12):
                    break
            print(f"DISCOVER {spec['category']} {count} {spec['page_url']}", flush=True)
        except Exception as e:
            errors.append({"page_url": spec["page_url"], "error": str(e)})
            print(f"DISCOVER ERROR {spec['page_url']} {e}", flush=True)
    json_write(root / "metadata/candidates.json", candidates)
    json_write(root / "metadata/discovery_errors.json", errors)
    print(f"Candidates: {len(candidates)}; source errors: {len(errors)}", flush=True)


def image_info(data):
    with Image.open(io.BytesIO(data)) as im:
        im.verify()
    with Image.open(io.BytesIO(data)) as im:
        im.load()
        small = im.convert("L").resize((9, 8))
        pixels = [small.getpixel((x, y)) for y in range(8) for x in range(9)]
        dhash = sum((pixels[y*9+x] > pixels[y*9+x+1]) << (y*8+x) for y in range(8) for x in range(8))
        return {"width": im.width, "height": im.height, "format": im.format, "mode": im.mode,
                "dhash": f"{dhash:016x}", "exif_orientation": im.getexif().get(274, 1)}


def download_one(candidate):
    try:
        h = {**HEADERS, "Referer": candidate["page_url"]}
        r = requests.get(candidate["image_url"], headers=h, timeout=(6, 25), stream=True)
        r.raise_for_status()
        parts, size = [], 0
        for chunk in r.iter_content(128 * 1024):
            size += len(chunk)
            if size > 35 * 1024 * 1024:
                raise ValueError("Over 35 MiB limit")
            parts.append(chunk)
        data = b"".join(parts)
        info = image_info(data)
        if min(info["width"], info["height"]) < candidate.get("min_short_side", 240):
            raise ValueError(f"Short side too small: {info['width']}x{info['height']}")
        if max(info["width"], info["height"]) < candidate.get("min_long_side", 480):
            raise ValueError(f"Long side too small: {info['width']}x{info['height']}")
        if info["format"] not in {"JPEG", "PNG", "WEBP", "TIFF", "BMP"}:
            raise ValueError(f"Unsupported image format: {info['format']}")
        return candidate, data, {**info, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                                 "download_resolved_url": r.url, "content_type": r.headers.get("Content-Type", ""),
                                 "last_modified": r.headers.get("Last-Modified", ""),
                                 "downloaded_at_utc": datetime.now(timezone.utc).isoformat()}, None
    except Exception as e:
        return candidate, None, None, str(e)


def download(root):
    candidates = json.loads((root / "metadata/candidates.json").read_text(encoding="utf-8"))
    manifest_path = root / "metadata/manifest.json"
    records = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else []
    errors = []
    seen = {r["sha256"] for r in records}
    counts = {}
    for r in records:
        counts[r["category"]] = max(counts.get(r["category"], 0), int(r["id"].rsplit("_", 1)[1]))
    existing_urls = {r["image_url"] for r in records}
    candidates = [c for c in candidates if c["image_url"] not in existing_urls]
    # Keep deterministic source order despite concurrent network IO.
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for candidate, data, info, error in pool.map(download_one, candidates):
            if error:
                errors.append({"image_url": candidate["image_url"], "error": error})
                continue
            if info["sha256"] in seen:
                continue
            seen.add(info["sha256"])
            category = candidate["category"]
            counts[category] = counts.get(category, 0) + 1
            image_id = f"{candidate['prefix']}_{counts[category]:03d}"
            ext = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp", "TIFF": ".tif", "BMP": ".bmp"}[info["format"]]
            rel = f"{category}/{image_id}{ext}"
            dst = root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            # Bytes from the HTTP response are written directly. Never save through Pillow.
            dst.write_bytes(data)
            record = {**candidate, **info, "id": image_id, "relative_path": rel,
                      "source_group": candidate.get("source_group", candidate["page_url"]),
                      "local_image_processing": "none; HTTP response bytes preserved",
                      "restoration_history": "unknown upstream; no restoration applied locally",
                      "training_overlap": "unknown; not acquired from a benchmark dataset",
                      "reference_pair": "none", "visual_review": "pending", "quality_tags": "pending"}
            records.append(record)
            print(f"SAVED {image_id} {info['width']}x{info['height']} {candidate['image_title'][:60]}", flush=True)
    json_write(root / "metadata/manifest.json", records)
    json_write(root / "metadata/download_errors.json", errors)
    export_csv(root, records)
    print(f"Saved {len(records)} images; failures {len(errors)}; categories {counts}", flush=True)


def export_csv(root, records):
    fields = ["id", "category", "image_title", "relative_path", "width", "height", "bytes", "format", "sha256",
              "page_url", "image_url", "download_resolved_url", "page_title", "source_group", "publisher",
              "rights_status", "rights_url", "input_type", "restoration_history", "training_overlap",
              "reference_pair", "visual_review", "quality_tags", "within_documented_input_limits",
              "low_resolution_web_asset", "degradation_ground_truth", "downloaded_at_utc"]
    with (root / "manifest.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(records)


def preview(root):
    records = json.loads((root / "metadata/manifest.json").read_text(encoding="utf-8"))
    out = root / "previews"
    out.mkdir(exist_ok=True)
    # Replace only contact sheets generated by this script; keep all originals intact.
    for previous in out.glob("contact_[0-9][0-9].jpg"):
        previous.unlink()
    font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 14)
    cards = []
    for r in records:
        card = Image.new("RGB", (280, 250), "#ffffff")
        with Image.open(root / r["relative_path"]) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((268, 193))
            card.paste(im, ((280-im.width)//2, (198-im.height)//2))
        draw = ImageDraw.Draw(card)
        draw.text((8, 201), f"{r['id']}  {r['width']}x{r['height']}", fill="#111111", font=font)
        draw.text((8, 224), r["image_title"][:17] or r["category"], fill="#333333", font=font)
        cards.append(card)
    for start in range(0, len(cards), 20):
        sheet = Image.new("RGB", (1400, 1000), "#dddddd")
        for i, card in enumerate(cards[start:start+20]):
            sheet.paste(card, ((i % 5)*280, (i//5)*250))
        sheet.save(out / f"contact_{start//20+1:02d}.jpg", quality=88)
    escaped = html.escape
    gallery = ['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>图像评测集原图预览</title>',
               '<style>body{font-family:system-ui;margin:28px;background:#f4f6fa}h1{font-size:25px}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}article{background:white;padding:14px;border-radius:12px}img{width:100%;height:230px;object-fit:contain}p{font-size:13px;overflow-wrap:anywhere}select{padding:9px;margin:12px 0}</style>',
               f'<h1>公开网页原图种子集 共 {len(records)} 张</h1><p>图片文件保持下载字节。网页显示缩放只用于浏览。未配对真值图；上游修图历史与训练重合均未知。</p>',
               '<label>类别 <select id="filter"><option value="">全部</option>']
    for category in dict.fromkeys(r["category"] for r in records):
        gallery.append(f'<option>{escaped(category)}</option>')
    gallery.append('</select></label><main>')
    for r in records:
        compatibility = "尺寸在项目文档记载范围内" if r.get("within_documented_input_limits") else "源图超出项目文档记载尺寸，勿直接送入接口"
        gallery.append(f'<article data-category="{escaped(r["category"])}"><a href="{escaped(r["relative_path"])}"><img loading="lazy" src="{escaped(r["relative_path"])}"></a><p><b>{r["id"]} · {escaped(r["image_title"] or r["page_title"])}</b><br>{escaped(r["category"])}<br>{r["width"]} × {r["height"]} · {r["bytes"]/1024:.0f} KB<br>{compatibility}<br><a href="{escaped(r["page_url"])}">来源页面</a> · {escaped(r["rights_status"])}<br>质检：{escaped(r["visual_review"])}<br>{escaped(r["quality_tags"])}</p></article>')
    gallery.append('</main><script>document.getElementById("filter").onchange=function(){document.querySelectorAll("article").forEach(e=>e.hidden=!!this.value&&e.dataset.category!==this.value)}</script></html>')
    (root / "index.html").write_text("\n".join(gallery), encoding="utf-8")


def verify(root):
    records = json.loads((root / "metadata/manifest.json").read_text(encoding="utf-8"))
    hashes, failures, near = {}, [], []
    for r in records:
        p = root / r["relative_path"]
        try:
            data = p.read_bytes()
            assert hashlib.sha256(data).hexdigest() == r["sha256"], "SHA256 mismatch"
            info = image_info(data)
            assert (info["width"], info["height"]) == (r["width"], r["height"]), "Dimension mismatch"
            assert r["sha256"] not in hashes, "Duplicate bytes"
            hashes[r["sha256"]] = r["id"]
        except Exception as e:
            failures.append({"id": r["id"], "error": str(e)})
    for i, a in enumerate(records):
        for b in records[i+1:]:
            dist = (int(a["dhash"], 16) ^ int(b["dhash"], 16)).bit_count()
            if dist <= 5:
                near.append({"id1": a["id"], "id2": b["id"], "dhash_distance": dist,
                             "note": "Candidate visual similarity only; inspect manually"})
    result = {"checked_files": len(records), "unique_sha256": len(hashes), "failures": failures,
              "total_bytes": sum(r["bytes"] for r in records), "categories": {}, "near_duplicate_candidates": near}
    for r in records:
        result["categories"][r["category"]] = result["categories"].get(r["category"], 0) + 1
    json_write(root / "metadata/verification.json", result)
    export_csv(root, records)
    preview(root)
    print(json.dumps(result, ensure_ascii=False, indent=2), flush=True)
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    modes = parser.add_mutually_exclusive_group(required=True)
    for flag in ("discover", "download", "verify"):
        modes.add_argument("--" + flag, action="store_true")
    args = parser.parse_args()
    if args.discover:
        discover(args.root)
    elif args.download:
        download(args.root)
    else:
        verify(args.root)
