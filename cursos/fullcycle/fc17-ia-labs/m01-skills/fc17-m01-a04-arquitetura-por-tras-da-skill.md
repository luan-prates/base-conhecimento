---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "IA Labs"
modulo: "Skills"
aula: 4
titulo: "Arquitetura por trás da Skill"
duracao: "14:26"
status: transcrita
conteudo_id: 18269
video_id: "f0e9e039-3ff5-4730-993e-3087b22bd09c"
temas: []
---

# Arquitetura por trás da Skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [IA Labs](../fc17-ia-labs.md) › [Skills](fc17-m01-skills.md)

← [Frontmatter e progressive discloure](../m01-skills/fc17-m01-a03-frontmatter-e-progressive-discloure.md) · [Primeira skill](../m01-skills/fc17-m01-a05-primeira-skill.md) →

## Material complementar

### Material complementar


### Arquitetura de uma Skill 

---

#### 1. O que é uma Skill

Uma Skill é uma **pasta no sistema de arquivos** que empacota instruções, metadados e recursos opcionais (scripts, referências, templates). Ela não é uma função nem um código — é conhecimento procedural que o modelo carrega **sob demanda**, quando o contexto da conversa bate com o que ela se propõe a fazer.

A diferença para um prompt: o prompt é instrução pontual, de conversa. A Skill é reutilizável, vive no disco e é descoberta automaticamente.

##### Estrutura vista na aula

```
.claude/skills/
└── team-code-review/
    ├── SKILL.md          ← obrigatório (front matter + corpo)
    ├── reference/        ← contexto detalhado, lido sob demanda
    ├── scripts/          ← execução determinística via bash
    └── eval/             ← testes/validação da skill
```

O `SKILL.md` é o único arquivo obrigatório. As demais pastas existem por causa do **Progressive Disclosure** — e é isso que a próxima seção explica.

---

#### 2. Front Matter

Bloco YAML **sempre no topo** do `SKILL.md`. É o cartão de visitas da Skill.

```yaml
---
name: team-code-review
description: Executa code review padronizado do time. Use quando o usuário pedir code review, revisão de PR ou análise de diff.
---
```

##### Os dois campos obrigatórios

| Campo | Papel | Requisitos oficiais |
|---|---|---|
| `name` | Padrão de **identidade** | Máx. 64 caracteres; apenas minúsculas, números e hífens; sem tags XML; não pode conter as palavras reservadas "anthropic" ou "claude" |
| `description` | Padrão de **disparo** (classificador) | Não pode ser vazia; máx. 1024 caracteres; sem tags XML |

> **A `description` é o coração do roteamento.** Ela não é uma descrição decorativa — funciona como um **classificador**. É lendo essa frase que o modelo decide chamar ou não chamar a Skill. Por isso ela precisa conter **o que a Skill faz** *e* **quando usá-la**.

Vale reforçar um ponto dito na aula: o CLI (Claude Code) apenas dispara. **Quem toma a decisão é o modelo**, com base no Nível 1.

##### Propriedades opcionais (por padrão de intenção)

Todas opcionais — use apenas o que fizer sentido para a sua Skill.

**Padrão de invocação — quem/quando pode chamar**
- `disable-model-invocation` — impede o CLI de carregar a Skill automaticamente. Ela só roda via slash command (`/team-code-review`).

**Padrão de ferramenta — foco em segurança**
- `allowed-tools` — tools que o CLI pode usar sem pedir permissão.
- `disallowed-tools` — tools bloqueadas por padrão.

**Padrão de execução — modelo e forma de rodar**
- `model` — qual modelo executa a Skill.
- `effort` — nível de esforço de raciocínio durante a execução.
- `context` — roda a Skill num subagente isolado (uma espécie de *fork*), onde o corpo da Skill vira o prompt do subagente.

> A disponibilidade dessas propriedades opcionais varia conforme a superfície (Claude Code, API, Claude.ai). `name` e `description` são universais.

