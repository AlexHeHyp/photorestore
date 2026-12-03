"""Fetch official public model weights with size and SHA256 verification."""
import hashlib,json,sys,time,concurrent.futures
from pathlib import Path
import requests

folder=Path(sys.argv[1]).resolve();folder.mkdir(parents=True,exist_ok=True)
repository=sys.argv[2] if len(sys.argv)>2 else 'Qwen/Qwen3-VL-2B-Instruct'
listing=f'https://modelscope.cn/api/v1/models/{repository}/repo/files?Revision=master&Recursive=true'
meta=requests.get(listing,timeout=(6,30));meta.raise_for_status();items=meta.json()['Data']['Files']
(folder/'download_manifest.json').write_text(json.dumps({'repository':repository,'listing_url':listing,'files':items},ensure_ascii=False,indent=2),'utf8')
def one(item):
    name=item['Path']
    if item['Type']!='blob' or name=='.gitattributes':return
    target=folder/name;expected=item['Sha256'];size=item['Size']
    def sha(p):
        h=hashlib.sha256()
        with p.open('rb') as f:
            for b in iter(lambda:f.read(4*1024**2),b''):h.update(b)
        return h.hexdigest()
    if target.is_file() and target.stat().st_size==size and sha(target)==expected:return
    url=f'https://modelscope.cn/api/v1/models/{repository}/repo?Revision=master&FilePath={name}'
    temporary=target.with_suffix(target.suffix+'.part');start=time.monotonic();last=start
    for attempt in range(4):
        offset=temporary.stat().st_size if temporary.exists() else 0
        try:
            response=requests.get(url,headers={'Range':f'bytes={offset}-'} if offset else {},timeout=(8,35),stream=True);response.raise_for_status()
            mode='ab' if offset and response.status_code==206 else 'wb'
            with temporary.open(mode) as stream:
                for block in response.iter_content(2*1024**2):
                    stream.write(block)
                    if time.monotonic()-last>20:
                        print(name,round(stream.tell()/1024**2),'/',round(size/1024**2),'MiB',flush=True);last=time.monotonic()
            assert temporary.stat().st_size==size,'size mismatch'
            assert sha(temporary)==expected,'SHA256 mismatch'
            temporary.replace(target);print('Verified',name,round(size/1024**2,1),'MiB',flush=True);break
        except Exception as exc:
            print('Download attempt',attempt+1,type(exc).__name__,str(exc)[:200],flush=True)
            if attempt==3:raise
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    for _ in pool.map(one,items):pass
print('Official weights verified',repository,flush=True)
