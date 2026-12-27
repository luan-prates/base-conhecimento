---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 1
titulo: "Introdução a session, app and runners"
duracao: "02:57"
status: transcrita
conteudo_id: 18476
video_id: "95323cd6-a945-4e82-9fb2-3319e8cdb814"
temas: []
---

# Introdução a session, app and runners

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [Material Didático Sobre o Capítulo](../m07-subagents/fc10-m07-a10-material-didatico-sobre-o-capitulo.md) · [Primeiro execução personalizada de um agente](../m08-session-app-and-runners/fc10-m08-a02-primeiro-execucao-personalizada-de-um-agente.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos iniciar um novo capítulo dedicado a entender os conceitos de Session, App e Runners, que são conceitos do ADK, mas o conceito de Sessão é algo que você vai encontrar em qualquer framework ágil, não importa. Você pode ver que nas suas ferramentas como o Cloud Code, qualquer coisa de codificação, você tem sessão envolvida. Se você vai lá no ChatGPT no seu browser, no Cloud AI, vai ter sessão envolvida. Então, esse capítulo agora é crucial, porque nós vamos entender como rodar os nossos agentes em qualquer lugar, seja nossa aplicação CLI, aplicação web, desktop, qualquer coisa que seja. Até o momento, nós rodamos tudo.

**[00:49]** Pegamos o nosso root agent e rodamos com o ADK Run, que é um CLI, e o ADK Web, que é uma aplicação web que vai ter um servidor ali por trás. Então não importa, um agente pode ficar em qualquer lugar. Nós vamos rodar esses agentes diretamente. Apesar de um agente como esse root agent, nós podemos rodá-lo usando o Run ou Run Async, ou seja, rodar diretamente, nós não vamos fazer isso, porque o agente vai precisar de sessão. Vai precisar de outros controles, que no caso o ADK vai nos dar isso. Ele vai gerenciar, inclusive, a sessão para que nós não tenhamos que fazer isso na mão. Seria bem complicado. Apesar de você fazer um teste muito básico com o Run, para rodar em produção não seria nada recomendado.

**[01:40]** Aqui a gente passaria o chamado invocation, contexto da invocação, mas quando eu faço isso aqui eu vou ter que salvar a sessão para o usuário poder retomar depois. Enfim, então nós temos essas outras camadas no ADK para nos ajudar a fazer todo esse gerenciamento. E vai ser muito legal aprender isso porque você vai sair daqui com a mente aberta em relação aos agentes. Você vai começar a ver o seu Cloud Code, qualquer outra ferramenta, na hora que você está interagindo, você sabe no que está acontecendo por trás. Ah, isso aqui gerou uma sessão, então foi salva em tal lugar, eu posso fazer um rewind, eu posso voltar para tal ponto, porque eu tenho os eventos que aconteceram, eu consigo reconstruir, enfim. Isso aqui vai ser muito legal, você nunca mais vai ver, com certeza você já está entendendo.

**[02:42]** Como funcionam os agentes, mas a partir de agora, você nunca mais vai ver qualquer ferramenta ágil da mesma forma. Você vai ser a pessoa técnica que vai conseguir enxergar do que está por trás. Então, bora lá.

---

← [Material Didático Sobre o Capítulo](../m07-subagents/fc10-m07-a10-material-didatico-sobre-o-capitulo.md) · [Primeiro execução personalizada de um agente](../m08-session-app-and-runners/fc10-m08-a02-primeiro-execucao-personalizada-de-um-agente.md) →
