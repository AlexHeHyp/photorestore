"""Acquire public source images targeted at visible degradation. Originals unchanged.

The candidate pool is separate from the delivered manifest until visual review.
Public IIIF ImageService3 requests use native dimensions, not intentionally reduced
thumbnails. No synthetic degradation, crops, enhancement, or image regeneration.
"""
from __future__ import annotations
import argparse
from collections import Counter
import concurrent.futures as cf
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urljoin,urlsplit

import requests
from lxml import html
from expand_dataset import CATS,page,host_lock,write_json,UA,fetch
from collect_public_images import image_info


def metadata(root):return root/'metadata/v3'


def cached_page(root,url):
    key=hashlib.sha256(url.encode()).hexdigest()[:20];cache=metadata(root)/'pages'/(key+'.html')
    if cache.exists():return html.fromstring(cache.read_text(encoding='utf-8')),cache.read_text(encoding='utf-8'),url
    d,text,resolved=page(url);cache.parent.mkdir(parents=True,exist_ok=True);cache.write_text(text,encoding='utf-8')
    return d,text,resolved


def plan_dunhuang(root):
    specs=[];errors=[]
    # search_page restores all preceding pages in this publisher's public UI.
    # Use one bounded cumulative request per category, not many overlapping ones.
    kinds=[('绢画',CATS[4],[3]),('纺织品',CATS[2],[8]),
           ('印刷品',CATS[6],[1]),('经卷',CATS[7],[54])]
    queries=[]
    for kind,cat,pages in kinds:
        base='https://cave17.e-dunhuang.com/query/?category='+kind
        d,text,resolved=cached_page(root,base)
        maximum=re.search(r"max_page\s*=\s*['\"](\d+)",text);maxpage=int(maximum.group(1)) if maximum else 1
        print('SOURCE available',kind,'pages',maxpage,flush=True)
        for p in pages:
            if p<=maxpage:queries.append((base+f'&search_page={p}',kind,cat))
    def one(q):
        url,kind,cat=q
        try:
            d,text,resolved=cached_page(root,url);found={}
            for a in d.xpath('//a[contains(@href,"/item/")]'):
                u=urljoin(resolved,a.get('href'));label=' '.join(a.text_content().split())
                found.setdefault(u,{'page_url':u,'category':cat,'image_title':label,'discovery_page':url,'source_kind':kind})
                if label and not found[u]['image_title']:found[u]['image_title']=label
            return list(found.values()),None
        except Exception as e:return [],{'url':url,'error':str(e)}
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for i,(rows,error) in enumerate(pool.map(one,queries)):
            specs.extend(rows)
            if error:errors.append(error)
            if (i+1)%10==0:print('SOURCE listings',i+1,'item references',len(specs),flush=True)
    unique={r['page_url']:r for r in specs}
    write_json(metadata(root)/'dunhuang_item_plan.json',list(unique.values()))
    write_json(metadata(root)/'dunhuang_plan_errors.json',errors)
    print('SOURCE distinct items',len(unique),dict(Counter(r['source_kind'] for r in unique.values())),flush=True)


