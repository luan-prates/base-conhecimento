---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 3
titulo: "Entendendo workflow de desenvolvimento expandido"
duracao: "12:58"
status: transcrita
conteudo_id: 17941
video_id: "ef6e1ac1-7de0-4e39-8d0e-d18a2835fe66"
temas: []
---

# Entendendo workflow de desenvolvimento expandido

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Revisando workflow de planejamento da fase](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a02-revisando-workflow-de-planejamento-da-fase.md) · [Adaptando as decisões técnicas existentes para o novo formato](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a04-adaptando-as-decisoes-tecnicas-existentes-para-o.md) →

## Resumo da plataforma

### Classificação da decisão antes do planejamento
O workflow expandido introduz uma triagem explícita para demandas que não nascem diretamente de uma fase. O `Decide` recebe uma intenção, como adotar um novo framework de testes ou habilitar execução paralela em múltiplos bancos no Postgres, e classifica se isso exige criar uma nova Technical Decision, atualizar uma existente ou marcar uma decisão anterior como superseded. Essa amarração evita que a IA consulte documentos obsoletos e preserve decisões conflitantes como se ainda fossem válidas. Quando a demanda representa uma decisão nova, o fluxo retorna para `/research`, que continua sendo o ponto de entrada para explorar e formalizar a decisão.

### Pipeline de planejamento em etapas
Retomando o planejamento já estruturado anteriormente, a diferença agora é a quebra em etapas menores e revisáveis. O objetivo não é apenas organizar melhor o trabalho humano, mas produzir artefatos intermediários que melhorem a qualidade da execução assistida por IA. Esse pipeline serve tanto para fases quanto para tarefas ad hoc, o que unifica o processo e reduz a necessidade de fluxos paralelos. O resultado é um planejamento mais cadenciado, com pontos claros de inspeção antes da implementação.

### `planContext`: consolidação do contexto executável
`planContext` gera um `context.md` a partir das decisões técnicas existentes e de restrições do projeto, incluindo aspectos de front-end quando necessário. Esse arquivo não é um resumo genérico: ele concentra o contexto operacional que será inspecionado nas etapas seguintes. Como o mesmo mecanismo vale para fase e task, o contexto passa a ser um artefato reutilizável do workflow, e não apenas uma preparação informal. Isso reduz perda de informação entre decisão técnica e plano de implementação.

### `planValidate` e os estados Clean/Dirty
`planValidate` produz um `validation.md` verificando o contexto contra decisões técnicas e entregas já realizadas. O resultado é binário: `Clean` indica ausência de inconsistências, ambiguidades e lacunas decisórias; `Dirty` indica que ainda existe algo indefinido o suficiente para comprometer a implementação. Essa distinção transforma validação em gate explícito do processo. Em vez de avançar com suposições implícitas, o fluxo exige que o plano esteja semanticamente consistente antes de virar código.

### `planResolve`: resolução iterativa de inconsistências
Quando a validação retorna `Dirty`, `planResolve` entra para corrigir o que está faltando ou contraditório. Lembra do `validation.md` gerado na etapa anterior: ele não é revalidado do zero aqui, mas usado como lista de problemas a resolver por meio de ajustes em decisões técnicas, no `context.md` e no próprio registro de validação. Isso cria um loop controlado entre validar e resolver até que o planejamento fique claro o suficiente para seguir. O ganho principal é impedir que ambiguidade seja empurrada para a implementação.

### `planBuild` e o documento de implementação
Depois que as rodadas de validação e resolução estabilizam o plano, `planBuild` gera o documento de implementação da fase ou da task. É nesse artefato que aparecem os `step implementations`, `technical actions`, modelagem de dados, contratos de API e demais especificações necessárias para execução. Retomando o workflow granular já conhecido, a novidade é que esse documento agora nasce de um pipeline validado, e não de um planejamento monolítico. Isso aumenta a precisão do que será consumido por `/implement`.

### Planejamento opcional de testes end-to-end
`planTestSpecs` adiciona uma camada opcional, mas estratégica, de planejamento de testes end-to-end. A partir do documento já existente, ele cria arquivos `.plan.md` nos subprojetos, como Nest.js ou Next.js, descrevendo cenários que validam o sistema de ponta a ponta e ficam mais próximos dos critérios de aceitação. Esses specs passam a acompanhar cada `step implementation`, permitindo que `/implement` execute a implementação já ancorada em validação funcional. O efeito prático é aproximar planejamento técnico e verificação comportamental no mesmo fluxo.

