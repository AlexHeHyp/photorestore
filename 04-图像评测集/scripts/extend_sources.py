"""Append sources found through public navigation and web search, using existing caches."""
import concurrent.futures as cf
import json
from pathlib import Path
import re
import sys
from urllib.parse import urljoin
from expand_dataset import CATS, page, anchors, write_json

root=Path(sys.argv[1]);plan=root/"metadata/v2/source_plan.json"
specs=json.loads(plan.read_text(encoding="utf-8"))
discovered=json.loads((root/"metadata/v2/web_discovered_sources.json").read_text(encoding="utf-8"))
def add(cat,url,pub,mode="article",limit=5,title="",**kw):
    specs.append(dict(category=cat,page_url=url,publisher=pub,mode=mode,per_page_limit=limit,title=title,**kw))
for key,cat in [("indoor",CATS[8]),("night",CATS[11]),("docs",CATS[12])]:
    for row in discovered[key]:
        u=row["url"]
        if re.search(r"\.pdf|scribd|wikipedia|youtube|index[^/]*\.html$|localshanghai|m12333|bcebos",u,re.I):continue
        if key=="indoor" and not re.search(r"\.gov\.cn",u):continue
        add(cat,u,"原发布机构，见来源页面",limit=6,title=row["title"],url_pattern=r"(cmsres|/images/|/upload|/Uploads|W020|attachment|_upload|/file/|/files/|storage)")
for url in [
 "https://english.shanghai.gov.cn/en-PlanANightOut/20260920/e6fc7d8a9d9e4552a0f96eb7184d59c3.html",
 "https://english.shanghai.gov.cn/en-LatestEvents/20260916/ca9a5f35fdb24882b251ef3806a07548.html",
 "https://english.shanghai.gov.cn/en-InFocus/20240628/0bcb584c7b5c453b9418b53e3b93b6bb.html",
 "https://english.shanghai.gov.cn/en-Nightlife/20240204/f02632bbe3be4aa3bf5d22c2d49e225b.html",
]:add(CATS[11],url,"上海市政府英文网",limit=6,url_pattern=r"/cmsres/")
add(CATS[1],"https://www.ikea.cn/cn/zh/cat/chairs-fu002/","宜家",mode="ikea",limit=85)
add(CATS[1],"https://www.ikea.cn/cn/zh/rooms/living-room/","宜家",mode="ikea",limit=50)
# New animal article links are explicit in the zoo's inline public catalogue.
zoo_index="https://www.bjzoo.com/activityNewsInsideOutsidePark.html"
_,text,_=page(zoo_index)
items=re.findall(r'\{\s*id:\s*(\d+),\s*title:\s*("(?:\\.|[^"\\])*?")\s*\}',text,re.S)
selected=[]
for ident,raw in items:
    title=json.loads(raw)
    if not re.search("大熊猫|小熊猫|金丝猴|黑麂|豹|虎|朱鹮|鹤|红猩猩|犀牛|长颈鹿|河马|企鹅|斑马|狮|黑鹳|袋鼠|水獭|红鹮|鹈鹕|火烈鸟",title):continue
    if re.search("干部|党建|会议|志愿|总结|科研|招聘|体检|开放|门票|防疫|工作|培训|科普|调查|参与|支部|保育员|饲养员|倡议",title):continue
    selected.append((ident,title))
for ident,title in selected[:80]:
    add(CATS[9],f"https://www.bjzoo.com/content_{ident}.html","北京动物园",mode="zoo",limit=5,title=title,discovery_page=zoo_index)
# More original printed pages and design drawings from public museum catalogues.
def museum_index(n):
    u=f"https://www.dpm.org.cn/searchs/ancient.html?category_id=179&pagesize=30&p={n}&tpl_file=galleries_read3"
    try:
        d,_,r=page(u,True)
        return [(link,t,u) for link,t in anchors(d,r) if "/ancient/" in link and "searchs" not in link]
    except Exception as e:
        print("Index failed",n,str(e)[:100],flush=True);return []
with cf.ThreadPoolExecutor(max_workers=6) as pool:
    for i,items in enumerate(pool.map(museum_index,[1,2,3,4,5,6,7,8,9,10,16,17,18,19])):
        for u,t,index in items:
            if re.search("图样|舆图|地图|图式|圖",t):cat=CATS[5]
            elif re.search("写本|抄本|手稿",t):continue
            else:cat=CATS[6]
            add(cat,u,"故宫博物院",mode="museum",limit=3,title=t,discovery_page=index)
        print("APPEND museum index",i+1,flush=True)
unique={}
for s in specs:unique[(s["category"],s["page_url"])]=s
write_json(plan,list(unique.values()))
print("Source plan extended",len(unique),"zoo sources",len(selected[:80]),flush=True)
