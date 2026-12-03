"""Organize reviewed originals by severity/content and regenerate delivery artifacts.

Original bytes are verified before every move. Only explicitly rejected, newly
downloaded V2 files may be removed; a full provenance record is retained.
"""
from __future__ import annotations
from collections import Counter,defaultdict
import csv
import hashlib
import html
import io
import json
from pathlib import Path
import shutil
import sys
from urllib.parse import urlsplit
from PIL import Image,ImageOps
from pypdf import PdfReader
from expand_dataset import CATS,write_json
from grade_degradation import analysis_rgb

LEVELS=['A_较清晰','B_轻度退化','C_明显退化','D_待复核']


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def inside(root,path):
    dest=(root/path).resolve()
    if not dest.is_relative_to(root):raise ValueError('Path escaped collection root: '+str(path))
    return dest


def organize(root):
    path=root/'metadata/manifest.json'
    records=json.loads(path.read_text(encoding='utf-8'))
    backup=root/'metadata/v2/pre_final_manifest.json'
    if not backup.exists():write_json(backup,records)
    notes=json.loads((root/'metadata/v2/visual_review_notes.json').read_text(encoding='utf-8'))
    rejected_ids=notes['rejections'];kept=[];rejected=[]
    # Validate the complete plan before any filesystem mutation.
    for r in records:
        src=inside(root,r['relative_path'])
        if not src.is_file() or sha(src)!=r['sha256']:raise ValueError('Source hash mismatch '+r['id'])
        if r['id'] in rejected_ids:
            if not r['id'].startswith('V2_'):raise ValueError('Never remove baseline originals')
        elif r['degradation_level'] not in LEVELS or r['category'] not in CATS:
            raise ValueError('Unexpected label/category '+r['id'])
    for r in records:
        src=inside(root,r['relative_path'])
        if r['id'] in rejected_ids:
            rejected.append({**r,'rejection_reason':rejected_ids[r['id']]})
            continue
        rel=Path(r['degradation_level'])/r['category']/src.name
        dest=inside(root,rel)
        if src!=dest:
            if dest.exists():raise FileExistsError(dest)
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.move(str(src),str(dest))
        r['relative_path']=rel.as_posix()
        r['visual_review']='已查看内容联系表及原尺寸局部；仅作筛选初标，非完整逐像素或专家真值审核'
        r['degradation_label_status']='规则线索结合联系表及原尺寸局部视觉初筛；未作真值验证'
        r['degradation_label_version']='v2_2026-12-01'
        r['content_review']=r.get('content_review','已查看内容联系表，未发现需剔除的明显无关主体')
        r['low_resolution_web_asset']=max(r['width'],r['height'])<650
        kept.append(r)
    previous=root/'metadata/v2/rejected_candidates.json'
    rejected_all=json.loads(previous.read_text(encoding='utf-8')) if previous.exists() else []
    rejected_all={r['id']:r for r in rejected_all+rejected}
    write_json(previous,list(rejected_all.values()))
    write_json(path,kept)
    # Explicit file deletion only after provenance is durable. Originals from the
    # earlier 93-image batch are never candidates for this operation.
    for r in rejected:
        src=inside(root,r['relative_path'])
        if src.exists():
            if sha(src)!=r['sha256']:raise ValueError('Changed rejected file '+r['id'])
            src.unlink()
    for cat in CATS:
        folder=inside(root,cat)
        if folder.is_dir() and not any(folder.iterdir()):folder.rmdir()
    return kept


def csv_write(path,fields,rows):
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)


