"""Converte o HTML dos textos e desafios da plataforma em Markdown."""
import html,re
from html.parser import HTMLParser
class H(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.o=[]; s.pre=0; s.li=[]; s.href=[]; s.cel=None; s.lin=None; s.bq=0
    def p(s,x): (s.cel if s.cel is not None else s.o).append(x)
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='pre': s.pre=1; s.lang=0; s.p('\n\n```')
        elif t=='code':
            if s.pre: s.p((re.search(r'language-(\w+)',a.get('class') or '') or ['',''])[1]+'\n'); s.lang=1
            else: s.p('`')
        elif re.fullmatch('h[1-6]',t): s.p('\n\n'+'#'*int(t[1])+' ')
        elif t in('p','div'): s.p('' if s.li and s.o and re.search(r'(- |\d+\. )$',s.o[-1]) else '\n\n'+'  '*len(s.li)+('> ' if s.bq else ''))
        elif t in('ul','ol'): s.li.append([t,0]); s.p('\n' if len(s.li)>1 else '\n\n')
        elif t=='li': s.li[-1][1]+=1; s.p('\n'+'   '*(len(s.li)-1)+(f'{s.li[-1][1]}. ' if s.li[-1][0]=='ol' else '- '))
        elif t in('strong','b'): s.p('**')
        elif t in('em','i'): s.p('*')
        elif t=='a': s.href.append(a.get('href') or ''); s.p('[')
        elif t=='hr': s.p('\n\n---\n\n')
        elif t=='br': s.p('\n')
        elif t=='blockquote': s.bq=1
        elif t=='tr': s.lin=[]
        elif t in('td','th'): s.cel=[]
        elif t=='table': s.p('\n\n'); s.tn=0
        elif t=='img': s.p(f"![{a.get('alt') or 'imagem'}]({a.get('src')})")
    def handle_endtag(s,t):
        if t=='pre': s.pre=0; s.p('\n```\n\n')
        elif t=='code' and not s.pre: s.p('`')
        elif t in('ul','ol'): s.li.pop(); s.li or s.p('\n\n')
        elif t in('strong','b'): s.p('**')
        elif t in('em','i'): s.p('*')
        elif t=='a': s.p(f']({s.href.pop()})')
        elif t=='blockquote': s.bq=0
        elif t in('td','th'): c=''.join(s.cel).strip().replace('|','\\|').replace('\n',' '); s.cel=None; s.lin.append(c)
        elif t=='tr':
            s.p('| '+' | '.join(s.lin)+' |\n'); s.tn+=1
            if s.tn==1: s.p('|'+'---|'*len(s.lin)+'\n')
    def handle_data(s,d):
        if s.pre and not s.lang: s.p('\n'); s.lang=1; d=d.lstrip('\r\n')
        s.p(d.rstrip('\n') if s.pre else ('' if not d.strip() and '\n' in d else re.sub(r'\s+',' ',d)))
def limpa(x): # junta linhas em branco só fora dos blocos de código
    b=re.split(r'(```.*?\n```)',x,flags=re.S); return ''.join(y if i%2 else re.sub(r'\n{3,}','\n\n',y) for i,y in enumerate(b)).strip()
def md(x):
    h=H(); h.feed(x.replace('\r\n','\n')); return limpa(''.join(h.o))
def plano(x): return re.sub(r'[\W_]+','',html.unescape(x))
def confere(x):
    """True se nenhuma palavra se perdeu na conversão."""
    t=re.sub(r'(?m)^```\w*$','',md(x)); t=re.sub(r'\]\([^)]*\)','',t); t=re.sub(r'(?m)^\s*\d+\. ','',t)
    return re.sub(r'\d','',plano(re.sub(r'<[^>]+>','',x)))==re.sub(r'\d','',plano(t))
LINK=r'(?s)(?:&lt;|<)a href=(?:"|&quot;|&#0?34;)([^"&]*)[^>]*?(?:&gt;|>)(\1)(?:&lt;|<)/a(?:&gt;|>)' # link que a plataforma deixou dentro do comando; só quando o texto é o próprio endereço
def sem_copia(x):
    """Páginas da Asimov trazem cada código duas vezes: o original num <textarea> e uma cópia colorida. Fica só o original."""
    k=lambda y: re.sub(r'\s+','',html.unescape(re.sub(r'<[^>]+>','',y)))
    def troca(m):
        cod=re.sub(r'<[^>]+>','',m[1]).strip('\r\n')
        cod=re.sub(LINK,r'\2',cod); novo=f'<pre><code>{cod}</code></pre>'
        return novo+(m[2] if k(m[1])==k(m[3]) else m[2]+m[3])
    return re.sub(r'(?s)<pre[^>]*>\s*<textarea[^>]*>(.*?)</textarea>\s*</pre>((?:(?!<pre).){0,600}?)(<pre\b.*?</pre>)',troca,x)
