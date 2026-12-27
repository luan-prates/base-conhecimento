# Base de conhecimento

Segundo cérebro de conhecimento técnico: reúne os cursos por tema, com busca e fonte.

Comece pelo [índice por tema](INDICE.md).

- `temas/`: páginas geradas, com as aulas de todos os cursos sobre cada tema. Não edite.
- `notas/`: o que você escreve, uma página por tema. O programa cria o modelo e nunca sobrescreve.
- `config/`: os cursos, os temas e as grafias erradas das legendas ("cloud code" é Claude Code).
- [Comparativo entre os cursos](comparativo.md)
- [Plano e decisões](docs/plano.md)
- `cursos/`: as aulas de cada curso e as legendas originais (`_legendas-originais/`). Não edite as legendas. Os vídeos não entram no repositório.

## Buscar

    python3 cerebro.py buscar "circuit breaker"
    python3 cerebro.py buscar "agentes com memória" --curso unipds --n 15

Cada resultado traz a aula, o minuto e o arquivo. Tudo roda no computador, sem internet.

## Incluir outro curso

1. Deixe as aulas em Markdown numa pasta dentro de `cursos/`, com este cabeçalho em cada uma:
   `tipo: aula`, `curso`, `disciplina`, `modulo`, `titulo`, `duracao`, `status`.
   O texto vem em seções `## Transcrição`, `## Resumo…`, com parágrafos iniciados por `**[mm:ss]**`.
2. Acrescente o curso em `config/cursos.json`.
3. Rode `python3 cerebro.py indexar` (cerca de 10 segundos).

É material pago, para estudo pessoal: mantenha o repositório privado e não publique.