### `/implement` unificado para fase e task
O comando `/implement` substitui a ideia anterior de implementação restrita à fase e passa a operar também sobre tarefas específicas. Ele consome o documento gerado pelo `planBuild`, executa os `step implementations` e usa os specs end-to-end quando eles existirem. Essa unificação elimina a diferença operacional entre entregar uma fase inteira e executar uma intervenção pontual. O que muda é o escopo do artefato, não o mecanismo de execução.

### Inventário de telas como base do front-end
A expansão para front-end exige decisões técnicas que não aparecem no back-end com a mesma granularidade, como escolha de bibliotecas de formulário e análise de interatividade por componente. Para isso, entra uma skill de inventário das telas, que consulta o Figma, identifica componentes, verifica se eles apenas exibem informação, se interagem com JavaScript ou se acionam o servidor, e registra esse mapeamento em uma pasta de inventário. Esse inventário reduz incerteza estrutural antes da implementação visual. No documento final, o implementador já encontra inclusive o URL do Figma por tela, o que encurta a distância entre design e execução.

### Estrutura documental por escopo: fase e ad hoc
Cada decisão técnica passa a declarar um `scope type`, que pode ser `phase` ou `ad hoc`, além de relacionamentos com uma ou mais fases. Em `docs/phase-*`, a estrutura concentra `context.md`, `validation.md`, `library-refs`, o arquivo principal de implementação e `progress.md`; em `docs/task-*`, a organização é equivalente, mas adaptada ao menor contexto de uma task, incluindo `task.slug.md`. O arquivo `library-refs`, gerado no fluxo de resolução, antecipa referências de bibliotecas e exemplos de código para apoiar a implementação posterior. Essa segregação torna o histórico mais navegável e permite rastrear claramente de onde veio cada decisão e como ela foi executada.

### Referências auxiliares e documentação do processo
Diagramas e documentos explicativos complementam o workflow como artefatos de apoio, sem substituir as skills. Eles servem para detalhar o processo, registrar a estrutura e facilitar consulta quando for necessário entender os pormenores de uma etapa. Como o fluxo agora é mais segmentado, essa documentação adicional ajuda a manter legibilidade sem concentrar tudo em um único arquivo. O valor está em tornar cada etapa observável e auditável.

## Transcrição

**[00:00]** Nesta aula, nós vamos entender esse novo workflow de desenvolvimento que vai expandir o nosso planejamento da fase. Ele vai ser um workflow orientado a etapas, então nós vamos quebrar todo esse processo para ele ser mais cadenciado, permitir revisões mais granulares, criando um plano de implementação muito mais conciso e adequado ao que nós queremos e também... para melhorar o resultado da inteligência artificial. Então, nós, usuários desse workflow, nós vamos ter uma escolha livre de continuar trabalhando com o research como passo inicial para poder explorar alguma decisão técnica, e daí para frente vai acontecer as etapas de planejamento, ou podemos usar o Decide, que é apenas, isso aqui não é opcional, ele serve apenas para que a gente entenda...

**[00:58]** Baseado no que eu quero fazer, isso quando não estamos relacionados a uma fase, eu quero implementar um novo framework de testes, eu quero permitir que os testes executem em paralelo em vários bancos de dados criados no meu Postgres. Então, eu posso passar isso, ele vai fazer uma triagem, se isso vai ser um TD, uma Technical Decision, em algum documento já existente. Às vezes pode ser uma decisão que vai sobrescrever uma antiga, isso é muito comum no projeto. Então teremos um supersite, nós vamos criar um novo documento de decisão técnica, mas o antigo lá vai constar que essa decisão já foi atualizada.

**[01:46]** Então quando a IAR lê, ela vai saber que ela tem que apontar para outro documento novo. Isso gera muitos problemas se nós não... adicionarmos essas amarras, esses ponteiros. E se por algum acaso for uma nova decisão, então ela vai, tanto se for esse supersede ou um greenfield, um novo TD, no caso nós não estamos falando de um projeto, estamos falando de uma nova decisão, ele vai abortar o Decide, na verdade aqui não é um aborto, ele vai só retornar um resultado que é para fazer o barra research. Caso seja essa... revisão que nós vamos adicionar alguma coisa, aí ela atualiza um documento de decisão.

