"""Prova a busca nos repositórios de código dos cursos, em pasta temporária."""
import json,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
B=Path(__file__).resolve().parent.parent
class Codigos(unittest.TestCase):
    def setUp(s):
        s.d=Path(tempfile.mkdtemp()); shutil.copytree(B/'config',s.d/'config'); shutil.copy(B/'cerebro.py',s.d); shutil.copy(B/'entrada.py',s.d)
        for x in('notas','temas'): (s.d/x).mkdir()
        P=s.d/'cursos/um/m1'; P.mkdir(parents=True)
        (P/'um-a01.md').write_text('---\ntipo: aula\ncurso: "C um"\ndisciplina: "Protocolos"\nmodulo: "M1"\ntitulo: "Aula de MCP"\nstatus: transcrita\n---\n\n## Transcrição\n\n**[00:05]** o mcp conecta ferramentas ao modelo\n')
        (s.d/'config/cursos.json').write_text(json.dumps([{'sigla':'um','nome':'C um','origem':'Um','pasta':'cursos/um','indice':'i.md'}]))
        (s.d/'config/codigos.json').write_text(json.dumps([{'sigla':'um-codigo','nome':'Códigos um','origem':'Um','pasta':'codigos/um','url':'x','mapa':{'modulo03':'Protocolos'}}]))
    def tearDown(s): shutil.rmtree(s.d)
    def arq(s,rel,txt): f=s.d/'codigos/um'/rel; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(txt)
    def run_(s,*a): return subprocess.run([sys.executable,'cerebro.py',*a],cwd=s.d,capture_output=True,text=True)
    def indexar(s): r=s.run_('indexar'); s.assertEqual(r.returncode,0,r.stdout+r.stderr); return r.stdout
    def test_busca_traz_aula_e_codigo_e_o_filtro_separa(s):
        s.arq('modulo03-mcp/README.md','# Servidor MCP em TypeScript\n\nExemplo de servidor mcp com stdio.\n\n## Como rodar\n\nnpm start\n'); s.indexar()
        t=s.run_('buscar','mcp').stdout; s.assertIn('[um] Aula de MCP',t); s.assertIn('[um-codigo] Servidor MCP em TypeScript — Protocolos',t)
        c=s.run_('buscar','mcp','--curso','um-codigo').stdout; s.assertNotIn('Aula de MCP',c); s.assertIn('Servidor MCP',c)
        s.assertNotIn('um-codigo',s.run_('buscar','mcp','--curso','um').stdout)
    def test_ignora_repetido_e_pasta_oculta(s):
        t='# Guia MCP\n\ntexto mcp\n'; s.arq('modulo03-mcp/a/README.md',t); s.arq('modulo03-mcp/b/README.md',t); s.arq('.claude/x.md','# Oculto mcp\n\nmcp\n'); s.arq('modulo03-mcp/node_modules/y.md','# Pacote mcp\n\nmcp\n'); s.indexar()
        r=s.run_('buscar','mcp','--curso','um-codigo').stdout; s.assertEqual(r.count('[um-codigo]'),1); s.assertNotIn('Oculto',r); s.assertNotIn('Pacote',r)
    def test_submodulo_nao_baixado_avisa_sem_quebrar_a_busca_de_aulas(s):
        s.assertIn('git submodule update --init',s.indexar()); s.assertIn('Aula de MCP',s.run_('buscar','mcp').stdout)
if __name__=='__main__': unittest.main()
