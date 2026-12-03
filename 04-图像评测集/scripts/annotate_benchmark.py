"""Local, resumable vision annotation using the project's image-quality protocol.

The vision model, not filename/category rules, supplies all 80 status decisions.
Raw responses, input manifests, sidecar backups and sample corrections are retained.
"""
from __future__ import annotations
import argparse,collections,hashlib,importlib.util,json,os,re,sys,time,zipfile
from pathlib import Path
from types import SimpleNamespace

REPO=Path(__file__).resolve().parents[2]
SKILL=REPO/'50-skills/image_quality'
spec=importlib.util.spec_from_file_location('quality_skill',SKILL/'scripts/quality_benchmark.py')
q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)

def prepare(root,session):
    scope=q.read_json(root/'_benchmark/image_quality/scope_2026-12-02.json')
    actual={p.relative_to(root).as_posix() for level in scope['scope'] for p in (root/level).rglob('*') if p.is_file() and p.suffix.lower() in q.EXTENSIONS}
    expected={r['image_file'] for r in scope['images']}
    if actual!=expected:raise ValueError('Frozen scope differs from A/B/C folders')
    original=q.board;done=0
    def logged(*a,**kw):
        nonlocal done
        v=original(*a,**kw);done+=1
        if done%40==0:print('PREPARE',done,'/',len(expected),flush=True)
        return v
    q.board=logged
    result=q.prepare(SimpleNamespace(root=root,session=session,date='2026-12-02',only=sorted(expected),crop_size=280))
    (session/'skill_snapshot').mkdir()
    for p in [SKILL/'SKILL.md',*list((SKILL/'references').glob('*'))]:
        if p.is_file():(session/'skill_snapshot'/p.name).write_bytes(p.read_bytes())
    q.atomic_write(session/'model_annotations.json',q.encoded({'images':{},'method':'local_vision_model_initial_labels_with_sample_review'}))
    print(json.dumps(result),flush=True)

def prompt(catalog):
    groups=[]
    for g in catalog['groups']:
        groups.append(g['key']+': '+','.join(d['key']+'='+d['name_zh'] for d in g['dimensions']))
    return '''你是严谨的图像内容描述和无参考画质初标员。输入是一张复查板：上方是完整原图缩略图，下方两个是同一原图的原生像素局部，不是原画面的一部分，不能写进构图描述或重复计算物体。灰色背景、Whole image和Native pixels标注都属于复查界面。只描述上方原图的真实可见内容，不猜身份、年份、型号、地点，不抄写无法可靠辨认的文字；描述内容与画质诊断分开。
逐项检查下列10组80项。每项用一个字符编码，组内严格按列出顺序，必须逐项判断且长度准确：n=检查范围内未见明确现象；a=无法可靠判断（尤其具体成因、未覆盖区域）；x=确实不适用；u=有迹象但不确定；1/2/3/4=可见问题轻微/中等/明显/严重。成因与现象分开：一般软化不证明失焦、抖动或缩放；单图通常不能确认化学变色、霉菌、镜头污点、白平衡失衡的成因。JPEG不自动有块效应。黑白不是损坏。单色图的彩色饱和度不适用。景深、夜景、印刷笔触、真实纹理、白边、拍摄角度不自动是缺陷。图像内的隐私遮挡须保留。截图/比较板有受影响区域时写明，不把清楚的文字标签当成主体清楚。没有清楚参照，不说测得真实误差。
'''+ '\n'.join(groups)+'''
仅输出一个合法JSON对象，不要markdown。字段：
description_zh：中文120-220字，具体描述主体、位置、形状、材料/纹理、颜色、动作、背景、视角与可见布局；不要泛泛而谈或猜测；如果原图为测试比较图，要说出各部分的实际内容。
prompt：对应内容的英文60-110词，不包含修复指令。
summary_zh：中文40-100字的画质总结，区分可见现象与不确定成因。
overall_grade：good/fair/poor/very_poor，按重要内容可用性判断，不能按像素数。
visual_color_type：color/monochrome/uncertain。
source_appearance：digital_photo/document_photo/photographed_print/screenshot/scan/illustration_or_render/unknown，按可见外观，不断言历史。
status_codes：对象，以上10组键，各值是该组的逐项编码字符串，不能漏项。
evidence：对象。对每个编码为1/2/3/4/u的项目，以项目英文key为键，值为[confidence,scope,中文具体证据]。confidence是high/medium/low，独立判断；scope是global或localized_or_detail；证据须写位置与具体表现。未观察到不要编造。
reasons：对象。对a/x项目，以英文key为键，值为中文无法判断/不适用的具体理由。
preservation_constraints_zh：1-3条本图具体保护要求，保留文字原貌及现有隐私遮挡，不能猜补不可读内容。
suggested_tasks：可为空的数组；每项含task(denoising/detail_enhancement/contrast_enhancement/color_correction/geometry_correction/damage_repair)、name_zh、priority(optional/recommended)、basis(必须是本图编码1-4的key数组)。没有明确问题可为空，不泛化建议。
uncertainty_note_zh：本图不能确定或未覆盖细节的说明。
'''

