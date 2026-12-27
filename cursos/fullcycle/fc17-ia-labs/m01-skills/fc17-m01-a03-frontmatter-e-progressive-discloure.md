---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "IA Labs"
modulo: "Skills"
aula: 3
titulo: "Frontmatter e progressive discloure"
duracao: "14:57"
status: transcrita
conteudo_id: 18268
video_id: "cc1ad7d1-b363-4ff3-a321-87a3a9a9a0a7"
temas: []
---

# Frontmatter e progressive discloure

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [IA Labs](../fc17-ia-labs.md) › [Skills](fc17-m01-skills.md)

← [O que é uma skill](../m01-skills/fc17-m01-a02-o-que-e-uma-skill.md) · [Arquitetura por trás da Skill](../m01-skills/fc17-m01-a04-arquitetura-por-tras-da-skill.md) →

## Material complementar

### Material complementar


### Anatomia de uma Skill

> Baseado na aula prática com a skill `TeamCodeReview`.

---

#### 1. O que é uma Skill na prática

Uma skill é, antes de tudo, **uma pasta com um arquivo de instruções**. Não é código, não é função — é texto estruturado que orienta o modelo.

##### Estrutura de pastas

```
.claude/
└── skills/
    └── team-code-review/
        ├── SKILL.md          ← arquivo de instrução (obrigatório)
        ├── scripts/          ← execuções determinísticas
        ├── reference/        ← contexto adicional sob demanda
        └── eval/             ← testes da skill
```

O `SKILL.md` é o coração. Ele se divide em duas partes:

| Parte | O que é |
|---|---|
| **Front matter** | Bloco YAML no topo, com propriedades |
| **Corpo** | Instruções em Markdown, logo abaixo do front matter |

##### Skills executam comandos

Apesar de não serem código, skills **podem executar comandos**. A `TeamCodeReview` usa Bash, mas nada impede Node, Java ou qualquer coisa que rode no terminal e faça sentido no contexto da skill.

---

#### 2. Front Matter

Bloco no estilo YAML, **sempre no topo** do `SKILL.md`.

```yaml
---
name: team-code-review
description: Executa code review padronizado em pull requests, verificando padrões de código, cobertura de testes e convenções do time. Use quando o usuário pedir revisão de código, code review ou análise de PR.
allowed-tools: Bash, Read, Grep
disable-model-invocation: false
model: sonnet
---
```

##### Os padrões do front matter

O front matter serve para identificar padrões. **A maioria das propriedades é opcional** — mas cada grupo resolve um problema:

**a) Padrão de identidade e disparo** — `name` e `description`
: Os dois únicos **obrigatórios**. Definem quem é a skill e quando ela roda.

**b) Padrão de invocação** — quem/quando pode chamar
: `disable-model-invocation` impede o CLI de carregar a skill sozinha. Com ela ativa, a skill só roda via slash command (`/team-code-review`).

**c) Padrão de ferramenta (foco em segurança)**
: `allowed-tools` — tools que o CLI pode usar **sem pedir permissão**
: `disallowed-tools` — o inverso; tools bloqueadas por padrão

**d) Padrão de execução**
: `model` — qual modelo executa a skill
: `effort` — nível de esforço de raciocínio durante a execução
: `context` — cria um "fork": a skill roda em subagente isolado e o corpo vira o prompt desse subagente

> Todos esses itens dependem do que você quer fazer. O que **sempre** precisa existir: `name` e `description`.

---

#### 3. A `description` é um classificador

Este é o ponto mais importante da aula.

A `description` **não é uma descrição simples**. Ela funciona como um **classificador**: é o texto que o modelo lê para decidir se dispara ou não a skill.

##### As duas formas de executar uma skill

| Forma | Como funciona |
|---|---|
| **Slash command** | Você digita `/team-code-review` — disparo explícito |
| **Contexto** | Você escreve "quero fazer um code review" e o modelo **interpreta**, encontra a skill que bate com o contexto e dispara |

Na segunda forma, tudo depende da `description`. Se ela estiver mal escrita, o disparo não acontece — ou acontece na hora errada.

> **Detalhe importante:** quem toma a decisão é o **modelo**, não o CLI. O Claude Code apenas dispara. A decisão é do modelo, seja ele qual for.

##### Checklist para escrever uma boa description

