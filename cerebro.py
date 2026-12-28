#!/usr/bin/env python3
"""Base de conhecimento dos cursos: busca local e páginas por tema.

  python3 cerebro.py buscar "como funciona rag com pgvector"   [--curso unipds] [--n 8]
  python3 cerebro.py indexar     refaz o índice e as páginas de tema (depois de mudar ou incluir um curso)
  python3 cerebro.py cursos      lista os cursos e o que há de cada um

Sem --curso, mostra antes as páginas de conceito aprovadas (conceitos/) e, no fim, até 3 resultados dos repositórios de código (config/codigos.json).
Só lê as pastas dos cursos. Escreve em .indice/, temas/ e INDICE.md. Nunca escreve em notas/.
"""
import argparse,json,os,re,sqlite3,sys,unicodedata
from pathlib import Path
from urllib.parse import quote
R=Path(__file__).resolve().parent; DB=R/'.indice'/'base.db'
cfg=lambda n: json.loads((R/'config'/f'{n}.json').read_text(encoding='utf8'))
VAZIAS=set('a o as os um uma de da do das dos e em no na nos nas com por para pra que qual quais como funciona fazer faz ser é sao são onde quando se diferenca entre eu meu minha sobre ao à the'.split())
AI_ADV=re.compile(r'\b([Aa])([Íí])\b')
def sem_adverbio(s):
    """Separa "aí" com hífen invisível, para não casar com "AI" depois que os acentos caem."""
    return AI_ADV.sub('\\1\u00ad\\2',unicodedata.normalize('NFC',s))
def norm(s):
    s=AI_ADV.sub(' ',unicodedata.normalize('NFC',s))
    s=unicodedata.normalize('NFKD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+',' ',s).strip()
TERMOS={norm(k):[norm(x) for x in v] for k,v in cfg('termos').items()}
INV={v:k for k,vs in TERMOS.items() for v in [k,*vs]}
def variantes(t): t=norm(t); return sorted(set([t]+TERMOS.get(INV.get(t,''),[])))
# da palavra do dia a dia para o termo das aulas, nunca o contrário: nos dois sentidos, o sinônimo pesa mais que a palavra buscada
SIN={norm(k):[norm(k),*map(norm,v)] for k,v in (cfg('sinonimos') if (R/'config'/'sinonimos.json').exists() else {}).items()}
def meta(t):
    m=re.match(r'---\n(.*?)\n---\n',t,re.S); d={}
    for l in (m[1] if m else '').split('\n'):
        k,_,v=l.partition(':'); v=v.strip(); d[k]=json.loads(v) if v[:1]=='"' else v
    return d,t[m.end():] if m else t
def trechos(corpo):
    """(minuto, seção, texto) em blocos de até ~220 palavras."""
    sec='';buf=[];mi='';n=0
    for par in re.split(r'\n\s*\n',corpo):
        par=par.strip()
        h=re.match(r'## (.+)',par)
        if h:
            if buf: yield mi,sec,'\n'.join(buf)
            sec=h[1].split('\n')[0];buf=[];n=0;mi='';par=par[h.end():].strip()
        if not par or not sec or par=='---' or re.match(r'(---\n)?← .*\]\(|\[.*\]\(.*\) →$',par): continue
        t=re.match(r'\*\*\[([\d:]+)\]\*\*\s*',par)
        if t: par=par[t.end():]
        if not buf: mi=t[1] if t else ''
        p=par.split()
        while p:
            buf.append(' '.join(p[:220])); n+=len(p[:220]); p=p[220:]
            if n>=170: yield mi,sec,'\n'.join(buf); buf=[];n=0
    if buf: yield mi,sec,'\n'.join(buf)
def codigos(): return cfg('codigos') if (R/'config'/'codigos.json').exists() else []
def documentos(cu):
    """Markdown do repositório de código: sem pasta oculta, node_modules nem arquivo repetido."""
    P=R/cu['pasta']; vistos=set()
    for f in sorted(P.rglob('*.md')):
        rel=f.relative_to(P)
        if any(x.startswith('.') or x=='node_modules' for x in rel.parts) or not f.is_file(): continue
        t=f.read_text(encoding='utf8',errors='replace')
        if t.strip() and t not in vistos: vistos.add(t); yield f,rel,sem_cabecalho(t)