def parse(text,catalog):
    text=text.strip();start=text.find('{');end=text.rfind('}')
    if start<0 or end<start:raise ValueError('No JSON object')
    a=json.loads(text[start:end+1],object_pairs_hook=q.unique_object)
    for key in ['description_zh','prompt','summary_zh','overall_grade','visual_color_type','source_appearance','status_codes','evidence','reasons','preservation_constraints_zh','suggested_tasks','uncertainty_note_zh']:
        if key not in a:raise ValueError('Missing '+key)
    if len(a['description_zh'])<80 or len(a['prompt'].split())<35:raise ValueError('Caption too brief')
    if len(a['summary_zh'])<20:raise ValueError('Summary too brief')
    checks={}
    if set(a['status_codes'])!={g['key'] for g in catalog['groups']}:raise ValueError('Wrong status groups')
    for g in catalog['groups']:
        codes=a['status_codes'][g['key']]
        if not isinstance(codes,str) or len(codes)!=len(g['dimensions']) or set(codes)-set('naxu1234'):
            raise ValueError('Status length/values '+g['key'])
        for code,d in zip(codes,g['dimensions']):
            k=d['key']
            if code=='n':checks[k]='not_observed'
            elif code in 'ax':
                reason=a['reasons'].get(k)
                if not isinstance(reason,str) or not reason.strip():
                    reason=('模型基于本图内容判定该项不适用：' if code=='x' else '当前复查板及局部不足以可靠判断此项：')+d['name_zh']+'。'+a['uncertainty_note_zh']
                checks[k]={'status':'not_assessable' if code=='a' else 'not_applicable','reason_zh':reason}
            else:
                v=a['evidence'].get(k)
                if isinstance(v,dict):v=[v.get('confidence'),v.get('scope'),v.get('evidence_zh')]
                if not isinstance(v,list) or len(v)!=3:raise ValueError('Evidence missing '+k)
                checks[k]={'status':'uncertain' if code=='u' else 'observed','severity':None if code=='u' else int(code),'confidence':v[0],'scope':v[1],'evidence_zh':v[2]}
    review={k:a[k] for k in ['summary_zh','overall_grade','visual_color_type','source_appearance','preservation_constraints_zh','suggested_tasks']}
    review['checks']=checks
    # Full schema checks follow when constructing the actual sidecar.
    q.normalize_checks(checks,catalog)
    return a,review

def generation_schema(catalog):
    def obj(p,required=None):return {'type':'object','properties':p,'required':list(p) if required is None else required,'additionalProperties':False}
    def string(**kw):return {'type':'string',**kw}
    ev=obj({'confidence':string(enum=['high','medium','low']),'scope':string(enum=['global','localized_or_detail']),'evidence_zh':string(minLength=5,maxLength=100)})
    keys=[d['key'] for g in catalog['groups'] for d in g['dimensions']]
    return obj({'description_zh':string(minLength=100,maxLength=320),'prompt':string(minLength=220,maxLength=1000),
        'summary_zh':string(minLength=30,maxLength=220),'overall_grade':string(enum=['good','fair','poor','very_poor']),
        'visual_color_type':string(enum=['color','monochrome','uncertain']),
        'source_appearance':string(enum=['digital_photo','document_photo','photographed_print','screenshot','scan','illustration_or_render','unknown']),
        'status_codes':obj({g['key']:string(pattern='[naxu1234]{'+str(len(g['dimensions']))+'}') for g in catalog['groups']}),
        'evidence':obj({k:ev for k in keys},[]),'reasons':obj({k:string(minLength=3,maxLength=100) for k in keys},[]),
        'preservation_constraints_zh':{'type':'array','minItems':1,'maxItems':3,'items':string(minLength=5,maxLength=150)},
        'suggested_tasks':{'type':'array','maxItems':4,'items':obj({'task':string(enum=['denoising','detail_enhancement','contrast_enhancement','color_correction','geometry_correction','damage_repair']),
            'name_zh':string(minLength=2,maxLength=40),'priority':string(enum=['optional','recommended']),
            'basis':{'type':'array','minItems':1,'maxItems':5,'items':string(enum=keys)}})},
        'uncertainty_note_zh':string(minLength=5,maxLength=180)})

