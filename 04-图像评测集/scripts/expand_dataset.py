"""Expand the existing collection from public individual webpages, never alter originals.

Commands: plan, discover, download, status. All progress is saved under metadata/v2.
"""
from __future__ import annotations
import argparse
from collections import Counter
import concurrent.futures as cf
from datetime import datetime, timezone
import hashlib
import html as html_std
import json
from pathlib import Path
import re
import threading
import time
from urllib.parse import urljoin, urlsplit, unquote

import requests
from lxml import html

from collect_public_images import image_info

CATS = [
    "01_电商数码商品", "02_电商家居小商品", "03_织物服饰与重复纹样", "04_平面设计海报与信息图",
    "05_绘画插画与笔触", "06_线条与图样设计", "07_古籍印刷文档", "08_手写书法与印章",
    "09_室内空间与建筑", "10_动物毛发与羽毛", "11_食品与包装静物", "12_夜间街景与灯光", "13_现代文档表格与扫描件",
    "14_历史人物与生活照片",
]
TARGETS = dict(zip(CATS, [75,85,65,90,90,75,90,75,80,70,65,70,70]))
UA = "PhotoRestoreResearch/2.0 (public webpage image sampling; no restoration)"
LOCKS = {}
LOCK = threading.Lock()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    # Short-lived Windows readers/antivirus can hold the destination during an
    # atomic replacement. Retry the same durable temporary file; never rewrite
    # image bytes or discard the recorded provenance on this transient error.
    import time
    for attempt in range(20):
        try:
            temp.replace(path)
            break
        except PermissionError:
            if attempt == 19:
                raise
            time.sleep(.1)


def host_lock(url):
    host = urlsplit(url).netloc
    with LOCK:
        return LOCKS.setdefault(host, threading.Semaphore(2))


def page(url, ajax=False):
    headers = {"User-Agent": UA}
    if ajax:
        headers.update({"X-Requested-With": "XMLHttpRequest", "Referer": "https://www.dpm.org.cn/ancients.html"})
    with host_lock(url):
        r = requests.get(url, headers=headers, timeout=(5, 15))
    r.raise_for_status()
    # UTF-8 is used by these source sites; HTML meta declarations are honoured by lxml.
    raw = r.content
    meta = re.search(br'charset=["\s]*([a-zA-Z0-9_-]+)', raw[:5000])
    encoding = meta.group(1).decode() if meta else "utf-8"
    text = raw.decode(encoding, errors="replace")
    doc = html.fromstring(text, base_url=r.url)
    return doc, text, r.url


def anchors(doc, base):
    result = []
    for a in doc.xpath('//a[@href]'):
        url = urljoin(base, html_std.unescape(a.get("href", "")))
        if url.startswith(("http://", "https://")):
            result.append((url, " ".join(a.text_content().split())))
    return result