def export(root,records):
    fields=['id','degradation_level','category','image_title','relative_path','degradation_reason','degradation_confidence',
            'degradation_label_status','low_resolution_web_asset','width','height','bytes','format','sha256','exif_orientation',
            'page_url','image_url','download_resolved_url','page_title','publisher','source_group','input_type',
            'local_image_processing','origin_container','pdf_page_number','pdf_image_object','pdf_object_id','pdf_sha256',
            'rights_status','rights_url','training_overlap','restoration_history','reference_pair','visual_review',
            'within_documented_input_limits','rule_initial_level','quality_rule_signals','downloaded_at_utc']
    metrics=['native_focus_ratio','native_edge_width_median','native_noise_sigma','native_block_excess','jpeg_luma_quantization_mean']
    rows=[]
    for r in records:
        row={**r,**{k:r['quality_metrics'].get(k) for k in metrics}}
        row['quality_rule_signals']='；'.join(r.get('quality_rule_signals',[]));rows.append(row)
    csv_write(root/'manifest.csv',fields+metrics,rows)
    cross=[]
    for cat in CATS:
        counts=Counter(r['degradation_level'] for r in records if r['category']==cat)
        cross.append({'内容类别':cat,**{lev:counts[lev] for lev in LEVELS},'合计':sum(counts.values())})
    cross.append({'内容类别':'合计',**{lev:sum(r['degradation_level']==lev for r in records) for lev in LEVELS},'合计':len(records)})
    csv_write(root/'退化程度统计.csv',['内容类别',*LEVELS,'合计'],cross)
    return cross


