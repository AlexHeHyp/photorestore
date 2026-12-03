"""Measure degradation cues and create provisional, auditable severity labels.

No ground-truth restoration pairs, no learned MOS predictions, no forced grade quotas.
Measurements and preview crops are derived artifacts; source images are never saved.
"""
from __future__ import annotations
import argparse
from collections import Counter
import concurrent.futures as cf
import hashlib
import json
import math
from pathlib import Path
import re

import cv2
import numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont

from expand_dataset import write_json,CATS
cv2.setNumThreads(1)


def analysis_rgb(original):
    """Composite transparency only in derived analysis/previews, never save originals."""
    im=ImageOps.exif_transpose(original)
    if im.mode in {"RGBA","LA"} or "transparency" in im.info:
        rgba=im.convert("RGBA");back=Image.new("RGBA",rgba.size,"white");back.alpha_composite(rgba)
        return back.convert("RGB")
    return im.convert("RGB")


def block_signal(g):
    values=[]
    for delta in [np.abs(np.diff(g,axis=1)),np.abs(np.diff(g,axis=0)).T]:
        phases=[]
        for offset in range(8):
            v=delta[:,offset::8]
            v=v[(v>0)&(v<45)]
            phases.append(float(v.mean()) if v.size else 0)
        values.append(max(phases)-float(np.median(phases)))
    return max(values)


def patch_stats(g):
    g=g.astype(np.float32)
    sx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3)
    sy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3)
    mag=np.sqrt(sx*sx+sy*sy)
    lap=cv2.Laplacian(g,cv2.CV_32F)
    energy=float(np.mean(mag*mag))
    focus=float(np.mean(lap*lap)/(energy+1e-5))
    contrast=float(np.percentile(g,95)-np.percentile(g,5))
    peaks=(mag>=cv2.dilate(mag,np.ones((3,3),np.uint8)))&(mag>max(25,float(np.percentile(mag,93))))
    peaks[:8]=False;peaks[-8:]=False;peaks[:,:8]=False;peaks[:,-8:]=False
    yy,xx=np.where(peaks)
    if len(xx)>120:
        idx=np.linspace(0,len(xx)-1,120).astype(int);xx=xx[idx];yy=yy[idx]
    widths=[]
    if len(xx):
        nx=sx[yy,xx]/(mag[yy,xx]+1e-6);ny=sy[yy,xx]/(mag[yy,xx]+1e-6)
        positions=np.arange(-6,7,dtype=np.float32)
        mx=xx[:,None].astype(np.float32)+nx[:,None]*positions
        my=yy[:,None].astype(np.float32)+ny[:,None]*positions
        profiles=cv2.remap(mag,mx,my,cv2.INTER_LINEAR)
        for row in profiles:
            half=row[6]*.5;l=6;r=6
            while l>0 and row[l-1]>=half:l-=1
            while r<12 and row[r+1]>=half:r+=1
            widths.append(r-l+1)
    residual=cv2.filter2D(g,cv2.CV_32F,np.array([[1,-2,1],[-2,4,-2],[1,-2,1]],np.float32))
    flat=(mag<np.percentile(mag,35))&(g>10)&(g<245)
    sig=float(np.median(np.abs(residual[flat]))/(.6745*6)) if flat.sum()>100 else 0.
    return dict(focus_ratio=focus,edge_width=float(np.median(widths)) if widths else None,
                contrast=contrast,noise_sigma=sig,edge_energy=energy,block_excess=block_signal(g))