---

#### 3. Progressive Disclosure

Estratégia de revelar informação **em camadas**, carregando só o necessário a cada momento.

##### A analogia da livraria

1. Você olha a **capa** e a **contracapa** → faz sentido?
2. Se sim, abre e lê o **índice / introdução** → é mesmo isso?
3. Se sim, vai aos **capítulos específicos** → detalhe completo.

Você nunca leu o livro inteiro para descobrir se ele servia. A Skill funciona igual.

##### Por que isso é o coração de tudo

**Escala.** O custo permanente é apenas o Nível 1 (~100 tokens por Skill). Você pode ter dezenas de Skills instaladas sem penalidade de contexto. Níveis 2 e 3 só pesam quando a Skill é de fato usada.

---

#### 4. Os três níveis de carregamento

| Nível | Conteúdo | Quando carrega | Custo |
|---|---|---|---|
| **Nível 1 — Metadados** | `name` + `description` do front matter | Sempre, na inicialização | ~100 tokens por Skill |
| **Nível 2 — Instruções** | Corpo do `SKILL.md` (passo a passo, formato de saída) | Quando a task casa com a `description` | < 5k tokens |
| **Nível 3 — Recursos e código** | `reference/`, `scripts/`, schemas, templates | Conforme necessário, arquivo por arquivo | Efetivamente ilimitado |

##### Detalhe crítico do Nível 3

Quando o Claude executa `scripts/validate.py`, **o código do script nunca entra no contexto** — só a saída dele. Um script de 500 linhas custa o mesmo que o `"Validação aprovada"` que ele imprime.

É por isso que a boa prática é:
- **Corpo curto** (Nível 2) — só o fluxo de decisão.
- **Peso empurrado para `reference/`** (Nível 3) — lido só quando necessário.
- **Dados e análises determinísticas em `scripts/`** (Nível 3) — executados, não lidos.

> Nem toda Skill precisa dos três níveis. Nível 1 é certeza. Algumas param no Nível 2. A maioria das Skills úteis chega ao Nível 3, com pesos diferentes.

O raciocínio em níveis também serve como **método de design**: escreva o Nível 1, depois o Nível 2, depois o Nível 3.

---

#### 5. As fases de execução

Mapeamento das fases da anotação da aula sobre a arquitetura oficial.

##### FASE 0 — Startup / Indexação
Na inicialização, o Claude varre o sistema de arquivos e injeta o **Nível 1** (name + description) de cada Skill no system prompt. Ele sabe apenas que a Skill existe e para que serve.

##### FASE 1 — Roteamento / Decisão
Chega o prompt do usuário. O **modelo** compara o contexto com as `description` indexadas e decide: chamo ou não chamo?

Duas formas de disparo:
- **Slash command** — `/team-code-review` (explícito, determinístico)
- **Contexto** — "quero fazer um code review" → o modelo casa com a Skill (implícito, depende da qualidade da `description`)

##### FASE 2 — Carregar o corpo
Decidido o disparo, o Claude lê o `SKILL.md` **via bash** e traz o **Nível 2** para a janela de contexto: os steps, o fluxo, o padrão de saída esperado.

##### FASE 3 — Leitura condicional (Nível 3, opcional)
Se o corpo referencia `reference/PADROES.md` ou um schema, o Claude lê esses arquivos — **só os que a task exige**. Precisa apenas do schema de vendas? Só ele é carregado. O resto permanece no disco custando zero tokens.

##### FASE 4 — Scripts / Execução (Nível 3, opcional)
Se o corpo menciona um executável, o Claude roda via bash e recebe **apenas a saída**. Aqui entram as operações determinísticas: parsing, validação, cálculo, lint.

##### FASE 5 — Execução de fato da tarefa
Com instruções (Nível 2) + contexto adicional (Fase 3) + resultados determinísticos (Fase 4), o Claude entrega a resposta no formato padronizado que a Skill definiu.

