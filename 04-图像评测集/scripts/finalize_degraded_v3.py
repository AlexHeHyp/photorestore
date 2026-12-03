"""Deliver visually reviewed B/C additions, preserving the earlier 935 originals.

Refuses delivery until both final severity classes have at least 301 files.
Unselected candidates remain separate from the evaluated folders and manifest.
"""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import urlsplit
from PIL import Image
from expand_dataset import CATS,write_json
from finalize_collection import LEVELS,inside,export,gallery,audit


root=Path(sys.argv[1]).resolve();folder=root/'metadata/v3'
baseline=json.loads((folder/'baseline_935_manifest.json').read_text(encoding='utf-8'))
current=json.loads((root/'metadata/manifest.json').read_text(encoding='utf-8'))
candidates=json.loads((folder/'candidate_manifest.json').read_text(encoding='utf-8'))
notes=json.loads((folder/'optical_visual_review_notes.json').read_text(encoding='utf-8'))
oldids={r['id'] for r in current};byid={r['id']:r for r in current};candidate_byid={r['id']:r for r in candidates}
new=[];errors=[]
for ident,decision in notes['decisions'].items():
    if ident in oldids:continue
    r=dict(candidate_byid[ident]);r.update(decision)
    if r['degradation_level'] not in {'B_轻度退化','C_明显退化'}:continue
    if r['category'] not in CATS:raise ValueError('Unregistered category '+r['category'])
    if 'quality_metrics' not in r or 'error' in r['quality_metrics']:raise ValueError('Missing measurement '+ident)
    p=inside(root,r['relative_path'])
    if not p.exists():
        # Resume a recorded merge interrupted after verified file moves.
        resumed=inside(root,Path(r['degradation_level'])/r['category']/p.name)
        if resumed.is_file() and hashlib.sha256(resumed.read_bytes()).hexdigest()==r['sha256']:
            p=resumed;r['relative_path']=p.relative_to(root).as_posix()
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']:raise ValueError('Candidate mismatch '+ident)
    r['visual_review']='已查看全图缩略与原尺寸局部的退化候选初筛；不是专家真值或完整逐像素检查'
    r['degradation_label_version']='v3_2026-12-01'
    r['content_review']='本轮逐图视觉检查后，按实际主体修正内容类别'
    r['low_resolution_web_asset']=max(r['width'],r['height'])<650
    r['rule_initial_level']=r.get('candidate_proposed_level','D_待复核')
    r['rule_initial_reason']=r.get('candidate_proposed_reason','规则仅为候选排序')
    r.setdefault('degradation_family','历史照片或公开发布图像的成像及传播退化')
    r['degradation_tags']=[]
    for tag,pattern in [('缺损/撕裂/孔洞','缺|撕|裂|孔|虫'),('折痕/褶皱','折|皱'),('污渍/斑驳','污|斑'),
                        ('颗粒/翻印网点','颗粒|网点|翻印|网纹'),('模糊/细节偏软','糊|偏软|柔化'),
                        ('像素化/传播压缩','像素|压缩|块化'),('颜色/灰阶/对比损失','偏色|褪色|灰阶|低对比|色彩|墨色|墨迹')]:
        if re.search(pattern,r['degradation_reason'].split('；')[0]):r['degradation_tags'].append(tag)
    if r.get('iiif_info_url'):
        r['source_object_id']=urlsplit(r['page_url']).path.rsplit('/',1)[-1].removesuffix('.html')
        r['source_group']=re.sub(r'(@\d+)V(@)',r'\1\2',r['page_url'])
        r['source_group']=re.sub(r'(@\d+)(?:\.\d+)+(?=@)',r'\1',r['source_group'])
        r['source_parent_inventory_group']=r['source_group']
    elif r.get('source_kind')=='相机实拍评测':
        parts=urlsplit(r['page_url'])
        r['source_group']=parts._replace(path=re.sub(r'_\d+(?=\.shtml$)','',parts.path),query='',fragment='').geturl()
    new.append(r)
