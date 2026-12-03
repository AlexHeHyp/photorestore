"""Targeted public-file acquisition; originals remain exact HTTP bytes."""
import argparse,concurrent.futures as cf,hashlib,json,re,sys
from pathlib import Path
from urllib.parse import urljoin,urlsplit
from PIL import Image,ImageDraw,ImageFont
from collect_degraded_v3 import cached_page
from expand_dataset import CATS,fetch,write_json
from grade_degradation import analysis_rgb,measure_one

def discover(root):
    folder=root/'metadata/v4';specs=json.loads((folder/'page_plan.json').read_text('utf8'));rows=[];errors=[]
    def one(s):
        try:
            d,t,u=cached_page(root,s['page_url']);title=' '.join(d.xpath('string(//title)').split())
            if re.search('AI.{0,6}修复|修复前后|高清修复|人工智能修复|上色重现|降噪软件评测',title,re.I):return [],{'url':u,'error':'Restoration output page excluded'}
            body=d.xpath('//*[@id="artibody" or @id="article_content" or @id="article" or @class="article-content" or @class="article_content"]');body=body[0] if body else d
            found=[]
            for im in body.xpath('.//img'):
                src=next((im.get(k) for k in ['data-original','data-src','real_src','data-url','src'] if im.get(k) and not im.get(k).startswith('data:')),None)
                if not src:continue
                src=urljoin(u,src)
                if not src.startswith(('http://','https://')) or re.search(r'logo|avatar|qrcode|icon|\.gif|w300h300z',src,re.I):continue
                after=im.xpath('following::text()[normalize-space() and not(ancestor::script) and not(ancestor::style)][position()<=3]')
                before=im.xpath('preceding::text()[normalize-space() and not(ancestor::script) and not(ancestor::style)][position()<=2]')
                caption=' '.join(str(x).strip() for x in after)[:500]
                context=' '.join([im.get('alt') or '',caption,*map(str,before)])[:900]
                if s.get('mode')=='camera' and not re.search('ISO|感光|噪点|高感|100%|样张|截图|实拍|焦距|快门',context,re.I):continue
                linked=im.xpath('ancestor::a[1]/@href')
                if linked:
                    full=urljoin(u,linked[0])
                    if re.search(r'\.(jpe?g|png)(?:$|\?)',full,re.I):src=full
                found.append({**s,'page_url':u,'page_title':title,'image_url':src,'image_title':(im.get('alt') or caption or title)[:160],
                    'nearby_caption':caption,'source_group':u,'publisher':urlsplit(u).hostname,
                    'source_kind':s.get('mode','public')+' public publication',
                    'native_source_representation':'published photograph/scan/crop/comparison image; exact HTTP bytes; no local resampling'})
            return list({x['image_url']:x for x in found}.values()),None
        except Exception as e:return [],{'url':s['page_url'],'error':str(e)}
    with cf.ThreadPoolExecutor(max_workers=5) as pool:
        for i,(result,err) in enumerate(pool.map(one,specs)):
            rows+=result
            if err:errors.append(err)
            if (i+1)%10==0:print('DISCOVER pages',i+1,'images',len(rows),flush=True)
    p=folder/'candidates.json';old=json.loads(p.read_text('utf8')) if p.exists() else []
    write_json(p,list({r['image_url']:r for r in old+rows}.values()));write_json(folder/'discovery_errors.json',errors)
    print('DISCOVER total',len(rows),'errors',len(errors),flush=True)