---

#### 6. Os ciclos possíveis

As Fases 3 e 4 são **condicionais** — daí os três caminhos.

##### Ciclo A — Skill simples
```
0 → 1 → 2 → 5
```
O corpo do `SKILL.md` já contém tudo. Nada de referências, nada de scripts.
*Ex.: uma Skill de tom de voz para respostas de suporte.*

##### Ciclo B — Skill completa
```
0 → 1 → 2 → 3 → 4 → 5
```
Carrega contexto adicional **e** executa scripts. O caminho mais comum em Skills robustas.
*Ex.: `TeamCodeReview` — lê o guia de padrões do time (`reference/`), roda o script de diff/lint (`scripts/`), e só então redige o review.*

##### Ciclo C — Contexto sem execução
```
0 → 1 → 2 → 3 → 5
```
Precisa de mais contexto, mas nada determinístico a executar.
*Ex.: uma Skill de arquitetura que consulta `reference/ADRs.md` antes de opinar.*

> Não existe caminho que pule a Fase 2. E a Fase 4 sem a Fase 3 também é válida (script sem referência) — o diagrama da aula apenas destaca os três cenários mais frequentes.

---

#### 7. Exemplo oficial: skill de PDF

Rastreando o exemplo da documentação pelas fases:

| Fase | O que acontece |
|---|---|
| **0** | System prompt recebe: `PDF Processing — Extract text and tables from PDF files, fill forms, merge documents` |
| **1** | Usuário: *"Extraia o texto deste PDF e resuma-o"* → casa com a description |
| **2** | `bash: read pdf-skill/SKILL.md` → instruções no contexto |
| **3** | Claude avalia: preenchimento de formulário não é necessário → **`FORMS.md` não é lido** |
| **4** | *(pulada — não há script necessário aqui)* |
| **5** | Executa a extração e o resumo |

Ciclo resultante: **0 → 1 → 2 → 3 → 5** (a Fase 3 aqui é a decisão *de não ler*).

---

#### 8. Checklist de boas práticas

- [ ] `description` diz **o que faz** e **quando usar** — ela é o classificador
- [ ] `name` em minúsculas com hífens, sem "claude"/"anthropic", ≤ 64 chars
- [ ] Corpo do `SKILL.md` curto — abaixo de ~5k tokens
- [ ] Detalhe extenso empurrado para `reference/`
- [ ] Lógica determinística em `scripts/`, não no corpo
- [ ] Referências a arquivos explícitas no corpo (o Claude só lê o que for citado)
- [ ] Padrão de saída definido no corpo
- [ ] `allowed-tools` / `disallowed-tools` configurados se houver risco de segurança
- [ ] Testar o disparo por contexto, não só pelo slash command

---

#### 9. Segurança

Skills dão ao Claude **novas capacidades via instruções e código**. Isso as torna poderosas — e arriscadas se vierem de fonte desconhecida.

- **Use apenas Skills de fontes confiáveis**: criadas por você ou pela Anthropic.
- **Audite todos os arquivos**: `SKILL.md`, scripts, imagens, recursos. Procure chamadas de rede inesperadas ou acessos a arquivos fora do escopo declarado.
- **Fontes externas são risco especial**: Skills que buscam dados de URLs podem receber instruções maliciosas no conteúdo retornado.
- **Trate como instalar software.**

---

#### 10. Restrições por superfície

| | Claude Code | Claude API | Claude.ai |
|---|---|---|---|
| **Rede** | Acesso total | Sem acesso | Variável (config. do admin) |
| **Instalar pacotes** | Local (global desencorajado) | Não — só pré-instalados | Depende da config. |
| **Escopo** | Pessoal (`~/.claude/skills/`) ou projeto (`.claude/skills/`) | Todo o workspace | Individual por usuário |
| **Skills pré-construídas** | Não (só custom) | Sim | Sim |