- [ ] Diz **o que a skill faz**
- [ ] Diz **quando usar** (gatilhos, palavras-chave, situações)
- [ ] Usa os termos que o usuário realmente escreveria
- [ ] Evita ambiguidade com outras skills instaladas

---

#### 4. Progressive Disclosure

Estratégia que **revela informação em camadas**, carregando apenas o necessário a cada momento.

##### A analogia da livraria

Você quer comprar um livro:

1. **Capa** → primeira leitura, decide se faz sentido
2. **Contracapa / prefácio** → resumo, índice, introdução — ainda faz sentido?
3. **Capítulos específicos** → só agora você lê os detalhes completos

A skill funciona exatamente assim.

##### Por que isso é o coração das skills

**Porque dá escala.** Você pode ter dezenas de skills instaladas, porque o custo permanente é apenas o Nível 1. Os níveis 2 e 3 só pesam quando a skill é de fato utilizada.

---

#### 5. Os três níveis

```
NÍVEL 1  ─── name + description
             metadados, SEMPRE carregados
             custo permanente, mínimo
                    │
                    ▼  (task casa com a description)
NÍVEL 2  ─── corpo da skill
             instruções, passo a passo
             lido só quando há match
                    │
                    ▼  (o corpo decide que precisa de mais)
NÍVEL 3  ─── reference/ + scripts/
             contexto extra e execução determinística
             carregado sob demanda
```

##### Nível 1 — Metadados

`name` + `description`. **Sempre carregados.** É aqui que, a partir do contexto do prompt, se decide: "preciso chamar essa skill ou não?"

##### Nível 2 — Corpo

As instruções que devem ser executadas. O passo a passo. **Lido só quando a task casa com a description** — e há um custo de token associado a essa leitura.

##### Nível 3 — Reference e Scripts

Após ler o corpo, a skill toma decisões que podem ser:

- **Carregar mais contexto** → pasta `reference/`
- **Executar um comando/script** → pasta `scripts/`

É aqui que a skill realmente ganha contexto e resolve o problema.

> **Nem toda skill passa por todos os níveis.** O Nível 1 é certeza. Algumas param no Nível 2. A maioria chega ao Nível 3 — com pesos diferentes: muita ou pouca informação, depende do caso.

---

#### 6. Boas práticas derivadas dos níveis

| Prática | Motivo |
|---|---|
| **Corpo curto** | O Nível 2 é lido inteiro; enxugue |
| **Empurre o peso para `reference/`** | Vira Nível 3, carregado só se necessário |
| **Dados e análises determinísticas em `scripts/`** | Precisão maior que instrução em texto |
| **Capriche na `description`** | A decisão de disparo acontece sobre textos curtos do Nível 1 |

**A precisão de disparo vem daqui:** a decisão acontece sobre os textos curtos do Nível 1. Uma boa description é o que separa um disparo correto de um incorreto.

---

#### 7. Progressive Disclosure como método de design

Além de ser um mecanismo de carregamento, o Progressive Disclosure serve como **modelo mental para projetar a skill**:

1. Comece pelo **Nível 1** — defina identidade e gatilho
2. Suba para o **Nível 2** — escreva o corpo, o passo a passo
3. Chegue ao **Nível 3** — externalize referências e scripts

Primeiro isso, depois aquilo. O design segue a mesma progressão do carregamento.

## Transcrição

**[00:00]** Show de bola, galera! Então, vamos lá! Falando agora um pouquinho mais sobre a skill de fato e como é uma skill na prática, tá? Conforme eu disse pra vocês, a gente apresentou ali o que é uma skill e agora eu trouxe pra vocês uma pequena skill, tá? De Code Review, e aí a gente vai entender na prática como ela funciona. Primeiro ponto, nós temos aqui um ponto cloud / skills, são pastas, tá? / o nome da nossa skill, TeamCodeReview. Depois disso, eu sempre terei um arquivo que se chama skill.md. Aqui é o nosso arquivo de instrução, que é de fato a nossa skill. Se vocês repararem bem, ao acessar o nosso skill.md, nós temos algo aqui em cima, logo de cara, e depois a gente tem o que a gente chama de corpo, que é o corpo da nossa skill. O que é este arquivo aqui?

