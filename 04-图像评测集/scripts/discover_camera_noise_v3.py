"""Public camera-review photographs and publisher crops; never create degradation."""
import concurrent.futures as cf
import hashlib,json,re,sys
from pathlib import Path
from urllib.parse import urljoin,urlsplit
from collect_degraded_v3 import cached_page
from expand_dataset import CATS,write_json

root=Path(sys.argv[1]).resolve();folder=root/'metadata/v3'
seeds=json.loads((folder/'camera_seed_pages.json').read_text(encoding='utf-8'))
plan={s['page_url']:s for s in seeds};done={};candidates=[];errors=[]
old=folder/'camera_discovery_state.json'
if old.exists():
    state=json.loads(old.read_text(encoding='utf-8'));plan.update({s['page_url']:s for s in state['plan']});done=state['done'];candidates=state['candidates'];errors=state['errors']


def parse(spec):
    try:
        d,text,resolved=cached_page(root,spec['page_url']);title=' '.join(d.xpath('string(//title)').split())
        if re.search('AI.{0,6}修复|修复前后|人工智能修复|降噪软件评测|PS教程',title,re.I):return [],[],{'url':resolved,'error':'Restoration output article excluded'}
        found=[];seen=set()
        for img in d.xpath('//img'):
            u=next((img.get(k) for k in ['data-original','data-src','real_src','data-url','src'] if img.get(k) and not img.get(k).startswith('data:')),None)
            if not u:continue
            u=urljoin(resolved,u)
            if u in seen or not u.startswith(('https://','http://')) or re.search(r'avatar|logo|icon|qrcode|weixin|/product/|\.gif',u,re.I):continue
            seen.add(u)
            after=[str(t).strip() for t in img.xpath('following::text()[normalize-space() and not(ancestor::script) and not(ancestor::style)][position()<=3]')]
            before=[str(t).strip() for t in img.xpath('preceding::text()[normalize-space() and not(ancestor::script) and not(ancestor::style)][position()<=2]')]
            primary=(after[0] if after else img.get('alt') or '').strip()
            # Use the local image caption, not a nearby product-spec paragraph
            # mentioning ISO that would admit unrelated clean product photographs.
            if len(primary)>190:continue
            if not re.search('ISO|感光度|噪点|高感|100%|截图|对焦|分辨率',primary,re.I):continue
            context=primary
            if not re.search('sinaimg|zol-img|pcpop|pconline|qudong',u,re.I):continue
            vals=[int(x) for x in re.findall(r'ISO\s*[:：-]?\s*(\d{2,6})',primary,re.I)]
            # Include original publisher test inputs, not a local crop or a local
            # noisy derivative. Exact ISO matching is confirmed in visual review.
            if vals and max(vals)<800 and not re.search('对焦|分辨率',context):continue
            full=img.xpath('ancestor::a[1]/@href')
            if full:
                linked=urljoin(resolved,full[0])
                if re.search(r'\.(jpg|jpeg|png)(?:$|\?)',linked,re.I):u=linked
            found.append({'page_url':resolved,'image_url':u,'image_title':primary[:120],
                 'page_title':title,'category':CATS[1],'publisher':urlsplit(resolved).hostname,'source_group':resolved,
                 'source_kind':'相机实拍评测','nearby_caption':' / '.join(after)[:180],'iso_context_values':sorted(set(vals)),
                 'native_source_representation':'publisher camera-review image/crop/comparison panel; downloaded unchanged; not locally cropped',
                 'candidate_issue_target':'实拍噪声、细节软化、对焦及发布压缩；需查看图像确认，不按ISO或文章标题直接分级'})
        found.sort(key=lambda r:(0 if r['iso_context_values'] and max(r['iso_context_values'])>=1600 else 1,-max(r['iso_context_values'] or [0])))
        found=found[:30]
        links=[]
        current_path=urlsplit(resolved).path;stem=re.sub(r'_\d+(?=\.shtml$)','',current_path)
        for a in d.xpath('//a[@href]'):
            u=urljoin(resolved,a.get('href'));label=' '.join(a.text_content().split())
            if urlsplit(u).hostname not in {'tech.sina.com.cn','tech.sina.cn','dcdv.zol.com.cn','www.qudong.com','mobile.qudong.com'}:continue
            if not re.search(r'\.(shtml|html)',u):continue
            sibling=re.sub(r'_\d+(?=\.shtml$)','',urlsplit(u).path)==stem
            if sibling or (re.search('评测|高感|画质|实拍|性能测试',label) and not re.search('手机|平板|显卡|CPU|耳机|笔记本|投影|电视',label)):
                links.append({'page_url':u,'title':label,'discovery_page':resolved})
        return found,links,None
    except Exception as e:return [],[],{'url':spec['page_url'],'error':str(e)}


while len(done)<1800:
    todo=[s for u,s in plan.items() if u not in done][:12]
    if not todo:break
    with cf.ThreadPoolExecutor(max_workers=6) as pool:
        for spec,(rows,links,error) in zip(todo,pool.map(parse,todo)):
            done[spec['page_url']]=len(rows);candidates+=rows
            if error:errors.append(error)
            for s in links:
                if len(plan)<1800:plan.setdefault(s['page_url'],s)
            print('CAMERA pages',len(done),'planned',len(plan),'candidates',len(candidates),flush=True)
    write_json(folder/'camera_discovery_state.json',{'plan':list(plan.values()),'done':done,'candidates':candidates,'errors':errors})
    write_json(folder/'additional_candidates.json',list({r['image_url']:r for r in candidates}.values()))
write_json(folder/'camera_discovery_errors.json',errors)
print('CAMERA complete',len(done),'unique images',len({r['image_url'] for r in candidates}),'errors',len(errors),flush=True)