> Skills **não sincronizam entre superfícies**. Uma Skill do Claude Code não aparece na API nem no Claude.ai.

## Transcrição

**[00:00]** Bom pessoal, então dando continuidade aqui, dessa vez eu decidi trazer para vocês uma skill já pronta, tá? Para que a gente consiga associar com uma realidade de fato, beleza? Então como vocês podem perceber, neste momento nós temos aqui uma skill de chamada Team Code Review. E aí eu tenho o meu arquivo skill.md e também tenho aquelas outras pastas que eu havia citado para vocês, que são... A parte de scripts, a parte de referências e também eu tenho aqui a parte de avaliação, para saber se realmente minha skill está funcionando da forma que eu quero ou não, perfeito? Mas abrindo aqui o nosso skill.md, eu queria mostrar alguns itens que são importantes para a gente entender também sobre...

**[00:46]** como funciona internamente a arquitetura dessa execução, da leitura da skill, perfeito? Primeira coisa que eu queria mostrar para vocês é em relação ao front matter. Lembra que eu falei que é o nosso YAML ali, no qual eu tenho alguns metadados, como, por exemplo, o nome da minha skill, description e allowed tools, perfeito? Posso também ter algumas outras informações aqui, como path, que eu vou dizer... aonde essa skill deve ou não rodar, dentre outras informações, tá? Mas o ponto que eu quero tocar aqui neste momento é falar um pouco de como é que vai funcionar essa questão da leitura, execução, decisão dessa execução por meio do Cloud Code, tá?

**[01:34]** Vou utilizar aqui o Cloud Code porque acaba sendo mais utilizado aí como base, perfeito? Então, a gente pode, galera, é... definir isso em três fases principais. Então, a gente tem aqui fase 0, fase 1, posteriormente vou colocar a fase 2 e a fase 3. Na verdade, acaba sendo quatro fases. Vou botar aqui logo. E o que acontece? Cada uma dessas fases vai ser responsável por uma coisa específica. É sobre isso que eu vou falar neste momento. Primeira parte. Fase zero. Aqui é a fase de startup. Ou seja, quando eu venho aqui e inicio o meu cloud. O que vai acontecer aqui?

**[02:21]** Ele vai fazer o processo de startup e vai executar um processo de indexação. Ou seja, isso vai acontecer uma vez todas as vezes que eu inicio uma nova sessão. Perfeito? Então, se... eu abro uma nova sessão, automaticamente ele já vem aqui e faz o processo de indexação e vê que, opa, eu tenho ali a presença de skills. Tanto que, se eu vim aqui nessa sessão, colocar uma barra Team Code Review, eu já consigo utilizar a minha skill, perfeito? Então, fase 0, fase da startup e fase da indexação, perfeito? Show! Agora, nós temos também a fase 1. E essa fase 1 é uma fase interessantíssima, que é a fase de roteamento e decisão. Aqui, o que vai acontecer?

**[03:13]** Lembrando o nosso front matter, que eu havia falado para vocês neste momento. Pois é, aqui eu tenho o name, eu tenho o description, E eu tenho diversos outros parâmetros que eu posso utilizar aqui, que logo mais a gente entra em aprofundamento acerca disso. Mas, neste momento... Na fase de roteamento barra decisão, vamos colocar assim, é o momento em que eu peço que o meu agente, no caso o Cloud Code, que aqui a gente vai chamar de Harness, que é o cara que vai encapsular toda a LLM, vai fazer o quê? Ao pedir alguma coisa, como por exemplo, revise... as minhas mudanças que estão em staged, ele vai fazer o quê?

**[04:03]** Ele vai pegar esse carinha aqui e vai começar a olhar a minha skill para ver se a descrição desta minha skill vai classificar para uma execução ou não. E o ponto que é importante aqui dizer que a decisão acaba sendo... do próprio modelo, a decisão de execução ou não. Por isso que é tão importante a gente ter esse processo, por exemplo, de EVOL, no qual a gente consegue fazer uma garantia de que, de fato, aquilo ali vai disparar na hora certa ou não vai disparar em horas erradas, tanto para um quanto para o outro. Então, por isso que a descrição aqui, ela literalmente é a feature classificadora.