**[00:54]** Este arquivo nada mais é... Que é o nosso front matter, que nós vamos entender daqui a pouco o que ele faz, tá? Logo depois disso, a gente tem o corpo da nossa skill, que são basicamente instruções. E aí, eu vou abrir aqui em preview para ficar até mais fácil da gente visualizar o conteúdo do nosso Markdown, tá? Então, aqui eu tenho o mesmo nome, que é o nome da pasta. Temos o mesmo nome aqui em cima nas propriedades. Eu tenho que ter esse nome aqui também. E seria o meu início do corpo. E após isso, a gente tem uma série de instruções. Note que essa skill, inclusive, o que ela está fazendo aqui? Ela está utilizando comandos Bash. Então, apesar dela não ser um código, uma função, eu disse pra vocês que uma skill pode executar comandos.

**[01:47]** E um dos comandos que ela vai executar é o Bash. Porém, nada impediria a gente de executar comandos Node, Java, qualquer coisa que faça sentido ali no contexto da skill, que rode dentro de um terminal, por exemplo. A gente conseguiria trabalhar aqui sem nenhum tipo de problema, tá? Depois a gente tem os meus steps bem definidos, tá? E aí eu tenho aqui basicamente a padronização do que eu espero de saída, certo? Repare que nessa skill, a gente tem também a presença de algumas outras pastas, né? Isso também a gente vai entender logo mais, porém, de forma bem rápida, nós temos aqui a presença de um script, a gente tem a presença de um arquivo que se chama reference, e a gente tem a presença de um arquivo que se chama eval, ok? E galera, para a gente entender o que são essas pastas, porque elas fazem parte de uma skill, eu vou voltar aqui no nosso Scale Draw, porque agora a gente precisa primeiro entender...

**[02:44]** O que é esse arquivo aqui para depois, como base, nós entendermos as pastas? Primeira coisa, referente ao front matter. Esse arquivo, basicamente, vai ser um bloco que está sempre no topo da sua skill, como a gente percebe aqui. E ele é um bloco no estilo YAML, com determinadas propriedades. A questão que vocês têm que entender aqui é Que grande parte dessas propriedades são opcionais. Porém... Existem duas propriedades que são extremamente importantes, tá? Porque elas vão nos guiar, inclusive, para a execução ou não dessa skill. Que é, primeiro, o name. E logo depois disso, nós temos a description. Então, de forma geral, o que é o front matter?

**[03:31]** Front matter nada mais é que este conjunto de propriedades que aparecem num bloco YAML e estão sempre no topo da skill, tá? E que vai nos servir... para a identificação de alguns padrões, como por exemplo, padrão de identidade e de disparo, que são através do name e da minha description. Outras coisas que a gente pode detectar padrão, quando ou onde a gente pode invocar. Existem algumas propriedades, como por exemplo, uma que se chama DisableModelInvocation, que vai fazer o quê? Vai impedir o seu CLI, no meu caso aqui, o Cloud Code, de carregar a skill sozinha. Ela só vai rodar quando você digitar o slash command team code reveal.

**[04:23]** Além dos dois padrões que eu falei com vocês, que é o padrão de identificação e disparo, e depois, quem pode invocar, nós temos também um padrão de ferramenta. Então, eu vou colocando aqui algumas informações e... que a gente pode utilizar, lembrando que grande parte dessas que eu estou passando para vocês são opcionais. Então, quando a gente chega no padrão de ferramenta, e aqui o foco é muito mais voltado na segurança, nós temos a presença de um cara que se chama Allowed Tools, por exemplo, que é uma propriedade que vai dizer quais são as tools que o seu CLI pode utilizar sem pedir permissão. Da mesma forma que eu tenho o Allowed Tools, eu tenho o Disallowed Tools, e aí, a gente segue o mesmo padrão daqui de cima. Então, eu poderia colocar quais são as tools presentes ali que eu quero habilitar ou desabilitar por padrão.

**[05:31]** Outra coisa importantíssima, que é um outro padrão, é a parte de execução. Qual é o modelo e qual é a forma de execução. Então, eu posso ter propriedades que se chamam model, posso ter o effort, que é a eficiência, ou seja, o nível de esforço de raciocínio enquanto a skill vai rodar, também posso ter um context, que é o quê? Meio que um fork para que a skill consiga rodar ali num subagente isolado e o corpo da skill vira o prompt do subagente. Mas, novamente, como eu sempre falo, todos esses itens aqui vão depender daquilo que você quer fazer. Por padrão, e o que vocês têm que ter noção e ter em mente é o name e a description.

