---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 4
titulo: "Adaptando as decisões técnicas existentes para o novo formato"
duracao: "11:47"
status: transcrita
conteudo_id: 17942
video_id: "a309cab6-0e10-498b-8621-a78e35bfaa84"
temas: []
---

# Adaptando as decisões técnicas existentes para o novo formato

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Entendendo workflow de desenvolvimento expandido](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a03-entendendo-workflow-de-desenvolvimento-expandido.md) · [Adaptando as fases implementadas para o novo formato](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a05-adaptando-as-fases-implementadas-para-o-novo.md) →

## Resumo da plataforma

### Normalização da estrutura de fases
O workflow expandido depende de uma convenção estável de arquivos e pastas para localizar contexto e progresso sem ambiguidade. Por isso, cada fase passa a ter sua própria pasta com arquivos como `context.md` e `progress.md`, substituindo variações anteriores de nomenclatura. Essa normalização reduz atrito operacional e permite que as próximas etapas do processo apontem sempre para a mesma estrutura.

### Convivência entre skills antigas e novas
A expansão do workflow não exige remover as skills anteriores. `Implement Phase` e `Plan Phase` continuam válidas, enquanto novas skills e a pasta de `Agents` passam a coexistir no mesmo repositório. Isso preserva compatibilidade com o fluxo já existente e prepara o terreno para subagents e execução paralela, tema que será explorado depois.

### Front matter nas decisões técnicas
As decisões técnicas passam a incluir um front matter padronizado no topo do arquivo. Esse bloco adiciona metadados como `scope_type`, status, data, `scope_description` e subprojetos afetados, transformando o documento em algo mais pesquisável e indexável. Retomando o uso de Markdown estruturado já presente no workflow, aqui ele deixa de ser apenas documentação e passa a orientar busca, filtragem e implementação assistida por IA.

### Classificação de escopo da decisão
Uma decisão técnica não pode mais ser tratada apenas como “do projeto” de forma genérica. Ela precisa declarar se é `repo-wide`, de back-end, de front-end ou `cross-layer`, porque essa informação altera diretamente a forma como a implementação será planejada. Quando um erro é produzido no back-end e consumido no front-end, por exemplo, a decisão é `cross-layer`, já que afeta mais de uma camada do sistema.

### Relação entre decisão técnica e planejamento do projeto
O campo de `capability` conecta cada decisão técnica a requisitos ou linhas do `project plan`. Essa ligação permite verificar se uma decisão cobre uma necessidade real do projeto e ajuda a identificar lacunas de cobertura. Em vez de manter decisões soltas, o workflow passa a tratá-las como artefatos rastreáveis em relação ao planejamento.

### Evolução da skill de research
A skill de `research`, já introduzida anteriormente, agora gera decisões técnicas com mais estrutura por causa da expansão para front-end e múltiplos subprojetos. Os novos campos incluem `Capability Gate`, escopo explícito, front matter padronizado e seção de subprojetos. Isso melhora a qualidade do diagnóstico antes da implementação e evita que a IA trate como local uma decisão que, na prática, afeta o repositório inteiro ou mais de uma camada.

### Adaptação de documentos existentes
A migração para o novo formato exige inventariar os arquivos antigos, rastrear diferenças em relação ao formato atual e aplicar renomeações sem quebrar referências externas. No caso descrito, havia 14 decisões técnicas distribuídas entre as fases 1 e 2, todas precisando de adaptação. O ponto importante não é apenas reformatar, mas preservar continuidade operacional enquanto os artefatos passam a obedecer à nova convenção.

### Front matter como índice pesquisável
O front matter funciona como um índice semântico para busca e automação. Como o workflow vai usar consultas com `grep` e outras estratégias para economizar janela de contexto, metadados no topo do arquivo tornam a recuperação de informação mais barata e precisa. Isso é especialmente útil quando o projeto cresce e a IA precisa localizar apenas o subconjunto relevante de decisões técnicas.

### Registro explícito de decisões adiadas
Nem toda decisão precisa ser implementada imediatamente, e isso também deve aparecer no arquivo. Quando o front-end está `deferred`, por exemplo, o documento registra que aquela parte foi conscientemente adiada, em vez de simplesmente omitida. Esse tipo de marcação evita interpretações erradas durante etapas futuras do workflow.