**[04:53]** É ela que vai nos proporcionar o roteamento e essa decisão de, opa, vai ou não vai ser executado. E um ponto que é importante ser analisado é que aqui embaixo nós temos o nosso corpo, veja só. E quando isso acontece, automaticamente nós ainda não lemos o corpo, porque eu só fiz um pedido. Então, o que está acontecendo aqui no primeiro momento? Eu tenho a minha fase de startup e indexação, na qual eu tenho ali, O Harness Cloud Code varrendo toda a minha estrutura de projeto. Neste caso em específico, nessa primeira fase, ele vai varrer a parte das pastas .cloud e as informações aqui dentro. Posterior a isso, eu vou para a fase 1, que é a fase de roteamento e decisão.

**[05:47]** Neste momento, baseado na minha description, no meu front matter, ele vai fazer a decisão se executa ou não executa. E a partir disso, o que vai acontecer? Eu entro na minha fase 2. E essa minha fase 2 é a fase de carregar o corpo. Ou seja, carregar de fato as instruções da minha skill. Então, quando foi decidido... acionar aquela skill, o modelo vai emitir uma tool call. E esta tool call é uma tool call de leitura. E como que eu sei que ele vai emitir isso? Simples, pessoal. Lembrando o nosso front matter, voltando nele de novo, olha só, nós temos aqui o nosso allow tools.

**[06:35]** E aqui eu estou dizendo o seguinte, eu tenho read, eu tenho rep, eu tenho bash. Da mesma forma que na skill eu digo o que ela pode usar e quais são as tools que ela internamente vai poder usar, o meu Harness consegue utilizar essas tools para fazer a minha leitura do corpo e, de fato, fazer essa carga das instruções para, então, começar o processo de execução. E aí, quando acontece o meu processo de execução, Nós entramos na fase 3. Na verdade, Aqui acaba sendo... a fase 4, que é a parte da leitura, de fato, Só que é uma leitura de forma condicional.

**[07:26]** E essa leitura de forma condicional vai vir de encontro com o que nós escrevemos, com as instruções que foram passadas. Então, o que acontece? A cada read, uma tool é chamada e note... Que aqui eu tenho steps, por exemplo, nesta skill em específico, Eu tenho steps. Não que toda skill eu precise ter esse step, mas aqui o modelo vai ter essa decisão. Então, ele vai interpretar isso aqui, vai fazer o load do meu contexto, vai interpretar isso aqui, vai pegar as minhas chains que estão no staging. Nesse caso, Nesse projeto ainda nós não temos nada de staging. Depois, ele vai ler o step 2, o step 3, assim.

**[08:13]** E tem um ponto aqui que é muito importante, que o modelo, neste caso, ele está apto a decidir se ele vai, de fato, seguir tudo isso aqui ou não. E aí, novamente, nós entramos com o teste para garantir se realmente o resultado está sendo esperado ou não. Da mesma forma que a nossa skill aqui de referência, que é o... CodeReview, eu posso passar também links nos quais eu pego os meus arquivos de referência. E aí, o modelo vai decidir ou não se ele vai fazer o download no contexto, se ele vai ler e tudo mais. Então, step zero aqui, o que está acontecendo? Eu já deixo uma instrução que é requerido que ele faça a leitura e acesse a linha de referência, tema, convenção e leia esse arquivo também.