def sem_cabecalho(t): return re.sub(r'\A---\n.*?\n---\n','',t,flags=re.S)
def pedacos(corpo):
    """(seção, texto) em blocos de até ~220 palavras, para Markdown de formato livre."""
    sec='';buf=[]
    for l in corpo.split('\n'):
        h=re.match(r'#{1,6} +(.+)',l)
        if (h or len(buf)>=170) and buf: yield sec,' '.join(buf); buf=[]
        if h: sec=h[1].strip()
        p=l.split()
        while len(buf)+len(p)>220: k=220-len(buf); yield sec,' '.join(buf+p[:k]); buf=[]; p=p[k:]
        buf+=p
    if buf: yield sec,' '.join(buf)
def indexar_codigos(c):
    """Tabela à parte: não altera a ordem das aulas na busca."""
    c.executescript('''create table codigo(id integer primary key,curso,arq,titulo,disc);
      create table trecho_codigo(id integer primary key,codigo int,secao);
      create virtual table busca_codigo using fts5(titulo,contexto,texto,tokenize="unicode61 remove_diacritics 2");''')
    tot={}
    for cu in codigos():
        q=0
        for f,rel,corpo in documentos(cu):
            h=re.search(r'^# +(.+)',corpo,re.M); tit=h[1].strip() if h else f.stem; topo=rel.parts[0]
            disc=next((v for k,v in cu['mapa'].items() if topo.startswith(k)),'Geral'); q+=1
            a=c.execute('insert into codigo(curso,arq,titulo,disc) values(?,?,?,?)',(cu['sigla'],os.path.relpath(f,R),tit,disc)).lastrowid
            for s,t in pedacos(corpo):
                i=c.execute('insert into trecho_codigo(codigo,secao) values(?,?)',(a,s)).lastrowid
                c.execute('insert into busca_codigo(rowid,titulo,contexto,texto) values(?,?,?,?)',(i,tit,disc+' '+' '.join(rel.parts[:-1]),sem_adverbio(t)))
        tot[cu['sigla']]=q
        if not q: print(f"Aviso: {cu['sigla']} vazio. Rode: git submodule update --init")
    return tot
def conceitos():
    """Páginas de conceito aprovadas: (arquivo, nome, frase, texto normalizado)."""
    for f in sorted((R/'conceitos').glob('*.md')):
        m,corpo=meta(f.read_text(encoding='utf8'))
        if m.get('tipo')!='conceito' or m.get('estado')!='aprovado': continue
        fr=re.search(r'^## Em uma frase\s+(.+)',corpo,re.M)
        yield os.path.relpath(f,R),m['conceito'],fr[1].strip() if fr else '',norm(re.sub(r'\]\([^)]*\)',']',corpo))
def buscar_conceitos(c,G):
    """Mostra a página se a pergunta cobre o nome dela, ou se a página cobre a pergunta e o nome entra em parte."""
    tem=lambda g,txt: any(re.search(r'\b'+re.escape(v)+(r'\b' if len(g)>1 or len(v)<=4 else ''),txt) for v in g)
    L=[]; sg=lambda g: {v.rstrip('s') for v in g}
    for arq,nome,frase,txt in c.execute('select arq,nome,frase,texto from conceito'):
        nn=norm(nome); N=consulta(nome); no=sum(tem(g,nn) for g in G)
        if all(any(sg(a)&sg(g) for g in G) for a in N) or (no and all(tem(g,txt) for g in G)): L.append((no,(None,'conceito',arq,nome,'Página aprovada','','Em uma frase',frase,0)))
    return [x for _,x in sorted(L,key=lambda y:-y[0])[:2]]
def plataformas(cursos):
    G={}
    for x in cursos: G.setdefault(x.get('plataforma',x['origem']),[]).append(x)
    return G
