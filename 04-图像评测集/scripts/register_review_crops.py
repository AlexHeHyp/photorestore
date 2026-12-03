"""Verify and register explicitly requested native crops; root is the sole writer."""
import argparse,time,json,hashlib
from pathlib import Path
from PIL import Image,ImageChops
import annotate_benchmark as a
q=a.q

p=argparse.ArgumentParser();p.add_argument('--session',type=Path,required=True);args=p.parse_args();s=args.session.resolve();m=q.read_json(s/'manifest.json');root=Path(m['root']);added=[];errors=[]
for request in sorted((s/'direct_reviews').glob('*/crop_requests.json')):
    owner=request.parent.name
    try:items=q.read_json(request)['crops']
    except (json.JSONDecodeError,PermissionError):continue
    for item in items:
        i=item['index'];box=item['box'];path=item['path'];e=m['images'][i-1]
        if any(v['path']==path and v['box']==box for v in e['extra_views']):continue
        try:
            target=q.contained(s,path);assert target.is_relative_to(request.parent.resolve())
            assert type(i)==int and 1<=i<=len(m['images']);assert len(box)==4
            x,y,w,h=box;im,meta=q.image_info(root/e['image_file']);assert meta['sha256']==e['technical_metadata']['sha256'];im=q.preview_rgb(im)
            assert min(x,y)>=0 and min(w,h)>0 and x+w<=im.width and y+h<=im.height
            with Image.open(target) as crop:
                assert crop.size==(w,h);assert ImageChops.difference(im.crop((x,y,x+w,y+h)),q.preview_rgb(crop)).getbbox() is None
            e['extra_views'].append({'path':path,'box':box});added.append({'index':i,'path':path,'box':box})
        except Exception as exc:errors.append({'index':i,'path':path,'error':str(exc) or type(exc).__name__})
if added:
    for attempt in range(20):
        try:q.atomic_write(s/'manifest.json',q.encoded(m));break
        except PermissionError:
            if attempt==19:raise
            time.sleep(.1)
report={'added':added,'errors':errors,'registered_total':sum(len(e['extra_views']) for e in m['images'])}
q.atomic_write(s/'crop_registration_latest.json',q.encoded(report));print(json.dumps({'added':len(added),'errors':errors,'registered_total':report['registered_total']},ensure_ascii=False))
