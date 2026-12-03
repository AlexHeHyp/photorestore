"""Local multimodal benchmark annotations with native byte-level JSON grammar."""
import argparse,json,time,collections,sys
from pathlib import Path
from PIL import Image
import annotate_benchmark as a
q=a.q
STATES={'not_observed':None,'not_assessable':None,'not_applicable':None,'uncertain':None,'mild':1,'moderate':2,'marked':3,'severe':4}

def schema(catalog):
    keys=[d['key'] for g in catalog['groups'] for d in g['dimensions']]
    def st(**kw):return {'type':'string',**kw}
    def obj(p):return {'type':'object','properties':p,'required':list(p),'additionalProperties':False}
    return obj({'description_zh':st(),'prompt':st(),'visual_color_type':st(enum=['color','monochrome','uncertain']),
        'source_appearance':st(enum=['digital_photo','document_photo','photographed_print','screenshot','scan','illustration_or_render','unknown']),
        'checks':obj({g['key']:{'type':'array','minItems':len(g['dimensions']),'maxItems':len(g['dimensions']),'items':st(enum=list(STATES))} for g in catalog['groups']}),
        'issues':{'type':'array','maxItems':16,'items':obj({'key':st(enum=keys),'confidence':st(enum=['high','medium','low']),'scope':st(enum=['global','localized_or_detail']),'evidence_zh':st()})},
        'summary_zh':st(),'overall_grade':st(enum=['good','fair','poor','very_poor']),
        'preservation_constraints_zh':{'type':'array','minItems':1,'maxItems':3,'items':st()},'uncertainty_note_zh':st()})

def prompt(catalog):
    text='''你是图像修复与增强 benchmark 的谨慎初标员。输入图1是完整原图，用于内容描述；图2是同图复查板：上方是重复的原图预览，下方是两个原生像素局部。图2的灰底、文字和重复局部不属于原图内容，不能计入主体数量或构图。
严格输出JSON，按下面字段顺序：
description_zh：中文120-220字，只描述图1可见主体、位置、颜色、材质/纹理、动作/朝向、前后景、视角与布局。没有可读品牌或型号就用通用物体名称，不猜地点、身份、年代或难读原文。不要把画质和修复要求混在内容描述里。
prompt：对应英文60-100词的内容描述，不是修复指令，不添加画面没有的物体。
visual_color_type：color/monochrome/uncertain；source_appearance：digital_photo/document_photo/photographed_print/screenshot/scan/illustration_or_render/unknown。按可见外观，不证明来源历史。
checks：以下10组80项，组名对应状态数组，组内严格按列出顺序，每项一个完整英文状态：not_observed=当前检查未见明确问题；not_assessable=单图证据/局部覆盖不足无法可靠判断；not_applicable=内容确实不适用；uncertain=疑似但未确认；mild=轻微可见问题；moderate=中等可见问题；marked=明显可见问题；severe=严重问题。必须逐项看图，不批量套同一状态。没有问题用not_observed，不用mild代替“没有”。具体成因与可见现象分开，失焦、抖动、缩放、霉菌、化学变色等成因证据不足时用not_assessable。
画质以图2原生局部为重要依据：主体能辨不等于微细节完整。细笔画/小字合并、像素方块、粗颗粒覆盖纹理、轮廓散开、对比度导致信息难辨，都应记录相应可见限制。印刷网纹若干扰细节，评估print_texture_interference。黑白、自然低饱和、夜景暗空、景深、水纹、织纹、场景旧墙裂缝不自动是损坏；不把噪声的存在推成具体拍摄历史。没有看过的区域不宣称无缺陷。
'''
    for g in catalog['groups']:
        text+=g['key']+f' ({len(g["dimensions"])}项): '+','.join(d['key']+'='+d['name_zh'] for d in g['dimensions'])+'\n'
    text+='''issues：为checks中所有mild/moderate/marked/severe/uncertain项目提供证据，每项含key、confidence(high/medium/low)、scope(global/localized_or_detail)、evidence_zh(中文，具体位置与表现)。没有观察到问题时为空数组。置信度独立于严重程度。不要给“边缘清楚、无噪声”写正向缺陷证据。
summary_zh：中文40-100字，综合实际观察到的问题、局部差异与不确定性，与checks一致。overall_grade：good/fair/poor/very_poor，按重要内容可用性，不能按像素数或年代分级。good允许极轻微问题；fair为局部/中等限制但主体可辨；poor为重要信息明显受损；very_poor为大范围关键内容难辨。
preservation_constraints_zh：1-3条本图具体保护要求，保护主体、文字、结构和真实纹理。看见主动遮挡才提及保留遮挡；不能猜补难辨文字为真值。
uncertainty_note_zh：中文说明具体不能确定的成因、内容或未覆盖细部。
'''
    return text

