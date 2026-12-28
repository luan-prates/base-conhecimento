import json,re,sys,os,time,html,unicodedata,urllib.request
from concurrent.futures import ThreadPoolExecutor
S,OUT=sys.argv[1:3]
ds=json.load(open(S+'/work/curso.json'))
CURSO='Engenharia de Software em IA Aplicada'
NOMES={'835136':'Ambientação','835121':'Fundamentos de IA e LLMs para Programadores','835122':'APIs de IA Generativa e Prompt Engineering','835123':'Model Context Protocol (MCP)','835124':'Criação de Agentes Autônomos','835125':'Ferramentas de IA para UX e UI','835126':'Ferramentas de IA para DevOps','835127':'Ferramentas de IA para Gestão de projetos','835128':'Arquitetura de Sistemas com IA','835129':'Processamento de Dados e Fine-Tuning de Modelos','835130':'Segurança e Governança em IA','835131':'Projeto Integrador – Capstone Project','835132':'Carreira e Entrevistas para Engenheiros de AI Aplicada','835133':'4ª Revolução Industrial e Tecnologias Emergentes'}
BLOQ=[('Foresight Estratégico','02/01/2027'),('Ecossistema De Inovação','26/01/2027')]
def slug(s,n=60):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub('[^a-z0-9]+','-',s).strip('-')
    return s if len(s)<=n else s[:n].rsplit('-',1)[0]
def sec(t):
    p=t.replace(',','.').split(':'); return sum(float(x)*60**i for i,x in enumerate(reversed(p)))
def parse(v):
    cues=[]
    for b in re.split(r'\n\s*\n',v.replace('\r','').lstrip('\ufeff')):
        L=b.split('\n')
        for i,l in enumerate(L):
            m=re.match(r'\s*([\d:.,]+)\s*-->\s*([\d:.,]+)',l)
            if m:
                t=html.unescape(re.sub(r'<[^>]+>','',' '.join(L[i+1:])))
                t=re.sub(r'\s+',' ',t).strip()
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
        if (b-ini>=45 and re.search(r'[.?!…]["”]?$',t)) or b-ini>=100:
            out.append((ini,' '.join(buf)));ini=None;buf=[]
    if buf: out.append((ini,' '.join(buf)))
    return out
def get(u):
    assert u.startswith('https://platform-static.cdn.mdstrm.com/subs/') , u
    for k in range(3):
        try:
            r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Referer':'https://infoprod.platosedu.io/'})
            return urllib.request.urlopen(r,timeout=30).read(5_000_000).decode('utf-8-sig','replace')
        except Exception as e: err=e; time.sleep(1+k)
    raise err
def esc(s): return s.replace('[','(').replace(']',')')
def w(p,t):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf8').write(t)
def q(s): return json.dumps(s,ensure_ascii=False)
os.makedirs(OUT+'/_legendas-originais',exist_ok=True)
jobs=[]
for di,d in enumerate(ds):
    d['nome']=NOMES[d['id']]; d['cod']=f'd{di:02d}'; d['dir']=f"{d['cod']}-{slug(d['nome'],45)}"; d['arq']=d['dir']+'.md'
    d['mods']=[m for m in d['mods'] if any(a['tipo']!='AVALIACAO_VIRTUAL' for a in m['aulas'])]
    for mi,m in enumerate(d['mods'],1):
        n=re.sub(r'^\d+\s+','',m['nome']).strip(); m['nome']=n
        x=re.fullmatch(r'Módulo (\d+)',n); m['cod']=f"m{x[1]}" if x else ('podcast' if n=='Podcast' else f'b{mi:02d}')
        m['dir']=m['cod'] if m['cod']=='podcast' or x else f"{m['cod']}-{slug(n,40)}"
        m['arq']=f"{d['cod']}-{m['dir']}.md"
        for ai,a in enumerate(m['aulas'],1):
            t=re.sub(r'\s+',' ',html.unescape(a['titulo'])).strip()
            t=re.sub(r'^M[ÓO]DULO \d+\s*-\s*','',t).strip(' -"') or re.sub(r'^\d+\s+','',a['nome'])
            t=re.sub(r'\.(mkv|mp4)$','',t,flags=re.I)
            a['t']=esc(t); a['n']=ai; a['arq']=f"{d['cod']}-{m['cod']}-a{ai:02d}-{slug(t,50)}.md"
            jobs.append((d,m,a))
def baixar(j):
    d,m,a=j; best=None; a['cues']=[]
    f=f"{OUT}/_legendas-originais/{a['arq'][:-3]}.vtt"
    if os.path.exists(f): a['cues']=parse(open(f,encoding='utf8').read()); return
    for s in a.get('subs') or []:
        if s.get('lang') not in ('pt','pt-br'): continue
        u=s['src']; u='https:'+u if u.startswith('//') else u
        try: v=get(u)
        except Exception as e: a['erro']=repr(e)[:120]; continue
        c=parse(v); k=(c[-1][1] if c else 0,sum(len(x[2]) for x in c))
        if c and (best is None or k>=best[0]): best=(k,c,v)
    if best:
        a['cues']=best[1]; open(f"{OUT}/_legendas-originais/{a['arq'][:-3]}.vtt",'w',encoding='utf8').write(best[2])
