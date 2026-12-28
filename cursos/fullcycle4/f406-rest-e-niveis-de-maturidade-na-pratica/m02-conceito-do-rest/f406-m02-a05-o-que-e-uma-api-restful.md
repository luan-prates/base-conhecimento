---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Conceito do REST"
aula: 5
titulo: "O que é uma API Restful"
duracao: "05:54"
status: transcrita
conteudo_id: 14738
video_id: "38e56ca9-9c6e-4755-857e-fdad2439bf5b"
temas: []
---

# O que é uma API Restful

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Conceito do REST](f406-m02-conceito-do-rest.md)

← [REST vs outros](../m02-conceito-do-rest/f406-m02-a04-rest-vs-outros.md) · [Conhecendo a lista de endpoint da aplicação REST freestyle](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a01-conhecendo-a-lista-de-endpoint-da-aplicacao-rest.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Agora nós podemos definir o que é uma API RESTful, mas aí vem um problema, porque algumas pessoas falam API REST, já outras falam APIs RESTful. E aí, qual a diferença entre elas? Como que a gente pode fazer uma definição? Primeira coisa, vamos definir o que é uma API. Claro que para que eu construa uma API REST ou uma API RESTful, eu tenho que ter uma API, ou seja, uma interface de programação, Application Program Interface. Vou criar um sistema que vai ser uma interface para que usuários e outros sistemas se comuniquem comigo. E eu tenho que utilizar, obviamente, o protocolo HTTP.

**[00:48]** Esses são os dois requisitos mais básicos possíveis. Agora, quando eu estou falando de API REST, eu estou falando mais no sentido conceitual da coisa, da filosofia do REST aplicada à API. Mas posso estar me referindo também, de uma forma mais genérica, aquela API ali é REST aplicada à API, mas posso estar me referindo também, de uma forma mais genérica, aquela API ali é REST, ela está aplicando os conceitos do REST, mas não necessariamente é um full. Ela está aplicando todos os conceitos, está seguindo esses conceitos à risca, está tendo uma boa implementação. Então, quando eu falo de uma API RESTful, eu estou falando de uma boa implementação dos princípios, uma implementação fiel dessa arquitetura. É isso que forma a API RESTful. Mas, muitas vezes, a gente acaba se referindo também usando o termo API REST.

**[01:39]** Então, tecnicalidade, isso não vai importar muito. A gente só está definindo aqui para poder ficar claro. Falar API REST for API REST acaba dando no mesmo quando a gente está se referindo a alguma coisa. Mas aí quando eu estou fazendo uma apresentação, estou falando de uma forma mais formal, aí é bom dar essa definição porque aí as pessoas vão ter uma noção, uma atenção totalmente diferente. Mas aí que é a questão. Como que eu vou definir que uma API é RESTful? Quais critérios? O que se basear? Então, desde que essa dissertação do Ray Fielding foi publicada, a comunidade de tecnologia ficou se debatendo como que isso iria ser feito.

**[02:25]** Até que em 2008, aqui no post do blog dele, 20 de outubro de 2008, ele fala aqui que ele está frustrado pelo número de pessoas que chamam qualquer interface HTTP de REST API, inclusive ele fala aqui desse REST API Social Site, que ele não é um REST API, inclusive ele fala aqui desse REST API Social Site que ele não é um REST, ele é um RPC que se aproxima mais ali do SOAP, um Remote Procedure Call e aí ele vem explicando aqui de como que a gente pode considerar que uma API é RESTful, ele está falando aqui inclusive tem vários comentários, o pessoal ao longo dos anos, ainda tem muitos anos, mas acho que não tem nem como fazer mais comentários aqui.

**[03:14]** O que ele está querendo dizer é que para você poder ter essa maturidade no seu REST, você precisa ser guiado por hipertexto. A sua API precisa ser autodescritiva. Ela precisa prover maneiras do usuário navegar nela sem que conheça. A gente está falando aqui justamente de links. Então, não interessa se você está retornando JSON, XML ou qual o formato que você está trabalhando. Mas ela precisa prover maneiras ali que a gente entenda quais são as operações disponíveis dos recursos, quais recursos relacionados, enfim. Quando você trabalha com hipertexto, muda totalmente. E aí é um nível de maturidade bem grande de uma API que trabalha com hipertexto. Então ele está querendo definir que se não trabalha com hipertexto, você apenas está tendo uma aplicação baseada em HTTP.

**[04:06]** Eu concordo com essa afirmação, mas eu entendo que a arquitetura REST não é restritiva. Às vezes você não tem necessidade de usar todos os princípios, eu considero isso bem comum, mas a questão é que não vamos falar que isso é uma API RESTful. Ah, estou utilizando os conceitos, eu tenho aqui uma API REST, tá bom. Você vai falar, mas estou usando alguns conceitos de REST. E aí por essa confusão de a gente não saber como definir ali a API RESTful, que surgiu aqueles níveis de maturidade do Richardson, o Richardson Maturity Model. Então ele define ali os três níveis e é justamente qual que a gente chega a glória do Rastro, vai ser o terceiro nível que é justamente o que o Roy Fielding está falando. E coincidência que a palestra do Richardson foi justamente em 2008.

**[05:04]** Então, pense que foi lançada a dissertação nos anos 2000 e a gente tem 8 anos aí, no mínimo ali até esse momento aqui, de brigas e provavelmente você está falando que ele está frustrado é porque ele ouviu muitas coisas e mesmo assim, hoje a gente tem essa discussão, você vai encontrar pessoas com várias opiniões diferentes eu sou do time que a gente não precisa levar tudo a ferro e fogo, você vai encontrar pessoas com várias opiniões diferentes eu sou do time que a gente não precisa levar tudo a ferro e fogo, você não precisa às vezes criar uma API com todos os níveis de maturidade que a gente vai acabar vendo aqui no curso, enfim o importante pessoal, na verdade, é que a gente entenda isso aqui, os conceitos, os princípios que a gente saiba o que está fazendo saiba o que está falando também. Mas show de bola. Então definido isso aqui, a gente sabe agora o que é uma API RESTful.

**[05:50]** Vamos seguir nossa saga. É isso aí. E até a próxima.

---

← [REST vs outros](../m02-conceito-do-rest/f406-m02-a04-rest-vs-outros.md) · [Conhecendo a lista de endpoint da aplicação REST freestyle](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a01-conhecendo-a-lista-de-endpoint-da-aplicacao-rest.md) →