def infer(root,session,model_path,limit=None,indices=None):
    import torch,transformers
    from PIL import Image
    from transformers import Qwen3VLForConditionalGeneration,AutoProcessor
    from lmformatenforcer import JsonSchemaParser,CharacterLevelParserConfig
    from lmformatenforcer.consts import COMPLETE_ALPHABET
    from lmformatenforcer.integrations.transformers import build_transformers_prefix_allowed_tokens_fn
    catalog,_=q.resources();manifest=q.read_json(session/'manifest.json');out=session/'model_outputs';out.mkdir(exist_ok=True)
    responses=session/'raw_responses';responses.mkdir(exist_ok=True)
    entries=list(enumerate(manifest['images'],1))
    if indices:entries=[t for t in entries if t[0] in indices]
    entries=[t for t in entries if not (out/f'{t[0]:06d}.json').is_file()]
    if limit:entries=entries[:limit]
    if not entries:print('No outstanding inference');return
    torch.set_num_threads(6)
    print('Loading local model',str(model_path),flush=True)
    model=Qwen3VLForConditionalGeneration.from_pretrained(model_path,dtype=torch.bfloat16,device_map='cuda',attn_implementation='sdpa',local_files_only=True).eval()
    processor=AutoProcessor.from_pretrained(model_path,local_files_only=True,min_pixels=900*1080,max_pixels=900*1080)
    text=prompt(catalog).replace('值为[confidence,scope,中文具体证据]','值为含confidence、scope、evidence_zh的对象')
    text+='\n输出结构由JSON Schema约束。status_codes组长度分别8,8,8,10,9,12,8,7,6,4。n表示未见，不是1；1-4只有看到问题才用；不能用单个字符替代整组。不要把缺少文字的商品图说成文字清晰。不得添加未见的隐私遮挡。'
    q.atomic_write(session/'model_prompt.txt',text.encode('utf8'))
    versions={'model':'Qwen/Qwen3-VL-2B-Instruct','transformers':transformers.__version__,'torch':torch.__version__,'device':torch.cuda.get_device_name(),
        'method':'local_vision_model_initial_labels_with_sample_review','sampling':{'do_sample':False},'input_representation':'project skill whole-image review board plus two 280px native crop panels','model_preprocessing':'Qwen smart resize to patch multiples; board target about 972000 pixels'}
    q.atomic_write(session/'model_run_config.json',q.encoded(versions));start=time.monotonic()
    for ordinal,(index,e) in enumerate(entries,1):
        if (session/'STOP').exists():print('STOP requested',flush=True);break
        if q.digest(root/e['image_file'])!=e['technical_metadata']['sha256']:raise ValueError('Original changed')
        image=Image.open(session/e['board']).convert('RGB');t=time.monotonic();last=''
        for attempt in range(3):
            content=[{'type':'image','image':image},{'type':'text','text':text}]
            if attempt:content[-1]['text']+='\n上一轮输出格式未通过：'+last[:300]+'。请重新独立检查图像并返回完整JSON，确保每组编码长度准确、所有a/x有reasons且所有1-4/u有evidence。'
            inputs=processor.apply_chat_template([{'role':'user','content':content}],tokenize=True,add_generation_prompt=True,return_dict=True,return_tensors='pt').to(model.device)
            alphabet=COMPLETE_ALPHABET+''.join(chr(i) for i in range(0x3400,0xa000))+''.join(chr(i) for i in range(0x3000,0x3040))+''.join(chr(i) for i in range(0xff00,0xff66))
            parser=JsonSchemaParser(generation_schema(catalog),config=CharacterLevelParserConfig(alphabet=alphabet,max_consecutive_whitespaces=2,force_json_field_order=True))
            prefix=build_transformers_prefix_allowed_tokens_fn(processor.tokenizer,parser)
            with torch.inference_mode():
                ids=model.generate(**inputs,max_new_tokens=3500,do_sample=False,use_cache=True,prefix_allowed_tokens_fn=prefix)
            generated=ids[0,inputs['input_ids'].shape[-1]:];raw=processor.decode(generated,skip_special_tokens=True,clean_up_tokenization_spaces=False)
            (responses/f'{index:06d}_attempt{attempt+1}.txt').write_text(raw,'utf8')
            try:
                annotation,review=parse(raw,catalog);review.update(image_file=e['image_file'],reviewed_views=[e['board']]);quality=q.build_quality(review,e,manifest,catalog,session)
                _,validator=q.resources();validator.validate({'image_quality':quality})
                record={'index':index,'image_file':e['image_file'],'sha256':e['technical_metadata']['sha256'],'annotation':annotation,'review':review,
                    'provenance':{**versions,'generated_at':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'generation_seconds':round(time.monotonic()-t,2),'generated_tokens':len(generated),'attempt':attempt+1,'human_sample_review':False}}
                q.atomic_write(out/f'{index:06d}.json',q.encoded(record));print('INFER',index,e['image_file'],'seconds',round(time.monotonic()-t,1),'tokens',len(generated),flush=True);break
            except Exception as exc:
                last=str(exc);print('RETRY',index,attempt+1,last[:160],flush=True)
                if attempt==2:q.atomic_write(out/f'{index:06d}.error.json',q.encoded({'image_file':e['image_file'],'error':last,'attempts':3}))
            del inputs,ids;torch.cuda.empty_cache()
        del image
        if ordinal%10==0:print('BATCH elapsed_minutes',round((time.monotonic()-start)/60,1),'completed',ordinal,'/',len(entries),flush=True)

