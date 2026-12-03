"""Screen photographic re-encodes, without deleting or changing originals."""
import concurrent.futures as cf
import json,sys
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont
from expand_dataset import write_json
root=Path(sys.argv[1]);f=root/'metadata/v3'
notes=json.loads((f/'optical_visual_review_notes.json').read_text('utf8'))
base=json.loads((root/'metadata/manifest.json').read_text('utf8'))
new=json.loads((f/'candidate_manifest.json').read_text('utf8'))
records=base+[{**r,**notes['decisions'][r['id']]} for r in new if r['id'] in notes['decisions']]
records=[r for r in records if not r.get('iiif_info_url') and r.get('source_kind')!='相机实拍评测']
def phash(r):
    with Image.open(root/r['relative_path']) as src:
        im=ImageOps.exif_transpose(src).convert('RGB').convert('L').resize((32,32))
        a=np.array(im).astype(np.float32)
    dc=cv2.dct(a)[:8,:8];bits=dc>np.median(dc.flatten()[1:])
    return sum(int(v)<<i for i,v in enumerate(bits.flatten()))
with cf.ThreadPoolExecutor(max_workers=4) as pool:hashes=list(pool.map(phash,records))
pairs=[]
for i,r in enumerate(records):
    for j,b in enumerate(records[:i]):
        if not (r['id'] in notes['decisions'] or b['id'] in notes['decisions']):continue
        if abs(r['width']/r['height']-b['width']/b['height'])>.08:continue
        distance=(hashes[i]^hashes[j]).bit_count()
        if distance<=4:pairs.append({'a':b['id'],'b':r['id'],'phash_distance':distance})
write_json(f/'photographic_similarity_candidates.json',pairs)
folder=root/'previews/v3_similarity_review';folder.mkdir(exist_ok=True)
byid={r['id']:r for r in records};font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',15)
for offset in range(0,len(pairs),12):
    canvas=Image.new('RGB',(1000,1200),'#e6e9ef');draw=ImageDraw.Draw(canvas)
    for k,p in enumerate(pairs[offset:offset+12]):
        y=k//2*200;x=k%2*500
        for z,key in enumerate(['a','b']):
            r=byid[p[key]]
            with Image.open(root/r['relative_path']) as im:
                im=ImageOps.exif_transpose(im).convert('RGB');im.thumbnail((238,165));canvas.paste(im,(x+z*250,y))
            draw.text((x+z*250,y+167),f"{r['id']} d={p['phash_distance']}",font=font,fill='black')
    canvas.save(folder/f'similar_{offset//12+1:02d}.jpg',quality=90)
print('Possible photographic re-encodes:',len(pairs),flush=True)