def measure_one(arg):
    root,r=arg;cache=root/("metadata/"+r.get("quality_cache_version","v2")+"/quality_cache")/(r["sha256"]+".json")
    if cache.exists():return json.loads(cache.read_text(encoding="utf-8"))
    try:
        with Image.open(root/r["relative_path"]) as original:
            q=original.quantization.get(0) if hasattr(original,"quantization") and original.quantization else None
            im=analysis_rgb(original)
            w,h=im.size
            small=im.copy();small.thumbnail((1400,1400))
            gray=cv2.cvtColor(np.array(small),cv2.COLOR_RGB2GRAY)
            hist=np.histogram(gray,bins=256,range=(0,256))[0].astype(float);hist=hist[hist>0];hist/=hist.sum()
            entropy=float(-np.sum(hist*np.log2(hist)))
            patches=[]
            pw,ph=min(320,w),min(320,h)
            for cy in [.25,.5,.75]:
                for cx in [.25,.5,.75]:
                    x=max(0,min(w-pw,int(w*cx-pw/2)));y=max(0,min(h-ph,int(h*cy-ph/2)))
                    a=np.array(im.crop((x,y,x+pw,y+ph)))
                    g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY)
                    stats=patch_stats(g);stats["bbox"]=[x,y,x+pw,y+ph];patches.append(stats)
            meaningful=[p for p in patches if p["edge_energy"]>40 and p["contrast"]>8]
            best=sorted(meaningful or patches,key=lambda p:p["edge_energy"],reverse=True)[:3]
            focus=float(np.median([p["focus_ratio"] for p in best]))
            widths=[p["edge_width"] for p in best if p["edge_width"] is not None]
            # Character fragments are a supporting cue, never a stand-alone degradation label.
            _,binary=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)
            n,_,cc,_=cv2.connectedComponentsWithStats(binary,8)
            chars=cc[1:];chars=chars[(chars[:,4]>2)&(chars[:,4]<500)&(chars[:,2]<60)&(chars[:,3]<70)]
            result={"sha256":r["sha256"],"id":r["id"],"native_size":[w,h],"analysis_preview_size":list(small.size),
                    "entropy":round(entropy,3),"mean_luminance":round(float(gray.mean()),2),
                    "dark_pixel_fraction":round(float((gray<24).mean()),4),"bright_pixel_fraction":round(float((gray>245).mean()),4),
                    "native_focus_ratio":round(focus,4),"native_edge_width_median":float(np.median(widths)) if widths else None,
                    "native_noise_sigma":round(float(np.median([p["noise_sigma"] for p in best])),3),
                    "native_block_excess":round(float(np.median([p["block_excess"] for p in best])),3),
                    "jpeg_luma_quantization_mean":round(float(np.mean(q)),2) if q else None,
                    "active_patch_contrast":round(float(np.median([p["contrast"] for p in best])),2),
                    "active_patch_bbox":best[0]["bbox"],"small_component_count":len(chars),
                    "small_component_height_median":float(np.median(chars[:,3])) if len(chars) else None,
                    "measurement_method":"native 320px patches; whole-image preview at max1400 for layout only"}
            write_json(cache,result);return result
    except Exception as e:
        return {"sha256":r["sha256"],"id":r["id"],"error":str(e)}


def measure(root):
    records=json.loads((root/"metadata/manifest.json").read_text(encoding="utf-8"));results=[]
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for i,v in enumerate(pool.map(measure_one,[(root,r) for r in records])):
            results.append(v)
            if (i+1)%100==0:print("QUALITY measured",i+1,"/",len(records),flush=True)
    write_json(root/"metadata/v2/quality_measurements.json",results)
    for cat in CATS:
        ids={r["id"] for r in records if r["category"]==cat};rr=[v for v in results if v["id"] in ids and "error" not in v]
        print(cat,"count",len(rr),{k:[round(float(np.percentile([v[k] for v in rr if v[k] is not None],p)),3) for p in [10,50,90]] for k in ["native_focus_ratio","native_edge_width_median","native_noise_sigma","native_block_excess"] if rr},flush=True)


def initial_label(r,m):
    if "error" in m:return "D_待复核","测量失败",[m["error"]],"低"
    focus=m["native_focus_ratio"];width=m["native_edge_width_median"] or 0
    noise=m["native_noise_sigma"];block=m["native_block_excess"];contrast=m["active_patch_contrast"]
    q=m["jpeg_luma_quantization_mean"] or 0
    cat=r["category"];signals=[];severe=0;mild=0
    if width>=5 and focus<.065:
        signals.append("原尺寸强边缘宽化且高频细节偏弱");severe+=1
    elif width>=3 and focus<.13:
        signals.append("原尺寸边缘存在柔化线索");mild+=1
    if block>=2.2 and q>=70:
        signals.append("JPEG粗量化伴随8像素栅格边界突变");severe+=1
    elif block>=1.1 and q>=40:
        signals.append("JPEG压缩与块边界线索");mild+=1
    if noise>=8:
        signals.append("平缓区域高频噪声较强");severe+=1
    elif noise>=3:
        signals.append("平缓区域存在噪声或细颗粒线索");mild+=1
    if contrast<25 and m["entropy"]>3.5:
        signals.append("有效细节区明暗对比很低");mild+=1
    native_small=max(r["width"],r["height"])<650
    if cat in {CATS[6],CATS[12]} and native_small and m["small_component_count"]>250 and (m["small_component_height_median"] or 99)<=4:
        signals.append("小尺寸文档的正文细节呈大量微小碎片，需重点复核可读性");severe+=1
    if severe:
        return "C_明显退化","存在较强退化线索",signals,"中"
    if mild:
        # Soft artistic edges, weave and fine printed strokes need contextual inspection.
        if cat in {CATS[2],CATS[4],CATS[7]} and all("边缘" in s or "颗粒" in s for s in signals):
            return "D_待复核","笔触或材质与退化难区分",signals,"低"
        return "B_轻度退化","存在轻度退化线索",signals,"中"
    if m["entropy"]<1.6 or contrast<9:
        return "D_待复核","内容过于平坦或低对比，自动判断不可靠",["不能仅据此认定模糊或清晰"],"低"
    return "A_较清晰","未检出明显退化线索",["原尺寸主要边缘较集中，未出现强噪声或明显块效应线索"],"中"


