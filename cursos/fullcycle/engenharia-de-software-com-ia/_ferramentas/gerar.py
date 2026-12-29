#!/usr/bin/env python3
"""Gera os Markdown dos cursos da Full Cycle. Um curso.json ao lado do mapa muda nome, prefixo e índice. Uso: python3 gerar.py <mapa.json> <pasta de saída>
Baixa só as legendas que ainda não estão em _legendas-originais; com SEM_BAIXAR=1, não baixa nada."""
import json,re,sys,os,time,html,unicodedata,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
MAPA,OUT=sys.argv[1:3]
ds=json.load(open(MAPA,encoding='utf8'))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from html_md import md
CJ=os.path.join(os.path.dirname(MAPA),'curso.json')
CF={'nome':'MBA em Engenharia de Software com IA','prefixo':'fc','indice':'00-mba-full-cycle.md','html':False,'revisada':[],'rodape':'','escola':'Full Cycle','referer':''}
if os.path.exists(CJ): CF.update(json.load(open(CJ,encoding='utf8')))
CURSO=CF['nome']; IND=CF['indice']
UA={'User-Agent':'Mozilla/5.0','Referer':CF['referer'] or 'https://player.mediadelivery.net/'}
def slug(s,n=60):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub('[^a-z0-9]+','-',s).strip('-')
    return (s if len(s)<=n else s[:n].rsplit('-',1)[0]) or 'sem-titulo'
def sec(t): return sum(float(x)*60**i for i,x in enumerate(reversed(t.replace(',','.').split(':'))))
def parse(v):
    cues=[]
    for b in re.split(r'\n\s*\n',v.replace('\r','').lstrip('\ufeff')):
        L=b.split('\n')
        for i,l in enumerate(L):
            m=re.match(r'\s*([\d:.,]+)\s*-->\s*([\d:.,]+)',l)
            if m:
                t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',' '.join(L[i+1:])))).strip()
                if t and not (cues and cues[-1][2]==t): cues.append((sec(m[1]),sec(m[2]),t))
                break
    return cues
def ts(s):
    s=int(s); h,r=divmod(s,3600); return (f'{h}:' if h else '')+f'{r//60:02d}:{r%60:02d}'
def paras(c):
    out=[];ini=None;buf=[]
    for a,b,t in c:
        if ini is None: ini=a
        buf.append(t)
        if (b-ini>=45 and re.search(r'[.?!…]["”]?$',t)) or b-ini>=100: out.append((ini,' '.join(buf)));ini=None;buf=[]
    if buf: out.append((ini,' '.join(buf)))
    return out
def get(u):
    if os.environ.get('SEM_BAIXAR'): raise OSError('download desligado')
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read(8_000_000).decode('utf-8-sig','replace')
        except urllib.error.HTTPError as e:
            if e.code in (403,404): raise
            err=e
        except Exception as e: err=e
        time.sleep(1+k)
    raise err
def q(s): return json.dumps(s,ensure_ascii=False)
def esc(s): return re.sub(r'\s+',' ',s or '').replace('[','(').replace(']',')').strip()
def w(p,t):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf8').write(t)
from urllib.parse import urljoin
EX={e['id']:e for e in json.load(open(os.path.dirname(MAPA)+'/extras.json',encoding='utf8'))}
MAT=OUT+'/_materiais'
def rebaixa(t):
    o=[];c=False
    for l in t.strip().split('\n'):
        if l.lstrip().startswith('```'): c=not c
        o.append(l if c else re.sub(r'^(#{1,4}) ',r'##\1 ',l))
    return '\n'.join(o)
def material(k):
    f=f'{MAT}/{k}.md'
    if os.path.exists(f):
        t=open(f,encoding='utf8').read(); u=re.match(r'Fonte: <(.*?)>',t); t=re.sub(r'^Fonte: <.*?>\s*','',t)
        if u:
            u=u[1]; g=re.match(r'https://github\.com/([^/]+)/([^/]+?)(?:\.git)?(?:/|$)',u)
            base=f'https://github.com/{g[1]}/{g[2]}/blob/HEAD/' if g else u
            t=re.sub(r'\]\((?![a-zA-Z][\w+.-]*:|#)([^)\s]+)',lambda m:']('+urljoin(base,m[1]),t)
        return rebaixa(t).replace('](16417.pdf)','](../../_materiais/16417.pdf)')
    if os.path.exists(f'{MAT}/{k}.pdf'): return f'[Abrir o PDF](../../_materiais/{k}.pdf)'
    for x in ('png','jpg'):
        if os.path.exists(f'{MAT}/{k}.{x}'): return f'![Material](../../_materiais/{k}.{x})'
    return ''
