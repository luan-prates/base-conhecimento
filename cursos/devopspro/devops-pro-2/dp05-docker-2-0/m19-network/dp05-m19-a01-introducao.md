---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 1
titulo: "Introdução"
duracao: "04:33"
status: transcrita
conteudo_id: 537
video_id: "4a7bafc7-9c31-49b2-9c67-3f621a619482"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Quiz 08](../m18-quiz-08/dp05-m18-a01-quiz-08.md) · [Componentes do Docker Network](../m19-network/dp05-m19-a02-componentes-do-docker-network.md) →

## Transcrição

**[00:00]** Show de bola! Agora, nesse capítulo aqui, eu vou falar com você sobre um assunto que é de extrema importância quando a gente está trabalhando com containers. A gente vai falar aqui sobre network. Você deve estar até pensando assim, ah, pô Fabrício, mas tudo é importante no Docker e tal. É verdade, tudo que eu estou falando aqui com você é importante, mas quando a gente fala em trabalhar com aplicações modernas, trabalhar com microserviços, principalmente, não dá para pensar em microserviços, em aplicações modernas, sem pensar em network. Porque quando nós estamos desenvolvendo uma aplicação, você tem que ter conectividade com outros recursos. Você não vai simplesmente criar uma aplicação web, se conectar com ela sozinha, persistir os dados todos nela.

**[00:46]** Não, você não vai fazer isso. O que você vai fazer? Você vai ter a sua aplicação, vai conectar minimamente com o banco de dados. E quando a gente fala em microserviços, você vai se conectar com outros serviços, você vai trabalhar com serviços de terceiros, com outras aplicações que você ou outras pessoas da equipe, da empresa também desenvolveu. Então, conectividade de rede não tem como você fugir, certo? E quando a gente fala em rede, como é que funciona uma rede? Deixa eu até compartilhar aqui a minha tela. Quando a gente fala em rede tradicional, nós temos vários computadores. Eu tenho aqui computador 1, aqui computador 1, eu tenho lá o computador 2, aqui o computador 2, tenho ali o computador 3, cadê? Pera aí, vamos lá, aqui ó, eu tenho o computador 3, né? E por aí vai, tem diversos computadores e quero ligar eles em redes. O que que eu faço? Normalmente você tem um cara aqui chamado switch, né? E esse switch, ele vai ser um concentrador de todas as máquinas aqui na rede. Você vai ter aqui o computador ligado a um switch, você vai ter o computador 2 ligado também a esse switch, você vai ter aqui o computador 3 também ligado a esse switch, e em cada computador você vai ter aqui o dispositivo de rede, você vai ter ali a placa de rede que vai te dar essa conectividade, vai fazer com que

**[02:27]** você conecte ali e ligue todos esses caras numa mesma rede. Aí, a partir disso, os computadores vão conseguir se conectar e aí você vai ter aqui um computador com uma aplicação web, o outro com banco de dados, o outro vai ter ali a mensagem ali e você vai conseguir fazer essa conectividade. Eu estou falando isso aqui numa visão muito macro. A galera de infraestrutura de rede deve estar olhando assim, pô, Fabrício, peraí, tem muito mais coisa aí. Eu sei, tem muito mais coisa quando a gente fala em conectividade de rede. Tem firewall, tem gateway, tem aqui um monte de outros elementos. Mas, basicamente, a rede funciona dessa forma aqui. E quando a gente fala em containers, quando a gente fala em executar nossas aplicações de forma isolada, por padrão, eu não tenho toda essa conectividade aqui.

**[03:22]** Eu não tenho switch, eu não tenho placa de rede, eu não tenho computador, eu não tenho nada disso. O meu container roda no ambiente de forma isolada. Eu tenho lá o meu container 1, eu tenho aqui o meu container 2, eu vou ter aqui o meu container 2, eu vou ter aqui o meu container 3 e por aí vai. Mas eles estão rodando de uma forma isolada. Eu não consigo me comunicar com todos eles entre si. Mas eu tenho o recurso de network no dock que vai fazer com que eu consiga montar uma solução muito parecida com o que eu mostrei e que nós temos hoje no mundo da computação, só que no mundo de containers.

**[04:08]** E aí eu consigo ter essa conectividade, eu consigo trabalhar com vários microserviços, eu consigo trabalhar com banco de dados e fazer toda a conectividade entre os meus processos. Então esse capítulo é dedicado a isso, ensinar você como montar algo muito similar ao que nós temos hoje no nosso dia a dia de computação em relação a redes em um cenário de containers, certo? Então, bora lá!

---

← [Quiz 08](../m18-quiz-08/dp05-m18-a01-quiz-08.md) · [Componentes do Docker Network](../m19-network/dp05-m19-a02-componentes-do-docker-network.md) →
