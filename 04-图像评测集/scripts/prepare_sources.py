"""Resolve a small, curated set of public webpage sources to sources.json."""
import json
from pathlib import Path
import sys
from urllib.parse import urljoin
from collect_public_images import get_page

root = Path(sys.argv[1])
sources = []


def add(category, prefix, url, publisher, input_type, **kwargs):
    rights_url = {
        "故宫博物院": "https://www.dpm.org.cn/bottom/apply_image.html",
        "Apple": "https://www.apple.com.cn/legal/internet-services/terms/site.html",
        "华为": "https://consumer.huawei.com/cn/legal/terms-of-use/",
        "小米": "https://www.mi.com/about/user-agreement/",
        "上海市政府英文网": "https://english.shanghai.gov.cn/",
        "中国日报网": "https://www.chinadaily.com.cn/",
        "国家数据局": "https://www.nda.gov.cn/",
    }.get(publisher, url)
    sources.append(dict(category=category, prefix=prefix, page_url=url, publisher=publisher,
                        input_type=input_type, rights_status="公开访问；未确认开放再许可，保留原署名",
                        rights_url=rights_url, **kwargs))


def dpm_list(kind, cid, page=1):
    url = f"https://www.dpm.org.cn/searchs/{kind}.html?category_id={cid}&pagesize=12&p={page}"
    if kind == "ancient":
        url += "&tpl_file=galleries_read3"
    p, _, _ = get_page(url, ajax=True)
    return [(urljoin(url, a["url"]), a["text"].strip()) for a in p.links
            if a["url"].startswith(("/collection/", "/ancient/"))], url


add("01_电商数码商品", "EC", "https://www.apple.com.cn/iphone/", "Apple", "品牌发布商品合成或渲染图",
    url_pattern=r"/select/", candidate_limit=3, min_long_side=480)
add("01_电商数码商品", "EC", "https://www.apple.com.cn/airpods/", "Apple", "品牌发布商品合成或渲染图",
    url_pattern=r"(select|hero|airpods).*\.(jpg|png)$", exclude_pattern="icon|logo|tile", candidate_limit=3)
add("01_电商数码商品", "EC", "https://consumer.huawei.com/cn/phones/", "华为", "品牌发布商品合成或渲染图",
    url_pattern=r"kv-mate.*\.jpg", candidate_limit=1)
add("01_电商数码商品", "EC", "https://consumer.huawei.com/cn/tablets/", "华为", "品牌发布商品合成或渲染图",
    url_pattern=r"(kv|product).*\.(jpg|png)$", exclude_pattern="logo|icon|weixin", candidate_limit=3)

add("02_电商家居小商品", "HM", "https://www.mi.com/shop", "小米", "品牌网页商品展示源图；拍摄或渲染历史未知",
    label_pattern="(路由器|手环|空气净化器|电饭煲|电水壶|吹风机|电动牙刷|剃须刀|净水器|扫拖机器人)",
    url_pattern="mi-img.com", candidate_limit=12, min_short_side=200, min_long_side=300)

textiles, listing = dpm_list("embroiders", 96, 3)
for url, title in textiles[:6]:
    add("03_织物服饰与重复纹样", "TX", url, "故宫博物院", "馆藏织物或服饰摄影", required_attr="data-img",
        candidate_limit=1, title=title, discovery_page=listing)

p, _, _ = get_page("https://www.nda.gov.cn/sjj/zwgk/ytdd/list/index_pc_1.html")
urls = list(dict.fromkeys(urljoin("https://www.nda.gov.cn/", a["url"]) for a in p.links
                          if "/ytdd/" in a["url"] and a["url"].endswith("_pc.html")))
for url in urls[:5]:
    add("04_平面设计海报与信息图", "DS", url, "国家数据局", "原发布信息图；含中文和数字",
        candidate_limit=2, url_pattern=r"\.(jpg|png|jpeg)(\?|$)", min_short_side=400)