L=OUT+'/_legendas-originais'; os.makedirs(L,exist_ok=True)
jobs=[]
for di,d in enumerate(ds,1):
    d['nome']=esc(d['nome']); d['cod']=f"{CF['prefixo']}{di:02d}"; d['dir']=f"{d['cod']}-{slug(d['nome'],45)}"; d['arq']=d['dir']+'.md'
    d['mods']=[m for m in d['mods'] if m['aulas']]
    for mi,m in enumerate(d['mods'],1):
        m['nome']=esc(m['nome']); m['cod']=f'm{mi:02d}'; m['dir']=f"{m['cod']}-{slug(m['nome'],40)}"; m['arq']=f"{d['cod']}-{m['dir']}.md"
        for ai,a in enumerate(m['aulas'],1):
            a['t']=esc(a['titulo']) or f'Aula {ai}'; a['n']=ai; a['arq']=f"{d['cod']}-{m['cod']}-a{ai:02d}-{slug(a['t'],50)}.md"; a['s']=sec(a['dur']) if a.get('vid') and re.fullmatch(r'[\d:]+',a.get('dur') or '') else 0
            if a['t']=='Iniciar': a['t']=m['nome']  # desafios: o nome do arquivo fica, o título passa a dizer qual é
            jobs.append((d,m,a))
hosts={}
for lib in {a['lib'] for _,_,a in jobs if a['vid']}:
    if os.environ.get('SEM_BAIXAR'): hosts[lib]=''; continue
    v=next(a['vid'] for _,_,a in jobs if a['lib']==lib)
    hosts[lib]=re.search(r'https://(vz-[0-9a-z-]+\.b-cdn\.net)/',get(f'https://player.mediadelivery.net/embed/{lib}/{v}'))[1]
print('hosts',hosts,flush=True)
def baixar(j):
    a=j[2]; a['cues']=[]
    if not a['vid']: return
    f=f"{L}/{a['arq'][:-3]}.vtt"
    try:
        if os.path.exists(f): v=open(f,encoding='utf8').read()
        else:
            v=None
            for lg in ('pt','pt-BR','pt-br'):
                try: v=get(f"https://{hosts[a['lib']]}/{a['vid']}/captions/{lg}.vtt"); break
                except urllib.error.HTTPError as e: a['erro']=f'HTTP {e.code}'
            if v is None: return
            open(f,'w',encoding='utf8').write(v)
        a['cues']=parse(v); a.pop('erro',None)
    except Exception as e: a['erro']=repr(e)[:100]
with ThreadPoolExecutor(8) as ex: list(ex.map(baixar,jobs))
def link(a,p): return f"[{a['t']}]({p}{a['arq']})"
pend=[]
for i,(d,m,a) in enumerate(jobs):
    ant=jobs[i-1] if i and jobs[i-1][0] is d else None; prox=jobs[i+1] if i+1<len(jobs) and jobs[i+1][0] is d else None
    fim=a['cues'][-1][1] if a['cues'] else 0
    a['parcial']=bool(a['cues'] and a['s']-fim>20 and fim/a['s']<.9)
    a['st']='material' if not a['vid'] else 'parcial' if a['parcial'] else 'transcrita' if a['cues'] else 'pendente'
    if a['st'] in ('parcial','pendente'): pend.append((d,m,a))
    nav=' · '.join(([('← '+link(ant[2],f"../{ant[1]['dir']}/"))] if ant else [])+([link(prox[2],f"../{prox[1]['dir']}/")+' →'] if prox else []))
    b=f"---\ntipo: {'aula' if a['vid'] else 'material'}\ncurso: {q(CURSO)}\ndisciplina: {q(d['nome'])}\nmodulo: {q(m['nome'])}\naula: {a['n']}\ntitulo: {q(a['t'])}\nduracao: {q(ts(a['s']) if a['s'] else '')}\nstatus: {a['st']}\nconteudo_id: {a['id']}\nvideo_id: {q(a['vid'] or '')}\ntemas: []\n---\n\n# {a['t']}\n\n[{CURSO}](../../{IND}) › [{d['nome']}](../{d['arq']}) › [{m['nome']}]({m['arq']})\n\n{nav}\n"
    e=EX.get(a['id'],{}); lk=e.get('link') or a.get('link')
    if lk and lk.startswith('http'): b+=f"\nMaterial: <{lk}>\n"
    if a.get('texto'): b+="\n## Conteúdo\n\n"+(rebaixa(md(a['texto'])) if CF['html'] else html.unescape(re.sub(r'<[^>]+>',' ',a['texto'])).strip())+"\n"
    if a.get('resumo'):
        if d['id'] in CF['revisada']: b+="\n## Transcrição revisada pela plataforma\n\n"+rebaixa(md(a['resumo']))+'\n'
        else: b+="\n## Resumo da plataforma\n\n"+re.sub(r'^(#{1,4}) ',r'#\1 ',a['resumo'].strip(),flags=re.M)+'\n'
    if not a['vid']:
        c=material(a['id'])
        if c: b+=f"\n## Conteúdo do material\n\n{c}\n"; a['salvo']=True
    if e.get('sup'):
        b+='\n## Material complementar\n'
        for n,y in enumerate(e['sup'],1):
            b+=f"\n### {esc(y.get('title')) or 'Material'}\n\n"+(f"{y['description']}\n\n" if y.get('description') else '')+(f"<{y['url']}>\n" if y.get('url') else '')
            if y.get('snippet'): b+=f"\n{rebaixa(y['snippet'])}\n"
            c=material(f"{a['id']}-{n}")
            if c: b+=f"\n{c}\n"
    if a['vid']:
        ps=[(ts(x),y) for x,y in paras(a['cues'])]
        tr=f"{OUT}/_traducoes/{a['arq'][:-3]}.txt"  # tradução com os mesmos tempos da legenda original
        if os.path.exists(tr):
            pt=[re.match(r'\[([\d:]+)\] (.+)',x).groups() for x in open(tr,encoding='utf8').read().splitlines() if x]
            assert [x for x,_ in pt]==[x for x,_ in ps],f'tradução fora de sincronia: {tr}'
            ps=pt
        b+='\n## Transcrição\n\n'
        if a['parcial']: b+=f"> A legenda da plataforma termina em {ts(fim)} de {ts(a['s'])}. O restante está pendente.\n\n"
        b+='\n\n'.join(f'**[{x}]** {y}' for x,y in ps)+'\n' if a['cues'] else '_Sem legenda na plataforma. Transcrição pendente._\n'
    w(f"{OUT}/{d['dir']}/{m['dir']}/{a['arq']}",b+f'\n---\n\n{nav}\n')
