#!/usr/bin/env python3
"""Baixa o conteúdo dos links do mapa para _materiais/. Só lê páginas públicas; nada é executado."""
import json,re,sys,html,time,urllib.request,urllib.error
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent; M=R/'_materiais'; M.mkdir(exist_ok=True)
SO_LINK=('forms.gle','survey.hsforms.com','amzn.to','youtu.be','www.youtube.com','portal.fullcycle.com.br','link.excalidraw.com')
def get(u,n=30_000_000):
    err=None
    for k in range(3):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30); return r.read(n),r.headers.get('content-type','')
        except urllib.error.HTTPError as e: raise
        except Exception as e: err=e; time.sleep(1+k)
    raise err
class T(HTMLParser):
    SKIP={'script','style','nav','footer','header','noscript','svg','form','aside'}
    def __init__(s): super().__init__(); s.o=[]; s.k=0
    def handle_starttag(s,t,a):
        if t in s.SKIP: s.k+=1
        elif re.fullmatch('h[1-6]',t): s.o.append('\n\n'+'#'*min(6,int(t[1])+1)+' ')
        elif t in('p','div','section','tr','br','ul','ol','blockquote'): s.o.append('\n\n' if t!='br' else '\n')
        elif t=='li': s.o.append('\n- ')
    def handle_endtag(s,t):
        if t in s.SKIP and s.k: s.k-=1
    def handle_data(s,d):
        if not s.k: s.o.append(re.sub(r'\s+',' ',d))
def texto(b):
    h=b.decode('utf8','replace'); m=re.search(r'<(main|article)\b.*?</\1>',h,re.S|re.I); p=T(); p.feed(m[0] if m and len(m[0])>2000 else h)
    return re.sub(r'\n[ \t]+\n','\n\n',re.sub(r'\n{3,}','\n\n',''.join(p.o))).strip()
def pega(it):
    i,u=it; h=urlparse(u).netloc; p=urlparse(u).path.strip('/').split('/')
    try:
        if h in SO_LINK: return i,u,'so-link',None
        if h=='devfullcycle.notion.site': return i,u,'notion',None
        if h=='github.com':
            dono,repo=p[0],re.sub(r'\.git$','',p[1]); sub='/'.join(p[4:]) if len(p)>4 and p[2]=='tree' else ''
            for c in ([sub] if sub else [])+['']:
                for n in ('README.md','readme.md','Readme.md'):
                    try: b,_=get(f"https://raw.githubusercontent.com/{dono}/{repo}/HEAD/{c+'/' if c else ''}{n}"); return i,u,'ok',b.decode('utf8','replace')
                    except urllib.error.HTTPError as e:
                        if e.code!=404: raise
            try: get(f'https://github.com/{dono}/{repo}',2000); return i,u,'sem-readme',None
            except urllib.error.HTTPError as e: return i,u,f'repo HTTP {e.code} (privado ou removido)',None
        if h=='gist.github.com': b,_=get(u.rstrip('/')+'/raw'); return i,u,'ok',b.decode('utf8','replace')
        if h=='drive.google.com':
            b,c=get('https://drive.google.com/uc?export=download&id='+re.search(r'/d/([\w-]+)',u)[1],100_000_000)
            if b[:4]==b'%PDF': (M/f'{i}.pdf').write_bytes(b); return i,u,'pdf',None
            return i,u,'drive: '+c,None
        b,c=get(u)
        if c.startswith('image/'): e='.'+c.split('/')[1].split(';')[0].replace('jpeg','jpg'); (M/f'{i}{e}').write_bytes(b); return i,u,'imagem',None
        t=texto(b); return i,u,'ok' if len(t)>400 else 'pagina vazia sem JS',t if len(t)>400 else None
    except Exception as e: return i,u,repr(e)[:90],None
its={}
for d in json.load(open(R/'_ferramentas/mapa.json',encoding='utf8')):
    for m in d['mods']:
        for a in m['aulas']:
            if a.get('link') and not a['vid']: its[a['id']]=a['link']
x=R/'_ferramentas/extras.json'
if x.exists():
    for e in json.load(open(x,encoding='utf8')):
        if e['id'] in its and e.get('link'): its[e['id']]=e['link']
        for n,y in enumerate(e.get('sup') or [],1):
            if y.get('url'): its[f"{e['id']}-{n}"]=y['url']
its={i:u for i,u in its.items() if not (M/f'{i}.md').exists()}
with ThreadPoolExecutor(4) as ex:
    for i,u,st,t in ex.map(pega,its.items()):
        if t and t.strip(): (M/f'{i}.md').write_text(f'Fonte: <{u}>\n\n{t}\n',encoding='utf8')
        print(i,st,len(t or ''),u.split('?')[0][:90])
