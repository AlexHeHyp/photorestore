"""Apply the documented visual review, preserving the bytes of retained images."""
import json
from pathlib import Path
import sys

from collect_public_images import json_write, export_csv

root = Path(sys.argv[1]).resolve()
manifest = root / "metadata/manifest.json"
records = json.loads(manifest.read_text(encoding="utf-8"))
if all(r.get("curation_version") == 1 for r in records):
    print("Visual curation already applied; no changes")
    raise SystemExit(0)
json_write(root / "metadata/uncurated_manifest.json", records)

rejections = {
    "EC_002": "以人像为主体的宣传图，用户已有人像样本",
    "EC_003": "以人像为主体的宣传图，用户已有人像样本",
    "HM_003": "压低同一类路由器的采样占比",
    "HM_004": "压低同一类路由器的采样占比",
    "HM_005": "浏览全部分类入口图，商品身份不明确",
    "TX_002": "减少同一刺绣册页重复风格的占比",
    "TX_003": "减少同一刺绣册页重复风格的占比",
    "TX_004": "减少同一刺绣册页重复风格的占比",
    "TX_005": "减少同一刺绣册页重复风格的占比",
    "DC_006": "书籍夹板外观，作为文档正文测试的价值较低",
    "AN_002": "网页推荐栏混入的会议图片",
    "AN_003": "网页推荐栏混入的植物图片；用户已拥有风景类别",
    "AN_004": "网页推荐栏混入的活动人物图片",
    "AN_005": "网页推荐栏混入的活动人物图片",
    "AN_006": "主要呈现游客人群，动物主体不足",
    "AN_007": "推荐栏插画，动物纹理测试无效",
    "AN_009": "拍摄者群像，不是动物主体",
    "FD_004": "推荐栏混入的玩具活动图片",
    "FD_006": "推荐栏混入的文章推广拼贴图",
    "FD_007": "推荐栏混入的演出图片",
    "NT_009": "主要呈现人物，且不属于夜景",
    "SC_004": "长达47628像素的多页拼接；本批已保留其他文档与长图",
}
changes = {
    "IN_001": ("04_平面设计海报与信息图", "世界读书日阅读空间宣传海报"),
    "NT_001": ("04_平面设计海报与信息图", "Shanghai After Dark 英文旅游海报"),
    "NT_007": ("04_平面设计海报与信息图", "2026上海旅游节英文海报"),
    "NT_006": ("09_室内空间与建筑", "POPME 商店室内空间"),
    "DC_004": ("08_手写书法与印章", "佛说普门品经 沈初泥金写本 经文"),
    "DC_005": ("05_绘画插画与笔触", "佛说普门品经 韦驮像"),
    "DC_008": ("08_手写书法与印章", "音韵阐微 手写序"),
    "FD_005": ("10_动物毛发与羽毛", "新疆巴尔鲁克山的猎隼"),
    "AN_008": ("13_现代文档表格与扫描件", "湖北日报 金雕育雏报道 多栏报纸版面"),
}
titles = {
    "EC_001": "AirPods 系列耳机商品合照",
    "HM_006": "宜家 VILDGAS 儿童椅 白色",
    "HM_007": "宜家 LISABO 桌子 白蜡木贴面",
    "HM_008": "宜家 TOSSBERG 灰色织物椅",
    "HM_009": "宜家 HEDBJOERNBAER 浅蓝色椅垫",
    "DS_009": "Xiaomi 18 营销横幅",
    "DS_010": "米家咖啡杯 营销横幅",
    "DS_011": "REDMI Clip Neo 营销横幅",
    "AN_001": "上海动物园 猴子与环境",
    "AN_010": "岩壁上展翅的金雕",
    "AN_011": "林间展翅的金雕",
    "AN_012": "飞翔金雕与岩壁",
    "FD_001": "粽子与红色礼盒 包装静物",
    "FD_002": "粽子与绿色礼盒 包装静物",
    "FD_003": "彩色粽子与纸盒 包装静物",
}
quality = {
    "01_电商数码商品": "商品轮廓；玻璃金属边缘；颜色；网页小尺寸",
    "02_电商家居小商品": "白色或透明背景；商品形状；木纹或织物；网页小尺寸",
    "03_织物服饰与重复纹样": "刺绣或织锦纹样；颜色；重复结构",
    "04_平面设计海报与信息图": "中文或英文文字；数字；平面色块；版式",
    "05_绘画插画与笔触": "笔触；留白；纸张底色；绘画风格",
    "06_线条与图样设计": "细线；轮廓；结构；尺寸标注；含小尺寸与超大源图",
    "07_古籍印刷文档": "竖排中文；古籍字形；纸张底色；边框",
    "08_手写书法与印章": "笔画连续性；墨迹；印章；古纸底色",
    "09_室内空间与建筑": "透视线；重复书架；家具结构；室内明暗",
    "10_动物毛发与羽毛": "毛发或羽毛；自然背景；小主体结构",
    "11_食品与包装静物": "食品材质；包装纹样；颜色；光影",
    "12_夜间街景与灯光": "暗部；高亮灯光；烟花；人群小细节；非噪声真值",
    "13_现代文档表格与扫描件": "现代中文；数字；多栏或表格；保留源水印与印章；含扫描和数字排版",
}

