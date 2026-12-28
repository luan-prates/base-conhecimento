# Base de conhecimento

Segundo cérebro de conhecimento técnico: reúne os cursos por tema, com busca e fonte.

Comece pelo [índice por tema](INDICE.md).

- `temas/`: páginas geradas, com as aulas de todos os cursos sobre cada tema. Não edite.
- `notas/`: o que você escreve, uma página por tema. O programa cria o modelo e nunca sobrescreve.
- `relacoes/`: aulas parecidas entre os cursos, sugeridas automaticamente e ainda não revisadas.
- `manifestos/`: a assinatura (hash) de cada original.
- `config/`: os cursos, os temas e as grafias erradas das legendas ("cloud code" é Claude Code).
- [Comparativo entre os cursos](comparativo.md)
- [Plano e decisões](docs/plano.md)
- `cursos/`: as aulas de cada curso e as legendas originais (`_legendas-originais/`). Não edite as legendas. Os vídeos não entram no repositório.

## Buscar

    python3 cerebro.py buscar "circuit breaker"
    python3 cerebro.py buscar "agentes com memória" --curso unipds --n 15

Cada resultado traz a aula, o minuto e o arquivo. Tudo roda no computador, sem internet.

## Incluir outro curso

Vale para qualquer plataforma. Só a coleta muda de uma para outra.

1. Coloque o curso em `cursos/<plataforma>/<formação>/`:
   - uma página Markdown por aula, com `tipo: aula`, `curso`, `disciplina`, `modulo`, `titulo`, `duracao` e `status` (`transcrita`, `parcial`, `pendente` ou `material`);
   - o texto em `## Transcrição`, com parágrafos iniciados por `**[mm:ss]**`, e o resumo da plataforma, se houver, em outra seção `##`;
   - a legenda original em `_originais/`, com o mesmo nome da página da aula.
2. Acrescente o curso em `config/cursos.json`, com a `plataforma` a que ele pertence.
3. Rode `python3 entrada.py entrar <sigla>`. A rotina:
   - confere campos, originais faltando e legendas cortadas, e recusa a entrada se houver erro;
   - congela os originais e registra o hash em `manifestos/`;
   - atualiza a busca e os temas;
   - sugere em `relacoes/` as aulas parecidas dos outros cursos, para você revisar.

Para conferir se algum original mudou: `python3 entrada.py verificar`. Testes: `python3 -m unittest discover testes`.

É material pago, para estudo pessoal: mantenha o repositório privado e não publique.

## Códigos dos cursos

Os repositórios de código entram como submódulo em `codigos/` e são listados em `config/codigos.json`. Para baixar depois de clonar ou atualizar:

```bash
git submodule update --init
```

A busca mostra as aulas e, no fim, até 3 resultados dos códigos. Para ver só os códigos, use `--curso unipds-codigo`. São indexados os arquivos `.md`, sem pastas ocultas nem repetidos; os arquivos de código (`.ts`, `.py`) ainda não entram na busca.

## Páginas de conceito e sinônimos

- `conceitos/` guarda páginas que juntam o que os cursos dizem sobre um assunto. Só as com `estado: aprovado` aparecem na busca, antes das aulas, e no `INDICE.md`.
- `config/sinonimos.json` leva da palavra do dia a dia para o termo que as aulas usam ("monitorar" → "observabilidade"). Não cadastre o caminho contrário: o sinônimo passa a pesar mais que a palavra buscada e piora o resultado.
- `config/termos.json` é outra coisa: grafias erradas da transcrição do mesmo termo.