def discover_dunhuang(root):
    specs=json.loads((metadata(root)/'dunhuang_item_plan.json').read_text(encoding='utf-8'));out=[];errors=[]
    # Reuse native metadata already obtained from individual public item viewers.
    # This avoids reparsing hundreds of large cached item HTML files on a resume.
    known={}
    for cache in (metadata(root)/'iiif_info').glob('*.json'):
        info=json.loads(cache.read_text(encoding='utf-8'))
        ident=info.get('id') or info.get('@id');ident=ident[0] if isinstance(ident,list) else ident
        if not ident:continue
        code=ident.rsplit('/',1)[-1];base=re.sub(r'@\d+$','',code)
        w,h=info['width'],info['height']
        if w*h>80000000 or max(w,h)>24000 or min(w,h)<110:continue
        # Whole item preferred; otherwise the first available native published section.
        rank=0 if code==base else int(code.rsplit('@',1)[-1])+1
        if base not in known or rank<known[base][0]:known[base]=(rank,ident,info)
    specs.sort(key=lambda s:(0 if s['source_kind']=='纺织品' else 1,s['page_url']))
    def candidate(s,title,ident,info,info_url):
        return {**s,'page_title':title,'image_title':title,'image_url':ident.rstrip('/')+'/full/max/0/default.jpg','iiif_info_url':info_url,
                'iiif_native_width':info['width'],'iiif_native_height':info['height'],
                'publisher':'数字藏经洞（敦煌研究院）；藏品原持有机构见单项页','source_group':s['page_url'],
                'native_source_representation':'public IIIF ImageService3 native-size JPEG; no local image processing',
                'candidate_issue_target':'纸绢原有缺损、孔洞、折痕、污渍或墨迹损失；分级需视觉确认'}
    def one(s):
        try:
            code=urlsplit(s['page_url']).path.rsplit('/',1)[-1].removesuffix('.html')
            if code in known:
                _,ident,info=known[code]
                return candidate(s,s['image_title'] or code,ident,info,ident+'/info.json'),None
            d,text,resolved=cached_page(root,s['page_url'])
            title=' '.join(d.xpath('string(//title)').split()).replace(' - 数字藏经洞','')
            blocks=re.findall(r'imglist\s*=\s*\[(.*?)\]',text,re.S)
            refs=list(dict.fromkeys(re.findall(r'https://[^\s\"\x27<>]+/info.json',max(blocks,key=len)))) if blocks else []
            if not refs:raise ValueError('No public image service in item viewer')
            # Whole object first. Fall back to one existing published page/section
            # only when the complete roll exceeds local source size limits.
            ordered=[refs[0]]+list(reversed(refs[1:]))[:2]
            for info_url in ordered:
                cache=metadata(root)/'iiif_info'/(hashlib.sha256(info_url.encode()).hexdigest()[:24]+'.json')
                if cache.exists():info=json.loads(cache.read_text(encoding='utf-8'))
                else:
                    with host_lock(info_url):
                        r=requests.get(info_url,timeout=(5,18));r.raise_for_status();info=r.json()
                    write_json(cache,info)
                w,h=info['width'],info['height']
                if w*h>80000000 or max(w,h)>24000 or min(w,h)<110:continue
                ident=info.get('id') or info.get('@id');ident=ident[0] if isinstance(ident,list) else ident
                if not ident:continue
                # Native IIIF representation: no requested downscaling or added
                # corruption. The source service supplies its standard JPEG.
                image_url=ident.rstrip('/')+'/full/max/0/default.jpg'
                return candidate(s,title,ident,info,info_url),None
            raise ValueError('No acceptable native-size representation')
        except Exception as e:return None,{'url':s['page_url'],'error':str(e)}
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for i,(row,error) in enumerate(pool.map(one,specs)):
            if row:out.append(row)
            if error:errors.append(error)
            if (i+1)%40==0:
                write_json(metadata(root)/'dunhuang_candidates.json',out);write_json(metadata(root)/'dunhuang_discovery_errors.json',errors)
                print('DISCOVER items',i+1,'/',len(specs),'native candidates',len(out),flush=True)
    write_json(metadata(root)/'dunhuang_candidates.json',out);write_json(metadata(root)/'dunhuang_discovery_errors.json',errors)
    print('DISCOVER complete',len(out),'errors',len(errors),flush=True)