### Crescimento sustentável do workflow
A nova estrutura foi pensada para suportar aumento de volume tanto nos arquivos quanto no próprio projeto. Com documentos mais indexáveis, escopos explícitos e convenções estáveis, o processo consegue crescer sem depender de contexto implícito ou leitura manual de tudo a cada etapa. O ganho principal é operacional: menos ruído na janela de contexto e mais previsibilidade na execução assistida por IA.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer as adaptações dos docs já criados anteriormente, nós desenvolvemos a fase 1 e 2, temos aqui as decisões técnicas e também das fases, nós vamos fazer as adaptações para os arquivos estarem no formato que o nosso workflow expandido vai usar, porque sempre ele vai apontar para essas fases, para os arquivos, então nós já vamos criar, no caso das fases, A fase 1 e 2 vai ter as suas devidas pastas, com aquele context.md, com o progress.md. Assim fica tudo normalizado. Eu já coloquei aqui dentro de Skills as novas Skills. As antigas, como o Implement Phase e o Plan Phase, vão continuar aqui. Eu não vou tirá-las.

**[00:50]** Então você pode ter todas as Skills no mesmo lugar. Tem a parte de Agents... que também é nova, que vão ser os subagents que vão rodar no meio desse processo, para que a gente consiga otimizar a janela de contexto, rodar multiagents em paralelo, mas a gente vai falar sobre isso depois. Então, em questão de mudanças para os arquivos de decisão técnica, nós teremos aqui um front matter no topo, em que vai ter um scope type. Por exemplo, ele vai ser de fase ou vai ser de ad-hoc. Então, isso é importante. Nós vamos ter também aqui para a fase, pastas para cada uma das fases que foram implementadas.

**[01:41]** Aí, esse arquivo de progress, como ele está prefixado, ele vai virar apenas progress.md. Então, nós temos essas mudanças na estrutura. Eu vou usar o CloudMD e vamos começar pelas decisões técnicas. Vou falar que, dado o que existe no skill de research, quero adaptar os TDs existentes para o formato que a skill gera depois das mudanças que fizemos nela. Isso aqui já vai ser...

**[02:40]** Na verdade, até podemos colocar aqui o modo plan para que ele pense um pouco mais. Então, a ideia é mudar esses dois arquivos. Então, vou colocar ainda análise como a skill gera as TDs, rastreie as mudanças nos TDs existentes e gere as alterações. Pensei em colocar somente daquela forma, mas essa questão de análise aqui faz total diferença.

**[03:30]** Ele vai fazer um rastreamento, as decisões, vai ler a skill e aí nós vamos ver as diferenças. Depois dele fazer uma análise, ele falou o seguinte, que eu tenho inventário completo agora, tenho 14 decisões técnicas, 4 na fase 1 e 10 na fase 2, que seguem o formato antigo e precisam ser adaptados ao novo formato. Então, nós vamos renomear para a nova convenção. Isso evita quebrar referências externas. Então, nós vamos fazer a renomeação. E temos aqui como tratar duas divergências entre recommendation e decision na fase 2.

**[04:16]** Nós temos o manter decisão já implementado, que é o recomendado. Nós não vamos fazer mudanças. nesse sentido, e vamos ver agora qual o planejamento. Além do cabeçalho que ele vai ter que acrescentar, nós temos uma melhoria nessa skill de research, e muito por conta do front -end, que nós vamos precisar entender se a decisão técnica que está sendo tomada, ela envolve às vezes o repositório inteiro, porque você está fazendo configuração, pode envolver a parte de CI dele, pode envolver o projeto como um todo, ou se é apenas de back -end, ou se é de front -end, ou se é um cross -layer, que vai afetar tanto o Next quanto o Next .js. Isso é muito importante, porque nós estamos envolvendo uma fase.

**[05:13]** Aí eu peço para fazer o research de algumas coisas. Então, eu sei que aquela decisão técnica vai afetar tanto o Mesh .js quanto o front -end. Isso é muito comum. Se a gente não deixa isso claro, isso afeta como a IA vai fazer a implementação. Então, vamos ler o que foi colocado aqui. O Research Evoluiu agora exige novos campos de Decision Technical Decisions. Então, tem o Capability Gate, o Scope Explícito, o Front -Matter Padronizado e a Seção de Subprojetos. Justamente até para a gente saber, aquela decisão técnica vai afetar qual deles. Então, esses dois arquivos aqui vão ser mudados. Por enquanto não teremos aqui as pastas, acredito que ele não vai criar.

