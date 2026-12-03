"""Additional public photography posts, food articles and notices."""
import json
from pathlib import Path
import re
import sys
from collections import Counter
from urllib.parse import urlsplit
from expand_dataset import CATS,page,anchors,write_json

root=Path(sys.argv[1]);path=root/"metadata/v2/source_plan.json"
specs=json.loads(path.read_text(encoding="utf-8"))
web=json.loads((root/"metadata/v2/additional_web_sources.json").read_text(encoding="utf-8"))
for key,cat in [("animals",CATS[9]),("food",CATS[10]),("docs",CATS[12])]:
    for r in web[key]:
        u=r["url"]
        if re.search(r"\.pdf|index[^/]*\.html$|wikipedia|scribd|youtube|apnews|axios|nationalgeographic|cctvplus|easyshb|tender",u,re.I):continue
        specs.append(dict(category=cat,page_url=u,publisher="原发布机构，见来源页面",title=r["title"],mode="article",per_page_limit=6,
                          url_pattern=r"(cmsres|/images/|/upload|/Uploads|W020|attachment|_upload|/file/|/files/|storage)"))
u="https://bjzoo.tuchong.com/"
d,_,base=page(u);seen=set();creators=Counter()
for link,title in anchors(d,base):
    if not re.match(r"https://[^/]+\.tuchong.com/\d+/$",link) or not title or re.search(r"^\d+年|AI|修复|训练",title):continue
    if link in seen:continue
    creator=urlsplit(link).netloc
    if creators[creator]>=8:continue
    seen.add(link);creators[creator]+=1
    specs.append(dict(category=CATS[9],page_url=link,publisher="图虫摄影作者 "+creator,title=title,mode="photo_post",per_page_limit=3,discovery_page=u))
# More original graphic pages from the public cybersecurity awareness poster set.
specs.append(dict(category=CATS[3],page_url="https://rsj.beijing.gov.cn/xxgk/tzgg/202609/t20260914_4863499.html",publisher="北京市人社局",title="网络安全宣传周海报",mode="article",per_page_limit=14,url_pattern=r"W020|/images/|/upload|\.jpg"))
# Follow only links actually published in selected multi-page food/animal articles.
for r in web["animals"]+web["food"]:
    u=r["url"]
    if not ("chinadaily" in u or "chinaculture" in u) or ".pdf" in u:continue
    try:
        doc,_,base=page(u)
        stem=re.sub(r"(?:_\d+)?\.html$","",base)
        cat=CATS[9] if r in web["animals"] else CATS[10]
        pages=set()
        for nxt,title in anchors(doc,base):
            if re.sub(r"(?:_\d+)?\.html$","",nxt)==stem and nxt!=base:pages.add(nxt)
        for nxt in sorted(pages)[:10]:specs.append(dict(category=cat,page_url=nxt,publisher="中国日报网或中国文化网",title=r["title"],mode="article",per_page_limit=3))
    except Exception:pass
unique={(s["category"],s["page_url"]):s for s in specs}
write_json(path,list(unique.values()))
print("Added photography albums",len(seen),dict(creators),"total source pages",len(unique),flush=True)