def plan(root):
    specs, errors = [], []
    def add(cat, url, publisher, mode="article", limit=4, title="", **kwargs):
        specs.append(dict(category=cat, page_url=url, publisher=publisher, mode=mode, per_page_limit=limit, title=title, **kwargs))
    # Stratified, individual museum pages; no computer-vision dataset packages.
    indexes = []
    for kind, cid, pages, cat in [
        ("embroiders",96,[1,2,4,5,6,7,8],CATS[2]),
        ("paints",91,[3,9,16,24,33,44,55,66,79,91],CATS[4]),
        ("handwritings",92,[2,6,15,22,32,42,52,62],CATS[7]),
        ("ancient",179,[11,12,13,14,15,16,17,18,19],CATS[6]),
        ("ancient",179,[1,2,3,4,5],CATS[5]),
    ]:
        for n in pages:
            url=f"https://www.dpm.org.cn/searchs/{kind}.html?category_id={cid}&pagesize=12&p={n}"
            if kind=="ancient": url+="&tpl_file=galleries_read3"
            indexes.append((url,kind,cat))
    def museum_index(item):
        url, kind, cat = item
        try:
            d,_,resolved=page(url,True)
            found=[]
            for link,title in anchors(d,resolved):
                path=urlsplit(link).path
                if not path.startswith(("/collection/", "/ancient/")): continue
                if cat==CATS[5] and not re.search("图样|舆图|地图|图式|圖",title): continue
                if cat==CATS[6] and re.search("图样|写本|抄本|手稿",title): continue
                found.append(dict(category=cat,page_url=link,publisher="故宫博物院",mode="museum",per_page_limit=3 if kind=="ancient" else 2,title=title,discovery_page=url))
            return found,None
        except Exception as e:return [],{"url":url,"error":str(e)}
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        for i,(items,error) in enumerate(pool.map(museum_index,indexes)):
            specs.extend(items)
            if error:errors.append(error)
            if i%10==0:print("PLAN museum indexes",i+1,"source pages",len(specs),flush=True)
    # Broad product range from explicit source-page image tags.
    add("auto_mi", "https://www.mi.com/shop", "小米", "mi", 250)
    # Graphic design: the official infographic listings contain individual image pages.
    for index in ["https://www.nda.gov.cn/sjj/zwgk/ytdd/list/index_pc_1.html", "https://www.nda.gov.cn/sjj/zwgk/ytdd/list/index_pc_2.html", "https://www.ndrc.gov.cn/xxgk/jd/zctj/"]:
        try:
            d,_,resolved=page(index)
            for u,t in anchors(d,resolved):
                if (("/ytdd/" in u and u.endswith("_pc.html")) or ("一图" in t and "/zctj/" in u)):
                    add(CATS[3],u,"国家数据局" if "nda.gov" in u else "国家发展改革委",limit=4,title=t,discovery_page=index)
        except Exception as e:errors.append({"url":index,"error":str(e)})
    # Original notices and published forms; do not download participant name lists.
    for index in ["https://www.ahdzj.gov.cn/gis/content/channel/6229af6c85c339006a005e0a/", "https://www.ahdzj.gov.cn/gis/"]:
        try:
            d,_,resolved=page(index)
            for u,t in anchors(d,resolved):
                if "/content/detail/" in u and re.search("通知|通告|邀请函",t) and not re.search("获奖|名单|聘|录用",t):
                    add(CATS[12],u,"安徽省地质矿产勘查局",limit=5,title=t,discovery_page=index)
        except Exception as e:errors.append({"url":index,"error":str(e)})
    # Food article pages, scoped to article body to exclude recommendation rails.
    for index in ["https://www.chinadaily.com.cn/food/", "https://www.chinadaily.com.cn/life/food"]:
        try:
            d,_,resolved=page(index)
            for u,t in anchors(d,resolved):
                if "/a/" in u and t and not re.search(r"expert|Pike|EP \d|video|chef|interview",t,re.I):
                    add(CATS[10],u,"中国日报网",limit=4,title=t,discovery_page=index)
        except Exception as e:errors.append({"url":index,"error":str(e)})
    # Expand wearable / computer / audio products through observed product links only.
    for index in ["https://consumer.huawei.com/cn/", "https://consumer.huawei.com/cn/phones/", "https://consumer.huawei.com/cn/tablets/", "https://consumer.huawei.com/cn/wearables/", "https://consumer.huawei.com/cn/audio/", "https://consumer.huawei.com/cn/laptops/"]:
        try:
            d,_,resolved=page(index)
            for u,t in anchors(d,resolved):
                if re.search(r"/cn/(phones|tablets|wearables|headphones|laptops|monitors)/[^/?]+/$",u):
                    add(CATS[0],u,"华为",mode="huawei",limit=3,title=t,discovery_page=index)
        except Exception as e:errors.append({"url":index,"error":str(e)})
    # Beijing Zoo has a public species catalogue and article pages.
    for index in ["https://www.bjzoo.com/protectAnimalKnowledgeBase.html", "https://www.bjzoo.com/activityNewsInsideOutsidePark.html", "https://www.bjzoo.com/protectAnimalFunKnowledge.html"]:
        try:
            d,text,resolved=page(index)
            links=anchors(d,resolved)
            for e in d.xpath('//*[@data-url]'):
                links.append((urljoin(resolved,e.get("data-url")),e.get("data-title", "") or " ".join(e.text_content().split())))
            for u,t in links:
                if re.search(r"content_\d+\.html",u) and re.search("熊|虎|豹|猴|猿|鸟|鹮|鹤|企鹅|鹿|斑马|动物|兽|獭|狮|象|龟|犀",t) and not re.search("会议|活动|招聘|科普周|修复|AI",t):
                    add(CATS[9],u,"北京动物园",limit=5,title=t,discovery_page=index)
        except Exception as e:errors.append({"url":index,"error":str(e)})
    # Keep one specification per category and page. Existing records stay untouched.
    unique={}
    for s in specs:unique[(s["category"],s["page_url"])]=s
    path=root/"metadata/v2/source_plan.json"
    write_json(path,list(unique.values()))
    write_json(root/"metadata/v2/planning_errors.json",errors)
    print("PLAN complete",len(unique),"sources",dict(Counter(s["category"] for s in unique.values())),flush=True)


