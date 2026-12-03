"""Re-download only reviewed files from manifest.json, enforcing expected SHA256.

python -X utf8 download_manifest.py D:/work/Collect-Dataset
Existing matching files are skipped. Changed remote files never replace originals.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import requests


def get_bytes(url, referer, limit):
    response=requests.get(url,headers={"User-Agent":"PhotoRestoreEvaluationResearch/1.0","Referer":referer},
                          timeout=(6,25),stream=True)
    response.raise_for_status();chunks=[];size=0
    for chunk in response.iter_content(128*1024):
        size+=len(chunk)
        if size>limit:raise ValueError("Download exceeds byte limit")
        chunks.append(chunk)
    return b"".join(chunks)


def source_bytes(record, root):
    if record.get("origin_container")!="PDF":
        return get_bytes(record["image_url"],record["page_url"],35*1024*1024)
    import io
    from pypdf import PdfReader
    container=(root/record["pdf_source_relative_path"]).resolve()
    if not container.is_relative_to(root):raise ValueError("PDF path escaped collection root")
    payload=container.read_bytes() if container.exists() else get_bytes(record["image_url"],record["page_url"],50*1024*1024)
    if hashlib.sha256(payload).hexdigest()!=record["pdf_sha256"]:raise ValueError("PDF source changed; SHA256 mismatch")
    reader=PdfReader(io.BytesIO(payload));page=reader.pages[record["pdf_page_number"]-1]
    obj=page["/Resources"]["/XObject"][record["pdf_image_object"]].get_object()
    if obj.get("/Filter")!="/DCTDecode":raise ValueError("Expected original JPEG /DCTDecode stream")
    return obj._data

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("root", type=Path)
parser.add_argument("--verify-only", action="store_true", help="No network or writes; verify local originals only")
args = parser.parse_args()
root = args.root.resolve()
records = json.loads((root / "metadata/manifest.json").read_text(encoding="utf-8"))
failed, downloaded, checked = [], 0, 0
for r in records:
    dest = (root / r["relative_path"]).resolve()
    if not dest.is_relative_to(root):
        raise ValueError("Destination escaped collection root")
    if dest.exists():
        if hashlib.sha256(dest.read_bytes()).hexdigest() != r["sha256"]:
            failed.append((r["id"], "Existing file does not match manifest; left unchanged"))
        else:
            checked += 1
        continue
    if args.verify_only:
        failed.append((r["id"], "Missing file"))
        continue
    try:
        data = source_bytes(r,root)
        if hashlib.sha256(data).hexdigest() != r["sha256"]:
            raise ValueError("Remote image changed; expected SHA256 does not match")
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as out:
            out.write(data)
        downloaded += 1
        print("Downloaded", r["id"], flush=True)
    except Exception as e:
        failed.append((r["id"], str(e)))
print(json.dumps({"checked": checked, "downloaded": downloaded, "failures": failed}, ensure_ascii=False, indent=2))
sys.exit(bool(failed))
