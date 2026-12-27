"""Prova a rotina com um curso fictício de outra plataforma, em pasta temporária. python3 -m unittest discover testes"""
import json,os,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
B=Path(__file__).resolve().parent.parent
TXT=' '.join(['o circuit breaker abre o circuito depois de falhas seguidas e protege o servidor com retry e fallback de resiliencia']*12)
class Entrada(unittest.TestCase):
    def setUp(s):
        s.d=Path(tempfile.mkdtemp()); shutil.copytree(B/'config',s.d/'config')
        for f in('cerebro.py','entrada.py'): shutil.copy(B/f,s.d)
        for x in('notas','temas'): (s.d/x).mkdir()
        s.cur=[]; s.curso('um','Plataforma Um'); s.curso('dois','Plataforma Dois')
    def tearDown(s): shutil.rmtree(s.d)
    def curso(s,sig,origem,fim='00:09:50',status='transcrita'):
        P=s.d/'cursos'/sig; (P/'m1').mkdir(parents=True,exist_ok=True); (P/'_originais').mkdir(exist_ok=True); n=f'{sig}-a01'
        (P/'m1'/f'{n}.md').write_text(f'---\ntipo: aula\ncurso: "C {sig}"\ndisciplina: "Arquitetura"\nmodulo: "M1"\ntitulo: "Circuit breaker {sig}"\nduracao: "10:00"\nstatus: {status}\n---\n\n# T\n\n## Transcrição\n\n**[00:05]** {TXT}\n')
        o=P/'_originais'/f'{n}.vtt'; o.write_text(f'WEBVTT\n\n00:00:05.000 --> {fim}.000\n{TXT}\n')
        if sig not in[x['sigla'] for x in s.cur]: s.cur.append({'sigla':sig,'nome':f'C {sig}','origem':origem,'pasta':f'cursos/{sig}','indice':'i.md'}); (s.d/'config/cursos.json').write_text(json.dumps(s.cur))
        return o
    def run_(s,*a): return subprocess.run([sys.executable,'entrada.py',*a],cwd=s.d,capture_output=True,text=True)
    def test_entra_congela_busca_e_relaciona(s):
        for x in('um','dois'): r=s.run_('entrar',x); s.assertEqual(r.returncode,0,r.stdout+r.stderr)
        s.assertEqual(s.run_('verificar').returncode,0)
        s.assertEqual((s.d/'cursos/dois/_originais/dois-a01.vtt').stat().st_mode&0o222,0)
        rel=(s.d/'relacoes/dois.md').read_text(); s.assertIn('um: [Circuit breaker um]',rel)
        b=subprocess.run([sys.executable,'cerebro.py','buscar','circuit breaker'],cwd=s.d,capture_output=True,text=True).stdout; s.assertIn('[um]',b); s.assertIn('[dois]',b)
    def test_original_alterado_e_recusado(s):
        s.run_('entrar','um'); o=s.d/'cursos/um/_originais/um-a01.vtt'; man=(s.d/'manifestos/um.json').read_text(); os.chmod(o,0o644); o.write_text(o.read_text().replace('abre','fecha'))
        s.assertEqual(s.run_('verificar').returncode,1); r=s.run_('entrar','um'); s.assertNotEqual(r.returncode,0); s.assertIn('RECUSADO',r.stderr); s.assertEqual(man,(s.d/'manifestos/um.json').read_text())
    def test_original_sumido_e_recusado(s):
        s.run_('entrar','um'); P=s.d/'cursos/um'; (P/'_originais/um-a01.vtt').unlink(); s.assertEqual(s.run_('verificar').returncode,1); s.assertNotEqual(s.run_('entrar','um').returncode,0)
    def test_legenda_cortada_precisa_ser_marcada(s):
        s.curso('um','Plataforma Um',fim='00:03:00'); r=s.run_('entrar','um'); s.assertNotEqual(r.returncode,0); s.assertFalse((s.d/'manifestos').exists())
        s.curso('um','Plataforma Um',fim='00:03:00',status='parcial'); s.assertEqual(s.run_('entrar','um').returncode,0)
    def test_repetir_nao_muda_nada(s):
        s.run_('entrar','um'); m=(s.d/'manifestos/um.json').read_bytes(); s.assertEqual(s.run_('entrar','um').returncode,0); s.assertEqual(m,(s.d/'manifestos/um.json').read_bytes())
if __name__=='__main__': unittest.main()
