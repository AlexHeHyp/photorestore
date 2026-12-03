"""Native detail review sheets and rule cues for targeted web candidates.

Rule proposals do not enter the delivered labels without visual decisions.
"""
import argparse
from collections import Counter
import concurrent.futures as cf
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from grade_degradation import measure_one,analysis_rgb,initial_label
from expand_dataset import write_json


def damage_cues(root,r):
    if r.get('source_kind') not in {'经卷','印刷品','绢画','纺织品'}:return {}
    with Image.open(root/r['relative_path']) as src:
        im=analysis_rgb(src);im.thumbnail((1500,1500));a=np.array(im)
    h,w=a.shape[:2];border=np.concatenate([a[:max(1,h//30)].reshape(-1,3),a[-max(1,h//30):].reshape(-1,3),a[:,:max(1,w//30)].reshape(-1,3),a[:,-max(1,w//30):].reshape(-1,3)])
    bg=np.median(border,axis=0);distance=np.sqrt(np.sum((a.astype(float)-bg)**2,axis=2))
    mask=(distance>35).astype(np.uint8)*255
    kernel=max(3,int(min(w,h)/100))|1
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((kernel,kernel),np.uint8))
    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    if not contours:return {'valid':False}
    largest=max(contours,key=cv2.contourArea);area=cv2.contourArea(largest)
    if area<w*h*.04:return {'valid':False}
    hull=cv2.convexHull(largest);hullarea=cv2.contourArea(hull)
    silhouette=np.zeros_like(mask);cv2.drawContours(silhouette,[largest],-1,255,-1)
    holemask=((silhouette>0)&(mask==0)).astype(np.uint8)
    n,l,cc,_=cv2.connectedComponentsWithStats(holemask,8)
    holes=sum(int(v[4]) for v in cc[1:] if v[4]>max(25,w*h*.00025))
    return {'valid':True,'paper_or_fabric_coverage':round(area/(w*h),4),'silhouette_missing_fraction':round(1-area/max(1,hullarea),4),
            'internal_gap_fraction':round(holes/max(1,area),4),'background_rgb':[round(float(v),1) for v in bg],
            'warning':'轮廓与空洞仅供排序；装裱、原生轮廓、墨迹与展陈背景会造成误判，必须查看图像'}


def measure(root,snapshot=False,camera=False,history=False):
    path=root/'metadata/v3/candidate_manifest.json';records=json.loads(path.read_text(encoding='utf-8'))
    if camera:records=[r for r in records if r.get('source_kind')=='相机实拍评测']
    if history:records=[r for r in records if r.get('source_kind')=='历史照片公开刊载']
    for r in records:r['quality_cache_version']='v3'
    def one(r):
        m=measure_one((root,r));cache=root/'metadata/v3/damage_cache'/(r['sha256']+'.json')
        if cache.exists():hints=json.loads(cache.read_text(encoding='utf-8'))
        elif 'physical_damage_cues' in r:hints=r['physical_damage_cues'];write_json(cache,hints)
        else:hints=damage_cues(root,r);write_json(cache,hints)
        return m,hints
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        for i,(r,(m,hints)) in enumerate(zip(records,pool.map(one,records))):
            r['quality_metrics']=m;r['physical_damage_cues']=hints
            level,reason,signals,confidence=initial_label(r,m)
            if hints.get('valid') and (hints.get('silhouette_missing_fraction',0)>.14 or hints.get('internal_gap_fraction',0)>.025):
                level='C_明显退化';reason='疑似较大缺口或孔洞，必须结合实物轮廓复核'
            elif hints.get('valid') and (hints.get('silhouette_missing_fraction',0)>.025 or hints.get('internal_gap_fraction',0)>.002):
                level='B_轻度退化';reason='疑似折损、边缘缺口或孔洞，必须结合实物轮廓复核'
            r.update(candidate_proposed_level=level,candidate_proposed_reason=reason,quality_rule_signals=signals)
            if (i+1)%50==0:print('MEASURE',i+1,'/',len(records),flush=True)
    write_json(root/'metadata/v3/history_analysis.json' if history else ('metadata/v3/camera_analysis.json' if camera else (root/'metadata/v3/candidate_analysis.json' if snapshot else path)),records)
    print('PROPOSALS only',dict(Counter(r['candidate_proposed_level'] for r in records)),flush=True)


def sheets(root,snapshot=False,camera=False,history=False):
    records=json.loads((root/('metadata/v3/history_analysis.json' if history else ('metadata/v3/camera_analysis.json' if camera else ('metadata/v3/candidate_analysis.json' if snapshot else 'metadata/v3/candidate_manifest.json')))).read_text(encoding='utf-8'))
    font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',13);folder=root/('previews/v3_history_review' if history else ('previews/v3_camera_review' if camera else 'previews/v3_review'));folder.mkdir(parents=True,exist_ok=True);layouts=[]
    oldpath=root/('metadata/v3/history_review_sheet_layouts.json' if history else ('metadata/v3/camera_review_sheet_layouts.json' if camera else 'metadata/v3/review_sheet_layouts.json'))
    previous={r['sheet']:r for r in json.loads(oldpath.read_text(encoding='utf-8'))} if oldpath.exists() else {}
    for offset in range(0,len(records),24):
        batch=records[offset:offset+24];name=f'review_{offset//24+1:03d}.jpg'
        expected=[{'id':r['id'],'position':i,'proposed_level':r.get('candidate_proposed_level','D'),'title':r['image_title'],'category':r['category']} for i,r in enumerate(batch)]
        if name in previous and previous[name]['entries']==expected and (folder/name).exists():
            layouts.append(previous[name]);continue
        canvas=Image.new('RGB',(1280,1800),'#e8edf4');draw=ImageDraw.Draw(canvas);entries=[]
        for i,r in enumerate(batch):
            x=(i%4)*320;y=(i//4)*300
            with Image.open(root/r['relative_path']) as src:
                im=analysis_rgb(src);fit=im.copy();fit.thumbnail((312,164));canvas.paste(fit,(x+(320-fit.width)//2,y+(166-fit.height)//2))
                if camera:
                    for cx,cy,dx in [(.5,.5,4),(.5,.85,164)]:
                        cw,ch=min(152,im.width),min(84,im.height)
                        left=max(0,min(im.width-cw,int(im.width*cx-cw/2)));top=max(0,min(im.height-ch,int(im.height*cy-ch/2)))
                        crop=im.crop((left,top,left+cw,top+ch));canvas.paste(crop,(x+dx,y+168))
                else:
                    bbox=r['quality_metrics'].get('active_patch_bbox',[0,0,312,84]);crop=im.crop(bbox)
                    left=max(0,(crop.width-312)//2);top=max(0,(crop.height-84)//2)
                    crop=crop.crop((left,top,min(crop.width,left+312),min(crop.height,top+84)));canvas.paste(crop,(x+(320-crop.width)//2,y+168))
            level=r.get('candidate_proposed_level','D');color={'A':'#146c4b','B':'#9b6400','C':'#aa2435','D':'#5e418b'}.get(level[0],'#333')
            draw.text((x+5,y+254),f"{r['id']} {r['width']}x{r['height']} {level}",font=font,fill=color)
            draw.text((x+5,y+276),r['image_title'][:21],font=font,fill='#182334')
            entries.append({'id':r['id'],'position':i,'proposed_level':level,'title':r['image_title'],'category':r['category']})
        canvas.save(folder/name,quality=89)
        layouts.append({'sheet':name,'entries':entries})
    write_json(oldpath,layouts);print('SHEETS',len(layouts),flush=True)


def measure_snapshot(root):measure(root,snapshot=True)
def sheets_snapshot(root):sheets(root,snapshot=True)
def measure_camera(root):measure(root,snapshot=True,camera=True)
def sheets_camera(root):sheets(root,snapshot=True,camera=True)


def measure_history(root):measure(root,snapshot=True,history=True)

def sheets_history(root):sheets(root,snapshot=True,history=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('command',choices=['measure','sheets','measure_snapshot','sheets_snapshot','measure_camera','sheets_camera','measure_history','sheets_history']);a=p.parse_args();globals()[a.command](a.root.resolve())