**[02:32]** Então nós temos uma nova skill que faz também essa atualização. Então aqui com Decide eu posso usá-lo para essas questões de tarefas esporádicas. Mas quando nós fazemos um research e criamos esse documento de decisão técnica, é daqui para frente que vai começar o nosso novo planejamento. Eu não vou chegar nessa parte aqui do front-end agora. Vamos ver esse bloco aqui chamado de pipeline de planejamento, que é a quebra das etapas. Tudo vai ser orientado a essas etapas. A primeira skill é o plan context, que vai criar um context.md dado as decisões técnicas existentes. Ela vai olhar várias decisões técnicas, questões de front-end. Então, ela cria um contexto que vai ser validado, vai ser revisado.

**[03:22]** nas próximas etapas. Então, todas essas skills que estão daqui para frente, elas estão preparadas para que seja também o planejamento de uma tarefa esporádica e não somente o desenvolvimento de uma fase. Então, uma vez que eu tenho esse contexto, teremos um planValidate que vai criar um validation .md Dado esse contexto, e ele vai acabar olhando também documentos de decisão técnica, outras fases que já foram desenvolvidas, e nós teremos dois estágios nesse arquivo, que é o Clean ou Dirty. Clean significa que a validação não encontrou nenhuma inconsistência, nenhuma ambiguidade, nenhuma decisão faltante. Então nós podemos seguir. Mas caso ela seja Dirty, teremos um Plan Resolve, que vai...

**[04:16]** validar os problemas aqui do Validate, mas a intenção aqui não é fazer a validação que o Validate já fez. É editar as decisões técnicas, editar o contexto, editar também o arquivo de validação. Então, ele pode vir aqui para a decisão técnica e fazer algumas mudanças. Pode vir aqui para o context e fazer algumas mudanças também. serve para resolver os problemas. Mas o legal dessa forma de trabalhar é que nós ficamos nesse looping até que nós consigamos resolver os problemas. Então, são duas skills que vão nos dar esse suporte para deixar tudo claro.

**[05:06]** Então, dado as rodadas que foram feitas, teremos o plan building. que é ele que vai desenvolver o arquivo de implementação da fase ou de uma tarefa específica, vai ser task -alguma -coisa. Então, o que vai acontecer, toda aquela questão dos step implementations, technical actions, as especificações técnicas, a modelagem de dados, API do contrato e tudo mais. Teremos também uma skill. que vai planejar os testes end -to -end. Ela é opcional, mas nós podemos rodar um plan test specs. Ela vai chegar no subprojeto, ou no caso do nest .js ou do next, e vai criar arquivos .plan .md.

**[05:56]** Isso aqui é muito importante porque esses testes end -to -end que vão ter aquela garantia de ponta a ponta, vai validar o software do início ao fim, que vai... estar mais perto dos critérios de aceitação. Então essa skill vai pegar o documento já existente e vai criar essas especificações. Então quando nós rodarmos o barra implement, que agora não é mais implement phase, porque ele trabalha tanto com a fase quanto com tarefas específicas, ele vai pegar o documento, vai... executando as step implementations, em cada step implementation teremos os end -to -end, os specs. Ele vai lá e executa para poder fazer a validação disso tudo. Então, é aqui que nós tivemos a grande mudança.

**[06:49]** Todo o processo está quebrado em cinco etapas, sendo essa aqui opcional a questão dos testes end -to -end. E aí fazemos a implementação, teremos o nosso código, mas os testes... Como nós temos o front-end, as decisões técnicas vão abranger essa parte de front-end, ver quando nós temos que tomar decisões sobre quais bibliotecas de formulário nós vamos ter que usar, ou questões que têm que ser estendidas, têm que ter uma visão mais apurada, não somente da forma que está para o back-end. Então nós vamos ter algumas mudanças aqui. Para expandir também um pouco a skill de research, mas nós teremos uma nova skill, que é a skill de inventário das telas.

**[07:41]** Isso aqui vai mudar completamente a forma de fazer a implementação do front-end. Porque um problema, nós vamos ver isso aqui depois com mais detalhes, um problema é justamente entender quais componentes estão ali, se esses componentes vão fazer alguma ação no servidor. Ou vão apenas ser mostrados na tela, ou têm alguma interatividade com o JavaScript. Então, nós vamos bater lá no Figma, puxar todo esse inventário, saber quais componentes vão ser implementados, se ele já foi implementado, e aí, obviamente, nós vamos precisar revisá-los, enfim. Nós vamos ter uma pasta de inventário com os inventários que são feitos ali para se eu estou trabalhando numa fase ou se eu vou trabalhar numa task.

