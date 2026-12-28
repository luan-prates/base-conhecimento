---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Patterns"
aula: 13
titulo: "Open Telemetry"
duracao: "07:42"
status: transcrita
conteudo_id: 9337
video_id: "8bfbdb41-f12d-487d-aefa-4c9d46e53fd6"
temas: []
---

# Open Telemetry

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Patterns](f324-m06-patterns.md)

← [Padronização de Logs](../m06-patterns/f324-m06-a12-padronizacao-de-logs.md) · [Service template](../m06-patterns/f324-m06-a14-service-template.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai falar, e falando ainda, entendendo ainda essa parte de observabilidade e alguns aspectos importantes, eu queria falar pra vocês sobre um projeto que hoje em dia ele é extremamente popular. Eu recomendo que vocês olhem esse projeto, inclusive no curso, a gente vai ter um módulo sobre isso, que é a parte de OTEL, Open Telemetry, tá? O que acontece? Como eu falei pra vocês, quando a gente tá falando sobre observabilidade, a gente tá falando sobre logs, tracing e métricas. Qual que é a ideia do projeto da OTEL, vou colocar aqui, Open Telemetry.

**[00:50]** O Open Telemetry é um projeto que é uma junção de dois outros projetos que ajudam a padronizar todo esse processo de geração de dados sobre o que tá acontecendo em relação a uma aplicação, ou seja, dados de telemetria, são todos os dados que a sua aplicação tá gerando, desde logs, desde tracing, desde métricas. Falando especificamente aqui desse projeto, o Open Telemetry, ele acaba sendo uma padronização, ele acaba sendo um SDK, ele acaba sendo uma especificação, ele acaba sendo a forma de evitar que você tenha, inclusive, um lock-in muito forte com o seu vendor, que grava essas informações dos seus logs.

**[01:41]** Quando eu falo lock-in, é você ficar preso. Imagina você contrata um Datadog e você tá preso no Datadog, porque toda a sua aplicação foi feita para guardar dados no seu Datadog, entendeu? Então como é que funciona essa ideia do Open Telemetry? A ideia principal desse cara é que você tenha um SDK, e esse SDK já tem implementação em tudo que contém linguagem de programação. E com esse SDK aqui, você já tem as implementações para você enviar os dados de tracing, principalmente, e de métricas. O log tá em draft ainda, se eu não me engano, pelo menos até o momento que eu tô gravando esse vídeo.

**[02:29]** Então, o que acontece? Vamos falar um pouquinho, rapidamente, só de tracing, só para todo mundo ficar na mesma página. Tem o microserviço 1, tem o microserviço 2, tem o microserviço 3, tudo bonitão, rolando aqui. O que que acontece? O fulano fez uma request aqui, essa request bateu aqui, depois bateu aqui para retornar. O problema é que a gente recebeu um erro 500.

**[03:14]** Agora a minha pergunta aqui tá, qual desses caras deu problema, especificamente nessa request, para a gente receber esse erro 500? Entende? Então, para a gente conseguir ter essas informações, a gente precisa ter algo que a gente chama de tracing. O tracing, basicamente, o que que ele faz? Ele pega essas informações e você consegue visualizar uma request batendo em cada microserviço e você consegue ver aonde deu erro, por exemplo, e aonde deu erro, você sabe aonde consertar aquele bug. Então, tem diversas ferramentas que fazem tracing e coisas desse tipo.

**[04:03]** Esse tipo aqui é chamado, normalmente, de tracing distribuído, por quê? Porque ele passa por diversos sistemas para conseguir te dar a resposta. O grande problema é que os dados desse tracing, eles podem ser guardados, por exemplo, vou dar um exemplo aqui, imagina que você fecha um contrato com a New Relic, legal? Aí, para fazer esse tracing, você usa e faz a configuração do seu sistema para usar New Relic. Aí, amanhã, o que que acontece? Você fala, ah não, eu vou mudar para o Datadog.

**[04:50]** Amanhã você fala, eu vou mudar para o Elastic, tá? Então, o que que acontece aqui nesse nosso caso? O que acontece é que você, cada vez que você faz uma implementação, você acaba ficando mais preso no seu vendor aqui. Então, o que que acontece no meio dessa história? O Open Telemetry, ele tem uma abstração, que aqui no meio do caminho, existem outras formas, você pode ter Sidecar, Collectors e coisas desse tipo, que você tem um serviço chamado Collector. E nesse serviço que a gente chama de Collector, o que que acontece?

**[05:41]** Todos os micro-serviços mandam os seus dados de telemetria, métricas, tracing, etc, para esse coletor. Esse coletor, ele consegue ter até uma pipeline de configuração, para fazer até algumas transformações e tudo mais. E daí, nesse coletor, você configura, por exemplo, que você está usando New Relic. Aí, ele pega e joga para o New Relic. Se um dia você mudar para o Datadog, o que que vai acontecer? Coletor pega e joga o Datadog. Ou você pode escolher para ele mandar nos dois. Ou você pode escolher para ele mandar nos três.

**[06:28]** Então esse tipo de projeto, ele ajuda muito a você descentralizar, ele ajuda muito você padronizar e ele ajuda muito a você ter mais segurança, como você vai trabalhar com esses dados, porque esse SDK, ele já está meio que pronto. Eu vou acessar aqui rapidamente, Hotel Open Telemetry. Aqui ó, esse é o projeto da Open Telemetry, eles têm diversos sistemas e ele é um dos projetos mais populares hoje em dia na CNCF. Então isso aqui é um ponto importante que eu devo falar. Eu quero que pelo menos você saiba que existe esse cara, não é difícil você implementar, você consegue facilitar o seu processo para ter uma padronização e então você fica mais feliz, contente e mais tranquilo como você lida com essas informações.

**[07:26]** Fechou? Então esse aqui era só um resumo, só para não dizer que eu não falei sobre esse tipo de coisa e perceba que isso acaba tendo tudo a ver com microserviços, porque quando a gente está falando de microserviços, a gente está falando de Tracing. Beleza? É isso aí galera!

---

← [Padronização de Logs](../m06-patterns/f324-m06-a12-padronizacao-de-logs.md) · [Service template](../m06-patterns/f324-m06-a14-service-template.md) →