accepted, rejected = [], []
for r in records:
    image_id = r["id"]
    path = (root / r["relative_path"]).resolve()
    assert path.is_relative_to(root), "Image path escaped collection root"
    if image_id in rejections:
        rejected.append({"id": image_id, "image_url": r["image_url"], "page_url": r["page_url"], "reason": rejections[image_id]})
        path.unlink()
        continue
    new_category, new_title = changes.get(image_id, (r["category"], r["image_title"]))
    if new_category == "13_现代印刷扫描文档":
        new_category = "13_现代文档表格与扫描件"
    if new_category != r["category"]:
        new_path = root / new_category / path.name
        new_path.parent.mkdir(exist_ok=True)
        assert not new_path.exists(), "Refusing to overwrite an existing image"
        path.rename(new_path)
        r["initial_category"] = r["category"]
        r["category"] = new_category
        r["relative_path"] = new_path.relative_to(root).as_posix()
    r["image_title"] = titles.get(image_id, new_title) or r["page_title"]
    r["visual_review"] = "通过类别与内容逐图初筛；修复历史未获上游证明"
    r["quality_tags"] = quality[r["category"]]
    r["curation_version"] = 1
    r["api_input_profile"] = "项目现有文档记载20MB与8192×6144；未调用API复核"
    r["within_documented_input_limits"] = (max(r["width"], r["height"]) <= 8192 and
                                             min(r["width"], r["height"]) <= 6144 and r["bytes"] <= 20*1024*1024)
    r["low_resolution_web_asset"] = max(r["width"], r["height"]) <= 600
    r["degradation_ground_truth"] = "未标注；语义类别和观察到的纸张或小图特征不等于退化真值"
    r["rights_status"] = "公开访问候选；未取得开放再许可；不可据此认定已授权发布或商用"
    if r["publisher"] == "故宫博物院":
        r["rights_url"] = "https://www.dpm.org.cn/bottom/apply_image.html"
        r["rights_status"] = "馆藏影像提供专门授权服务；本次未取得使用或再发布许可"
    if r["publisher"] == "Apple":
        r["rights_url"] = "https://www.apple.com.cn/legal/internet-services/terms/site.html"
        r["rights_status"] = "Apple版权内容；网站条款限制复制与使用；本次未取得额外许可"
    if image_id in {"TX_001", "TX_006"}:
        r["source_group"] = "故宫博物院 韩希孟宋元名迹册 同册作品"
    if image_id == "FD_005":
        r["input_type"] = "动物实拍网页源图；由推荐区发现并人工核对主体"
    if image_id == "AN_008":
        r["input_type"] = "原发布报纸版面栅格图；无本地PDF转换"
    if image_id in {"DC_004", "DC_008"}:
        r["input_type"] = "手写文献原发布影像"
    accepted.append(r)

accepted.sort(key=lambda r: (r["category"], r["id"]))
json_write(manifest, accepted)
json_write(root / "metadata/rejected_candidates.json", rejected)
json_write(root / "metadata/curation_summary.json", {
    "downloaded_candidates": len(records), "accepted": len(accepted), "rejected": len(rejected),
    "images_modified": 0, "review_method": "Every candidate viewed in contact sheets; selected documents viewed individually",
    "source_groups": len({r["source_group"] for r in accepted}),
    "within_documented_input_limits": sum(r["within_documented_input_limits"] for r in accepted),
    "outside_documented_input_limits": [r["id"] for r in accepted if not r["within_documented_input_limits"]],
})
export_csv(root, accepted)
# Consolidate source specifications for audit; final downloads should use manifest URLs.
source_specs = []
for p in [root/"metadata/initial_sources.json", root/"metadata/supplement_sources.json", root/"metadata/third_sources.json", root/"sources.json"]:
    if p.exists():
        source_specs.extend(json.loads(p.read_text(encoding="utf-8")))
spec_map = {(s["category"], s["page_url"]): s for s in source_specs}
json_write(root / "sources.json", list(spec_map.values()))
print(f"Visual review retained {len(accepted)}; removed {len(rejected)}; image bytes unchanged")
