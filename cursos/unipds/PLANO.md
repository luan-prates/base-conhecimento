# Plano da ferramenta de estudo

## Estrutura

`00-curso.md` → disciplina → módulo → aula, com links relativos nos dois sentidos. Cada aula também aponta para a anterior e a próxima. Os nomes dos arquivos são únicos, para o grafo ficar legível no Obsidian ou em ferramenta parecida.

- `dNN-disciplina/`: índice da disciplina e uma pasta por módulo
- `mNN/`, `bNN-.../` ou `podcast/`: índice do módulo e as aulas
- `_legendas-originais/`: arquivos VTT, para gerar tudo de novo sem baixar outra vez

Cada aula traz no cabeçalho disciplina, módulo, duração, status e uma lista `temas`, ainda vazia.

## Etapas

1. [x] Mapear disciplinas, módulos e aulas
2. [x] Baixar as legendas e gerar os Markdown com índices
3. [ ] Fechar as legendas: 3 aulas de DevOps com Whisper (lista em [00-curso.md](00-curso.md)) e correção de termos técnicos
4. [ ] Baixar os vídeos, depois que as legendas estiverem fechadas
5. [ ] Definir os temas e preencher `temas` em cada aula
6. [ ] Criar uma página por tema, ligando aulas de disciplinas diferentes
7. [ ] Recursos de estudo: busca, resumos, perguntas e revisão
8. [ ] Acrescentar as disciplinas bloqueadas: Foresight Estratégico (02/01/2027) e Ecossistema De Inovação (26/01/2027)

## Vídeos

`python3 _ferramentas/baixar_videos.py` salva em `_videos/`, com as mesmas pastas e nomes das aulas. Pode ser interrompido com Ctrl+C e rodado de novo: pula os prontos e retoma o que parou.

- `--altura 360|480|720|1080` (padrão: 480)
- `--disciplina d04` baixa só uma disciplina
- `--listar` mostra o que falta

Tamanho estimado do curso: 360p 14 GB, 480p 21 GB, 720p 41 GB, 1080p 84 GB.

## Observações

- As legendas vêm da plataforma e podem ter erros em termos técnicos e nomes próprios.
- Avaliações e PDFs ficaram de fora.
- Material da Anhanguera, para estudo pessoal: não publicar.

Para gerar tudo de novo, dentro desta pasta: `python3 _ferramentas/gerar.py _ferramentas .` (sobrescreve as páginas de curso, disciplina, módulo e aula).
