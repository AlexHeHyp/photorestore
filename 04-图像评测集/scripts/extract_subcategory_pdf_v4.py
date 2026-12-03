"""Retain original public PDF JPEG streams as candidates; never rasterize originals."""
import sys,json,hashlib
from pathlib import Path
from pypdf import PdfReader
from collect_public_images import image_info
from expand_dataset import write_json

root=Path(sys.argv[1]).resolve();folder=root/'metadata/v4';p=folder/'candidate_manifest.json'
a=json.loads(p.read_text('utf8'));known=a+json.loads((root/'metadata/manifest.json').read_text('utf8'))
seen={r['sha256'] for r in known};num=max(int(r['id'].split('_')[1]) for r in a)
for s in json.loads((folder/'pdf_probe.json').read_text('utf8')):
    pdf=root/s['relative_path'];raw=pdf.read_bytes();sha=hashlib.sha256(raw).hexdigest()
    assert sha==s['pdf_sha256'];reader=PdfReader(pdf)
    for page_no,page in enumerate(reader.pages,1):
        if not s['page_min']<=page_no<=s['page_max']:continue
        objects=page['/Resources'].get('/XObject',{})
        if hasattr(objects,'get_object'):objects=objects.get_object()
        for key,ref in objects.items():
            obj=ref.get_object()
            if obj.get('/Subtype')!='/Image' or obj.get('/Filter')!='/DCTDecode':continue
            if obj.get('/Decode') or obj.get('/SMask') or obj.get('/ImageMask'):continue
            data=obj._data;h=hashlib.sha256(data).hexdigest()
            if h in seen or min(obj['/Width'],obj['/Height'])<600:continue
            info=image_info(data);num+=1;ident=f'V4_{num:05d}';rel=f'_待筛选_v4/{ident}.jpg'
            (root/rel).write_bytes(data);seen.add(h)
            a.append({**info,'id':ident,'sha256':h,'bytes':len(data),'relative_path':rel,'category':s['category'],
                'page_url':s['page_url'],'image_url':s['page_url'],'download_resolved_url':s['page_url'],
                'page_title':'国道216线恰库尔图镇至马依喀腊水土保持监测总结报告','image_title':f'原PDF内JPEG扫描页 {page_no}',
                'source_group':s['page_url'],'source_kind':'public PDF original JPEG stream','publisher':'新疆交通运输厅公开报告',
                'origin_container':'PDF','pdf_source_relative_path':s['relative_path'],'pdf_sha256':sha,
                'pdf_page_number':page_no,'pdf_image_object':str(key),'pdf_object_id':getattr(ref,'idnum',None),
                'input_type':'PDF原有JPEG扫描页；原DCT流，不是渲染页','native_source_representation':'original PDF DCT JPEG stream',
                'local_image_processing':'none; original PDF DCT JPEG stream bytes preserved',
                'restoration_history':'unknown upstream; no local restoration','training_overlap':'unknown; not a CV benchmark',
                'reference_pair':'none','rights_status':'公开访问；再许可未知，沿用来源限制','rights_url':s['page_url'],
                'acquisition_batch':'v4_subcategory_topup','within_documented_input_limits':max(info['width'],info['height'])<=8192 and min(info['width'],info['height'])<=6144 and len(data)<=20*1024**2})
write_json(p,a);print('Candidates',len(a))