**[06:03]** Então, ele vai colocar nesse arquivo 1 o scope, type, fase e relativo com a fase 1. Ele já está decidido e finalizado. Isso aqui é importante também, esse status aí como está no topo, a questão de data, o escopo da descrição, subprojetos. Aí temos aqui alguns campos novos justamente por conta do front -end. Aí ele está colocando, de cada decisão técnica, então eu tenho essa aqui de password hashing, lá do cadastro do usuário, também na hora de manipular a SEM, back -end. Então todas aqui de back -end.

**[06:50]** Aí temos uma cross layer, que é a questão do erro, ele considerou cross layer, porque o back -end vai retornar o erro e o front -end vai consumir, exatamente o que está escrito aqui. Então pronto, vamos pedir para ele fazer a implementação e nós fazemos alguns ajustes pontuais, caso seja necessário. Aí nós vamos ver as mudanças propriamente ditas. Pronto, agora com tudo implementado, vamos abrir. o arquivo, os arquivos, porque aí vai ficar bem claro essas mudanças que aconteceram. Logo aqui no topo nós temos esse front matter, então nós estamos na fase 1. O scope type é de fase relacionado com a fase 1, O status já está decidido, porque não tem nenhuma decisão técnica que não está coberta, sempre tem as decisões. Tem a data, que é importante para que nós saibamos quando isso aqui foi feito.

**[07:53]** E o Scope, o Scope Description. Então, isso vai ser a fundação do sistema de configuração do NestJS. Isso aqui também serve como algo pesquisável. Nós temos que sempre lembrar que o Front Matter, que nós estamos vendo muito em Skills, mas nós podemos criar nos nossos Prompts, nossos Markdowns, isso serve como um índice. Então... Aqui logo no topo, ele vai demonstrar quais subprojetos estão envolvidos com essas decisões técnicas. Então, tem o Next.js Project e o Next, que na verdade até o nome aqui está errado, né?

**[08:43]** Acho que tem algum lugar que a gente tem que consertar, mas eu não vou consertar isso aqui agora. Ele está falando que ele não foi inicializado. Então, para cada decisão técnica, nós temos o escopo dela, se ela é algo... Pode ser um repo wild, que envolve o repositório inteiro, pode ser um back-end, pode ser um cross-layer ou pode ser um front-end. E tem também o capability, porque uma vez que nós temos o project plan, por exemplo, eu tenho cada um desses requisitos, então esse capability cobre alguns desses requisitos. Fica claro que...

**[09:28]** Essa decisão técnica vai afetar, está relacionada com uma linha aqui do nosso planejamento do projeto. Então, eu sei se essas decisões técnicas cobriram tudo, por exemplo. Então, nós vemos que a estrutura, o esqueleto permanece o mesmo. Então, essa parte aqui do ambiente, ambiente e desenvolvimento local com todos os serviços via Docker Compose, que é justamente essa que está sendo coberta aqui. Ele fez essas mudanças pontuais. E até esse new dependency aqui, files to create, poderia ser removido.

**[10:15]** Vamos aqui para a fase 2. Então, é a fundação do back-end para trabalhar com a autenticação e etc. Aí ele vai falar que o front-end foi deferido, não estamos desenvolvendo essa decisão, que é importante também estar nesse arquivo. Aí o escopo de back-end, escopo de back-end, login e controle de usuário da sessão. Então nós temos isso aqui também, login e controle de sessão do usuário. Na verdade eu falei o contrário, né? Enfim, ele foi fazendo essas mudanças em cada um desses arquivos. Porque depois isso aqui vai ser usado pelo decorrer do processo como algo pesquisável. Nós vamos usar bastante grep para não encher a janela de contexto, enfim, vai ser um workflow expandido e otimizado, suportando o crescimento desses arquivos, suportando também o crescimento do projeto.

**[11:16]** Então já temos essas mudanças aqui. Eu vou olhar alguns detalhes como esse Next.js project, que não é assim. Provavelmente eu devo ter colocado isso... Aqui, neste... Eu vou olhar onde tem e vou fazer mais alguns ajustes pontuais, algumas correções, só para dar aquele refinamento. Na próxima aula, nós vamos fazer a refatoração da pasta de fases.

---

← [Entendendo workflow de desenvolvimento expandido](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a03-entendendo-workflow-de-desenvolvimento-expandido.md) · [Adaptando as fases implementadas para o novo formato](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a05-adaptando-as-fases-implementadas-para-o-novo.md) →
