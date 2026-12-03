"""Validate and assemble explicit per-image annotations from direct visual review.

Every status code is supplied by the visual annotator for the specific image.
This program never assigns quality labels using image folders or metadata.
"""
import json,argparse,time,collections,functools,re
from pathlib import Path
import annotate_benchmark as a
q=a.q
GROUPS=['sharpness_detail','noise','compression_resampling','exposure_tone','color','physical_damage','optics_atmosphere','capture_reproduction','processing_artifacts','text_content']
CAUSE_REASONS={
 'defocus_blur':'单张发布图不足以把发软明确归因于对焦偏离。',
 'camera_shake_blur':'缺少拍摄参数或连拍参照，不能确认相机抖动成因。',
 'resampling_softness':'缺少原始母版或处理记录，不能确认缩放/重采样成因。',
 'white_balance_imbalance':'缺少真实照明和可靠中性参照，不能确定白平衡是否失衡。',
 'color_fading':'缺少原始色彩参照，不能把现有色调直接认定为年代性褪色。',
 'mold_spots':'单张图像不能可靠确认斑点是否由霉菌造成。',
 'chemical_discoloration':'缺少材料与保存史，不能确认化学变色成因。',
 'missing_emulsion':'当前图像不足以确定缺损的材料层及其成因。',
 'lens_dirt_spots':'缺少跨场景对照，不能确认污点是否来自镜头。',
 'scanning_streaks':'缺少可靠采集过程证据，不能确认扫描成因。',
 'distortion':'缺少准确几何或镜头参照，无法可靠区分光学畸变与场景几何。',
}

@functools.lru_cache(maxsize=1)
def validation_resources():
    return q.resources()

def convert(note,entry,manifest,catalog,session):
    serialized=json.dumps(note,ensure_ascii=False)
    if '???' in serialized or '\ufffd' in serialized or len(re.findall('[\u3400-\u9fff]',note['description_zh']))<40:
        raise ValueError('Chinese annotation encoding is invalid or missing')
    if note['index']!=manifest['images'].index(entry)+1:raise ValueError('Index mismatch')
    if len(note['codes'])!=10:raise ValueError('Exactly 10 explicit code groups required')
    evidence=note.get('evidence',{});reasons=note.get('reasons',{});checks={}
    for group,codes in zip(catalog['groups'],note['codes']):
        if len(codes)!=len(group['dimensions']) or set(codes)-set('naxu1234'):raise ValueError('Wrong code length/values '+group['key'])
        for d,code in zip(group['dimensions'],codes):
            key=d['key']
            if code=='n':checks[key]='not_observed'
            elif code in 'ax':
                reason=reasons.get(key)
                if reason is None and code=='a':reason=CAUSE_REASONS.get(key)
                if reason is None and code=='a' and note.get('a_reason_zh'):reason=note['a_reason_zh']+'（'+d['name_zh']+'）'
                if reason is None and code=='x' and note.get('x_reason_zh'):reason=note['x_reason_zh']+'（'+d['name_zh']+'）'
                if not reason:raise ValueError('Explicit reason required '+key)
                checks[key]={'status':'not_assessable' if code=='a' else 'not_applicable','reason_zh':reason}
            else:
                ev=evidence.get(key)
                if not isinstance(ev,list) or len(ev)!=3:raise ValueError('Evidence [confidence,scope,text] required '+key)
                checks[key]={'status':'uncertain' if code=='u' else 'observed','severity':None if code=='u' else int(code),'confidence':ev[0],'scope':ev[1],'evidence_zh':ev[2]}
    if len(note['description_zh'])<80 or len(note['prompt'].split())<30:raise ValueError('Caption too brief')
    review={k:note[k] for k in ['summary_zh','overall_grade','visual_color_type','source_appearance','preservation_constraints_zh']}
    review.update(image_file=entry['image_file'],reviewed_views=[entry['board']]+note.get('reviewed_extra_views',[]),checks=checks,suggested_tasks=note.get('suggested_tasks',[]))
    quality=q.build_quality(review,entry,manifest,catalog,session);_,validator=validation_resources();validator.validate({'image_quality':quality})
    return {'index':note['index'],'image_file':entry['image_file'],'sha256':entry['technical_metadata']['sha256'],
       'annotation':{'description_zh':note['description_zh'],'prompt':note['prompt'],'uncertainty_note_zh':note.get('uncertainty_note_zh','无干净参照；不把推测细节视为真实恢复。')},'review':review,
       'provenance':{'model':'current Codex session vision model; precise backend version not exposed','method':'direct_visual_annotation_in_Codex',
          'human_sample_review':False,'assistant_sample_review':bool(note.get('independent_sample_review')),
          'reviewed_atlas':note.get('reviewed_atlas'), 'annotator':note.get('annotator','root'),'generated_at':note.get('review_date','2026-12-02'),
          'scope_note_zh':'逐图查看整图与原生像素局部；非逐像素遍历。状态逐图提供，程序只展开结构并校验。'}}

def assemble(session,allow_partial=False):
    m=q.read_json(session/'manifest.json');catalog,_=q.resources();notes={};source={}
    for p in sorted((session/'direct_reviews').rglob('batch_*.json')):
        for note in q.read_json(p)['images']:
            idx=note['index']
            if idx in notes:raise ValueError(f'Duplicate annotation index {idx}: {source[idx]}, {p}')
            notes[idx]=note;source[idx]=p
    output=session/'model_outputs';output.mkdir(exist_ok=True);records=[];errors=[]
    for i,note in sorted(notes.items()):
        try:
            if not 1<=i<=len(m['images']):raise ValueError('Out of scope index')
            r=convert(note,m['images'][i-1],m,catalog,session);records.append(r)
        except Exception as exc:errors.append({'index':i,'source':str(source[i]),'error':str(exc)})
    report={'valid_annotations':len(records),'scope':len(m['images']),'errors':errors,'missing_indices':sorted(set(range(1,len(m['images'])+1))-set(notes))}
    q.atomic_write(session/'direct_review_validation.json',q.encoded(report))
    if errors:raise ValueError(json.dumps(errors,ensure_ascii=False))
    if not allow_partial and len(records)!=len(m['images']):raise ValueError('Incomplete direct annotations')
    for r in records:q.atomic_write(output/f'{r["index"]:06d}.json',q.encoded(r))
    print(json.dumps({k:v for k,v in report.items() if k!='missing_indices'},ensure_ascii=False),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--session',type=Path,required=True);p.add_argument('--allow-partial',action='store_true');args=p.parse_args();assemble(args.session.resolve(),args.allow_partial)