def make_index(tokenizer,output_schema):
    import outlines_core as core
    from transformers.models.gpt2.tokenization_gpt2 import bytes_to_unicode
    inverse={v:k for k,v in bytes_to_unicode().items()};special=set(tokenizer.all_special_ids);vocab=collections.defaultdict(list)
    for token,ident in tokenizer.get_vocab().items():
        if ident in special:continue
        try:b=bytes(inverse[c] for c in token)
        except KeyError:b=token.encode('utf8')
        vocab[b].append(ident)
    vocabulary=core.Vocabulary(tokenizer.eos_token_id,dict(vocab))
    regex=core.json_schema.build_regex_from_schema(json.dumps(output_schema),whitespace_pattern='[ ]?')
    return core.Index(regex,vocabulary)

def parse(raw,catalog,e,m,session):
    v=json.loads(raw,object_pairs_hook=q.unique_object)
    if len(v['description_zh'])<85 or len(v['prompt'].split())<35:raise ValueError('Content description too brief')
    if len(v['summary_zh'])<20:raise ValueError('Quality summary too brief')
    evidence={x['key']:x for x in v['issues']};checks={}
    for g in catalog['groups']:
        labels=v['checks'][g['key']]
        if len(labels)!=len(g['dimensions']):raise ValueError('Wrong group length')
        for d,label in zip(g['dimensions'],labels):
            key=d['key']
            if label=='not_observed':checks[key]='not_observed'
            elif label in ['not_assessable','not_applicable']:
                checks[key]={'status':label,'reason_zh':('当前单图和所示局部不足以可靠判定：' if label=='not_assessable' else '模型基于本图内容判断此项不适用：')+d['name_zh']+'。'+v['uncertainty_note_zh']}
            else:
                ev=evidence.get(key)
                if not ev or len(ev.get('evidence_zh',''))<4:raise ValueError('Missing visual evidence '+key)
                checks[key]={'status':'uncertain' if label=='uncertain' else 'observed','severity':STATES[label],**{k:ev[k] for k in ['confidence','scope','evidence_zh']}}
    review={k:v[k] for k in ['summary_zh','overall_grade','visual_color_type','source_appearance','preservation_constraints_zh']}
    review.update(image_file=e['image_file'],reviewed_views=[e['board']],checks=checks,suggested_tasks=[])
    quality=q.build_quality(review,e,m,catalog,session);_,validator=q.resources();validator.validate({'image_quality':quality})
    return v,review