def parse_images(spec):
    try:
        d,text,resolved=page(spec["page_url"])
        title=" ".join(d.xpath('string(//title)').split()) or spec.get("title", "")
        # Exclude published restoration outputs and AI restoration case galleries.
        if re.search(r"AI.{0,12}(修复|restor)|修复前后|before.and.after|AI.enhanced",title,re.I):
            return [],{"url":resolved,"error":"Restoration demonstration excluded"}
        mode=spec.get("mode","article")
        if mode=="museum":nodes=d.xpath('//img[@data-img]')
        elif mode=="zoo":nodes=d.xpath('//img[contains(@src,"uploadedFiles")]')
        elif mode=="photo_post":nodes=d.xpath('//article[contains(@class,"post-content")]//img[contains(@src,"photo.tuchong.com")]')
        elif mode=="ikea":
            found=re.findall(r'https://[^\s"<>\\]+/images/products/[^\s"<>\\]+\.(?:jpg|jpeg|png)',text)
            items=[];products=set()
            for u in dict.fromkeys(found):
                name=urlsplit(u).path.rsplit('/',1)[-1].split('__')[0]
                if name in products:continue
                products.add(name)
                items.append(html.fromstring('<img/>'))
                items[-1].set('src',u);items[-1].set('alt',name.replace('-',' '))
            nodes=items
        elif mode in {"mi","huawei"}:nodes=d.xpath('//img')
        else:
            containers=d.xpath('//*[@id="Content" or @id="UCAP-CONTENT" or @id="Zoom" or @id="zoom" or contains(@class,"TRS_Editor") or contains(@class,"article-content") or contains(@class,"news-content") or contains(@class,"newsContent") or contains(@class,"contentDetail")]')
            nodes=containers[0].xpath('.//img') if containers else d.xpath('//img')
        candidates=[];seen=set()
        for el in nodes:
            attrs=dict(el.attrib)
            u=next((attrs[k] for k in ["data-original","data-img","data-src","data-lazy-src","src"] if attrs.get(k) and not attrs[k].startswith("data:")), "")
            if not u:continue
            u=urljoin(resolved,html_std.unescape(u))
            if not u.startswith(("http://","https://")):continue
            if re.search(r"\.svg|\.gif|logo|icon|qrcode|weixin|placeholder|/common/|sidebar|footer|header|wechat|blank|share|copyright|btn_|button",u,re.I):continue
            if u in seen:continue
            seen.add(u)
            label=attrs.get("data-option") or attrs.get("alt") or attrs.get("title") or ""
            if not label and mode=="mi":
                parents=el.xpath('ancestor::a[1]')
                if parents:label=" ".join(parents[0].text_content().split())
            cat=spec["category"]
            if mode=="mi":
                if not label or re.search("查看全部|浏览更多|服务|保障|团购|充值|下载",label):continue
                cat=CATS[0] if re.search(r"手机|平板|笔记本|键盘|鼠标|耳机|音箱|手表|手环|Redmi Note|REDMI Note|Xiaomi \d|小米\d|Book|Pad|Buds|Watch|显示器|智能眼镜",label,re.I) else CATS[1]
            if mode=="huawei":
                if not re.search(r"(kv|hero|product|color|design|appearance|overview|intro|rear|camera|strap)",u,re.I):continue
                if re.search("people|portrait|charging|battery|payment|feature|sport|health|sleep|ecg|ui-|screen-|privacy",u,re.I):continue
            if mode=="museum" and re.search("函套|书衣|夹板|书面|封面",label) and cat in {CATS[6],CATS[7]}:continue
            if cat in {CATS[8],CATS[9],CATS[10],CATS[11]} and re.search(r"poster|rendering|artist.s|海报|二维码|LOGO",label,re.I):continue
            if spec.get("url_pattern") and not re.search(spec["url_pattern"],u,re.I):continue
            if spec.get("label_pattern") and not re.search(spec["label_pattern"],label):continue
            candidates.append({**spec,"category":cat,"image_url":u,"image_title":label or spec.get("title") or title,
                               "page_title":title,"page_resolved_url":resolved,"observed_image_attributes":attrs})
            if len(candidates)>=spec.get("per_page_limit",4):break
        return candidates,None
    except Exception as e:return [],{"url":spec["page_url"],"error":str(e)}


