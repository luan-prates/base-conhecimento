---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra - Interface Adapters"
aula: 1
titulo: "Introdução do capítulo 4"
duracao: "06:18"
status: transcrita
conteudo_id: 7835
video_id: "b1bc4654-f1a7-41ea-aff5-e979317cf299"
temas: []
---

# Introdução do capítulo 4

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra - Interface Adapters](f336-m05-infra-interface-adapters.md)

← [Recapitulando](../m04-use-cases-categoria/f336-m04-a34-recapitulando.md) · [Criando a base para os testes do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a02-criando-a-base-para-os-testes-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais um capítulo. Nessa aula a gente vai iniciar o nosso quarto capítulo, e o quarto capítulo a gente vai focar nos Interface Adapters, ou ali na camada de infraestrutura, tudo ali está... a camada de infraestrutura, de certa forma, está dentro da camada de Interface Adapters, a gente já vai entender um pouquinho melhor, e a gente vai estar focando ainda nos itens relacionados, e componentes relacionados à categoria. Beleza? Então vamos lá. Bom, esse aqui é o desenho que a gente trouxe lá do artigo do Robert Martin de 2012, onde ele trouxe a arquitetura pela primeira vez, e a gente vai focar nesse carinha verde aqui, que é o Interface Adapters. Quando eu falo que a infra, entre aspas, é uma camada, ou é um componente dentro do Interface Adapters, é porque normalmente, pelo menos no mundo do hot net, o que a gente vê sendo adotado atualmente em projetos, é que a gente encara esse cara como dois projetos diferentes, a gente cria dois projetos diferentes para essa mesma camada.

**[01:04]** E quais são esses dois projetos? A gente cria um projeto API, que é referente aos Controllers aqui, e normalmente a gente coloca o framework, o hot net MVC, a gente coloca ali várias coisinhas ali para lidar com as chamadas, HTTP, etc. E a gente também cria um outro projeto que vai ficar aqui nessa parte, que são os gateways, que a gente chama de gateways aí, mas são, por exemplo, a implementação do repositório, que se a gente for pensar a implementação do repositório é, na verdade, um adapter, um gateway entre o banco de dados e o nosso ORM, e o que o use case precisa, o contrato que o use case pregou, na verdade, o contrato que o nosso domínio pregou e o use case usa. Então, nada mais é do que um gateway, um adapter para o banco, se a gente for pensar assim, a implementação do repositório, então ele está aqui nesse lugar, a implementação do repositório.

**[01:54]** Se a gente for pensar também, digamos que a gente consuma uma API externa para recuperar algo de uma API externa, recuperar dados dali, não sei, recuperar a cotação, ou recuperar de um outro serviço, conquistar os saldos daquele cara, daquele cliente, daquele usuário. Então, a gente vai utilizar um cara que também vai ser um gateway aqui, vai ser um serviço externo. A gente vai ter um gateway entre o nosso use case e esse serviço externo, é claro. Vai passar por essas duas camadas, a gente vai ter aqui provavelmente um adapter para esse serviço externo também, um gateway barra adapter para esse serviço externo. Aqui vai ser a camada que de fato vai ser o nosso FLIR, enfim, a lib que vai fazer a nossa chamada para o outro serviço, e o outro serviço vai responder, vai passar por esse cara e vai voltar.

**[02:41]** Ou seja, essa camada interface adapters, o objetivo dela é realmente interfaciar, digamos assim, é realmente transformar os dados do mundo externo nos dados mais convenientes para o nosso use case. E assim também é o inverso, na hora que o meu use case responde um DTO, o nosso controller vai transformar aquele dado que veio do DTO no dado mais conveniente para o cliente que pediu aquele dado, e aí ele vai responder para o cliente. Ou seja, é uma via de mãos duplas. Então, esse cara, interface adapters, as interfaces dos adaptadores, na verdade, os adaptadores das interfaces, é isso, eles vão adaptar o mundo externo para o mundo dos use cases.

**[03:26]** E quando a gente fala adaptadores das interfaces, na verdade, é os contratos que a gente colocou aqui dentro. Ele vai adaptar, por exemplo, o nosso ORM, digamos, o entity framework, ele vai adaptar o entity framework para o contrato de repositório que eu coloquei lá no meu domínio. Enfim, então é isso, e também já antecipando, nessa aula a gente vai focar na infra, e quando a gente fala infra, na maioria das vezes a gente está dizendo que esses carinhas aqui são a infra. Esses gateways aqui para o mundo externo, gateways para o banco, gateways para serviço de mensageiria, gateways para serviços externos, é esse cara que a gente chama de infra normalmente. Esse carinha aqui a gente chama de realmente API. E aí até um pouco de herança de outras arquiteturas, arquitetura de encamados, também arquitetura hexagonal.

**[04:11]** Na arquitetura hexagonal a gente tem os drivers, os driving adapters, os driving adapters são aqueles adaptadores que, por exemplo, o controller é um driving adapter, porque o controller chama o use case, não é o use case que chama o controller. Tem os driving adapters, que são os adapters drivados, digamos assim, são os adapters utilizados pelo nosso use case. Então, se a gente for ver, fica meio que um pouco essa diferença. Os controllers e o nosso projeto de API, ele usa os use cases. A gente recebe o input e chama o use case para executar aquela loja. A gente recebe alguma coisa e passa para o use case. Enquanto que os gateways, na imensa maioria das vezes, e na verdade acredito eu que em todas, vai ser o use case que vai acionar esses caras.

**[05:02]** O use case vai lá guardar um dado, o use case vai lá separar uma mensagem, o use case vai lá bater em outro serviço para recuperar algo. Então, meio que por isso que a gente divide esses dois caras. Se a gente for pensar assim a grosso modo, eles acabam tendo responsabilidades um pouquinho distintas. Esse cara que é o cara que vai utilizar a nossa aplicação, é o cara que vai ser a porta de entrada dos usuários para a nossa aplicação, usuários sistemas ou usuários pessoas. E esses caras aqui são, digamos, a porta do nosso sistema para utilizar recursos externos. Por isso são os gateways e os controllers. E nesse capítulo a gente vai focar no que a gente chama de gateway, ou seja, o que a gente chama de infra também. Ainda assim na interface adapters, mas nesse infra. E no outro capítulo a gente vai atacar a API.

**[05:49]** Mas esse é que a gente vai focar aqui nos nossos contextos, o DBContext ali e também vamos focar aí no REST Framework, a gente vai estar utilizando ele. Vamos focar em implementar os repositórios, vai ser bem massa mesmo. Vai ser o foco ali no repositório da categoria. Enfim, espero que você goste bastante. Eu estou bastante empolgado para a gente fazer essa parte aí juntos. E vamos lá. Obrigado pela presença e até a próxima aula. Abração, hein!

---

← [Recapitulando](../m04-use-cases-categoria/f336-m04-a34-recapitulando.md) · [Criando a base para os testes do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a02-criando-a-base-para-os-testes-do.md) →