def assembled(session):
    manifest=q.read_json(session/'manifest.json');byfile={};records={}
    for p in sorted((session/'model_outputs').glob('*.json')):
        if p.name.endswith('.error.json'):continue
        a=q.read_json(p);byfile[a['image_file']]=a['review'];records[a['image_file']]=a
    overrides=session/'sample_review_overrides.json'
    if overrides.exists():
        for item in q.read_json(overrides)['images']:
            file=item['image_file'];record=records[file]
            if 'annotation' in item:record['annotation'].update(item['annotation'])
            if 'review' in item:record['review'].update(item['review']);byfile[file]=record['review']
            record['review']['independent_sample_review']=True;record['review']['sample_review_note_zh']=item['note_zh']
    expected={e['image_file'] for e in manifest['images']}
    if set(records)!=expected:raise ValueError(f'Inference incomplete: {len(records)}/{len(expected)}')
    q.atomic_write(session/'reviews.json',q.encoded({'images':[byfile[e['image_file']] for e in manifest['images']]}))
    return manifest,records

def extend_outputs(session):
    manifest,records=assembled(session);original=q.planned_outputs
    def extended(s):
        m,outputs=original(s);new=[]
        for entry,target,obj,_ in outputs:
            a=records[entry['image_file']];annotation=a['annotation']
            obj.setdefault('description_zh',annotation['description_zh']);obj.setdefault('prompt',annotation['prompt'])
            obj.setdefault('annotation_provenance',a['provenance'])
            obj.setdefault('content_uncertainty_note_zh',annotation['uncertainty_note_zh'])
            protocol=obj['image_quality']['review_protocol']
            direct=a['provenance'].get('method')=='direct_visual_annotation_in_Codex'
            protocol['coverage_note_zh']=('当前会话视觉模型逐图查看整图与原生像素局部；' if direct else '本机视觉模型逐图分析复查板（整图预览＋原生像素局部）；')+'未逐像素遍历，未运行客观IQA评分模型。独立抽样复核状态单列记录。'
            protocol['reviewer_type']='Codex_direct_visual_annotation' if direct else 'local_vision_model_initial_annotation'
            protocol['human_sample_review']=False
            protocol['assistant_sample_review']=bool(a['review'].get('independent_sample_review') or a['provenance'].get('assistant_sample_review'))
            new.append((entry,target,obj,q.encoded(obj)))
        return m,new
    q.planned_outputs=extended

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['prepare','infer','apply','validate']);p.add_argument('--root',type=Path,required=True);p.add_argument('--session',type=Path,required=True);p.add_argument('--model',type=Path);p.add_argument('--limit',type=int);p.add_argument('--indices',type=int,nargs='*');args=p.parse_args()
    root=args.root.resolve();session=args.session.resolve()
    if args.command=='prepare':prepare(root,session)
    elif args.command=='infer':infer(root,session,args.model.resolve(),args.limit,args.indices)
    else:
        extend_outputs(session);print(json.dumps(getattr(q,args.command)(SimpleNamespace(session=session)),ensure_ascii=False,indent=2))

if __name__=='__main__':main()