**[06:21]** São itens obrigatórios. Aqui, esses caras, a gente precisa trabalhar muito bem eles, principalmente a description. E por quê? Porque a description é essencial para a produção de qualquer skill. Explico o porquê. Esse cara, basicamente, vai descrever o que a skill faz. Mas não é apenas uma descrição simples. Na verdade, vai servir como um classificador. Tudo que a gente escreve aqui, eu vou utilizar isso como um classificador. Para quê? Para que o Cloud consiga interpretar isso e saber quando executar a skill ou não. Para quem não sabe, uma skill pode ser executada de duas formas. Já apresento essas formas para vocês neste momento. Vou abrir aqui o meu Cloud Code.

**[07:10]** E a primeira forma é através do nosso slash command. Então, eu tenho aqui o barra e eu tenho a presença de várias skills e comandos que eu posso utilizar. A outra é através de contexto. Então, por exemplo, eu quero fazer um code review. O que vai acontecer aqui? LLM vai tender a interpretar. Code Review, vai encontrar uma skill que bata com esse mesmo contexto de Code Review, no nosso caso aqui é a Team Code Review, tá? E para que ela consiga encontrar isso, a nossa description tem que estar muito bem feita, tá? Por quê? Porque ela é o nosso classificador. Ela é quem vai editar se o Cloud vai chamar ou não. Na verdade, nem é o Cloud, né? O Cloud só vai disparar. O modelo vai tomar essa decisão efetivamente, independente qual seja o modelo que você esteja utilizando. Então, por isso, eu gosto sempre de falar que esses dois carinhas são obrigatórios e a gente tem que ter um carinho no momento de escrever esses caras aqui.

**[08:10]** Obviamente, durante o andar das aulas, a gente vai ter alguns padrões e tudo mais que... a gente consegue implementar aqui para garantir que a gente faça aqui da melhor maneira, né? Os famosos best practice, ok? Vendida essa parte, então, do front matter, a gente tem que voltar aqui para a gente finalizar sobre um cara que se chama progressive disclosure, tá? Esse cara também é extremamente importante porque, através dele... Mas principalmente através dos níveis que a gente consegue atingir devido ao uso do Progressive Disclosure, a gente vai fazer com que a skill se torne cada vez mais capacitada e impactante mesmo a nível de resultado, tá? Então, o que é esse cara que se chama Progressive Disclosure? Nada mais é que uma estratégia que vai revelar as informações a nível de camadas, tá? E o ponto principal é que só carrega -se o necessário a cada momento.

**[09:05]** Se eu pudesse fazer uma analogia bem rápida aqui, pensa que você está dentro de uma biblioteca ou de uma livraria e você quer comprar um determinado livro. O Progressive Disclosure basicamente vai te revelar informações em camadas. Então, você pega o seu livro e a primeira coisa que você lê num livro quando você está buscando algo é o quê? A capa. E logo atrás você vira o livro para ver ali o prefácio, para ver um pequeno resumo daquilo que você está buscando. Primeiro, analisa. Faz sentido ou não faz sentido? Se fizer, o que você faz? Você abre o livro e continua lendo um pouco mais sobre os índices, a introdução, para ver se realmente aquilo ali que você está buscando faz sentido ou não. Se fez, você vai para um próximo nível, que é o que? Você vai começar a ler o livro, vai focar em detalhes específicos que se encontram Dentro de capítulos específicos e aí Sim, a gente consegue ter as informações completas De forma muito detalhada daquele livro.

**[10:05]** A skill vai funcionar exatamente desta forma. E por que isso aqui a gente considera o coração de tudo acerca de skill? Porque ela vai te dar escala. Então, eu consigo ter dezenas de skills instaladas porque o meu custo permanente é só o nível 1. E a gente vai entender o que é esse nível 1. E somente quando eu preciso de mais detalhes, fazendo analogia ali com o livro, é que eu vou ter acesso ao nível 2 e 3. E aí, esses níveis 2 e 3, eles só vão passar a pesar de fato quando a skill for realmente utilizada. Então... De forma geral, existe até algumas boas práticas, já que a gente já tem a tendência de começar a utilizar, que é o quê? Toda boa prática, ela vem dos níveis de skill, ou seja, o corpo curto, o que é o corpo?