def run(args):
    import torch,transformers,outlines_core as core
    from transformers import Qwen3VLForConditionalGeneration,AutoProcessor,BitsAndBytesConfig
    from transformers.generation.configuration_utils import CompileConfig
    catalog,_=q.resources();m=q.read_json(args.session/'manifest.json');root=Path(m['root']);out=args.session/'model_outputs';out.mkdir(exist_ok=True);rawdir=args.session/'native_responses';rawdir.mkdir(exist_ok=True)
    entries=list(enumerate(m['images'],1))
    if args.indices:entries=[t for t in entries if t[0] in args.indices]
    entries=[t for t in entries if not (out/f'{t[0]:06d}.json').exists()]
    if args.limit:entries=entries[:args.limit]
    if not entries:print('No pending inference');return
    torch.set_num_threads(6);model=Qwen3VLForConditionalGeneration.from_pretrained(args.model,dtype=torch.bfloat16,device_map='cuda',attn_implementation='sdpa',local_files_only=True,
        quantization_config=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_compute_dtype=torch.bfloat16,bnb_4bit_quant_type='nf4',bnb_4bit_use_double_quant=True)).eval()
    processor=AutoProcessor.from_pretrained(args.model,local_files_only=True,min_pixels=3136,max_pixels=600*850);processor.tokenizer.padding_side='left'
    text=prompt(catalog);print('Compiling native JSON grammar',flush=True);index=make_index(processor.tokenizer,schema(catalog));print('Native grammar ready',flush=True)
    repo=q.read_json(args.model/'download_manifest.json')['repository'];config={'model':repo,'quantization':'NF4 double quant','method':'local_vision_model_initial_labels_with_sample_review','torch':torch.__version__,'transformers':transformers.__version__,'device':torch.cuda.get_device_name(),'sampling':{'do_sample':False},
        'pipeline':'one joint visual pass: whole image plus skill review board; all 80 statuses generated individually by model; native byte-level schema grammar only enforces structure','model_preprocessing':'Qwen smart resize to patch multiples, minimum 3136 and maximum 510000 pixels per input image','human_sample_review':False,'assistant_sample_review':False}
    q.atomic_write(args.session/'model_run_config.json',q.encoded(config));q.atomic_write(args.session/'model_prompt.txt',text.encode('utf8'));q.atomic_write(args.session/'generation_schema.json',q.encoded(schema(catalog)))
    if args.cudagraphs:
        torch._dynamo.config.cudagraph_backend_keep_input_mutation=True
        # Current bitsandbytes supports compile; the older Transformers adapter
        # still inherits the historical false flag. This override is process-local.
        type(model.hf_quantizer).is_compileable=property(lambda self:True)
    for offset in range(0,len(entries),args.batch_size):
        if (args.session/'STOP').exists():print('STOP requested');break
        batch=entries[offset:offset+args.batch_size]
        for attempt in range(2):
            messages=[]
            for i,e in batch:
                if q.digest(root/e['image_file'])!=e['technical_metadata']['sha256']:raise ValueError('Original changed')
                im,_=q.image_info(root/e['image_file']);im=q.preview_rgb(im)
                with Image.open(args.session/e['board']) as board:board=board.convert('RGB')
                messages.append([{'role':'user','content':[{'type':'text','text':'图1：完整原图。'},{'type':'image','image':im},{'type':'text','text':'图2：同图的画质复查板。'},{'type':'image','image':board},{'type':'text','text':text+('上一轮格式或证据未通过，请补齐所有必要证据。' if attempt else '')}]}])
            inputs=processor.apply_chat_template(messages,tokenize=True,add_generation_prompt=True,return_dict=True,return_tensors='pt',padding=True).to(model.device);n=inputs['input_ids'].shape[-1]
            guides=[core.Guide(index) for _ in batch];seen=[n]*len(batch)
            def allowed(b,tokens):
                if len(tokens)>seen[b]:
                    for token in tokens[seen[b]:].tolist():
                        if not guides[b].is_finished():guides[b].advance(token)
                    seen[b]=len(tokens)
                return guides[b].get_tokens()
            extra={}
            if args.cudagraphs:extra={'cache_implementation':'static','compile_config':CompileConfig(backend='cudagraphs',fullgraph=False,mode=None)}
            started=time.monotonic()
            with torch.inference_mode():ids=model.generate(**inputs,max_new_tokens=args.max_tokens,do_sample=False,use_cache=True,prefix_allowed_tokens_fn=allowed,**extra)
            responses=processor.batch_decode(ids[:,n:],skip_special_tokens=True,clean_up_tokenization_spaces=False)
            duration=round(time.monotonic()-started,2);print('GENERATED',[i for i,e in batch],'seconds',duration,'max_tokens',ids.shape[-1]-n,flush=True)
            retry=[]
            for (i,e),raw in zip(batch,responses):
                (rawdir/f'{i:06d}_attempt{attempt+1}.json.txt').write_text(raw,'utf8')
                try:
                    annotation,review=parse(raw,catalog,e,m,args.session)
                    record={'index':i,'image_file':e['image_file'],'sha256':e['technical_metadata']['sha256'],'annotation':annotation,'review':review,
                        'provenance':{**config,'generated_at':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'batch_generation_seconds':duration,'attempt':attempt+1}}
                    q.atomic_write(out/f'{i:06d}.json',q.encoded(record));print('ANNOTATED',i,e['image_file'],flush=True)
                except Exception as exc:print('RETRY',i,str(exc)[:150],flush=True);retry.append((i,e));q.atomic_write(rawdir/f'{i:06d}_error.json',q.encoded({'error':str(exc),'image_file':e['image_file']}))
            del inputs,ids;torch.cuda.empty_cache();batch=retry
            if not batch:break
        valid=len([p for p in out.glob('*.json') if not p.name.endswith('.error.json')]);q.atomic_write(args.session/'progress.json',q.encoded({'valid_model_annotations':valid,'scope':len(m['images']),'last_updated':time.strftime('%Y-%m-%dT%H:%M:%S%z')}));print('PROGRESS',valid,'/',len(m['images']),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--session',type=Path,required=True);p.add_argument('--model',type=Path,required=True);p.add_argument('--indices',nargs='*',type=int);p.add_argument('--limit',type=int);p.add_argument('--batch-size',type=int,default=6);p.add_argument('--max-tokens',type=int,default=2000);p.add_argument('--cudagraphs',action='store_true');args=p.parse_args();run(args)