def download(root,photos_only=False,focused=False,additional_only=False):
    files=[metadata(root)/'additional_candidates.json'] if additional_only else ([metadata(root)/'photo_candidates.json'] if photos_only else [metadata(root)/'dunhuang_candidates.json',metadata(root)/'photo_candidates.json',metadata(root)/'additional_candidates.json'])
    candidates=[]
    for p in files:
        if p.exists():candidates+=json.loads(p.read_text(encoding='utf-8'))
    path=metadata(root)/'candidate_manifest.json';records=json.loads(path.read_text(encoding='utf-8')) if path.exists() else []
    baseline=json.loads((root/'metadata/manifest.json').read_text(encoding='utf-8'))
    seen={r['sha256'] for r in baseline+records};urls={r['image_url'] for r in baseline+records}
    for c in candidates:
        if c['image_url'].startswith('http://'):
            c['observed_image_url']=c['image_url'];c['image_url']='https://'+c['image_url'][7:]
    candidates=list({r['image_url']:r for r in candidates if r['image_url'] not in urls}.values())
    if focused:
        # Prefer already published native-size damaged document fragments. Do not
        # downscale a large source or treat a sharp photograph of a cord as damaged.
        candidates=[c for c in candidates if c.get('source_kind')!='纺织品' and
                    (not c.get('iiif_native_width') or
                     (c['iiif_native_width']*c['iiif_native_height']<=15000000 and max(c['iiif_native_width'],c['iiif_native_height'])<=8192))]
        candidates.sort(key=lambda c:(0 if c.get('search_target') else 1,c.get('iiif_native_width',1000)*c.get('iiif_native_height',1000)))
        print('FOCUSED remaining source candidates',len(candidates),flush=True)
    errors=[];counter=max([int(r['id'].split('_')[1]) for r in records]+[0]);folder=root/'_待筛选_v3';folder.mkdir(exist_ok=True)
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for offset in range(0,len(candidates),12):
            # Bounded batches prevent large completed JPEG payloads piling up in
            # memory behind a single slow request, and allow safe checkpoint stops.
            for c,data,info,error in pool.map(fetch,candidates[offset:offset+12]):
                if error:errors.append({'url':c['image_url'],'error':error});continue
                if info['sha256'] in seen:continue
                if c.get('iiif_native_width') and (info['width'],info['height'])!=(c['iiif_native_width'],c['iiif_native_height']):
                    errors.append({'url':c['image_url'],'error':'IIIF native dimensions differ; do not accept resized substitute'});continue
                counter+=1;ident=f'V3_{counter:05d}';ext={'JPEG':'.jpg','PNG':'.png','WEBP':'.webp','TIFF':'.tif'}[info['format']]
                rel=f'_待筛选_v3/{ident}{ext}';dest=root/rel
                with dest.open('xb') as f:f.write(data)
                seen.add(info['sha256'])
                records.append({**c,**info,'id':ident,'relative_path':rel,'source_group':c.get('source_group',c['page_url']),
                    'acquisition_batch':'v3_targeted_degradation','local_image_processing':'none; HTTP response bytes preserved',
                    'restoration_history':'unknown upstream; no restoration applied locally','training_overlap':'unknown; not acquired from a benchmark dataset',
                    'rights_status':'公开访问候选；未取得开放再许可；沿用来源使用限制','rights_url':c['page_url'],
                    'input_type':c.get('native_source_representation','原发布网页图像；上游后期史未知'),'reference_pair':'none',
                    'within_documented_input_limits':max(info['width'],info['height'])<=8192 and min(info['width'],info['height'])<=6144 and info['bytes']<=20*1024*1024})
                if len(records)%5==0:write_json(path,records)
            write_json(path,records);write_json(metadata(root)/'download_errors.json',errors)
            print('DOWNLOAD attempts',min(offset+12,len(candidates)),'/',len(candidates),'stored',len(records),'errors',len(errors),flush=True)
            if (metadata(root)/'stop_after_checkpoint').exists():
                print('Stopped at a durable metadata checkpoint',flush=True);break
    write_json(path,records);write_json(metadata(root)/'download_errors.json',errors)
    print('DOWNLOAD complete',len(records),'failed',len(errors),flush=True)


def download_photos(root):download(root,photos_only=True)
def download_focused(root):download(root,focused=True)
def download_additional(root):download(root,additional_only=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('root',type=Path);p.add_argument('command',choices=['plan_dunhuang','discover_dunhuang','download','download_photos','download_focused','download_additional'])
    a=p.parse_args();root=a.root.resolve();metadata(root).mkdir(parents=True,exist_ok=True)
    backup=metadata(root)/'baseline_935_manifest.json'
    if not backup.exists():write_json(backup,json.loads((root/'metadata/manifest.json').read_text(encoding='utf-8')))
    globals()[a.command](root)