def indexar():
    DB.parent.mkdir(exist_ok=True); tmp=DB.with_suffix('.novo'); tmp.unlink(missing_ok=True); c=sqlite3.connect(tmp)
    c.executescript('''create table aula(id integer primary key,curso,arq,titulo,disc,modulo,dur,status,palavras int);
      create table trecho(id integer primary key,aula int,minuto,secao);
      create virtual table busca using fts5(titulo,contexto,texto,tokenize="unicode61 remove_diacritics 2");''')
    cursos=cfg('cursos'); temas=cfg('temas'); por={k:[] for k in temas}; tot={}
    pad={k:re.compile(r'\b(?:'+'|'.join(re.escape(v) for v in sorted({v for t in d['termos'] for v in variantes(t)},key=len,reverse=True))+r')\b') for k,d in temas.items()}
    for cu in cursos:
        P=(R/cu['pasta']).resolve()
        if not P.is_dir(): sys.exit(f"Pasta do curso {cu['sigla']} não encontrada: {P}")
        q=0
        for f in sorted(P.rglob('*.md')):
            if any(x.startswith('_') for x in f.relative_to(P).parts): continue
            m,corpo=meta(f.read_text(encoding='utf8'))
            if m.get('tipo')!='aula': continue
            rel=os.path.relpath(f,R); tr=list(trechos(corpo)); txt=norm(' '.join(x[2] for x in tr)); np=len(txt.split()); q+=1
            a=c.execute('insert into aula(curso,arq,titulo,disc,modulo,dur,status,palavras) values(?,?,?,?,?,?,?,?)',(cu['sigla'],rel,m['titulo'],m['disciplina'],m['modulo'],m.get('duracao',''),m.get('status',''),np)).lastrowid
            for mi,s,t in tr:
                i=c.execute('insert into trecho(aula,minuto,secao) values(?,?,?)',(a,mi,s)).lastrowid
                c.execute('insert into busca(rowid,titulo,contexto,texto) values(?,?,?,?)',(i,sem_adverbio(m['titulo']),m['disciplina']+' '+m['modulo'],sem_adverbio(t)))
            nt=norm(m['titulo']+' '+m['modulo']); nd=norm(m['disciplina'])
            for k,r in pad.items():
                n=len(r.findall(txt)); no=bool(r.search(nt)); dens=n*1000/max(np,300)
                if no or (n>=5 and dens>=2) or n>=20 or (n and r.search(nd)): por[k].append((dens+(15 if no else 0),n,cu['sigla'],rel,m['titulo'],m['disciplina'],m.get('duracao','')))
        tot[cu['sigla']]=q
        if not q: sys.exit(f"Nenhuma aula com 'tipo: aula' em {P}")
    con=list(conceitos()); c.execute('create table conceito(arq,nome,frase,texto)'); c.executemany('insert into conceito values(?,?,?,?)',con)
    cod=indexar_codigos(c); c.commit(); c.close(); tmp.replace(DB)
    for k,d in temas.items():
        L=[f"---\ntipo: tema\ntema: {json.dumps(d['nome'],ensure_ascii=False)}\ngrupo: {json.dumps(d['grupo'],ensure_ascii=False)}\n---\n\n# {d['nome']}\n\n[Índice](../INDICE.md) · [Minhas notas sobre este tema](../notas/{k}.md)\n\n_Página gerada: não edite aqui, escreva nas suas notas._\n"]
        for pl,cu in ((pl,cu) for pl,cs in plataformas(cursos).items() for cu in cs):
            A=sorted((x for x in por[k] if x[2]==cu['sigla']),reverse=True)
            if f'\n## {pl}' not in L: L.append(f'\n## {pl}')
            L.append(f"\n### {cu['nome']} — {len(A)} aulas\n")
            if not A: L.append('Nenhuma aula com foco neste tema.')
            for j,(_,n,_,rel,t,di,du) in enumerate(A[:40]):
                if j==0: L.append('**Comece por estas:**\n')
                if j==8: L.append('\n**Também falam do tema:**\n')
                t=t.replace('[','(').replace(']',')'); L.append(f"- [{t}](../{quote(rel,safe='/.')}) — {di}, {du or 'material'}, {n} menções")
            if len(A)>40: L.append(f"\nMais {len(A)-40} aulas: use a busca.")
        (R/'temas'/f'{k}.md').write_text('\n'.join(L)+'\n',encoding='utf8')
        nf=R/'notas'/f'{k}.md'
        if not nf.exists(): nf.write_text(f"---\ntipo: nota\ntema: {json.dumps(d['nome'],ensure_ascii=False)}\n---\n\n# {d['nome']} — minhas notas\n\n[Aulas deste tema](../temas/{k}.md)\n\n## Em uma frase\n\n## O que aprendi\n\n## Dúvidas\n\n## Onde usei\n",encoding='utf8')
    L=['# Base de conhecimento\n','Conhecimento dos cursos, organizado por tema.\n','## Cursos']
    for pl,cs in plataformas(cursos).items(): L+=[f'\n### {pl}\n']+[f"- [{x['nome']}]({x['pasta']}/{x['indice']}) — {tot[x['sigla']]} aulas" for x in cs]
    if con: L+=['\n## Conceitos\n']+[f'- [{n}]({quote(a,safe="/.")}) — {fr}' for a,n,fr,_ in con]
    g=None
    L.append('\n## Temas\n')
    for k,d in temas.items():
        if d['grupo']!=g: g=d['grupo']; L.append(f'\n### {g}\n')
        L.append(f"- [{d['nome']}](temas/{k}.md) — "+', '.join(f"{sum(x[2] in {c['sigla'] for c in cs} for x in por[k])} {pl}" for pl,cs in plataformas(cursos).items()))
    (R/'INDICE.md').write_text('\n'.join(L)+'\n',encoding='utf8'); print('Aulas indexadas:',tot,'| temas:',len(temas),*(['| códigos:',cod] if cod else []))