def gallery(root,records):
    folder=root/'previews/gallery';folder.mkdir(parents=True,exist_ok=True);data=[]
    for r in records:
        thumb=folder/(r['id']+'.jpg');detail=folder/(r['id']+'_native.jpg')
        with Image.open(root/r['relative_path']) as src:
            im=analysis_rgb(src)
            fit=im.copy();fit.thumbnail((420,320));fit.save(thumb,quality=85)
            bbox=r['quality_metrics']['active_patch_bbox'];crop=im.crop(bbox)
            left=max(0,(crop.width-300)//2);top=max(0,(crop.height-150)//2)
            crop.crop((left,top,min(crop.width,left+300),min(crop.height,top+150))).save(detail,quality=92)
        data.append({**{k:r.get(k,'') for k in ['id','category','degradation_level','image_title','relative_path','width','height',
                     'degradation_reason','page_url','source_group','low_resolution_web_asset','within_documented_input_limits']},
                     'thumb':thumb.relative_to(root).as_posix(),'detail':detail.relative_to(root).as_posix()})
    blob=json.dumps(data,ensure_ascii=False).replace('</','<\\/')
    template='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>修复与增强候选图像 · 退化分级浏览</title><style>
*{box-sizing:border-box}body{margin:0;background:#f1f4f8;color:#182334;font:15px/1.6 "Microsoft YaHei",sans-serif}header,main{max-width:1600px;margin:auto;padding:20px}h1{font-size:26px;margin:0 0 8px}p{margin:6px 0}.note{color:#57677b}nav{background:white;border:1px solid #d5deea;border-radius:12px;padding:14px;display:flex;gap:12px;flex-wrap:wrap;position:sticky;top:0;z-index:2}select,input,button{font:inherit;padding:8px 12px;border:1px solid #bdc9d8;border-radius:7px;background:white}input{min-width:250px;flex:1}button{cursor:pointer}button:disabled{opacity:.4}#count{padding:14px 0;font-weight:bold}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}.card{background:white;border:1px solid #d6deea;border-radius:12px;overflow:hidden}.full{display:block;width:100%;height:230px;object-fit:contain;background:#fff}.detailbox{height:150px;display:flex;align-items:center;justify-content:center;background:#e8edf4;overflow:hidden}.detail{max-width:none;flex:none}.body{padding:13px}.badge{display:inline-block;padding:2px 8px;background:#d9efe8;border-radius:5px;font-weight:bold}.B{background:#fff0d3}.C{background:#ffdedc}.D{background:#ece2ff}.title{font-weight:bold;overflow-wrap:anywhere;margin-top:8px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.meta,.reason{font-size:13px;color:#526174;overflow-wrap:anywhere}.links{display:flex;gap:16px;margin-top:8px}a{color:#1854b6}.pager{display:flex;align-items:center;justify-content:center;gap:16px;margin:22px 0}.tag{color:#8f5700}footer{padding:24px;color:#526174}
</style><header><h1>图像修复与增强 · 原始候选图像</h1><p>共 __COUNT__ 张 · 13 类内容 · 按退化程度与内容交叉筛选</p><p class="note">A 较清晰 / B 轻度退化 / C 明显退化 / D 待复核。标签仅供初筛；各级数量未人为配平。预览为派生图，上方为缩略图，下方为 1:1 原尺寸局部。</p><p><a href="manifest.csv">逐图清单 CSV</a> · <a href="退化程度统计.csv">分类统计</a> · <a href="README.md">采集与分级说明</a></p></header><main><nav><select id="level"><option value="">全部退化等级</option></select><select id="category"><option value="">全部内容类别</option></select><input id="search" placeholder="搜索编号、标题、分级原因或来源"><select id="resolution"><option value="">全部分辨率</option><option value="small">仅低分辨率网页图（长边 &lt;650）</option><option value="large">仅超出项目文档输入范围</option></select></nav><div id="count"></div><div id="grid" class="grid"></div><div class="pager"><button id="prev">上一页</button><span id="page"></span><button id="next">下一页</button></div><footer>原始图像没有在本地修复、增强、缩放或重编码。公开图片的既往处理史、模型训练重合及再使用许可见清单；本批不是成对真值评测集。局部裁剪可能落在背景，请打开源图复核完整主体。</footer></main>
<script>const items=__DATA__;let page=0;const size=48;const el=id=>document.getElementById(id);const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
for(const key of ['level','category']){const field=key==='level'?'degradation_level':'category';for(const val of [...new Set(items.map(x=>x[field]))].sort()){const o=document.createElement('option');o.value=val;o.textContent=val+'（'+items.filter(x=>x[field]===val).length+'）';el(key).append(o)}}
function render(){const q=el('search').value.toLowerCase();const found=items.filter(x=>(!el('level').value||x.degradation_level===el('level').value)&&(!el('category').value||x.category===el('category').value)&&(!q||[x.id,x.image_title,x.degradation_reason,x.page_url,x.source_group].join(' ').toLowerCase().includes(q))&&(!el('resolution').value||(el('resolution').value==='small'?x.low_resolution_web_asset:x.within_documented_input_limits===false)));const pages=Math.max(1,Math.ceil(found.length/size));page=Math.min(page,pages-1);el('count').textContent='筛选结果 '+found.length+' 张 / 总计 '+items.length+' 张';el('page').textContent=(page+1)+' / '+pages;el('prev').disabled=page===0;el('next').disabled=page>=pages-1;el('grid').innerHTML=found.slice(page*size,(page+1)*size).map(x=>`<article class="card"><a href="${encodeURI(x.relative_path)}" target="_blank"><img class="full" loading="lazy" src="${encodeURI(x.thumb)}" alt="${esc(x.id)}"></a><div class="detailbox"><img class="detail" loading="lazy" src="${encodeURI(x.detail)}" alt="原尺寸局部"></div><div class="body"><span class="badge ${x.degradation_level[0]}">${esc(x.degradation_level)}</span><div class="title">${esc(x.id)} · ${esc(x.image_title)}</div><div class="meta">${esc(x.category)} · ${x.width} × ${x.height}</div><div class="reason">${esc(x.degradation_reason)}</div><div class="meta tag">${x.low_resolution_web_asset?'低分辨率网页图；不单独代表重度退化':''}${x.within_documented_input_limits===false?' · 超出项目文档记载输入范围':''}</div><div class="links"><a href="${encodeURI(x.relative_path)}" target="_blank">打开原图</a><a href="${esc(x.page_url)}" target="_blank" rel="noreferrer">来源页面</a></div></div></article>`).join('')}
for(const id of ['level','category','search','resolution'])el(id).addEventListener('input',()=>{page=0;render()});el('prev').onclick=()=>{page--;render();window.scrollTo(0,0)};el('next').onclick=()=>{page++;render();window.scrollTo(0,0)};const params=new URLSearchParams(location.search);for(const id of ['level','category','search','resolution'])if(params.has(id))el(id).value=params.get(id);render();</script></html>'''
    (root/'index.html').write_text(template.replace('__COUNT__',str(len(records))).replace('__DATA__',blob),encoding='utf-8')


def audit(root,records):
    errors=[];digests=[];total=0;pdf_count=0;baseline=json.loads((root/'metadata/v2/baseline_93_manifest.json').read_text(encoding='utf-8'))
    byid={r['id']:r for r in records};readers={}
    for r in records:
        p=inside(root,r['relative_path']);digest=sha(p);digests.append(digest);total+=p.stat().st_size
        if digest!=r['sha256']:errors.append([r['id'],'SHA256 mismatch'])
        with Image.open(p) as im:
            im.load()
            if im.size!=(r['width'],r['height']):errors.append([r['id'],'dimensions mismatch'])
        if r.get('origin_container')=='PDF':
            pdf_count+=1;container=inside(root,r['pdf_source_relative_path'])
            if sha(container)!=r['pdf_sha256']:errors.append([r['id'],'PDF container hash mismatch'])
            if str(container) not in readers:readers[str(container)]=PdfReader(container)
            page=readers[str(container)].pages[r['pdf_page_number']-1]
            obj=page['/Resources']['/XObject'][r['pdf_image_object']].get_object()
            if hashlib.sha256(obj._data).hexdigest()!=r['sha256']:errors.append([r['id'],'PDF original JPEG stream mismatch'])
    for r in baseline:
        if r['id'] not in byid or byid[r['id']]['sha256']!=r['sha256']:errors.append([r['id'],'baseline changed/missing'])
    if len(set(digests))!=len(digests):errors.append(['all','duplicate hashes'])
    allowed={str(inside(root,r['relative_path'])) for r in records};found=set()
    for lev in LEVELS:
        for p in (root/lev).rglob('*'):
            if p.is_file():found.add(str(p.resolve()))
    if found!=allowed:errors.append(['all','severity folders do not match manifest'])
    result={'date':'2026-12-01','total_images':len(records),'total_bytes':total,'total_mib':round(total/1024**2,1),
            'severity_counts':dict(Counter(r['degradation_level'] for r in records)),
            'category_counts':dict(Counter(r['category'] for r in records)),
            'format_counts':dict(Counter(r['format'] for r in records)),
            'publisher_domains':dict(Counter(urlsplit(r['page_url']).hostname for r in records)),
            'source_groups':len({r['source_group'] for r in records}),'baseline_93_preserved':not any(e[1]=='baseline changed/missing' for e in errors),
            'unique_sha256':len(set(digests)),'pdf_original_jpeg_streams_verified':pdf_count,
            'visual_review_sheets':33,'visual_review_scope':'content thumbnails and native detail crops, preliminary screening only',
            'low_resolution_web_assets':sum(r['low_resolution_web_asset'] for r in records),
            'outside_documented_input_limits':sum(r.get('within_documented_input_limits') is False for r in records),
            'errors':errors}
    write_json(root/'metadata/verification.json',result);write_json(root/'metadata/delivery_audit.json',result)
    if errors:raise ValueError(errors)
    return result


def documentation(root,records,stats,result):
    counts=result['severity_counts'];n=len(records)
    rows='\n'.join('| '+r['内容类别']+' | '+' | '.join(str(r[k]) for k in [*LEVELS,'合计'])+' |' for r in stats)
    text=f'''# 图像修复与增强候选图像：扩充与退化初筛

日期：2026年12月1日。当前有效集合 **{n} 张、13 个内容类别**，为首批 93 张的 **{n/93:.2f} 倍**；首批 93 张全部保留且 SHA256 未变。本轮检查的累计候选 969 张，剔除 {969-n} 张明显无关、占位、背景图层或重复发布版本。所有有效原图总大小约 {result['total_mib']} MiB。

数据位于 `D:\\work\\Collect-Dataset`。原图目录层级为 **退化程度 / 内容类别 / 稳定编号.扩展名**。打开 [index.html](index.html) 可交叉筛选等级、内容类别、低分辨率标记和关键词，查看缩略图、1:1 局部、原图与来源链接。[manifest.csv](manifest.csv) 便于后续筛选；完整信息在 `metadata/manifest.json`。

## 退化程度

| 初筛等级 | 数量 | 判断方式与用途 |
|---|---:|---|
| A 较清晰 | {counts.get('A_较清晰',0)} | 未发现强退化线索，主体边缘或文字较清楚；用于保真检查或后续另建派生输入 |
| B 轻度退化 | {counts.get('B_轻度退化',0)} | 可见偏软、像素化、压缩、颗粒、局部曝光损失，或纸面折痕污渍；主体仍可辨认 |
| C 明显退化 | {counts.get('C_明显退化',0)} | 局部小字或主体细节损失明显，或存在较强颗粒与成像缺陷；正式使用前应优先人工复核 |
| D 待复核 | {counts.get('D_待复核',0)} | 绘画笔触、淡色图样、材质、原作暗底或设计条纹与退化难区分 |

这是 **规则质量线索结合视觉初筛的候选标签**，不是专家标注真值、MOS 分数或已验证的无参考质量评价。全部素材已查看 33 张内容联系表中的全图缩略图和原尺寸局部；没有完成完整原图逐像素检查或多人标注。原始规则级别和信号另存 `rule_initial_level`、`quality_rule_signals`；最终原因以 `degradation_reason` 为准。

规则在原尺寸局部测量边缘宽化、相对高频能量、平缓区域高频残差、8 像素边界突变和 JPEG 量化表等线索；全图缩略测量只用于版面与对比辅助。它们会受文字、织物、岩石、毛发、景深和艺术风格影响，因此不能直接等同于真实噪声强度、失焦程度或视觉分数。明显误判已经人工改标；不确定项保留 D。强颗粒还可能是摄影风格，不能从公开成图确认其形成原因。

**各级没有配平，当前明显退化样本只有 {counts.get('C_明显退化',0)} 张，公开素材仍以较清晰图片为主。** 本批适合建立候选池与继续筛选，不能作为三个严重程度均衡的正式基准。分级描述的是当前文件可见状态，既往拍摄、压缩或编辑历史未知。

长边小于 650 像素另标 `low_resolution_web_asset`，共 {result['low_resolution_web_assets']} 张。低分辨率不直接等于严重退化。局部景深虚化、天然材料纹理、古纸本色和设计软边也不直接等于缺陷。文档可读性损失会结合实际字形判断。

## 内容与等级分布

| 内容类别 | A 较清晰 | B 轻度退化 | C 明显退化 | D 待复核 | 合计 |
|---|---:|---:|---:|---:|---:|
{rows}

这些内容分别覆盖商品边缘与颜色、白底家具结构、织物重复纹理、设计小字与版式、绘画风格与笔触、图样细线、古籍字形、手写连笔与印章、建筑透视、毛发羽毛、食品与包装细节，以及低光夜景。现代文档包括扫描公文、表格、印章和版面图。馆藏与中文材料占比较高；商品中含同款不同颜色、书画中含同册不同页，不应视作相互独立的拍摄来源。

## 网络来源与原始性

通过公开网页单项发现并下载，来源包括故宫博物院单件馆藏、品牌商品页面、宜家商品页、政府公开图解与文档、上海政府英文网站、中国日报文章和图虫公开摄影帖子。未下载现成计算机视觉训练集或评测集，也没有用图像生成模型补图。逐图保留实际 URL、页面、尺寸、下载时间、来源分组、SHA256 和权利说明；发现页面缓存与错误日志在 `metadata/v2/`。

直接图像保留 HTTP 响应图像字节，没有通过 Pillow 重新保存原图。另有 **{result['pdf_original_jpeg_streams_verified']} 张**直接提取自公开 PDF 原有的 `/DCTDecode` JPEG 编码流；没有把 PDF 页面渲染成新图。对应 PDF、哈希、页码和 XObject 标识保存在清单及 `metadata/v2/source_containers`；JPEG 本身可能与 PDF 中的显示旋转不同。所有原图均未在本地修复、增强、降噪、缩放、重压缩或人为添加退化。`previews/` 是另存的浏览派生图，不能计入原始样本。

这里的“原始”指本次从发布源取得的未修改文件，**不等于相机 RAW、未经过网站压缩或从未被上游修图**。公开图也可能进入过模型训练；避开现成数据集不能证明没有训练重合。公开可下载不等于开放再许可，品牌、摄影与馆藏影像可能有使用限制，许可状态以清单和来源为准。

## 校验、去重与使用

当前 {n} 张全部通过解码、尺寸和 SHA256 校验；SHA256 无重复；首批 93 张原图字节全部保留；PDF 提取图与其原 JPEG 流逐一核对一致。感知哈希发现 27 对相似候选，查看后剔除了 5 张重复发布版本；其余主要是不同商品型号、颜色、不同文档页面或同场景照片，保留并记录在 `metadata/v2/similarity_candidates.json`。感知哈希不保证检出全部近重复。

依据项目已有文档的 20 MiB、长边 8192 / 短边 6144 范围，{result['outside_documented_input_limits']} 张超出其记载范围，已经标记；未重新调用当前项目 API 验证限制。长图和大图原样保留，后续如需分块或缩放，应另建派生目录并记录变换。

本批没有真实清晰目标配对，不能直接据此计算有效的成对 PSNR/SSIM。建议人工复核后固定测试清单，以内容保持、可读性、结构、颜色、伪影及处理耗时比较输出。同商品、同文档、同摄影组、同建筑项目应按 `source_group` 分组，避免调参与盲测跨组泄漏；当前为 {result['source_groups']} 个来源分组，来源分组仍不等于独立作者或独立拍摄。

## 主要文件

- `A_较清晰/`、`B_轻度退化/`、`C_明显退化/`、`D_待复核/`：有效原始图像；每级下再分内容类别。
- `index.html`：可直接离线打开的交叉筛选预览。
- `manifest.csv`、`metadata/manifest.json`：逐图退化标签、原因、来源及字节校验信息。
- `退化程度统计.csv`：内容与程度交叉统计。
- `metadata/verification.json`、`metadata/delivery_audit.json`：本次校验与实际统计。
- `metadata/v2/visual_review_notes.json`、`visual_overrides.json`：视觉修正与剔除依据。
- `metadata/v2/rejected_candidates.json`：本轮剔除候选的来源与原因，不保留其图像文件。
- `metadata/v2/quality_measurements.json`：候选质量线索，含已剔除候选，不能直接当最终样本清单。
- `previews/v2_review/`：初筛时的候选联系表，含后来剔除的图片缩略图，编号与初始标签仅供审计；当前有效标签以清单和首页为准。
- `scripts/download_manifest.py`：按当前清单校验或补下载，核对 SHA256；上游变化时停止该项，绝不覆盖不匹配文件。

本地只读校验命令：`python -X utf8 scripts/download_manifest.py D:/work/Collect-Dataset --verify-only`。脚本所需依赖见 `scripts/requirements.txt`。后续筛选建议优先复核 C、D 和低分辨率图，再按业务类别固定清单。
'''
    old=root/'README.md';archive=root/'metadata/v1/README.md'
    if old.exists() and not archive.exists():archive.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(old,archive)
    old.write_text(text,encoding='utf-8')
    repo=Path(__file__).resolve().parents[1]
    (repo/'02-扩充与退化分级说明.md').write_text(text.replace('[index.html](index.html)','[本地预览页](D:/work/Collect-Dataset/index.html)').replace('[manifest.csv](manifest.csv)','[逐图清单](D:/work/Collect-Dataset/manifest.csv)'),encoding='utf-8')


if __name__=='__main__':
    root=Path(sys.argv[1]).resolve();records=organize(root);cross=export(root,records)
    result=audit(root,records);gallery(root,records);documentation(root,records,cross,result)
    print(json.dumps(result,ensure_ascii=False,indent=2))