def discover(root):
    specs=json.loads((root/"metadata/v2/source_plan.json").read_text(encoding="utf-8"))
    dest=root/"metadata/v2/page_cache"
    dest.mkdir(parents=True,exist_ok=True)
    allc=[];errors=[]
    def task(s):
        key=hashlib.sha256((s["category"]+s["page_url"]).encode()).hexdigest()[:20]
        cache=dest/(key+".json")
        if cache.exists():
            v=json.loads(cache.read_text(encoding="utf-8"))
            return v["candidates"],v["error"]
        c,e=parse_images(s);write_json(cache,{"candidates":c,"error":e})
        return c,e
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        for i,(c,e) in enumerate(pool.map(task,specs)):
            allc.extend(c)
            if e:errors.append(e)
            if i%40==0:print("DISCOVER",i+1,"/",len(specs),"candidates",len(allc),flush=True)
    unique={}
    for c in allc:unique.setdefault((c["category"],c["image_url"]),c)
    write_json(root/"metadata/v2/candidates.json",list(unique.values()))
    write_json(root/"metadata/v2/discovery_errors.json",errors)
    print("DISCOVER complete",len(unique),dict(Counter(c["category"] for c in unique.values())),"errors",len(errors),flush=True)


def fetch(c):
    try:
        u=c["image_url"]
        with host_lock(u):
            r=requests.get(u,headers={"User-Agent":UA,"Referer":c["page_url"]},timeout=(5,20),stream=True)
            r.raise_for_status()
            buf=[];size=0
            for part in r.iter_content(128*1024):
                size+=len(part)
                if size>30*1024*1024:raise ValueError("File exceeds 30 MiB")
                buf.append(part)
        data=b"".join(buf);info=image_info(data)
        w,h=info["width"],info["height"]
        if min(w,h)<110 or max(w,h)<240 or w*h<40000:raise ValueError(f"Small decorative asset {w}x{h}")
        if max(w,h)>24000 or w*h>85000000:raise ValueError(f"Excessively large source {w}x{h}")
        if info["format"] not in {"JPEG","PNG","WEBP","TIFF"}:raise ValueError("Unsupported format")
        info.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),download_resolved_url=r.url,
                    content_type=r.headers.get("Content-Type",""),last_modified=r.headers.get("Last-Modified",""),
                    downloaded_at_utc=datetime.now(timezone.utc).isoformat())
        return c,data,info,None
    except Exception as e:return c,None,None,str(e)


