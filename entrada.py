#!/usr/bin/env python3
"""Rotina única de entrada de cursos, igual para qualquer plataforma.

  python3 entrada.py entrar <sigla>     confere, congela com hash, indexa e sugere relações
  python3 entrada.py verificar          confere se algum original mudou ou sumiu

O curso precisa estar em config/cursos.json. Original congelado nunca é aceito com conteúdo novo:
correção vira outra camada, com outro arquivo.
"""
import argparse,datetime,hashlib,json,math,os,re,sys
from collections import Counter,defaultdict
from pathlib import Path
from urllib.parse import quote
import cerebro as C
R=C.R; MAN=R/'manifestos'; REL=R/'relacoes'
ORIGINAIS=('_legendas-originais','_originais','_materiais'); LEGENDA=('.vtt','.srt','.txt')
CAMPOS=('curso','disciplina','modulo','titulo','status')
def pasta(c): return (R/c['pasta']).resolve()
def sha(f):
    h=hashlib.sha256()
    with open(f,'rb') as a:
        for b in iter(lambda:a.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def seg(x):
    t=0
    for y in re.findall(r'\d+',x or '')[:3]: t=t*60+int(y)
    return t
def originais(P): return sorted(f for d in ORIGINAIS if (P/d).is_dir() for f in (P/d).rglob('*') if f.is_file())
def aulas(P):
    for f in sorted(P.rglob('*.md')):
        if any(x.startswith('_') for x in f.relative_to(P).parts): continue
        m,corpo=C.meta(f.read_text(encoding='utf8'))
        if m.get('tipo')=='aula': yield f,m,corpo
def conferir(c):
    """Devolve (erros que impedem a entrada, avisos, contagem)."""
    P=pasta(c); E=[];A=[];n=Counter(); leg={}
    for f in originais(P):
        if f.suffix.lower() in LEGENDA and f.parent.name!='_materiais': leg[f.stem]=f
    nomes=set()
    for f,m,corpo in aulas(P):
        n['aulas']+=1; st=m.get('status',''); n[st]+=1; rel=f.relative_to(P)
        falta=[k for k in CAMPOS if not m.get(k)]
        if falta: E.append(f'{rel}: faltam os campos {", ".join(falta)}')
        if f.name in nomes: E.append(f'{rel}: nome de arquivo repetido')
        nomes.add(f.name)
        if st not in('transcrita','parcial'):
            if st=='pendente': A.append(f'{rel}: sem transcrição')
            continue
        o=leg.pop(f.stem,None)
        if not o: E.append(f'{rel}: transcrita, mas sem o original {f.stem}.vtt'); continue
        T=[max(map(seg,x)) for x in re.findall(r'((?:\d+:)?\d+:\d+)[.,]\d+ --> ((?:\d+:)?\d+:\d+)[.,]\d+',o.read_text(encoding='utf8',errors='replace'))]
        d=seg(m.get('duracao')); fim=max(T,default=0)
        if '## Transcrição' not in corpo: E.append(f'{rel}: sem a seção Transcrição')
        if T and not re.search(r'\*\*\[[\d:]+\]\*\*',corpo): A.append(f'{rel}: transcrição sem minutos')
        if T and d and fim<d*.9 and d-fim>20:
            (A if st=='parcial' else E).append(f'{rel}: legenda termina em {fim}s de {d}s'+('' if st=='parcial' else '; marque como parcial'))
    A+=[f'original sem aula: {x.name}' for x in leg.values()]
    if not n['aulas']: E.append('nenhuma aula encontrada')
    return E,A,n
def comparar(c):
    P=pasta(c); f=MAN/f"{c['sigla']}.json"; M=json.loads(f.read_text(encoding='utf8'))['arquivos'] if f.exists() else {}
    at={str(x.relative_to(P)):x for x in originais(P)}
    return M,at,[k for k in M if k in at and sha(at[k])!=M[k]['sha256']],[k for k in M if k not in at],[k for k in at if k not in M]
def congelar(c):
    M,at,mud,som,nov=comparar(c)
    if mud or som: sys.exit(f"RECUSADO: originais alterados {mud[:5]} ou sumidos {som[:5]}. Recupere pelo git antes de continuar.")
    hoje=datetime.date.today().isoformat()
    for k in nov: M[k]={'sha256':sha(at[k]),'bytes':at[k].stat().st_size,'entrada':hoje}
    for x in at.values(): os.chmod(x,0o444)
    if nov:
        MAN.mkdir(exist_ok=True)
        (MAN/f"{c['sigla']}.json").write_text(json.dumps({'curso':c['nome'],'origem':c['origem'],'arquivos':dict(sorted(M.items()))},ensure_ascii=False,indent=1)+'\n',encoding='utf8')
    return len(M),len(nov)
def relacionar(c,cursos,minimo=.2):
    """Aulas parecidas em outros cursos, por TF-IDF. São sugestões: ninguém aprovou."""
    frases={C.norm(t) for d in C.cfg('temas').values() for t in d['termos']}
    inv={**{t:t.replace(' ','_') for t in frases},**{v:k.replace(' ','_') for k,vs in C.TERMOS.items() for v in [k,*vs]}}; tec=set(inv.values())
    pad=re.compile(r'\b('+'|'.join(sorted(map(re.escape,inv),key=len,reverse=True))+r')\b'); D=[]
    for x in cursos:
        for f,m,corpo in aulas(pasta(x)):
            t=pad.sub(lambda y:inv[y[1]],C.norm(' '.join(z[2] for z in C.trechos(corpo)))); w=Counter(p for p in t.split() if len(p)>2 and not p.isdigit()); tit=set(pad.sub(lambda y:inv[y[1]],C.norm(m['titulo'])).split())
            if sum(w.values())>=120: D.append((x['sigla'],f,m,w,tit))
    df=Counter(p for d in D for p in d[3]); N=len(D); V=[]; idx=defaultdict(list)
    piso=5 if N>=50 else 1; teto=N*.25 if N>=50 else N
    for i,(s,_,_,w,tit) in enumerate(D):
        # palavra rara costuma ser erro de transcrição: exige repetição na aula e em várias aulas
        v={p:(1+math.log(k))*math.log(1+N/df[p])*(2.5 if p in tit else 1)*(2 if p in tec else 1) for p,k in w.items() if k>=2 and piso<=df[p]<=(max(teto,N*.6) if p in tec else teto)}
        z=math.sqrt(sum(a*a for a in v.values())) or 1; v={p:a/z for p,a in v.items()}; V.append(v)
        if s!=c['sigla']:
            for p,a in v.items(): idx[p].append((i,a))
    L=[f"---\ntipo: relacoes\ncurso: {json.dumps(c['nome'],ensure_ascii=False)}\nestado: sugestao\n---\n\n# Relações sugeridas: {c['origem']}\n\nAulas de outros cursos que parecem tratar do mesmo assunto, por semelhança de vocabulário. São sugestões automáticas, ainda não revisadas.\n"]; q=0;disc=None
    for i,(s,f,m,_,_) in enumerate(D):
        if s!=c['sigla']: continue
        sc=defaultdict(float)
        for p,a in V[i].items():
            for j,b in idx.get(p,()): sc[j]+=a*b
        top=[(x,j) for x,j in sorted(((x,j) for j,x in sc.items()),reverse=True)[:3] if x>=minimo]
        if not top: continue
        q+=1
        if m['disciplina']!=disc: disc=m['disciplina']; L.append(f'\n## {disc}\n')
        lk=lambda f,m:f"[{m['titulo'].replace('[','(').replace(']',')')}](../{quote(os.path.relpath(f,R),safe='/.')})"
        L.append(f"- {lk(f,m)}")
        for x,j in top: L.append(f"  - {D[j][0]}: {lk(D[j][1],D[j][2])} — {D[j][2]['disciplina']}, {round(x*100)}%")
    REL.mkdir(exist_ok=True)
    if len(cursos)>1: (REL/f"{c['sigla']}.md").write_text('\n'.join(L)+'\n',encoding='utf8')
    return q
def verificar(cursos):
    ruim=0
    for c in cursos:
        M,at,mud,som,nov=comparar(c); ruim+=bool(mud or som or nov or not M)
        print(f"{c['sigla']}: {len(M)} congelados, {len(mud)} alterados, {len(som)} sumidos, {len(nov)} sem registro"); [print('  ',k) for k in (mud+som+nov)[:10]]
    return ruim
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); s=p.add_subparsers(dest='c',required=True)
    e=s.add_parser('entrar'); e.add_argument('sigla'); s.add_parser('verificar'); a=p.parse_args(); cursos=C.cfg('cursos')
    if a.c=='verificar': sys.exit(1 if verificar(cursos) else 0)
    c=next((x for x in cursos if x['sigla']==a.sigla),None)
    if not c: sys.exit(f"'{a.sigla}' não está em config/cursos.json")
    if not pasta(c).is_dir(): sys.exit(f"Pasta não encontrada: {pasta(c)}")
    E,A,n=conferir(c); print('1. Conferência:',dict(n)); [print('   aviso:',x) for x in A[:30]]
    if E: [print('   ERRO:',x) for x in E[:30]]; sys.exit(f'Entrada recusada: {len(E)} erro(s). Nada foi congelado.')
    t,nv=congelar(c); print(f'2. Originais congelados: {t} ({nv} novos)')
    print('3. Busca e temas:',end=' '); C.indexar()
    for x in cursos: print(f"4. Relações sugeridas para {x['sigla']}: {relacionar(x,cursos)} aulas")
if __name__=='__main__': main()
