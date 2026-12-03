"""Discover unretouched public historical image publications; content review follows."""
import concurrent.futures as cf
import json,re,sys
from pathlib import Path
from urllib.parse import urljoin,urlsplit
from lxml import html
from collect_degraded_v3 import cached_page,metadata
from expand_dataset import CATS,write_json

root=Path(sys.argv[1]).resolve();folder=metadata(root)
sources=json.loads((folder/'photo_search_sources.json').read_text(encoding='utf-8'))
sources += [{'url':'https://mp.visitbeijing.com.cn/a1/48AMHdnYEIJ','title':'300张北京老照片，处处都是景儿'},
            {'url':'https://www.jiemian.com/article/578336.html','title':'老照片图集：八十年代的中国生活'}]
sources=list({s['url']:s for s in sources}.values());errors=[];out=[]


def one(s):
    try:
        d,text,resolved=cached_page(root,s['url']);title=' '.join(d.xpath('string(//title)').split())
        if re.search('修复前后|AI修复|智能修复|修复版|彩色修复|清晰修复',title):return [],{'url':resolved,'error':'Restoration gallery excluded'}
        containers=d.xpath('//*[contains(@class,"content_con") or contains(@class,"article-content") or contains(@class,"article_content") or @id="articleContent" or @id="artibody" or @id="content" or contains(@class,"content-wap")]')
        nodes=containers[0].xpath('.//img') if containers else d.xpath('//img')
        found=[];seen=set()
        for e in nodes:
            u=e.get('data-original') or e.get('data-src') or e.get('src') or ''
            if not u or u.startswith('data:'):continue
            u=urljoin(resolved,u)
            if not re.search(r'\.(jpg|jpeg|png|webp)(?:$|[?!])',u,re.I) or re.search('logo|icon|qr-code|qrcode|/static/|avatar|footer|share|weixin',u,re.I):continue
            if 'xinhuanet' in resolved and not re.search(r'124143475_\d+n\.jpg',u):continue
            if u in seen:continue
            seen.add(u)
            # Preserve publisher-supplied image caption and nearby prose as review
            # context. Labels are not inferred from the article title alone.
            context=[]
            p=e.getparent()
            for sibling in [p.getprevious(),p.getnext()]:
                if sibling is not None:context.append(' '.join(sibling.text_content().split())[:220])
            label=e.get('alt') or e.get('title') or ''
            cat=CATS[3] if re.search('广告|招贴|商标',title) else CATS[8]
            found.append({'page_url':resolved,'image_url':u,'page_title':title,'image_title':label or title,
               'nearby_caption':' / '.join(context),'category':cat,'source_group':resolved,'publisher':urlsplit(resolved).hostname,
               'discovery_page':s['url'],'source_kind':'公开历史照片文章','candidate_issue_target':'历史照片颗粒、折痕、污渍、褪色、模糊与传播压缩；分级需视觉确认'})
        if '48AMHdnYEIJ' in resolved:found=found[::2][:150]
        else:found=found[:65]
        return found,None
    except Exception as e:return [],{'url':s['url'],'error':str(e)}


with cf.ThreadPoolExecutor(max_workers=6) as pool:
    for i,(rows,error) in enumerate(pool.map(one,sources)):
        out+=rows
        if error:errors.append(error)
        print('PHOTO source',i+1,'candidates',len(rows),'total',len(out),flush=True)
write_json(folder/'photo_candidates.json',list({r['image_url']:r for r in out}.values()))
write_json(folder/'photo_discovery_errors.json',errors)
print('PHOTO discovery complete',len(out),'errors',len(errors),flush=True)