**[09:06]** E aí, depois, ele tem que vir aqui, desde que nós temos aqui algum tipo de alteração que afete input, autenticação, consultas ao banco de dados ou requests externas. Se isso acontecer, então eu tenho que vir aqui e ler. E o que tem aqui dentro? Basicamente, nós temos o quê? Convenções, neste caso, convenções de WASP e... Aqui, convenções do nosso time, como por exemplo, arquitetura, naming, errors, teste, como tudo vai funcionar a nível de projetos, convenções do nosso projeto. Então, veja bem que se a gente voltar aqui, a gente meio que consegue gerar um modelo mental, ou seja, eu indexo, eu tomo a decisão, eu carrego as informações como necessárias e a partir disso, eu capturo os resultados, faço as leituras e... crio as minhas condições. Se você reparar bem, bate muito com aquilo que nós estávamos falando lá das questões dos níveis, né? Ou seja, se a gente retorna aqui no nosso guia, deixa eu fechar esse cara rapidinho, a gente percebe que o nível 1, ele vai fazer o quê? Ele vai ler só a parte de front matter.

**[10:25]** Aqui, lá no nível 2, a gente tem o carregamento do corpo, né? Onde ele vai ler, ou seja... associando às fases. E, por fim, o nível 3, onde a gente consegue atingir referências. Scripts e tudo mais que pode acontecer aqui dentro. Só que, Até aqui, eu acho que está super claro, mas temos ainda a fase 4 e a fase 5. Eu dividi elas em situações um pouco diferentes. Na verdade, a gente pode até colocar a fase 3 aqui embaixo também. E aí eu vou completar com algumas informações que são bem importantes, Beleza? Por quê? Porque como eu disse, Na fase 3 nós temos ali uma leitura de forma condicional, ou seja, Ele vai buscar se existem referências e tudo mais e vai me trazer quando for necessário.

**[11:21]** Já quando nós estamos falando da fase 4, Basicamente, nós estamos nos referindo a scripts / execução. E aí, Retornando aqui na nossa skill, você pode perceber que já no step 1, Isso aqui é a nossa instrução, É o nosso corpo, tá? Na nossa instrução, então, A gente já tem primeiro as referências, Depois a gente pede para executar os scripts que estão aqui dentro da nossa skill de code review. Para quê? Para que eu colete as diferenças em stage, beleza? Então, Nesta fase aqui, ele vai fazer a execução desse meu script. E por fim, qual vai ser a fase 5? A execução de Fato da tarefa. Ou seja, Ele vai passar por todas essas etapas para me devolver lá Na fase 5 o resultado da tarefa que a skill está resolvendo.

**[12:22]** Então, para a gente finalizar, o que nós teríamos aqui em relação a ciclos? Para ficar fácil de ser entendido. Eu poderia ter, por exemplo, Uma skill que é muito mais simplificada, no caso, A minha pasta e o meu arquivo skill.md, Que funcionaria no seguinte ciclo. Quando eu digo ciclo aqui, São ciclos de fase. Então, vai lá na fase 0, Depois vai para a fase 1, Depois vai para a fase 2 e automaticamente eu teria a minha fase 5. Seria um dos ciclos. Poderia ter. Um outro tipo de skill. Que vai, fase 1, Fase 2, Faz a leitura. E vai para a fase 5. Poderia ter.

**[13:24]** Mais um aqui no meio, Que é o que está acontecendo nesta skill que nós estamos utilizando. De exemplo. Então, você repare que, A gente consegue, Criar diversas formas, Cenários e, consequentemente, habilidades para a gente tratar quando nós estamos falando de skill. É importante que a gente entenda essa arquitetura por trás para que a gente consiga entender realmente como ela vai funcionar. E, obviamente, estou usando aqui o harness do Cloud Code como referência, mas... O processo é muito similar em todos os outros. Entendido essa parte mais técnica, mais arquitetural, agora a gente vai partir para uma outra etapa que já é mais voltada para a criação de fato da skill.

---

← [Frontmatter e progressive discloure](../m01-skills/fc17-m01-a03-frontmatter-e-progressive-discloure.md) · [Primeira skill](../m01-skills/fc17-m01-a05-primeira-skill.md) →
