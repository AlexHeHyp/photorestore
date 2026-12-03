"""Find possible re-encodes/near duplicates for visual review; never delete automatically."""
import json
from pathlib import Path
import sys
import cv2
import numpy as np
from PIL import Image,ImageOps,ImageDraw,ImageFont

root=Path(sys.argv[1]).resolve()
records=json.loads((root/'metadata/manifest.json').read_text(encoding='utf-8'))
hashes=[]
for r in records:
    with Image.open(root/r['relative_path']) as src:
        im=ImageOps.exif_transpose(src).convert('RGBA')
        rgb=Image.new('RGBA',im.size,'white');rgb.alpha_composite(im)
        a=np.array(rgb.convert('L').resize((32,32))).astype(np.float32)
    dct=cv2.dct(a)[:8,:8];bits=dct>np.median(dct.flatten()[1:])
    h=sum(int(v)<<i for i,v in enumerate(bits.flatten()))
    hashes.append(h)
pairs=[]
for i,r in enumerate(records):
    for j in range(i):
        b=records[j]
        if abs(r['width']/r['height']-b['width']/b['height'])>.08:continue
        distance=(hashes[i]^hashes[j]).bit_count()
        if distance<=5:pairs.append({'a':b['id'],'b':r['id'],'phash_distance':distance})
(root/'metadata/v2/similarity_candidates.json').write_text(json.dumps(pairs,ensure_ascii=False,indent=2),encoding='utf-8')
byid={r['id']:r for r in records};font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',15)
for offset in range(0,len(pairs),12):
    canvas=Image.new('RGB',(1000,1200),'#e6e9ef');draw=ImageDraw.Draw(canvas)
    for k,p in enumerate(pairs[offset:offset+12]):
        y=(k//2)*200;x=(k%2)*500
        for z,key in enumerate(['a','b']):
            r=byid[p[key]]
            with Image.open(root/r['relative_path']) as im:
                im=ImageOps.exif_transpose(im).convert('RGB');im.thumbnail((238,165));canvas.paste(im,(x+z*250,y))
            draw.text((x+z*250,y+167),f"{r['id']}  d={p['phash_distance']}",font=font,fill='black')
    canvas.save(root/f'previews/v2_review/similar_{offset//12+1:02d}.jpg',quality=90)
print('Possible similar pairs:',len(pairs))