**[10:53]** Basicamente, é essa parte aqui, logo abaixo do front matter, tá? Depois, eu vou empurrar todo o peso para dentro daquela pastinha referência, e aí, por isso que existe aquela... a pasta de referência, para assim eu começar a utilizar o nível 3. E quando eu tenho dados ou análises determinísticas, a gente vai imputar essas informações dentro de scripts. Por isso que existe aquela pastinha lá chamada scripts. Dessa forma, eu consigo garantir uma precisão de disparo. E por que isso? Porque a decisão vai acontecer sobre os textos, curtos que estão lá dentro do nível 1. Então, uma boa descrição, aquilo que a gente já havia conversado, é o que vai separar da forma que foi disparado, se foi de uma forma correta ou não. E aí, o que é essa questão de níveis?

**[11:48]** Porque até agora a gente entrou ali em dois pontos, que é o front matter e o progressive disclosure. E aí a gente começou a falar muito sobre esses níveis. Basicamente, pessoal... Nós temos três níveis para se trabalhar com uma skill. O nível 1, basicamente, é o nome mais a descrição. Então, quando a gente gera uma pasta, gera o arquivo skill.md, por padrão, eu disse para vocês o quê? Que ele deve, obrigatoriamente, inclusive, deixa eu até retirar isso aqui, ele deve, obrigatoriamente, ter o name e o description muito bem desenvolvidos. Por quê? Porque aqui a gente já chega no nível 1. E esse nível 1... são os metadados, porque eles são sempre carregados. Aqui, que a partir do contexto ali que eu estou passando no prompt, é que vai ser tomada a decisão de, opa, tenho que chamar essa skill ou, provavelmente, não preciso chamar essa skill, tá?

**[12:43]** Outra coisa importante é quando a gente passa para o nível 2, porque aqui, ao ser identificado, que realmente faz sentido, usar e executar essa skill, o que vai acontecer? Eu vou ter a presença do meu corpo, que nada mais é que as instruções que ele deve executar. Então, aqui eu vou ter o passo a passo daquilo que deve ser executado. O nível 2 vai ser lido só quando a task casa com a description. E aqui tem mais ou menos um cálculo de token que pode ser gasto nesse processo. Por fim, dado a leitura... do nosso nível 2, que é o corpo da skill, ela vai ter decisões a serem tomadas. E essas decisões podem ser download em mais contexto, através das minhas pastas de referência, executar um comando, um script, através da minha parte de scripts.

**[13:38]** E é aqui que eu vou realmente começar a trabalhar com a minha skill para dar bastante contexto e resolver o problema que eu desejo. Então, se você reparar bem, tudo acontece... de maneira progressiva mesmo, né? A gente começa aqui no nível 1, depois vai para o nível 2 e chega até o nível 3. Inclusive, a gente pode utilizar essa mesma ideia de design para que a gente consiga estruturar as nossas skills. Então, a gente começa ali do nível 1, depois... Faz o nível 2, que é o corpo, depois chega no nível 3. Óbvio, nem toda skill vai ter a necessidade de passar por todos os níveis. Algumas vão parar no nível 2, né? O nível 1, é certeza que vai ter. Mas algumas podem parar no nível 2 e outras, grande maioria, vai chegar com um peso maior no nível 3, tá?

**[14:26]** E também com pesos diferentes, né? A gente pode ter muitas informações no nível 3, pode ter poucas informações e assim por diante. Então... O Progressive Disclosure basicamente vai conseguir fazer esse carregamento por etapa, mas também vai nos ajudar, de certa forma, a fazer o design da nossa solução se a gente utilizar um pensamento de níveis. Primeiro eu faço isso, aí eu subo para o nível 1, depois eu faço isso, subo para o nível 2 e assim por diante até chegar ao nível 3. Beleza, pessoal?

---

← [O que é uma skill](../m01-skills/fc17-m01-a02-o-que-e-uma-skill.md) · [Arquitetura por trás da Skill](../m01-skills/fc17-m01-a04-arquitetura-por-tras-da-skill.md) →