add("04_平面设计海报与信息图", "DS", "https://www.mi.com/shop", "小米", "品牌原发布营销横幅",
    url_pattern=r"(w=2452|w=632)", candidate_limit=3, min_short_side=300)

paints, listing = dpm_list("paints", 91, 47)
for url, title in paints[:8]:
    add("05_绘画插画与笔触", "AR", url, "故宫博物院", "原发布馆藏绘画数字影像", required_attr="data-img",
        candidate_limit=1, title=title, discovery_page=listing)

ancients, listing = dpm_list("ancient", 179, 1)
designs = [(u, t) for u, t in ancients if "图样" in t]
for url, title in designs[:6:2]:
    add("06_线条与图样设计", "LN", url, "故宫博物院", "原发布器物设计图样数字影像", required_attr="data-img",
        candidate_limit=1, title=title, discovery_page=listing)

printed = [
    "https://www.dpm.org.cn/ancient/yuanmingqing/151940.html",
]
old_books, listing = dpm_list("ancient", 179, 10)
for url, title in old_books[:5]:
    printed.append(url)
for url in printed:
    add("07_古籍印刷文档", "DC", url, "故宫博物院", "古籍页面原发布影像；排印与手写须复核",
        required_attr="data-img", candidate_limit=3, exclude_pattern="书面|封面|函套|书衣")

hands, listing = dpm_list("handwritings", 92, 12)
for url, title in hands[:6]:
    add("08_手写书法与印章", "HW", url, "故宫博物院", "手写书法及纸张数字影像", required_attr="data-img",
        candidate_limit=1, title=title, discovery_page=listing)

shanghai = "https://english.shanghai.gov.cn"
add("09_室内空间与建筑", "IN", shanghai+"/en-BookstoresLibraries/20260423/43f1b0f2d5b44d67abbb2c310a2b1309.html",
    "上海市政府英文网", "室内建筑摄影", url_pattern=r"/cmsres/", candidate_limit=7, min_short_side=400)
add("09_室内空间与建筑", "IN", shanghai+"/en-MuseumsGalleries/20260903/aa40197ac022441887608d8bbd0b5613.html",
    "上海市政府英文网", "室内建筑摄影", url_pattern=r"/cmsres/", candidate_limit=2, min_short_side=400)

add("10_动物毛发与羽毛", "AN", "https://www.shcn.gov.cn/col7345/20260426/1308773.html", "上海长宁区政府", "动物实拍；逐张复核主体",
    candidate_limit=10, url_pattern=r"(jpg|png|jpeg)(\?|$)", min_short_side=400, exclude_pattern="logo|icon|banner|weixin|qrcode")
add("10_动物毛发与羽毛", "AN", "https://govt.chinadaily.com.cn/s/202608/10/WS6a7a9503498e23165e071d12/dalian-zoo-celebrates-giant-panda-miaoyins-16th-birthday.html",
    "中国日报网", "动物实拍；逐张复核主体", candidate_limit=3, url_pattern=r"/images/", min_short_side=400)

add("11_食品与包装静物", "FD", "https://www.chinadaily.com.cn/a/202606/09/WS6a27a74ea310d6866eb4d3a3.html", "中国日报网", "食品及包装摄影",
    url_pattern=r"/images/", candidate_limit=8, min_short_side=350, exclude_pattern="logo|icon")

add("12_夜间街景与灯光", "NT", shanghai+"/en-2026ShanghaiTourismFestival/20260922/90051c31e5d04bca90fdbccf75d711af.html", "上海市政府英文网", "夜间活动或灯光实拍；非已标注噪声真值",
    url_pattern=r"/cmsres/", candidate_limit=7, min_short_side=400)
add("12_夜间街景与灯光", "NT", shanghai+"/en-Latest-WhatsNew/20260607/5c12f98b1e014a1b82d3d49e98ce8ac3.html", "上海市政府英文网", "夜间活动实拍；非已标注噪声真值",
    url_pattern=r"/cmsres/", candidate_limit=2, min_short_side=400)

root.mkdir(parents=True, exist_ok=True)
(root/"sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Prepared {len(sources)} source pages", flush=True)
