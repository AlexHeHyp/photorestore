"""Lossless 2x2 atlas of existing whole-image/native-crop review boards."""
import argparse,json
from pathlib import Path
from PIL import Image,ImageDraw

p=argparse.ArgumentParser();p.add_argument('--session',type=Path,required=True);p.add_argument('--worker',required=True);p.add_argument('--indices',nargs='+',type=int,required=True);args=p.parse_args()
s=args.session.resolve();m=json.loads((s/'manifest.json').read_text('utf8'));out=s/'atlases'/args.worker;out.mkdir(parents=True,exist_ok=True)
for offset in range(0,len(args.indices),4):
    ids=args.indices[offset:offset+4];canvas=Image.new('RGB',(1200,1760),'#b9c3d0');d=ImageDraw.Draw(canvas)
    for j,i in enumerate(ids):
        e=m['images'][i-1];x=j%2*600;y=j//2*880
        with Image.open(s/e['board']) as image:
            assert image.size==(600,850);canvas.paste(image,(x,y+30))
        d.text((x+8,y+8),f'INDEX {i:06d} | '+Path(e['image_file']).name,fill='black')
    target=out/('atlas_'+'_'.join(str(i) for i in ids)+'.png');canvas.save(target);print(str(target),flush=True)
