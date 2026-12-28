---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 1
titulo: "Introdução Capítulo 5"
duracao: "05:12"
status: transcrita
conteudo_id: 7926
video_id: "29c2804e-114f-4cfc-8796-a194bb6f6a15"
temas: []
---

# Introdução Capítulo 5

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Recapitulando o Capítulo 4](../m05-infra-interface-adapters/f336-m05-a22-recapitulando-o-capitulo-4.md) · [Criando o primeiro teste EndToEnd](../m06-api-interface-adapters/f336-m06-a02-criando-o-primeiro-teste-endtoend.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula e a mais um capítulo. A gente entra então no nosso capítulo 5 aí. A gente segue, né, criando aí o microserviço que vai ser o admin do catálogo de vídeos, o back-end do admin do catálogo de vídeos, a gente segue nele. E agora a gente entra aí na parte da API, a gente segue na camada de interface adapters, porém, agora a gente vai para outra ponta do interface adapters, a API, que é onde entram as requests, é o cadê que conversa com o nosso user case, traduz as requests que vêm para HTTP para os DTOs que o nosso user case precisa, e faz o inverso também, né, traduz a resposta com o IDTO para o que o nosso cliente precisa. Então é esse carinha aí que a gente vai estar atacando nesse capítulo, beleza? Bom, vamos seguir aqui um pouquinho. Aqui é só para a gente se situar, né, onde a gente está aí na Clean Architecture, o que a gente vai fazer?

**[00:47]** A gente estava aqui nos gateways, né, os gateways de banco de dados ou os repositórios, né, porque na verdade o gateway é bem genético, repositório já tem um significado para o domínio muito mais específico, né, mas o repositório de certa forma é um gateway para o banco de dados. Então a gente implementou aqui os nossos repositórios, as nossas questões de infra, de persistência ali, e agora a gente vai para essa ponta aqui, os controllers, que ainda são a camada verdinha, né, que é a nossa interface adapters, que é os carinhas que, poxa, vai bater aqui uma requisição web e vai chegar nele, né, ele vai traduzir, na verdade o próprio .NET já traduz o JSON para a gente ali, o payload, né, todas as questões de infra, ele já recebe um objeto, e aí o que a gente vai precisar fazer vai ser eventualmente mapear esse objeto para os objetivos que a gente precisa aqui, ou simplesmente chamar aqui os nossos use cases e depois também mapear o retorno aí para algo que faça sentido para o nosso client, né, para quem chamou a gente aí, beleza?

**[01:39]** Então é aqui que a gente está, é aqui que a gente vai atacar os controllers, né, as questões de API aí, a gente vai fazer bastante coisa legal, vai envolver questões de filtro de exception, né, global, para pegar todas as exceptions, também vai envolver bastante coisinhas legais aí, vai envolver alguns mapeamentos também aqui, vai envolver algumas questões interessantes, por exemplo, né, nessa situação nossa hipotética aqui, digamos que a gente está desenvolvendo para uma aplicação que já existe, e de fato é o que está acontecendo, a gente está desenvolvendo para um front-end que já existe, e esse front-end que já existe, que é o nosso front-end do admin que está atrás dos vídeos, ele já se prepara para receber alguns payloads, né, ele já está preparado para receber alguns tipos de payloads, e para a gente, que é o de .NET, vai ser alguns payloads um pouquinho diferentes, por quê?

**[02:26]** Porque não vai ser camel case, como a gente é acostumado, né, a responder as nossas APIs com camel case, pascal case, na verdade o payload vai ser sneak case, né, que vai ser aquele separado por underline, tudo minúsculo, então vai ser legal que a gente vai criar alguns mappers aí de JSON, né, alguns carinhas aí para transformar o JSON que a gente usa no dia-a-dia, que é o JSON DPU do .NET, né, que é o JSON que transforma em pascal case ali, a gente vai transformar esse carinha, a gente vai criar um novo carinha, na verdade, que transforma em sneak case, então a gente vai acabar recebendo sneak case e respondendo sneak case. E aqui é um exemplo, né, de algo que vai acontecer bastante, né, no dia-a-dia de trabalho aí, acontece no meu dia-a-dia de trabalho bastante, poxa, eu prefiro responder de certa maneira, mas eventualmente eu vou trabalhar com um sistema, vou trabalhar com API, vou trabalhar com client, que já é opinado ali, ele já espera receber de certa forma.

**[03:20]** E, até aqui trazendo, né, o controller é exatamente o cara específico para fazer isso, né, porque, por exemplo, o nosso user case responde um DTO, e aí o controller vai pegar esse DTO e vai mapear do jeito que o client precisa. Ah, o client precisa de sneak case? Ele vai fazer isso? Beleza. Outra coisinha também, que a gente vai ter algumas questões aí no nosso payload, que vão divergir um pouquinho do padrão que a gente, que muitas vezes a gente vê algumas aplicações, né, e, novamente, é algo que acontece no dia-a-dia, é algo aqui que vai acontecer aqui no nosso projeto, porque o nosso front-end, ele já espera receber dois, na verdade, o payload de resposta, ele espera receber dois carinhas, né, um mera e um deira. O mera são os metadados ali do nosso payload, e o deira são, de fato, os dados do nosso payload.

**[04:07]** Então, vai acabar, aí a gente já viu que a gente vai ter algumas divergências, né, do que a gente vê muito aí sendo o default, né, do próprio .NET, que é responder como passar o case, o camel case, e também responder direto, né, no payload o objeto, né, e aqui a gente vai ter dois carinhas, o mera e o deira, aí, porque o nosso front-end espera receber um mera. Por exemplo, o mera, nas questões de paginação, os metadados são, tipo, a página em que eu estou, a quantidade de itens que eu tenho, e aí o deira são os itens, de fato, né, os dados ali são os itens, de fato, que eu retornei. Então, vai ser um mapeamento aí também para a gente fazer, vai ser algo legal, e vai ser algo legal que a gente vai demonstrar como que a gente pode, igual, o nosso front-end precisa disso, mas o nosso user case não tem nada a ver com o que o front-end precisa. Então, a gente vai isolar, de fato, na camada onde esse tipo de transformação tem que ser isolada, que é a camada que faz a tradução do que entra para o nosso user case e do que sai.

**[04:59]** Então, é isso aí que a gente vai fazer, e vai ser um ótimo exemplo aí de algumas coisinhas assim, beleza? Bom, então vamos lá, espero que vocês gostem, está sendo um prazer estar aqui com vocês, e até a próxima aula. Abração, hein? Valeu!

---

← [Recapitulando o Capítulo 4](../m05-infra-interface-adapters/f336-m05-a22-recapitulando-o-capitulo-4.md) · [Criando o primeiro teste EndToEnd](../m06-api-interface-adapters/f336-m06-a02-criando-o-primeiro-teste-endtoend.md) →