with ThreadPoolExecutor(6) as ex: list(ex.map(baixar,jobs))
def link(a,p): return f"[{a['t']}]({p}{a['arq']})"
pend=[]
for i,(d,m,a) in enumerate(jobs):
    ant=jobs[i-1] if i and jobs[i-1][0] is d else None
    prox=jobs[i+1] if i+1<len(jobs) and jobs[i+1][0] is d else None
    dur=a.get('dur')
    a['parcial']=bool(a['cues'] and dur and dur-a['cues'][-1][1]>30 and a['cues'][-1][1]/dur<.9)
    st='parcial' if a['parcial'] else 'transcrita' if a['cues'] else 'pendente'
    if st!='transcrita': pend.append((d,m,a))
    nav=[]
    if ant: nav.append('← '+link(ant[2],f"../{ant[1]['dir']}/"))
    if prox: nav.append(link(prox[2],f"../{prox[1]['dir']}/")+' →')
    nav=' · '.join(nav)
    b=f"---\ntipo: aula\ncurso: {q(CURSO)}\ndisciplina: {q(d['nome'])}\nmodulo: {q(m['nome'])}\naula: {a['n']}\ntitulo: {q(a['t'])}\nformato: {a['tipo'].lower()}\nduracao: {q(ts(dur) if dur else '')}\nstatus: {st}\nvideo_id: {q(a['vid'] if len(a['vid'])==24 else '')}\ntemas: []\n---\n\n# {a['t']}\n\n"
    b+=f"[{CURSO}](../../00-curso.md) › [{d['nome']}](../{d['arq']}) › [{m['nome']}]({m['arq']})\n\n{nav}\n\n## Transcrição\n\n"
    if a['parcial']: b+=f"> A legenda da plataforma termina em {ts(a['cues'][-1][1])} de {ts(dur)}. O restante está pendente.\n\n"
    if a['cues']: b+='\n\n'.join(f'**[{ts(x)}]** {y}' for x,y in paras(a['cues']))+'\n'
    else: b+='_Sem legenda na plataforma. Transcrição pendente._\n'
    w(f"{OUT}/{d['dir']}/{m['dir']}/{a['arq']}",b+f'\n---\n\n{nav}\n')
def hm(s): s=int(s); return f'{s//3600}h{s%3600//60:02d}' if s>=3600 else f'{s//60} min'
soma=lambda A: sum(a.get('dur') or 0 for a in A)
for di,d in enumerate(ds):
    A=[a for m in d['mods'] for a in m['aulas']]
    for m in d['mods']:
        b=f"---\ntipo: modulo\ndisciplina: {q(d['nome'])}\nmodulo: {q(m['nome'])}\n---\n\n# {m['nome']} — {d['nome']}\n\n[{CURSO}](../../00-curso.md) › [{d['nome']}](../{d['arq']})\n\n## Aulas\n\n"
        b+=''.join(f"{a['n']}. {link(a,'')}{' — '+ts(a['dur']) if a.get('dur') else ''}{' — **transcrição parcial**' if a['parcial'] else '' if a['cues'] else ' — **transcrição pendente**'}\n" for a in m['aulas'])
        w(f"{OUT}/{d['dir']}/{m['dir']}/{m['arq']}",b)
    b=f"---\ntipo: disciplina\ndisciplina: {q(d['nome'])}\n---\n\n# {d['nome']}\n\n[{CURSO}](../00-curso.md)\n\n{len(A)} aulas · {hm(soma(A))}\n\n## Módulos\n\n"
    b+=''.join(f"- [{m['nome']}]({m['dir']}/{m['arq']}) — {len(m['aulas'])} aula(s), {hm(soma(m['aulas']))}\n" for m in d['mods'])
    w(f"{OUT}/{d['dir']}/{d['arq']}",b)
T=[j[2] for j in jobs]
b=f"---\ntipo: curso\ncurso: {q(CURSO)}\n---\n\n# {CURSO}\n\nPós-graduação Anhanguera · {len(T)} aulas · {hm(soma(T))}\n\n## Disciplinas\n\n"
for di,d in enumerate(ds):
    A=[a for m in d['mods'] for a in m['aulas']]
    b+=f"{di+1}. [{d['nome']}]({d['dir']}/{d['arq']}) — {len(d['mods'])} módulos, {len(A)} aulas, {hm(soma(A))}\n"
b+='\n## Ainda bloqueadas na plataforma\n\n'+''.join(f'- {n} (libera em {x})\n' for n,x in BLOQ)
if pend: b+='\n## Transcrições pendentes ou parciais\n\n'+''.join(f"- {link(a,d['dir']+'/'+m['dir']+'/')} — {d['nome']}, {m['nome']}{' (parcial)' if a['parcial'] else ''}\n" for d,m,a in pend)
w(OUT+'/00-curso.md',b)
print('aulas',len(jobs),'transcritas',len(jobs)-len(pend),'pendentes',[(a['arq'],a.get('erro')) for _,_,a in pend])
print('cobertura baixa:'); 
for d,m,a in jobs:
    if a['cues'] and a.get('dur') and a['cues'][-1][1]/a['dur']<.9: print(' ',a['arq'],ts(a['cues'][-1][1]),'de',ts(a['dur']))
print('caracteres',sum(len(x[2]) for a in T for x in a['cues']))