def grade(root):
    path=root/"metadata/manifest.json";records=json.loads(path.read_text(encoding="utf-8"))
    override_path=root/"metadata/v2/visual_overrides.json"
    overrides=json.loads(override_path.read_text(encoding="utf-8")) if override_path.exists() else {}
    out=[]
    for r in records:
        cache=root/("metadata/"+r.get("quality_cache_version","v2")+"/quality_cache")/(r["sha256"]+".json")
        if not cache.exists():raise ValueError("Missing quality measurement for "+r["id"])
        m=json.loads(cache.read_text(encoding="utf-8"));level,reason,signals,confidence=initial_label(r,m)
        r.update(degradation_level=level,degradation_reason=reason,degradation_signals=signals,degradation_confidence=confidence,
                 rule_initial_level=level,rule_initial_reason=reason,quality_rule_signals=signals,
                 degradation_label_status="规则初筛，未作为退化真值验证",quality_metrics=m,
                 low_resolution_web_asset=max(r["width"],r["height"])<650)
        if r["id"] in overrides:r.update(overrides[r["id"]])
        out.append(r)
    write_json(path,out)
    print("DEGRADATION",dict(Counter(r["degradation_level"] for r in out)),flush=True)


def sheets(root):
    records=json.loads((root/"metadata/manifest.json").read_text(encoding="utf-8"))
    records.sort(key=lambda r:(r["category"],r["id"]))
    folder=root/"previews/v2_review";folder.mkdir(parents=True,exist_ok=True)
    font=ImageFont.truetype("C:/Windows/Fonts/msyh.ttc",12)
    layouts=[]
    for offset in range(0,len(records),30):
        batch=records[offset:offset+30];canvas=Image.new("RGB",(1440,1680),"#e6e9ef");draw=ImageDraw.Draw(canvas)
        entries=[]
        for i,r in enumerate(batch):
            col,row=i%6,i//6;x,y=col*240,row*336
            with Image.open(root/r["relative_path"]) as src:
                im=analysis_rgb(src)
                fit=im.copy();fit.thumbnail((232,144))
                canvas.paste(fit,(x+(240-fit.width)//2,y+(146-fit.height)//2))
                bbox=r["quality_metrics"]["active_patch_bbox"]
                crop=im.crop(bbox)
                # Centre a 224x112 crop, never enlarge it: one source pixel is one preview pixel.
                left=max(0,(crop.width-224)//2);top=max(0,(crop.height-112)//2)
                crop=crop.crop((left,top,min(crop.width,left+224),min(crop.height,top+112)))
                canvas.paste(crop,(x+(240-crop.width)//2,y+150))
            color={"A":"#0c714c","B":"#ad6500","C":"#b52831","D":"#665399"}.get(r.get("degradation_level","D")[0],"#333333")
            draw.text((x+5,y+268),f"{r['id']}  {r['width']}x{r['height']}",font=font,fill="#111111")
            draw.text((x+5,y+287),r.get("degradation_level","待分级"),font=font,fill=color)
            draw.text((x+5,y+306),(r["image_title"] or r.get("page_title", ""))[:17],font=font,fill="#333333")
            entries.append({"id":r["id"],"category":r["category"],"position":i,"level":r.get("degradation_level"),"title":r["image_title"][:80]})
        name=f"review_{offset//30+1:02d}.jpg";canvas.save(folder/name,quality=90)
        layouts.append({"sheet":name,"entries":entries})
    write_json(root/"metadata/v2/review_sheet_layouts.json",layouts)
    print("REVIEW sheets",len(layouts),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("root",type=Path);p.add_argument("command",choices=["measure","grade","sheets"])
    a=p.parse_args();globals()[a.command](a.root.resolve())
