"""Supplement explicit source pages after the first visual review."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
extra = []


def add(cat, pre, url, pub, kind, **opts):
    extra.append(dict(category=cat, prefix=pre, page_url=url, publisher=pub, input_type=kind,
                      rights_status="公开访问；未确认开放再许可，保留原署名", rights_url=url, **opts))


add("01_电商数码商品", "EC", "https://www.apple.com.cn/iphone/", "Apple", "品牌原发布商品合成或渲染图",
    url_pattern="/select/", candidate_limit=3, min_short_side=200, min_long_side=300)
add("02_电商家居小商品", "HM", "https://www.ikea.cn/cn/zh/cat/chairs-fu002/", "宜家", "品牌原发布家具展示图片；摄影或渲染历史未知",
    extract_mode="embedded_urls", url_pattern="/images/products/", unique_product=True, candidate_limit=6, min_short_side=350, min_long_side=480)
for url in ["https://www.dpm.org.cn/collection/embroider/230296.html", "https://www.dpm.org.cn/collection/embroider/234498.html"]:
    add("03_织物服饰与重复纹样", "TX", url, "故宫博物院", "服饰或织锦实物原发布影像",
        required_attr="data-img", candidate_limit=2, min_long_side=400)
for url in ["https://www.dpm.org.cn/ancient/special/181759.html", "https://www.dpm.org.cn/ancient/special/181757.html", "https://www.dpm.org.cn/ancient/special/181728.html"]:
    add("06_线条与图样设计", "LN", url, "故宫博物院", "器物设计图样原发布影像",
        required_attr="data-img", candidate_limit=1, min_short_side=200, min_long_side=300)
add("06_线条与图样设计", "LN", "https://public.xinzheng.gov.cn/D0303Y/10113453.jhtml", "新郑市政府", "建筑平面图原发布图像",
    extract_mode="links", label_pattern="(总平面|1#楼LG一层|3#楼LG一层)", candidate_limit=4, min_short_side=400)
for url in ["https://www.dpm.org.cn/ancient/hall/149459.html", "https://www.dpm.org.cn/ancient/hall/149435.html", "https://www.dpm.org.cn/ancient/hall/149987.html"]:
    add("07_古籍印刷文档", "DC", url, "故宫博物院", "古籍印刷页面原发布影像",
        required_attr="data-img", candidate_limit=2, exclude_pattern="书面|封面|函套|书衣", min_long_side=300, min_short_side=200)
add("13_现代印刷扫描文档", "SC", "https://sthjt.nx.gov.cn/zfxxgk/fdzdgknr/lzyj/gfxwj/202604/t20260423_5224243.html", "宁夏生态环境厅", "原发布正式通知扫描PNG",
    url_pattern="W020.*png", candidate_limit=4, min_short_side=600)
add("10_动物毛发与羽毛", "AN", "https://lyj.baoji.gov.cn/col1181/col1190/202609/t20260907_1299458.html", "宝鸡市林业局", "白鹭实拍原发布图像",
    url_pattern="(jpg|png|jpeg)", candidate_limit=3, min_short_side=350, exclude_pattern="logo|icon|weixin|qrcode")
add("10_动物毛发与羽毛", "AN", "https://epaper.hubeidaily.net/pc/content/202608/14/content_355780.html", "湖北日报", "金雕实拍原发布图像",
    url_pattern="(jpg|png|jpeg)", candidate_limit=5, min_short_side=300, exclude_pattern="logo|icon|weixin|qrcode")

initial = json.loads((root / "sources.json").read_text(encoding="utf-8"))
(root / "metadata/initial_sources.json").write_text(json.dumps(initial, ensure_ascii=False, indent=2), encoding="utf-8")
(root / "metadata/initial_candidates.json").write_bytes((root / "metadata/candidates.json").read_bytes())
(root / "sources_supplement.json").write_text(json.dumps(extra, ensure_ascii=False, indent=2), encoding="utf-8")
(root / "sources.json").write_text(json.dumps(extra, ensure_ascii=False, indent=2), encoding="utf-8")
print("Supplementary source pages", len(extra))
