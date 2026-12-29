---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Trace"
aula: 2
titulo: "O que é Tracing"
duracao: "07:30"
status: transcrita
conteudo_id: 1238
video_id: "bfc88279-f220-46e1-bd37-89c2bed3e12b"
temas: []
---

# O que é Tracing

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Trace](dp19-m03-instrumentando-trace.md)

← [Introdução](../m03-instrumentando-trace/dp19-m03-a01-introducao.md) · [Conceitos básicos de Tracing](../m03-instrumentando-trace/dp19-m03-a03-conceitos-basicos-de-tracing.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, antes da gente então começar aqui a instrumentar a nossa aplicação, vamos entender aqui o conceito de Tracing, para que serve o Tracing, onde você vai utilizar e quais são os componentes que você vai utilizar aqui também para instrumentar a aplicação, entender melhor o conceito de Tracing. Se você já assistiu a aula de Jäger, como trabalhar com Jäger, algumas coisas eu vou falar aqui novamente, mas é importante sempre revisar o conteúdo, às vezes você pega aqui uma sacada diferente, então não pula esse vídeo, porque ele vai complementar a aula de Jäger, fechado? Bom, então vamos lá, o que é Trace? A gente viu ali na nossa aula de Prometheus, no capítulo de Prometheus, ou melhor, de métricas, que a métrica é um pilar da observabilidade onde eu coleto os parâmetros em formato numérico.

**[01:00]** Eu coleto as informações de observabilidade da minha aplicação ou do meu ambiente, especificamente os dados numéricos. Eu vou coletar ali alguns parâmetros que eu vou mensurar de forma quantitativa. Quantidade de CPU, quantidade de memória sendo utilizada, quantidade de requisições e tudo mais. Tracing já é diferente. O tracing aí está muito mais ligado a eventos. Então, no tracing, eu vou registrar o que está acontecendo na minha aplicação. O que aconteceu na minha aplicação no evento, como, por exemplo, tentativa de autenticação, cadastro de usuário, coisas nesse nesse sentido e aí você pode estar perguntando aí pô Fabrício mas isso daí é o log não é o log ele funciona dessa forma sim o log ele tem também esse objetivo você registrar eventos que aconteceram na sua aplicação. Mas tem uma diferença em relação ao Trace.

**[02:07]** E a gente vai falar aqui agora. Qual é essa diferença? Quando a gente fala em log, quando a gente fala aqui em log, a gente está falando em relação ao que aconteceu em relação à minha aplicação, certo? Eu vou ter ali os eventos da minha aplicação, certo? Eu vou ter ali os eventos da minha aplicação, o que está acontecendo ali na minha aplicação, e eu vou coletar essas informações aqui e vou exibir esses eventos em log, certo? Isso é o log, são eventos relacionados à aplicação. A gente vai aprender depois como instrumentar também aqui o log, no próximo capítulo, agora, o que que é o trace? O trace ele também está relacionado a eventos como eu disse antes só que ele está relacionado a um fluxo e não a uma aplicação, pô Fabrício mas não é a mesma coisa? Não porque quando a gente faz um fluxo quando a a uma aplicação. Pô, Fabrício, mas não é a mesma coisa?

**[03:05]** Não, porque quando a gente faz um fluxo, quando a gente faz uma requisição, principalmente quando a gente trabalha em aplicações distribuídas ou arquiteturas baseadas em microserviços, esse fluxo, essa requisição, ela vai transitar por várias aplicações. Eu estou trabalhando com aplicação distribuída, eu estou trabalhando numa arquitetura moderna, trabalhando com microserviços. Então, esse cara aqui, o Trace, ele vai estar relacionado a eventos de diversas aplicações voltadas ao fluxo. Então, aqui eu vou ter uma aplicação A, eu vou ter aqui a minha aplicação B, certo? Microserviço, enfim, você sacou aqui a ideia.

**[03:53]** Na aplicação A, aplicação B ou microserviço e aqui microserviço ou aplicação C. E aí o Tracing vai registrar os eventos relacionados a todo esse fluxo. O que aconteceu desde que eu fiz a requisição, a chamada na aplicação A, até chegar aqui na C e retornar a resposta. Ele vira aqui e retornar essa resposta aqui para mim. Então o Trace vai registrar todo esse fluxo. Então percebe a diferença entre o Log e o Trace? O Log é muito mais simples, a granularidade dele é muito menor porque ele está relacionado só à aplicação.

**[04:39]** E aqui o Trace está relacionado a todo o fluxo, transitando por diversas aplicações, por diversos microserviços. Por isso, o modo que nós vamos instrumentar o tracing, ele vai ser diferente da forma que nós vamos instrumentar, por exemplo, o log. Por quê? Porque no log, eu vou colocar dados mais relevantes aos eventos da minha aplicação. Então, o log vai ser muito mais detalhado. Eu vou registrar muito mais eventos, muito mais acontecimentos em relação à minha aplicação. O trace, não. Eu vou colocar os eventos mais importantes, para que eu tenha uma visão macro do que está acontecendo.

**[05:25]** O trace me dá uma visão do fluxo como um todo. O log, ele tem que ter uma granularidade menor. Então, eu acabo tendo muito mais detalhes. Quando a gente fala em trace, eu tenho que ser mais genérico. Eu tenho que ter menos detalhes, porque eu estou vendo o fluxo como um todo. Então, onde é que eu vou utilizar ali o trace? O trace eu vou utilizar principalmente em aplicações baseadas em microserviços, baseadas em sistemas distribuídos, que eu tenho várias comunicações, porque isso vai me ajudar a detectar aonde está a raiz do problema. É muito comum, quando nós estamos trabalhando com esse tipo de arquitetura, dar um problema, por exemplo, aqui na aplicação B. Mas, na verdade, o problema não está na aplicação B.

**[06:17]** Está na aplicação A, que enviou um parâmetro errado. Ou a aplicação C, que teve ali um problema e acabou impactando no retorno da aplicação B, do meu microserviço. Então, o Trace me dá essa visão para que eu consiga detectar a causa raiz do meu problema, me ajuda a detectar gargalos também no meu fluxo e acaba que eu consigo debugar, fazer o debug entre vários microserviços. Eu faço o debug ali do meu fluxo. É como se eu tivesse ali vários breakpoints que vão ser os meus eventos, só aqui em cada microserviço para poder fazer esse registro do meu fluxo. Então, essa é a diferença entre log e entre trace.

**[07:07]** Agora, é importante também você entender quais são os componentes que são formados ali no trace, né? Porque como você viu aqui, por ele trabalhar com todo o fluxo, eu tenho muito mais detalhes e componentes do que quando a gente está trabalhando com log, que é simplesmente ali um evento. Então, vamos ver os componentes agora no próximo vídeo.

---

← [Introdução](../m03-instrumentando-trace/dp19-m03-a01-introducao.md) · [Conceitos básicos de Tracing](../m03-instrumentando-trace/dp19-m03-a03-conceitos-basicos-de-tracing.md) →
