#!/usr/bin/env python3
"""Converte páginas públicas do Notion citadas no mapa em Markdown (_materiais/<id>.md), com subpáginas."""
import json,re,time,urllib.request
from pathlib import Path
from urllib.parse import urlparse
R=Path(__file__).resolve().parent.parent; M=R/'_materiais'
def uid(s): s=s.replace('-','')[-32:]; return f'{s[:8]}-{s[8:12]}-{s[12:16]}-{s[16:20]}-{s[20:]}'
def chunk(host,pid):
    B={}; cur={'stack':[]}
    for n in range(40):
        q=json.dumps({'page':{'id':pid},'limit':100,'cursor':cur,'chunkNumber':n,'verticalColumns':False}).encode()
        for k in range(3):
            try: r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://{host}/api/v3/loadCachedPageChunkV2',q,{'Content-Type':'application/json','User-Agent':'Mozilla/5.0'}),timeout=30)); break
            except Exception as e:
                if k==2: raise
                time.sleep(1+k)
        for i,b in r.get('recordMap',{}).get('block',{}).items():
            v=b.get('value') or {}; v=v.get('value',v) if isinstance(v,dict) else {}
            if v: B[i]=v
        cs=r.get('cursors') or ([r['cursor']] if r.get('cursor',{}).get('stack') else [])
        cur=cs[0] if cs else {'stack':[]}
        if not cur.get('stack'): break
    return B
def rt(t):
    o=''
    for s in t or []:
        x=s[0]
        for f in (s[1] if len(s)>1 else []):
            if f[0]=='b': x=f'**{x}**'
            elif f[0]=='c': x=f'`{x}`'
            elif f[0]=='a' and len(f)>1: x=f'[{x}]({f[1]})'
        o+=x
    return o
def md(B,pid,host,subs,nivel=0,vis=None):
    vis=vis if vis is not None else set(); o=[]; n=0
    for c in B.get(pid,{}).get('content',[]) or []:
        b=B.get(c)
        if not b or c in vis: continue
        vis.add(c); t=b.get('type'); p=b.get('properties') or {}; x=rt(p.get('title')); ind='  '*nivel; filhos=True
        n=n+1 if t=='numbered_list' else 0
        if t in('header','sub_header','sub_sub_header','header_4'): o.append('\n'+'#'*({'header':2,'sub_header':3,'sub_sub_header':4,'header_4':5}[t])+' '+x+'\n')
        elif t in('bulleted_list','toggle'): o.append(f'{ind}- {x}')
        elif t=='numbered_list': o.append(f'{ind}{n}. {x}')
        elif t=='to_do': o.append(f"{ind}- [{'x' if (p.get('checked') or [['No']])[0][0]=='Yes' else ' '}] {x}")
        elif t=='code': o.append(f"\n```{(p.get('language') or [['']])[0][0].lower().replace('plain text','')}\n{''.join(s[0] for s in p.get('title') or [])}\n```\n")
        elif t in('quote','callout'): o.append('\n> '+x.replace('\n','\n> ')+'\n')
        elif t=='divider': o.append('\n---\n')
        elif t=='page': subs.append((c,x)); o.append(f'\n**Subpágina:** {x}\n'); filhos=False
        elif t in('bookmark','embed','video','file','pdf','image'):
            l=(p.get('link') or p.get('source') or [['']])[0][0]; l=l if l.startswith('http') and 'secure.notion' not in l and 'X-Amz' not in l else ''
            o.append(f"\n{'Imagem' if t=='image' else 'Link'}: {x or l or 'no Notion'}{f' <{l}>' if l else ''}\n")
        elif t=='table':
            cs=(b.get('format') or {}).get('table_block_column_order') or []; rows=[B[r].get('properties') or {} for r in b.get('content',[]) if r in B]
            if rows: L=['| '+' | '.join(rt(r.get(k)).replace('\n',' ').replace('|','\\|') for k in cs)+' |' for r in rows]; o.append('\n'+'\n'.join([L[0],'|'+'---|'*len(cs)]+L[1:])+'\n')
            filhos=False
        elif t in('collection_view','collection_view_page'): o.append('\n_Tabela de banco de dados do Notion: ver no original._\n'); filhos=False
        elif x: o.append('\n'+ind+x+'\n')
        if filhos and b.get('content'): o+=md(B,c,host,subs,nivel+(t in('bulleted_list','numbered_list','toggle','to_do')),vis)
    return o
def pagina(host,pid,feito,prof=0):
    if pid in feito or len(feito)>60: return ''
    feito.add(pid); B=chunk(host,pid); subs=[]; tit=rt((B.get(pid,{}).get('properties') or {}).get('title'))
    s='\n'.join(md(B,pid,host,subs)); s=re.sub(r'\n{3,}','\n\n',s).strip()
    out=(f'\n\n---\n\n## {tit}\n\n' if prof else '')+s
    if prof<3:
        for c,_ in subs: out+=pagina(host,c,feito,prof+1)
    return out
if __name__=='__main__':
    for d in json.load(open(R/'_ferramentas/mapa.json',encoding='utf8')):
        for m in d['mods']:
            for a in m['aulas']:
                u=a.get('link') or ''
                if 'notion.site' not in u or (M/f"{a['id']}.md").exists(): continue
                f=set()
                try:
                    t=pagina(urlparse(u).netloc,uid(urlparse(u).path),f)
                    if len(t)>80: (M/f"{a['id']}.md").write_text(f'Fonte: <{u}>\n\n{t}\n',encoding='utf8')
                    print(a['id'],a['titulo'][:30],len(t),'caracteres',len(f),'paginas',flush=True)
                except Exception as e: print(a['id'],a['titulo'][:30],'ERRO',repr(e)[:120],flush=True)