**[08:29]** Nós vamos entender também essa questão aqui, nós teremos algumas novas pastas, mas dado esse documento, nós teremos ali já o Figma URL por tela, vai ficar fácil do implementador puxar essas informações. No documento final aqui nós já vamos ter essas informações para que o implementador só cuide mesmo de saber o que tem que chamar, a forma como ele vai trabalhar, como ele vai rodar os testes e etc. E aí nós teremos uma nova estrutura de pastas. Isso aqui vai ficando mais claro à medida que nós vamos implementando na prática. Mas agora nós vamos ter, dentro das decisões, se ela tem um escopo de fase ou ad hoc, que é essa questão esporádica.

**[09:20]** Então, no topo da decisão técnica vai ter o scope type, que é fase ou ad hoc. E qual o relacionamento daquela fase com outras fases? Nós vamos pegar as fases já implementadas e fazer as adaptações dos documentos. Mas para cada fase implementada dentro de Docs, nós vamos ter o fase mais o número dela e um slug relativo a ela. Aí tem o arquivo de context.md gerado pelo planContext, o validation.md gerado pelo planValidate. Um library refs que vai ser gerado pelo plan resolve, justamente porque ele já vai consultar ali uma série de questões das bibliotecas com o Contact 7 e exemplos de código.

**[10:06]** Isso aqui já serve para que depois a implementação já use isso como referência e também o plan build. Aí, esse arquivo, que vai ser o arquivo que nós estávamos utilizando antes, que tem a implementação, todo o histórico ali do que tem que ser implementado para aquela fase, com os step implementations e etc. Que é gerado pelo plan build, e o arquivo do progresso de implementação, Que vai sendo gerado pelo bar implement, É só progress.md. Então, a pasta acaba condensando tudo isso. E aí, isso permite também que nós adicionemos outras coisas. Já tinham falado do spec em cada subprojeto que eu vou ter o cenário, Plan.md, que é gerado ali pelo plan-tasks-spec.

**[10:54]** Então, nós podemos ter vários testes, vários cenários dos testes end-to-end. E quando é uma task convencional, por exemplo, Posso ter uma task de implementar um MSW, Que vai ser uma coisa que a gente vai fazer ali no front-end. É uma tarefa que eu preciso fazer antes para deixar as Coisas organizadas para a gente fazer o nosso front-end. Então, eu tenho a decisão técnica, ad-hoc, que é o scope type. Ela pode estar relacionada com uma fase ou não, Pode ser um array vazio, ela pode estar relacionada com várias fases, Assim também como aqui o related phase pode estar relacionado com várias fases, É um array. Então, eu tenho a pasta dentro de docs, task, Com a task mais o slug, os mesmos cinco arquivos que estão aqui em cima.

**[11:41]** Mais o task.slug.md, que tem todas as step implementations, Que não vai ser tão complexo quanto uma fase, Que carrega muito mais contexto. E o progress.md também da mesma forma. E aí, para o caso dos specs, a mesma coisa. Então, isso aqui já deixa mais claro como Que vai ser essa mudança. Nós segregamos mais, Fizemos quebras. Esse cadastramento vai fazer total diferença. Vai ser muito interessante ver isso na prática. Eu deixei aqui também um documento mais detalhado de como que é esse processo. À medida que nós vamos avançando através dessas skills, Nós vamos ter outros diagramas e documentos desse tipo também.

**[12:28]** Eu separei sempre... Um diagrama e um documento mais explicativo. Então, Ele serve como material didático rico para que você entenda mais detalhes. Obviamente, você vai ter as skills, Pode jogar isso no seu agente para ter mais detalhes, Se você quiser entender os pormenores do que estão acontecendo. Então, vamos começar o Nosso novo workflow de desenvolvimento orientado a Etapas expandindo o que nós fizemos.

---

← [Revisando workflow de planejamento da fase](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a02-revisando-workflow-de-planejamento-da-fase.md) · [Adaptando as decisões técnicas existentes para o novo formato](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a04-adaptando-as-decisoes-tecnicas-existentes-para-o.md) →
