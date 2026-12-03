"""Extract existing JPEG payloads from publicly accessible PDFs without re-encoding.

No PDF rasterization, no image generation, no restoration. JPEG /DCTDecode streams only.
"""
from collections import Counter
from datetime import datetime,timezone
import hashlib
import io
import json
from pathlib import Path
import sys
import requests
from pypdf import PdfReader
from expand_dataset import CATS,TARGETS,write_json
from collect_public_images import image_info

root=Path(sys.argv[1]).resolve();path=root/"metadata/manifest.json"
records=json.loads(path.read_text(encoding="utf-8"))
sources=[
 "https://indico.ihep.ac.cn/event/24476/attachments/92568/121015/第二轮会通知扫描版.pdf",
 "https://www.fengshun.gov.cn/attachment/0/234/234317/2876314.pdf",
 "https://rsj.nanjing.gov.cn/njsrlzyhshbzj/202603/P020260316376009111220.pdf",
 "https://www.xixianxinqu.gov.cn/web_files/xixianxinqu/file/2026/08/19/202608191150175700122.pdf",
 "https://jtw.beijing.gov.cn/xxgk/ztbxx/202306/P020230628638597114822.pdf",
 "https://jtyst.xinjiang.gov.cn/xjjtysj/zwgg/202305/61ba117121ee4adf93f1e4e7028bc134/files/3.国道216线恰库尔图镇至马依喀腊水土保持监测总结报告.pdf",
]
extra=root/"metadata/v2/pdf_web_sources.json"
if extra.exists():
    for row in json.loads(extra.read_text(encoding="utf-8")):
        u=row["url"].split("#",1)[0]
        if ".pdf" in u.lower() and any(host in u for host in [".gov.cn/",".edu.cn/"]):sources.append(u)
previous_log=root/"metadata/v2/pdf_extraction_log.json"
previous=json.loads(previous_log.read_text(encoding="utf-8")) if previous_log.exists() else []
previous_errors={v["url"] for v in previous if v.get("error")}
seen={r["sha256"] for r in records};counts=Counter(r["category"] for r in records)
n=max([int(r["id"].split("_")[-1]) for r in records if r["id"].startswith("PDF_")]+[0])
logs=list(previous);folder=root/"metadata/v2/source_containers";folder.mkdir(parents=True,exist_ok=True)
for u in sources:
    if counts[CATS[12]]>=TARGETS[CATS[12]]:break
    if u in previous_errors:continue
    try:
        key=hashlib.sha256(u.encode()).hexdigest()[:16];pdf_path=folder/(key+".pdf")
        if not pdf_path.exists():
            response=requests.get(u,timeout=(6,25),stream=True);response.raise_for_status()
            parts=[];size=0
            for chunk in response.iter_content(128*1024):
                size+=len(chunk)
                if size>45*1024*1024:raise ValueError("PDF exceeds 45 MiB")
                parts.append(chunk)
            content=b"".join(parts)
            if not content.startswith(b"%PDF"):raise ValueError("Not a PDF")
            pdf_path.write_bytes(content)
        pdf_bytes=pdf_path.read_bytes();pdf_sha=hashlib.sha256(pdf_bytes).hexdigest();reader=PdfReader(io.BytesIO(pdf_bytes))
        taken=0
        for page_no,p in enumerate(reader.pages,1):
            if taken>=12 or counts[CATS[12]]>=TARGETS[CATS[12]]:break
            resources=p.get("/Resources")
            if resources is None:continue
            xobjects=resources.get_object().get("/XObject")
            if xobjects is None:continue
            for name,reference in xobjects.get_object().items():
                obj=reference.get_object()
                if obj.get("/Subtype")!="/Image" or obj.get("/Filter")!="/DCTDecode":continue
                w,h=int(obj.get("/Width",0)),int(obj.get("/Height",0))
                if min(w,h)<600 or w*h<600000:continue
                ratio=float(p.mediabox.width)/float(p.mediabox.height)
                if abs(w/h-ratio)>.15:continue
                if obj.get("/Decode") or obj.get("/SMask") or obj.get("/ImageMask"):continue
                data=obj._data  # Original JPEG encoded stream, not pypdf/Pillow re-save.
                if not data.startswith(b"\xff\xd8"):continue
                info=image_info(data);sha=hashlib.sha256(data).hexdigest()
                if sha in seen:continue
                n+=1;ident=f"PDF_{n:04d}";cat=CATS[12];rel=f"{cat}/{ident}.jpg";dest=root/rel
                with dest.open("xb") as out:out.write(data)
                seen.add(sha);counts[cat]+=1;taken+=1
                records.append({**info,"id":ident,"category":cat,"relative_path":rel,"bytes":len(data),"sha256":sha,
                  "image_title":f"公开文档原始扫描JPEG 第{page_no}页 {name}","page_url":u,"image_url":u,"download_resolved_url":u,
                  "page_title":"公开PDF中的原始扫描页面","publisher":"原公开PDF发布机构，见来源地址","source_group":u,
                  "input_type":"PDF内原有JPEG扫描页；直接提取DCT编码流；未做渲染",
                  "origin_container":"PDF","pdf_source_relative_path":pdf_path.relative_to(root).as_posix(),"pdf_sha256":pdf_sha,
                  "pdf_page_number":page_no,"pdf_image_object":str(name),"pdf_object_id":getattr(reference,"idnum",None),
                  "local_image_processing":"none; original PDF DCT JPEG stream bytes preserved",
                  "restoration_history":"unknown upstream; no restoration applied locally","training_overlap":"unknown; not acquired from a benchmark dataset",
                  "reference_pair":"none","visual_review":"等待逐图视觉初筛","quality_tags":"原有扫描文档JPEG",
                  "rights_status":"公开访问候选；未取得开放再许可；沿用来源使用限制","rights_url":u,"acquisition_batch":"v2_pdf_original_jpeg",
                  "downloaded_at_utc":datetime.now(timezone.utc).isoformat(),
                  "within_documented_input_limits":max(w,h)<=8192 and min(w,h)<=6144 and len(data)<=20*1024*1024})
                if counts[cat]>=TARGETS[cat]:break
        logs.append({"url":u,"pages":len(reader.pages),"extracted_original_jpegs":taken,"pdf_sha256":pdf_sha})
        write_json(path,records);print("PDF",u,"raw JPEG images",taken,"total",len(records),flush=True)
    except Exception as e:
        logs.append({"url":u,"error":str(e)});print("PDF ERROR",u,str(e)[:160],flush=True)
write_json(root/"metadata/v2/pdf_extraction_log.json",logs)
