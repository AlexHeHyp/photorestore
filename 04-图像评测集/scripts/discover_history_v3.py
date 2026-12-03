"""Discover openly published historical photographic reproductions, not benchmarks."""
import concurrent.futures as cf
import json,re,sys
from pathlib import Path
from urllib.parse import urljoin
from collect_degraded_v3 import cached_page
from expand_dataset import write_json,CATS

root=Path(sys.argv[1]);folder=root/'metadata/v3'
plan={};errors=[];rows=[]
def links(url):
    try:
        d,t,u=cached_page(root,url)
        return [(urljoin(u,a.get('href')),' '.join(a.text_content().split())) for a in d.xpath('//a[@href]')],None
    except Exception as e:return [],{'url':url,'error':str(e)}
seeds=['https://www.krzzjn.com/','https://www.krzzjn.com/list-598-1.html','https://www.krzzjn.com/list-1227-1.html','https://www.krzzjn.com/list-1228-1.html','https://www.krzzjn.com/list-1553-1.html','https://www.krzzjn.com/list-1706-1.html','https://www.krzzjn.com/list-1851-1.html','https://www.krzzjn.com/list-1949-1.html']
for url in seeds:
    ls,err=links(url)
    if err:errors.append(err)
    for u,label in ls:
        if re.search(r'/show-\d+-\d+\.html',u) and label and re.search('老照片|影像|风貌|街市|历史照片|画报|相册',label) and not re.search('修复|上色|屠杀|尸|暴行|惨案|刺杀|慰安|血泊',label):plan.setdefault(u,label)
write_json(folder/'history_article_plan.json',plan)
def one(item):
    url,label=item
    try:
        d,t,u=cached_page(root,url);title=' '.join(d.xpath('string(//title)').split())
        if re.search('修复|上色|高清重现|AI重现',title):return [],None
        body=d.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," show_l ")]')
        body=body[0] if body else d
        found=[]
        for im in body.xpath('.//img[@src]'):
            src=urljoin(u,im.get('src'))
            if not re.search(r'/uploadfile/.+\.(jpg|jpeg|png)(?:$|\?)',src,re.I):continue
            caption=' '.join(im.xpath('following::text()[normalize-space()][position()<=2]'))[:220]
            found.append({'page_url':u,'image_url':src,'image_title':im.get('alt') or label,'page_title':title,'category':CATS[-1],'publisher':'抗日战争纪念网（单篇注明上游来源）','source_group':u,'source_kind':'历史照片公开刊载','nearby_caption':caption,'native_source_representation':'published historical photograph reproduction; HTTP bytes unchanged; upstream history unknown','candidate_issue_target':'可见颗粒、模糊、低对比、传播压缩；不以年代或黑白风格直接判退化'})
        return found,None
    except Exception as e:return [],{'url':url,'error':str(e)}
with cf.ThreadPoolExecutor(max_workers=4) as pool:
    for i,(result,err) in enumerate(pool.map(one,list(plan.items()))):
        rows+=result
        if err:errors.append(err)
        if (i+1)%10==0:print('HISTORY articles',i+1,'images',len(rows),flush=True)
old=folder/'additional_candidates.json'
previous=json.loads(old.read_text('utf8')) if old.exists() else []
write_json(folder/'history_candidates.json',list({r['image_url']:r for r in rows}.values()))
write_json(old,list({r['image_url']:r for r in previous+rows}.values()))
write_json(folder/'history_discovery_errors.json',errors)
print('HISTORY complete articles',len(plan),'images',len(rows),'errors',len(errors),flush=True)