combined=current+new;counts=Counter(r['degradation_level'] for r in combined)
all_v3=[r for r in combined if r.get('acquisition_batch')=='v3_targeted_degradation'];new_total=len(all_v3)
if counts['B_轻度退化']<301 or counts['C_明显退化']<301:
    raise ValueError('Review/acquisition incomplete; no delivery mutation: '+str(dict(counts)))
if len({r['sha256'] for r in combined})!=len(combined):raise ValueError('Exact duplicate detected')
if set(notes['decisions']) & set(notes['rejections']):raise ValueError('Conflicting review decisions')
for r in baseline:
    if r['id'] not in byid or byid[r['id']]['sha256']!=r['sha256']:raise ValueError('Baseline changed '+r['id'])
backup=folder/'pre_merge_manifest.json'
if not backup.exists():write_json(backup,current)
archive=folder/'README_before_v3.md'
if not archive.exists():shutil.copy2(root/'README.md',archive)
json.dumps(combined,ensure_ascii=False)
write_json(folder/'merge_plan.json',combined)
for r in new:
    old=inside(root,r['relative_path']);rel=(Path(r['degradation_level'])/r['category']/old.name).as_posix();dest=inside(root,rel)
    if old!=dest:
        if dest.exists():raise FileExistsError(dest)
        dest.parent.mkdir(parents=True,exist_ok=True);shutil.move(str(old),str(dest))
    r['relative_path']=rel
    candidate_byid[r['id']].update(r,included_in_delivery=True)
write_json(root/'metadata/manifest.json',combined)
for r in candidates:r.setdefault('included_in_delivery',r['id'] in oldids)
write_json(folder/'candidate_manifest.json',candidates)
with (folder/'candidate_review.csv').open('w',encoding='utf-8-sig',newline='') as f:
    fields=['id','included_in_delivery','degradation_level','category','relative_path','review_reason','page_url','image_url','sha256']
    w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader()
    for r in candidates:
        d=notes['decisions'].get(r['id'],{});w.writerow({**r,**d,'review_reason':d.get('degradation_reason') or notes['rejections'].get(r['id'],'未选入交付集，待后续筛选')})
stats=export(root,combined)
result=audit(root,combined)
for r in baseline:
    delivered=next(x for x in combined if x['id']==r['id'])
    if hashlib.sha256(inside(root,delivered['relative_path']).read_bytes()).hexdigest()!=r['sha256']:raise ValueError('Baseline byte mismatch '+r['id'])
result.update(baseline_935_preserved=True,new_v3_images=new_total,target_minimum_per_B_C=301,target_counts_passed=True,
              v3_candidate_count=len(candidates),v3_reviewed_candidate_count=len(notes['decisions'])+len(notes['rejections']),
              v3_reviewed_sheet_references={k:v for k,v in notes.items() if k.startswith('reviewed_')},
              v3_severity_counts=dict(Counter(r['degradation_level'] for r in all_v3)),
              v3_degradation_family_counts=dict(Counter(r['degradation_family'] for r in all_v3)))
result['baseline_visual_review_sheets']=result['visual_review_sheets']
result['v3_reviewed_sheet_count']=sum(len(set(v)) for k,v in notes.items() if k.startswith('reviewed_'))
result['visual_review_sheets']+=result['v3_reviewed_sheet_count']
result['photographic_similarity_screen']={'phash_threshold':4,'candidate_pairs':len(json.loads((folder/'photographic_similarity_candidates.json').read_text(encoding='utf-8'))),'scope':'selected photographs and baseline, excluding IIIF objects and camera setting variants; heuristic, not exhaustive'}
write_json(root/'metadata/verification.json',result);write_json(root/'metadata/delivery_audit.json',result)
gallery(root,combined)
p=root/'index.html';s=p.read_text(encoding='utf-8').replace('13 类内容',str(len(CATS))+' 类内容');p.write_text(s,encoding='utf-8')
# Add the task-family and visible-degradation fields to the flat screening file.
with (root/'manifest.csv').open(encoding='utf-8-sig',newline='') as f:
    reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