def consulta(q):
    w=norm(q).split(); G=[]; i=0
    while i<len(w):
        for n in (4,3,2,1):
            t=' '.join(w[i:i+n])
            if len(w[i:i+n])==n and (n==1 or t in INV or t in SIN):
                if n>1 or t not in VAZIAS: G.append(sorted({v for x in SIN.get(t,[t]) for v in variantes(x)}))
                i+=n; break
    return G
def buscar(q,curso=None,n=8):
    if not DB.exists(): sys.exit('Índice não existe. Rode: python3 cerebro.py indexar')
    G=consulta(q)
    if not G: return []
    c=sqlite3.connect(f'file:{DB}?mode=ro',uri=True)
    def f(op): return op.join('('+' OR '.join('"'+v+'"'+('*' if len(g)==1 and len(v)>4 else '') for v in g)+')' for g in G)
    vistos={}; cod=[]; con=[] if curso else buscar_conceitos(c,G)
    if curso is None or curso in {x['sigla'] for x in codigos()}:
        m=n if curso else 3; v={}
        for op in (' AND ',' OR ') if curso else (' AND ',):
            for x in c.execute('''select a.id,a.curso,a.arq,a.titulo,a.disc,'',t.secao,snippet(busca_codigo,2,'**','**',' … ',34),bm25(busca_codigo,6,2,1) r
                from busca_codigo join trecho_codigo t on t.id=busca_codigo.rowid join codigo a on a.id=t.codigo where busca_codigo match ? '''+('and a.curso=? ' if curso else '')+'order by r limit 200',[f(op)]+([curso] if curso else [])): v.setdefault(x[0],x)
            if len(v)>=m: break
        cod=list(v.values())[:m]
        if curso: return cod
    for op in (' AND ',' OR '):
        s='''select a.id,a.curso,a.arq,a.titulo,a.disc,t.minuto,t.secao,snippet(busca,2,'**','**',' … ',34),bm25(busca,6,2,1) r
             from busca join trecho t on t.id=busca.rowid join aula a on a.id=t.aula where busca match ? '''+('and a.curso=? ' if curso else '')+'order by r limit 200'
        for x in c.execute(s,[f(op)]+([curso] if curso else [])): vistos.setdefault(x[0],x)
        if len(vistos)>=n: break
    return con+list(vistos.values())[:n]+cod
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); s=p.add_subparsers(dest='c',required=True)
    b=s.add_parser('buscar'); b.add_argument('q',nargs='+'); b.add_argument('--curso',choices=[x['sigla'] for x in cfg('cursos')+codigos()]); b.add_argument('--n',type=int,default=8)
    s.add_parser('indexar'); s.add_parser('cursos'); a=p.parse_args()
    if a.c=='indexar': return indexar()
    if a.c=='cursos':
        for x in cfg('cursos')+codigos(): print(f"{x['sigla']}: {x['nome']} ({x['origem']}) em {(R/x['pasta']).resolve()}")
        return
    r=buscar(' '.join(a.q),a.curso,a.n)
    if not r: print('Nada encontrado.')
    for i,(_,cu,arq,t,d,mi,se,sn,_) in enumerate(r,1): print(f"{i}. [{cu}] {t} — {d}{' ['+mi+']' if mi else ''} ({se})\n   {' '.join(sn.replace(chr(173),'').split())}\n   {(R/arq).resolve()}\n")
if __name__=='__main__': main()