def download(root):
    folder=root/'metadata/v4';p=folder/'candidate_manifest.json';records=json.loads(p.read_text('utf8')) if p.exists() else []
    known=json.loads((root/'metadata/manifest.json').read_text('utf8'))+json.loads((root/'metadata/v3/candidate_manifest.json').read_text('utf8'))+records
    sha={r['sha256'] for r in known};urls={r['image_url'] for r in known}
    cs=json.loads((folder/'candidates.json').read_text('utf8'))
    cs=[c for c in cs if c['image_url'] not in urls and c['image_url'].replace('http://','https://',1) not in urls]
    raw=root/'_待筛选_v4';raw.mkdir(exist_ok=True);errors=[];num=max([int(r['id'].split('_')[1]) for r in records]+[0])
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for start in range(0,len(cs),12):
            for c,data,info,err in pool.map(fetch,cs[start:start+12]):
                if err:errors.append({'url':c['image_url'],'error':err});continue
                if info['sha256'] in sha:continue
                num+=1;ident=f'V4_{num:05d}';ext={'JPEG':'.jpg','PNG':'.png','WEBP':'.webp','TIFF':'.tif'}[info['format']]
                rel=f'_待筛选_v4/{ident}{ext}';(root/rel).write_bytes(data);sha.add(info['sha256'])
                records.append({**c,**info,'id':ident,'relative_path':rel,'acquisition_batch':'v4_subcategory_topup','local_image_processing':'none; HTTP response bytes preserved','restoration_history':'unknown upstream; no local restoration','training_overlap':'unknown; not acquired from a CV benchmark','rights_status':'公开可访问；再许可未知，沿用原站限制','rights_url':c['page_url'],'input_type':c['native_source_representation'],'reference_pair':'none','within_documented_input_limits':max(info['width'],info['height'])<=8192 and min(info['width'],info['height'])<=6144 and info['bytes']<=20*1024**2})
            write_json(p,records);write_json(folder/'download_errors.json',errors)
            print('DOWNLOAD',min(start+12,len(cs)),'/',len(cs),'stored',len(records),'errors',len(errors),flush=True)
    print('DOWNLOAD complete',len(records),flush=True)

def measure(root):
    f=root/'metadata/v4';a=json.loads((f/'candidate_manifest.json').read_text('utf8'))
    for r in a:r['quality_cache_version']='v4'
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for r,m in zip(a,pool.map(measure_one,[(root,r) for r in a])):r['quality_metrics']=m
    write_json(f/'candidate_manifest.json',a);print('Measured',len(a),flush=True)

def sheets(root):
    f=root/'metadata/v4';a=json.loads((f/'candidate_manifest.json').read_text('utf8'));out=root/'previews/v4_review';out.mkdir(parents=True,exist_ok=True)
    font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',13);layouts=[]
    for offset in range(0,len(a),24):
        canvas=Image.new('RGB',(1280,1800),'#e8edf4');draw=ImageDraw.Draw(canvas)
        for j,r in enumerate(a[offset:offset+24]):
            x=j%4*320;y=j//4*300
            with Image.open(root/r['relative_path']) as src:
                im=analysis_rgb(src);fit=im.copy();fit.thumbnail((312,164));canvas.paste(fit,(x+(320-fit.width)//2,y+(166-fit.height)//2))
                for cx,cy,dx in [(.5,.5,4),(.5,.85,164)]:
                    cw,ch=min(152,im.width),min(84,im.height);left=max(0,min(im.width-cw,int(im.width*cx-cw/2)));top=max(0,min(im.height-ch,int(im.height*cy-ch/2)))
                    canvas.paste(im.crop((left,top,left+cw,top+ch)),(x+dx,y+168))
            draw.text((x+4,y+254),f"{r['id']} {r['width']}x{r['height']}",font=font,fill='#123')
            draw.text((x+4,y+275),r['image_title'][:22],font=font,fill='#123')
        name=f'review_{offset//24+1:03d}.jpg';canvas.save(out/name,quality=90);layouts.append({'sheet':name,'ids':[r['id'] for r in a[offset:offset+24]]})
    write_json(f/'sheet_layouts.json',layouts);print('SHEETS',len(layouts),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('command',choices=['discover','download','measure','sheets']);a=p.parse_args();globals()[a.command](a.root.resolve())