def download(root):
    path=root/"metadata/manifest.json"
    records=json.loads(path.read_text(encoding="utf-8"))
    backup=root/"metadata/v2/baseline_93_manifest.json"
    if not backup.exists():write_json(backup,records)
    candidates=json.loads((root/"metadata/v2/candidates.json").read_text(encoding="utf-8"))
    seen={r["sha256"] for r in records};urls={r["image_url"] for r in records}
    canonical={(urlsplit(r["image_url"]).netloc,urlsplit(r["image_url"]).path) for r in records}
    counts=Counter(r["category"] for r in records)
    errors=[];n=max([int(r["id"].split("_")[-1]) for r in records if r["id"].startswith("V2_")]+[0])
    candidates=[c for c in candidates if c["image_url"] not in urls and counts[c["category"]]<TARGETS.get(c["category"],0)]
    # Batches prevent queuing downloads after a category is already full.
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for offset in range(0,len(candidates),24):
            batch=[c for c in candidates[offset:offset+24] if counts[c["category"]]<TARGETS.get(c["category"],0)]
            for c,data,info,error in pool.map(fetch,batch):
                if error:
                    errors.append({"url":c["image_url"],"category":c["category"],"error":error});continue
                cat=c["category"];key=(urlsplit(c["image_url"]).netloc,urlsplit(c["image_url"]).path)
                if info["sha256"] in seen or key in canonical or counts[cat]>=TARGETS[cat]:continue
                n+=1;image_id=f"V2_{n:05d}"
                ext={"JPEG":".jpg","PNG":".png","WEBP":".webp","TIFF":".tif"}[info["format"]]
                rel=f"{cat}/{image_id}{ext}"
                dst=root/rel;dst.parent.mkdir(parents=True,exist_ok=True)
                with dst.open("xb") as out:out.write(data)
                seen.add(info["sha256"]);canonical.add(key);counts[cat]+=1
                record={**c,**info,"id":image_id,"relative_path":rel,"source_group":c["page_url"],
                        "local_image_processing":"none; HTTP response bytes preserved",
                        "restoration_history":"unknown upstream; no restoration applied locally",
                        "training_overlap":"unknown; not acquired from a benchmark dataset","reference_pair":"none",
                        "visual_review":"来源范围自动筛选；尚未逐图人工确认", "quality_tags":"等待退化初筛",
                        "input_type":"原发布网页图像；拍摄、渲染及上游后期史见来源",
                        "rights_status":"公开访问候选；未取得开放再许可；沿用来源使用限制",
                        "rights_url":c["page_url"],"acquisition_batch":"v2_expansion",
                        "within_documented_input_limits":max(info["width"],info["height"])<=8192 and min(info["width"],info["height"])<=6144 and info["bytes"]<=20*1024*1024}
                records.append(record)
                if len(records)%25==0:print("SAVED total",len(records),dict(sorted(counts.items())),flush=True)
            write_json(path,records)
            write_json(root/"metadata/v2/download_errors.json",errors)
            if sum(counts.values())>=sum(TARGETS.values()):break
    print("DOWNLOAD complete",len(records),"failures",len(errors),"remaining",{k:TARGETS[k]-counts[k] for k in TARGETS if counts[k]<TARGETS[k]},flush=True)


def status(root):
    records=json.loads((root/"metadata/manifest.json").read_text(encoding="utf-8"))
    counts=Counter(r["category"] for r in records)
    print(json.dumps({"total":len(records),"categories":dict(sorted(counts.items())),"remaining":{k:TARGETS[k]-counts[k] for k in TARGETS if counts[k]<TARGETS[k]}},ensure_ascii=False,indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path);p.add_argument("command",choices=["plan","discover","download","status"])
    a=p.parse_args();globals()[a.command](a.root.resolve())