def hm(s): s=int(s); return f'{s//3600}h{s%3600//60:02d}' if s>=3600 else f'{s//60} min'
soma=lambda A: sum(a['s'] for a in A)
MK={'parcial':' — **transcrição parcial**','pendente':' — **transcrição pendente**','material':' — material','transcrita':''}
for d in ds:
    A=[a for m in d['mods'] for a in m['aulas']]
    for m in d['mods']:
        w(f"{OUT}/{d['dir']}/{m['dir']}/{m['arq']}",f"---\ntipo: modulo\ndisciplina: {q(d['nome'])}\nmodulo: {q(m['nome'])}\n---\n\n# {m['nome']} — {d['nome']}\n\n[{CURSO}](../../{IND}) › [{d['nome']}](../{d['arq']})\n\n## Aulas\n\n"+''.join(f"{a['n']}. {link(a,'')}{' — '+ts(a['s']) if a['s'] else ''}{MK[a['st']]}\n" for a in m['aulas']))
    w(f"{OUT}/{d['dir']}/{d['arq']}",f"---\ntipo: disciplina\ndisciplina: {q(d['nome'])}\n---\n\n# {d['nome']}\n\n[{CURSO}](../{IND})\n\n{len(A)} itens · {hm(soma(A))}\n\n## Módulos\n\n"+''.join(f"- [{m['nome']}]({m['dir']}/{m['arq']}) — {len(m['aulas'])} item(ns), {hm(soma(m['aulas']))}\n" for m in d['mods']))
T=[j[2] for j in jobs]
b=f"---\ntipo: curso\ncurso: {q(CURSO)}\n---\n\n# {CURSO}\n\n{CF['escola']} · {len(T)} itens · {hm(soma(T))}\n\n## Disciplinas\n\n"
tri=None
for i,d in enumerate(ds,1):
    if d.get('trilha')!=tri: tri=d['trilha']; b+=f"\n### {tri}\n\n"
    A=[a for m in d['mods'] for a in m['aulas']]; b+=f"{i}. [{d['nome']}]({d['dir']}/{d['arq']}) — {len(d['mods'])} módulos, {len(A)} itens, {hm(soma(A))}\n"
b+=CF['rodape']
if pend: b+='\n## Transcrições pendentes ou parciais\n\n'+''.join(f"- {link(a,d['dir']+'/'+m['dir']+'/')} — {d['nome']}, {m['nome']}{' (parcial)' if a['parcial'] else ''}\n" for d,m,a in pend)
w(OUT+'/'+IND,b)
from collections import Counter
print(len(jobs),'itens',Counter(a['st'] for a in T)); print('pendentes por disciplina',Counter((d['nome'],a['st'],a.get('erro')) for d,_,a in pend))
print('materiais com conteudo',sum(bool(a.get('salvo')) for a in T),'| so link ou vazio',[a['t'][:35] for a in T if not a['vid'] and not a.get('salvo') and not a.get('texto')])
print('MB texto',round(sum(len(x[2]) for a in T for x in a['cues'])/1e6,1),'com resumo',sum(bool(a.get('resumo')) for a in T))
