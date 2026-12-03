"""Batched local VLM captioning and an independent 80-check visual pass.

Natural-language evidence stays unconstrained; the ASCII status pass has a small
grammar that enforces item counts without assigning any visual labels in code.
"""
import argparse,json,time,sys,hashlib,collections
from pathlib import Path
from PIL import Image,ImageDraw
import annotate_benchmark as a
q=a.q

def compact(session):
    m=q.read_json(session/'manifest.json');root=Path(m['root']);out=session/'model_views';out.mkdir(exist_ok=True)
    for i,e in enumerate(m['images'],1):
        p=out/f'{i:06d}.png'
        if not p.exists():
            im,meta=q.image_info(root/e['image_file']);im=q.preview_rgb(im);canvas=Image.new('RGB',(600,850),'#e1e1e1');d=ImageDraw.Draw(canvas)
            fit=im.copy();fit.thumbnail((590,500));canvas.paste(fit,((600-fit.width)//2,25+(500-fit.height)//2));d.text((8,7),f'Whole image: {im.width} x {im.height}',fill='black')
            for j,(x,y,w,h) in enumerate(e['crop_boxes']):
                d.text((10+j*300,540),f'Native ({x},{y},{w},{h})',fill='black');canvas.paste(im.crop((x,y,x+w,y+h)),(10+j*300,560))
            canvas.save(p);im.close()
        e['board']=p.relative_to(session).as_posix()
        if i%200==0:print('COMPACT',i,flush=True)
    m['view_layout_note']='600x850 board: whole image fitted within 590x500; two unchanged 280px native crops below. Original images untouched.'
    q.atomic_write(session/'manifest.json',q.encoded(m));print('COMPACT complete',len(m['images']),flush=True)

CONTENT='''只分析这张复查板上方的原图。下方两幅是同一原图的原生像素局部，不能把它们算入原图构图、物体数量或拼接内容。灰底、Whole image、Native标注都是界面，不是原图。不要猜身份、型号、地点、年代或不可读原文。
输出一个完整JSON对象，不要markdown，字段严格如下：
description_zh: 中文120-220字，具体描述主体、颜色、位置、动作/朝向、形状材质、背景、视角和布局；只写可见内容，不写处理要求。若原图本身是比较板/图表，要准确说明。
prompt: 对应英文60-100词的内容描述，不是修复指令。
summary_zh: 中文40-100字的当前画质总结，具体区分主体清晰度、纹理、颗粒、明暗、可读性与不确定成因。
overall_grade: good/fair/poor/very_poor，按主体可用性，不按像素数。
visual_color_type: color/monochrome/uncertain，黑白不等于损坏。
source_appearance: digital_photo/document_photo/photographed_print/screenshot/scan/illustration_or_render/unknown，按外观，不证明来源历史。
issues: 可为空的数组，仅包含实际观察到的主要问题，每项为{"key":"下面目录的英文key","severity":1到4,"confidence":"high/medium/low","scope":"global/localized_or_detail","evidence_zh":"本图具体位置和可见表现"}。
preservation_constraints_zh: 1-3条本图保护要求。保留真实纹理、身份、结构与现有文字；没看见隐私遮挡就不要编造。
uncertainty_note_zh: 单图无法确定或当前局部没覆盖的内容。
不要把景深、彩色灯光、真实织纹/纸纹/水波、低饱和风格、白边或陈旧物体表面自动说成图像缺陷；单纯发软不证明失焦/抖动/缩放；不推断曾经美颜或AI修复；不将普通打印网纹断言成噪点；不可读文字不能猜补。severity 1轻微、2中等、3明显、4严重；confidence与严重程度独立。
可选问题目录：'''

def status_prompt(catalog,caption):
    text='''逐项检查这张复查板的图像质量。上方是完整原图，下方是同图的两个原生像素局部，不是场景拼接。仅输出JSON对象：每个英文检查key分别对应以下一个英文状态：not_observed=实际检查范围内未见明确问题；not_assessable=证据/局部覆盖不足无法判断；not_applicable=确实不适用；uncertain=有疑似迹象但不确定；mild=可见轻微问题；moderate=可见中等问题；marked=可见明显问题；severe=可见严重问题。必须逐项看图判读。没有问题用not_observed，不能用mild代替“没有问题”。重要区缺少证据用not_assessable；单图不能确认失焦/抖动/缩放/霉菌/化学/镜头污点/白平衡等成因时用not_assessable。JPEG格式不证明块效应；单色不是损坏；景深、自然纹理和场景照明不自动是缺陷。\n'''
    for g in catalog['groups']:
        text+=g['key']+f'（{len(g["dimensions"])}项）: '+','.join(f'{j+1}.{d["key"]}={d["name_zh"]}' for j,d in enumerate(g['dimensions']))+'\n'
    text+='特别关注原生裁片的细字/笔画、细线、毛发、叶片、织物边缘和颗粒。主体可认不等于微细节无损。若翻印网纹影响画面细节，应评估print_texture_interference，而非一律当正常。不要仅因是静物、纸面、夜景或无参考就忽略可见模糊与像素化。所有具体成因不明仍用not_assessable。'
    return text

def load_json(text):
    start=text.find('{');end=text.rfind('}')
    if start<0 or end<start:raise ValueError('Incomplete JSON')
    return json.loads(text[start:end+1],object_pairs_hook=q.unique_object)

def content_parse(raw,keys):
    v=load_json(raw)
    for k in ['description_zh','prompt','summary_zh','overall_grade','visual_color_type','source_appearance','issues','preservation_constraints_zh','uncertainty_note_zh']:
        if k not in v:raise ValueError('Missing '+k)
    if len(v['description_zh'])<90 or len(v['prompt'].split())<35 or len(v['summary_zh'])<20:raise ValueError('Description too brief')
    if not isinstance(v['issues'],list):raise ValueError('issues must be array')
    for issue in v['issues']:
        if issue.get('key') not in keys:raise ValueError('Noncanonical issue '+str(issue.get('key')))
        for k in ['severity','confidence','scope','evidence_zh']:
            if k not in issue:raise ValueError('Issue field missing '+k)
    if isinstance(v['preservation_constraints_zh'],str):v['preservation_constraints_zh']=[v['preservation_constraints_zh']]
    return v

def run(args):
    import torch,transformers
    from transformers import AutoProcessor,Qwen3VLForConditionalGeneration,BitsAndBytesConfig
    from lmformatenforcer import JsonSchemaParser,CharacterLevelParserConfig
    from lmformatenforcer.integrations.transformers import build_transformers_prefix_allowed_tokens_fn,build_token_enforcer_tokenizer_data
    m=q.read_json(args.session/'manifest.json');catalog,_=q.resources();root=Path(m['root']);keys=[d['key'] for g in catalog['groups'] for d in g['dimensions']]
    entries=list(enumerate(m['images'],1))
    if args.indices:entries=[v for v in entries if v[0] in args.indices]
    outputs=args.session/'model_outputs';outputs.mkdir(exist_ok=True);stages=args.session/'stages_v2';stages.mkdir(exist_ok=True)
    entries=[v for v in entries if not (outputs/f'{v[0]:06d}.json').is_file()]
    if args.limit:entries=entries[:args.limit]
    if not entries:print('No outstanding records');return
    repo=q.read_json(args.model/'download_manifest.json')['repository'];torch.set_num_threads(6)
    kwargs={'dtype':torch.bfloat16,'device_map':'cuda','attn_implementation':'sdpa','local_files_only':True}
    if args.quantize:kwargs['quantization_config']=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_compute_dtype=torch.bfloat16,bnb_4bit_quant_type='nf4',bnb_4bit_use_double_quant=True)
    print('MODEL',repo,'quantize',args.quantize,flush=True);model=Qwen3VLForConditionalGeneration.from_pretrained(args.model,**kwargs).eval()
    processor=AutoProcessor.from_pretrained(args.model,local_files_only=True,min_pixels=600*850,max_pixels=600*850);processor.tokenizer.padding_side='left'
    state_codes={'not_observed':'n','not_assessable':'a','not_applicable':'x','uncertain':'u','mild':'1','moderate':'2','marked':'3','severe':'4'}
    schema={'type':'object','properties':{g['key']:{'type':'array','minItems':len(g['dimensions']),'maxItems':len(g['dimensions']),'items':{'type':'string','enum':list(state_codes)}} for g in catalog['groups']},'required':[g['key'] for g in catalog['groups']],'additionalProperties':False}
    tokenizer_data=build_token_enforcer_tokenizer_data(processor.tokenizer)
    content_text=CONTENT[CONTENT.index('输出一个完整JSON对象'):]+','.join(d['key']+'='+d['name_zh'] for g in catalog['groups'] for d in g['dimensions'])
    content_text='这是单张完整原图。请具体描述实际可见内容，不猜型号、身份、地点、年代；不要把附加对话和示例当成图像内容。\n'+content_text
    config={'model':repo,'torch':torch.__version__,'transformers':transformers.__version__,'device':torch.cuda.get_device_name(),'quantization':'NF4 double quant' if args.quantize else 'BF16','method':'local_vision_model_initial_labels_with_sample_review','sampling':{'do_sample':False},'input_representation':m.get('view_layout_note'),'model_preprocessing':'Qwen smart resize to patch multiples; approximately 510000 input pixels per review board','pipeline':'content and evidence pass; separate model-generated status for each of all 80 items; additional evidence pass when required'}
    q.atomic_write(args.session/'model_run_config.json',q.encoded(config));q.atomic_write(args.session/'content_prompt.txt',content_text.encode('utf8'));q.atomic_write(args.session/'status_prompt_template.txt',status_prompt(catalog,{'summary_zh':'（逐图内容）'}).encode('utf8'))
    def generate(batch,texts,stage,max_tokens=1500,constrain=False):
        messages=[]
        for (index,e),text in zip(batch,texts):
            if stage.startswith('content'):
                image,_=q.image_info(root/e['image_file']);image=q.preview_rgb(image)
                image.thumbnail((1024,1024))
            else:
                with Image.open(args.session/e['board']) as im:image=im.convert('RGB')
            messages.append([{'role':'user','content':[{'type':'image','image':image},{'type':'text','text':text}]}])
        inputs=processor.apply_chat_template(messages,tokenize=True,add_generation_prompt=True,return_dict=True,return_tensors='pt',padding=True).to(model.device)
        kw={}
        if constrain:
            parser=JsonSchemaParser(schema,config=CharacterLevelParserConfig(max_consecutive_whitespaces=1,force_json_field_order=True))
            kw['prefix_allowed_tokens_fn']=build_transformers_prefix_allowed_tokens_fn(tokenizer_data,parser)
        t=time.monotonic()
        with torch.inference_mode():ids=model.generate(**inputs,max_new_tokens=max_tokens,do_sample=False,use_cache=True,**kw)
        texts_out=processor.batch_decode(ids[:,inputs['input_ids'].shape[-1]:],skip_special_tokens=True,clean_up_tokenization_spaces=False)
        for (index,e),text in zip(batch,texts_out):(stages/f'{index:06d}_{stage}.txt').write_text(text,'utf8')
        print('GENERATE',stage,[i for i,_ in batch],'seconds',round(time.monotonic()-t,1),'tokens',ids.shape[-1]-inputs['input_ids'].shape[-1],flush=True)
        del inputs,ids;torch.cuda.empty_cache();return texts_out
    for offset in range(0,len(entries),args.batch_size):
        if (args.session/'STOP').exists():print('STOP requested');break
        batch=entries[offset:offset+args.batch_size];captions={};status={};started=time.monotonic()
        for index,e in batch:
            if q.digest(root/e['image_file'])!=e['technical_metadata']['sha256']:raise ValueError('Original changed '+e['image_file'])
        pending=[]
        for item in batch:
            cp=stages/f'{item[0]:06d}_content.json'
            if cp.exists():captions[item[0]]=q.read_json(cp)
            else:pending.append(item)
        if pending:
            raws=generate(pending,[content_text]*len(pending),'content',1600)
            for item,raw in zip(pending,raws):
                index,e=item
                try:v=content_parse(raw,keys)
                except Exception as exc:
                    print('CONTENT RETRY',index,str(exc)[:100],flush=True)
                    try:v=content_parse(generate([item],[content_text+'\n请确保字段完整、有效JSON，中文描述不少于100字。'],'content_retry',1900)[0],keys)
                    except Exception as exc:print('CONTENT FAILED',index,str(exc)[:100],flush=True);continue
                captions[index]=v;q.atomic_write(stages/f'{index:06d}_content.json',q.encoded(v))
        active=[v for v in batch if v[0] in captions]
        if not active:continue
        raws=generate(active,[status_prompt(catalog,captions[i])+'\n输出改为每个组名对应状态数组，组内严格按列出项目顺序，每个检查项有一个完整英文状态，不输出项目key。' for i,e in active],'status',850,True)
        for (index,e),raw in zip(active,raws):
            try:
                labels=load_json(raw);assert set(labels)==set(schema['properties'])
                for g in catalog['groups']:assert len(labels[g['key']])==len(g['dimensions'])
                codes={g['key']:''.join(state_codes[label] for label in labels[g['key']]) for g in catalog['groups']}
                status[index]=codes
            except Exception as exc:print('STATUS FAILED',index,str(exc),flush=True)
        missing=[];evidences={}
        for index,e in active:
            if index not in status:continue
            v=captions[index];ev={x['key']:x for x in v['issues']};evidences[index]=ev
            needed=[d['key'] for g in catalog['groups'] for d,c in zip(g['dimensions'],status[index][g['key']]) if c in 'u1234' and d['key'] not in ev]
            if needed:missing.append(((index,e),needed))
        if missing:
            ps=['实际查看本图复查板：上方整图，下方两个重复的原生局部。请为这些待确认质量项目补写可见证据：'+','.join(needed)+'''。仅输出JSON对象，键是每个上述英文key，值是{"confidence":"high/medium/low","scope":"global/localized_or_detail","evidence_zh":"中文位置和现象"}。若本次确实看不到该项证据，值改为null；不得编造。''' for _,needed in missing]
            raws=generate([t for t,_ in missing],ps,'extra_evidence',1100)
            for ((index,e),needed),raw in zip(missing,raws):
                try:
                    patch=load_json(raw)
                    for key in needed:
                        if key in patch:evidences[index][key]=patch[key]
                except Exception as exc:print('EVIDENCE FAILED',index,str(exc)[:100],flush=True)
        for index,e in active:
            if index not in status:continue
            try:
                v=captions[index];checks={};method_notes=[]
                for g in catalog['groups']:
                    for d,code in zip(g['dimensions'],status[index][g['key']]):
                        key=d['key']
                        if code=='n':checks[key]='not_observed'
                        elif code in 'ax':checks[key]={'status':'not_assessable' if code=='a' else 'not_applicable','reason_zh':('当前整图和所示局部不足以可靠判定：' if code=='a' else '模型基于本图内容判断不适用：')+d['name_zh']+'。'+v['uncertainty_note_zh']}
                        else:
                            evidence=evidences[index].get(key)
                            if not evidence:
                                # A second visual pass withdrew support. Do not fabricate evidence.
                                checks[key]={'status':'not_assessable','reason_zh':'逐项初标提出此项，但补充看图未能提供可靠的具体视觉证据，保守记为无法判断。'};method_notes.append(key+'：补查未确认');continue
                            checks[key]={'status':'uncertain' if code=='u' else 'observed','severity':None if code=='u' else int(code),**{k:evidence[k] for k in ['confidence','scope','evidence_zh']}}
                review={k:v[k] for k in ['summary_zh','overall_grade','visual_color_type','source_appearance','preservation_constraints_zh']};review.update(image_file=e['image_file'],reviewed_views=[e['board']],checks=checks,suggested_tasks=[])
                quality=q.build_quality(review,e,m,catalog,args.session);_,validator=q.resources();validator.validate({'image_quality':quality})
                annotation={**v,'uncertainty_note_zh':v['uncertainty_note_zh']+('；'+','.join(method_notes) if method_notes else '')}
                record={'index':index,'image_file':e['image_file'],'sha256':e['technical_metadata']['sha256'],'annotation':annotation,'review':review,'provenance':{**config,'generated_at':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'human_sample_review':False,'batch_generation_seconds':round(time.monotonic()-started,2),'consistency_notes':method_notes}}
                q.atomic_write(outputs/f'{index:06d}.json',q.encoded(record));print('ANNOTATED',index,e['image_file'],'issues',len(quality['primary_issues']),flush=True)
            except Exception as exc:print('RECORD FAILED',index,str(exc)[:180],flush=True);q.atomic_write(stages/f'{index:06d}_error.json',q.encoded({'error':str(exc),'image_file':e['image_file']}))
        valid=len([p for p in outputs.glob('*.json') if not p.name.endswith('.error.json')]);q.atomic_write(args.session/'progress.json',q.encoded({'valid_model_annotations':valid,'scope':len(m['images']),'last_batch_indices':[i for i,_ in batch],'last_updated':time.strftime('%Y-%m-%dT%H:%M:%S%z')}))
        print('PROGRESS',valid,'/',len(m['images']),flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['compact','run']);p.add_argument('--session',type=Path,required=True);p.add_argument('--model',type=Path);p.add_argument('--batch-size',type=int,default=4);p.add_argument('--indices',nargs='*',type=int);p.add_argument('--limit',type=int);p.add_argument('--quantize',action='store_true');args=p.parse_args();args.session=args.session.resolve()
    if args.command=='compact':compact(args.session)
    else:run(args)
if __name__=='__main__':main()