extra=['degradation_family','degradation_tags','native_source_representation','iiif_info_url','source_object_id','source_parent_inventory_group','source_kind','degradation_label_status','degradation_confidence']
records_byid={r['id']:r for r in combined}
with (root/'manifest.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields+[k for k in extra if k not in fields],extrasaction='ignore');writer.writeheader()
    for row in rows:
        r=records_byid[row['id']];row.update({k:'；'.join(r.get(k,[])) if k=='degradation_tags' else r.get(k,'') for k in extra});writer.writerow(row)
cross='\n'.join('| '+r['内容类别']+' | '+' | '.join(str(r[k]) for k in [*LEVELS,'合计'])+' |' for r in stats)
families=Counter(r['degradation_family'] for r in all_v3);family_text='\n'.join(f'| {k} | {v} |' for k,v in families.items())
text=f"""# 图像修复与增强候选集：B / C 扩充

更新日期：2026年12月1日。当前有效原图 **{len(combined)} 张**；**B 轻度退化 {counts['B_轻度退化']} 张，C 明显退化 {counts['C_明显退化']} 张**，均超过300张。本轮新增选入 {new_total} 张。原有935张全部保留原文件字节。本轮没有从现成计算机视觉数据集取图。

目录：`D:/work/Collect-Dataset/退化程度/内容类别/编号.扩展名`。打开 [index.html](index.html) 按退化程度、内容、关键词筛选；点开原图及来源。逐图信息见 [manifest.csv](manifest.csv)，完整数据见 `metadata/manifest.json`。离线浏览不需要联网。

## 分级口径

- A 较清晰：{counts['A_较清晰']} 张，保留上一批分级。
- B 轻度退化：{counts['B_轻度退化']} 张，可见细颗粒、边缘偏软、轻微采样/压缩、灰阶或细节损失，主要结构仍可辨。
- C 明显退化：{counts['C_明显退化']} 张，主体或图中受影响局部存在较强颗粒/彩色噪斑、明显模糊、块状或条带式像素化、笔画涂抹、灰阶信息显著损失，影响细节判读。
- D 待复核：{counts['D_待复核']} 张，保留原有待复核素材。

新增入选图片逐张查看过全图缩略和原尺寸局部，记录程度、理由及置信度。标签是单人视觉初筛，**不是专家真值、MOS、标定的IQA分数或完整逐像素检查**。规则和物体缺损提示只用于候选排序，最终标签以清单和 `metadata/v3/optical_visual_review_notes.json` 为准。

新增文献中一部分同时存在纸张缺损；本轮B/C按扫描/刊载图的可见像素化、笔画模糊和细节损失分级，**清晰拍摄的破损实物没有用于满足B/C数量**。黑白、泛黄、纸纤维、原生织纹、尺寸较小或文章提到高ISO，均不单独构成退化证据。原有935张的历史标签未全部重评。

部分相机评测原发布图是100%裁片、图表或多档设置拼接比较图，按可见受影响区域记录程度；它们不等同于完整相机原片。图中文字标签及其他设置区域可能仍然清晰，后续应与整幅自然照片分开评测。图表只保留能观察到图像退化的候选，单纯仪器统计曲线没有入选。

## 内容分布

B/C达标是程度总数达标，不代表14个内容类别各有300张，也不代表全部退化因素均衡。新增仍以文档扫描、历史照片和相机测试素材较多，现代电商随手拍及真实运动模糊覆盖较少。请依据业务需求和下面的交叉统计筛选，不应直接将本批称为均衡的全面评测基准。

| 内容类别 | A 较清晰 | B 轻度退化 | C 明显退化 | D 待复核 | 合计 |
|---|---:|---:|---:|---:|---:|
{cross}

| 新增任务族 | 数量 |
|---|---:|
{family_text}

## 来源和原始性

来源包括公开新闻/历史照片文章、数字藏经洞单件公开查看页，以及新浪数码和中关村在线等相机评测文章。逐图记录页面URL、实际图像URL、附近说明、来源组、尺寸及SHA256；IIIF来源还记录元信息地址、对象编号和原生响应尺寸。公开网页及服务请求均不使用登录或访问限制绕过。

本轮保存服务器返回的图像文件字节，**本地没有修复、增强、加噪、制造模糊、降质压缩、裁剪、缩放或重编码**。数字藏经洞采用公开服务的原生尺寸JPEG表示，并核对响应尺寸；没有故意请求小缩略图制造退化。原始在此指原发布文件，不保证是相机RAW、机构底层母版或从未经过上游编辑的文件。上游处理历史未知；来源明确为修复/上色结果的文章不纳入。

`previews/` 中缩略图与原尺寸局部是另存的浏览派生文件，不计入有效原图。原有9张PDF中直接提取的JPEG编码流仍保留，并再次验证原流一致。没有把PDF页面渲染成新原图。

避开公开视觉数据集不能证明这些公开网络图没有进入模型训练。公开可访问也不等于开放再许可；权利状态与使用限制见清单和来源页。

## 校验、分组和评测建议

有效文件全部通过图像解码、尺寸、SHA256及目录清单一致性复核；没有相同SHA256的重复文件。上一批935张文件字节均保持一致。另进行感知相似候选筛查；相似分数不能保证排除全部裁剪、翻拍或重复场景。

同一文献的碎片及正反面按父库存编号合并 `source_group`，单张仍保留完整 `source_object_id`；同一相机评测/历史文章内图片共享来源组。不同拍摄设置可能保留同一场景，应按组拆分调参与盲测，不能把文件数当独立场景数。视觉发现的同一照片不同发布版本未重复入选。

本批没有真实清晰目标图配对，不能直接用于成对PSNR/SSIM。后续请复核分级、固定测试清单，按内容与退化类型分别评估内容保持、文字/纹样可读性、伪影、耗时。缺失内容没有真值时，不能确认模型补全的事实准确性。

当前原图约 {result['total_mib']} MiB。按项目已有文档的20MiB、长边8192/短边6144范围，{result['outside_documented_input_limits']} 张超限并标记；本轮未调用API重验限制。如需缩放/分块，请另存派生输入和变换记录。

## 文件入口

- `B_轻度退化/`、`C_明显退化/`：有效原图，内部按内容分类。
- `index.html`、`manifest.csv`、`退化程度统计.csv`：预览、逐图信息、交叉统计。
- `metadata/verification.json`、`metadata/delivery_audit.json`：达标与文件校验结果。
- `metadata/v3/optical_visual_review_notes.json`：最终入选决定；`candidate_review.csv` 含未入选的理由。
- `_待筛选_v3/`：未入选原始候选，含实物损坏但画质清晰的候选、近似重复、未复核与不合适的素材，**不计入上述数量**。
- `previews/v3_review/`、`v3_camera_review/`、`v3_history_review/`：候选联系表，图上程度是规则提议，不是最终标签。
- `metadata/v3/carrier_and_early_review_notes.json`：早期包括载体损坏的探索性记录，已被严格画质分级记录取代，不能用于统计有效B/C。
- `metadata/v3/baseline_935_manifest.json`、`README_before_v3.md`：上一批快照。
- `scripts/`：采集、复核、整理及按清单校验脚本。

只读校验命令：`python -X utf8 scripts/download_manifest.py D:/work/Collect-Dataset --verify-only`。
"""
(root/'README.md').write_text(text,encoding='utf-8')
repo=Path(__file__).resolve().parents[1]
(repo/'03-B_C退化图像扩充说明.md').write_text(text,encoding='utf-8')
for p in (repo/'scripts').glob('*.py'):shutil.copy2(p,root/'scripts'/p.name)
shutil.copy2(repo/'scripts/requirements.txt',root/'scripts/requirements.txt')
print(json.dumps(result,ensure_ascii=False,indent=2))
