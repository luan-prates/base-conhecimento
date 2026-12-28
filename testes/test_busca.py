"""Prova sinônimos, a confusão entre "AI" e "aí" e as páginas de conceito, em pasta temporária."""
import json,shutil,subprocess,sys,tempfile,unicodedata,unittest
from pathlib import Path
B=Path(__file__).resolve().parent.parent
class Busca(unittest.TestCase):
    def setUp(s):
        s.d=Path(tempfile.mkdtemp()); shutil.copytree(B/'config',s.d/'config'); shutil.copy(B/'cerebro.py',s.d)
        for x in('notas','temas','conceitos'): (s.d/x).mkdir()
        (s.d/'config/codigos.json').write_text('[]'); (s.d/'config/cursos.json').write_text(json.dumps([{'sigla':'um','nome':'C um','origem':'Um','pasta':'cursos/um','indice':'i.md'}]))
        (s.d/'cursos/um').mkdir(parents=True)
    def tearDown(s): shutil.rmtree(s.d)
    def aula(s,n,tit,txt): (s.d/f'cursos/um/{n}.md').write_text(f'---\ntipo: aula\ncurso: "C um"\ndisciplina: "Geral"\nmodulo: "M1"\ntitulo: "{tit}"\nstatus: transcrita\n---\n\n## Transcrição\n\n**[00:05]** {txt}\n')
    def conceito(s,estado): (s.d/'conceitos/obs.md').write_text(f'---\ntipo: conceito\nconceito: "Observabilidade de agentes"\nestado: {estado}\n---\n\n# Observabilidade de agentes\n\n## Em uma frase\n\nReconstruir o que o agente fez.\n\n## Limites\n\nOrçamento e langfuse. [x](../cursos/kubernetes.md)\n')
    def run_(s,*a): r=subprocess.run([sys.executable,'cerebro.py',*a],cwd=s.d,capture_output=True,text=True); s.assertEqual(r.returncode,0,r.stderr); return r.stdout
    def test_ai_nao_casa_com_o_adverbio(s):
        s.aula('a','Conversa','e aí pessoal, aí a gente vai, aí termina'); s.aula('b','Conversa dois',unicodedata.normalize('NFD','e aí a gente continua')); s.aula('c','Sistema','uma plataforma de AI moderna'); s.run_('indexar')
        r=s.run_('buscar','AI'); s.assertIn('Sistema',r); s.assertNotIn('Conversa',r)
    def test_trecho_mostrado_continua_igual(s):
        s.aula('a','Conversa','e aí o langfuse mostra'); s.run_('indexar'); r=s.run_('buscar','langfuse'); s.assertIn('e aí o **langfuse** mostra',r); s.assertNotIn('\u00ad',r)
    def test_sinonimo_encontra_a_aula(s):
        s.aula('a','Painéis','observabilidade em producao'); s.aula('b','Base','arquitetura ai first'); s.run_('indexar')
        s.assertIn('Painéis',s.run_('buscar','como monitorar')); s.assertIn('Base',s.run_('buscar','sistema AI native'))
    def test_termo_das_aulas_nao_e_alterado_pelos_sinonimos(s):
        r=subprocess.run([sys.executable,'-c','import cerebro as C; print(C.consulta("observabilidade de agentes com IA"))'],cwd=s.d,capture_output=True,text=True).stdout
        s.assertEqual(r.strip(),"[['observabilidade'], ['agentes'], ['ia']]")
    def test_conceito_aprovado_vem_primeiro(s):
        s.aula('a','Observabilidade de agentes','observabilidade de agentes'); s.conceito('aprovado'); s.run_('indexar')
        for q in('observabilidade','como monitorar agentes em outra coisa qualquer','agentes langfuse','monitorar um agente em producao'): s.assertTrue(s.run_('buscar',q).startswith('1. [conceito] Observabilidade de agentes'),q)
        s.assertIn('conceitos/obs.md',(s.d/'INDICE.md').read_text())
    def test_conceito_nao_aparece_fora_do_assunto_nem_em_rascunho(s):
        s.aula('a','Aula','langfuse kubernetes limites observabilidade'); s.conceito('aprovado'); s.run_('indexar')
        for q in('kubernetes','limites','langfuse'): s.assertNotIn('[conceito]',s.run_('buscar',q),q)
        s.assertNotIn('[conceito]',s.run_('buscar','observabilidade','--curso','um'))
        s.conceito('rascunho'); s.run_('indexar'); s.assertNotIn('[conceito]',s.run_('buscar','observabilidade')); s.assertNotIn('obs.md',(s.d/'INDICE.md').read_text())
if __name__=='__main__': unittest.main()
