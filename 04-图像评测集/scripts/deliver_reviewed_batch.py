"""Derive a closed subset of a prepared session and run skill apply/validate."""
import argparse,json,shutil,zipfile
from pathlib import Path
from types import SimpleNamespace
import annotate_benchmark as a
q=a.q

p=argparse.ArgumentParser();p.add_argument('--session',type=Path,required=True);p.add_argument('--name',required=True)
selection=p.add_mutually_exclusive_group(required=True);selection.add_argument('--indices',nargs='+',type=int);selection.add_argument('--indices-file',type=Path)
args=p.parse_args()
if args.indices_file:args.indices=q.read_json(args.indices_file)['indices']
if not args.indices or len(set(args.indices))!=len(args.indices):raise ValueError('Select nonempty unique indices')
source=args.session.resolve();m=q.read_json(source/'manifest.json');batch=source/'deliveries'/args.name
if batch.exists():raise ValueError('Use a fresh batch name')
chosen=[m['images'][i-1] for i in args.indices];batch.mkdir(parents=True);(batch/'model_outputs').mkdir()
for i,e in zip(args.indices,chosen):
    r=source/'model_outputs'/f'{i:06d}.json'
    if not r.exists():raise ValueError('No validated annotation '+str(i))
    if q.read_json(r)['image_file']!=e['image_file']:raise ValueError('Index/file mismatch')
    shutil.copy2(r,batch/'model_outputs'/r.name)
    v=q.contained(source,e['board']);dest=q.contained(batch,e['board']);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(v,dest)
    for extra in e.get('extra_views',[]):
        dest=q.contained(batch,extra['path']);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(q.contained(source,extra['path']),dest)
subset={**m,'images':chosen};q.atomic_write(batch/'manifest.json',q.encoded(subset))
overrides=source/'sample_review_overrides.json'
if overrides.exists():
    files={e['image_file'] for e in chosen}
    filtered=[r for r in q.read_json(overrides)['images'] if r['image_file'] in files]
    q.atomic_write(batch/'sample_review_overrides.json',q.encoded({'images':filtered}))
with zipfile.ZipFile(source/'sidecars_before.zip') as old,zipfile.ZipFile(batch/'sidecars_before.zip','w',zipfile.ZIP_DEFLATED) as new:
    for e in chosen:
        if e['original_sidecar_sha256'] is not None:new.writestr(e['json_file'],old.read(e['json_file']))
a.extend_outputs(batch)
print(json.dumps(q.apply(SimpleNamespace(session=batch)),ensure_ascii=False))
print(json.dumps(q.validate(SimpleNamespace(session=batch)),ensure_ascii=False))
