---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Tráfego de Rede - Primeiros Passos"
aula: 4
titulo: "Aplicação de Exemplo"
duracao: "09:31"
status: transcrita
conteudo_id: 1395
video_id: "7899c892-4cc6-444b-bb55-a241810c834e"
temas: []
---

# Aplicação de Exemplo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Tráfego de Rede - Primeiros Passos](dp22-m02-trafego-de-rede-primeiros-passos.md)

← [Conceitos Básicos](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a03-conceitos-basicos.md) · [Istio Injection](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a05-istio-injection.md) →

## Transcrição

**[00:00]** Agora, para a gente entender na prática como funciona o Virtual Service, o Destination Rule, trabalhar com o Gateway e montar a nossa malha de serviço para gerenciar os tráfegos, eu preciso ter uma aplicação de exemplo. Então, antes da gente realmente montar tudo, eu quero mostrar o nosso projeto exemplo, que vai ser a aplicação Bookinfo. essa aplicação ela é uma aplicação que é fornecida inclusive pela própria equipe da ishu para ser utilizada como exemplo é um exemplo cara fantástico que reproduz ali bastante o cenário ali de vários micro serviços se comunicando e essa solução Ela é uma aplicação que trabalha apresentando review de livros, certo? Então, você tem ali o livro, tem a descrição do livro e tem a classificação com algumas estrelas também, com pontuações. Então, ele é formado por quatro microserviços.

**[01:04]** o microserviço ProductPage, que é uma aplicação em Python, que vai fornecer o front-end. Então, toda a interface que é fornecida pelo BookInfo vai ser por esse microserviço ProductPage. E esse ProductPage também vai orquestrar as chamadas dos outros microserviços, que vai ser o Details e também o Reviews. Eu tenho também aqui o Rating, mas quem orquestra ele não é o ProductPage. Vai ser aqui no caso o Reviews. O Reviews chama aqui o Rating. Então, o ProductPage vai chamar o Details, que vai ter as informações do livro. É um microserviço aqui escrito em rubi. Eu tenho aqui o Reviews, que vai mostrar a avaliação do livro. Uma aplicação em Java. E eu tenho aqui o Rating, que vai ser uma aplicação em Node.

**[01:55]** Mas tem um detalhe muito importante em relação a essa aplicação Bookinfo. O microserviço de Review, na verdade, tem três versões diferentes. Você tem aqui a versão 1, que não conecta com o rating, que vai ser aquela pontuação, a quantidade de estrelas. Então, a primeira versão vai simplesmente retornar o Review, vai falar sobre a avaliação daquele livro. A versão 2 e a 3, elas já se comunicam aqui com o rating, para pegar a pontuação do livro. Você tem uma estrela, duas, três, quatro, cinco e por aí vai. E tem um detalhe muito importante. A versão 2, ela tem aqui estrelas pretas. Então ele vai mostrar ali as estrelas pintadas ali com preto.

**[02:43]** E a versão 3, ela tem estrelas vermelhas. Então, são quatro microserviços, onde eu tenho também esse cenário com versões diferentes de um microserviço. E aí, o fluxo, ele é mais ou menos dessa forma aqui. Eu vou ter o usuário, chamando aqui o Istio. vai bater ali no nosso front-end, onde o front-end vai carregar aqui o Details, vai se comunicar aqui com o serviço de Reviews, e o serviço de Reviews vai fazer essa regra de roteamento que vai fazer o balanceamento entre versão 2, versão 3 e a versão 1, onde a versão 2 e 3 tem aqui o rating.

**[03:29]** Então aqui nesse cenário a gente tem aqui o issue gateway, mas aqui no caso pode ser um serviço externo ou um ingress. A gente ainda não tem aqui os virtual services e também os destination rules, certo? Então eu vou mostrar aqui pra você a nossa estrutura inicial. Essa aplicação aqui rodando sozinha, só ela como está desenvolvida aqui, antes da gente começar a implementar o Istio aqui no nosso ambiente. Então, eu vou abrir aqui o nosso código de exemplo, nosso repositório aqui de exemplo, e eu vou fazer o seguinte, aqui eu tenho o nosso script de instalação, na verdade os nossos scripts, onde eu crio aqui o Cluster Kubernetes com o Kind e faço a instalação do Istio.

**[04:19]** No caso aqui, eu já executei tudo porque é a mesma coisa que a gente fez na aula anterior, no capítulo anterior. Então aqui, cubectl get all, eu tenho o cluster kubernetes rodando, cubectl get pod, aqui no caso, Tem também nada, é get all, get pod, mesma coisa. Mas se eu vir aqui, cubectl, get all, "-n", isto, system, eu tenho aqui, opa, isso, opa, faz certo que dá certo, isto, system, tá lá, eu tenho aqui o isto instalado, da mesma forma que a gente fez antes. E agora, eu quero mostrar para você só a aplicação, só o Bookinfo, sem mexer em ishos, sem nada disso por enquanto, só para você ver como é que é a aplicação funcionando. Então, eu tenho aqui também um outro manifesto, que eu vou colocar aqui, e esse cara também vai estar disponível aí para você, para você fazer esse deploy inicial, certo?

**[05:23]** e a gente vai fazer o seguinte, vamos executar aqui, cubectl apply-f manifesto vou deixar no namespace default mesmo, não tem problema nenhum e aí aqui ele vai fazer a criação, aqui no caso foi do detail, mas eu tenho aqui o product page, tenho aqui o reviews, e aí eu tenho aqui 1, 2, 3, tem aqui as três versões, os três deployments eu tenho aqui o service do reviews, o rating, o service também, e aqui o detail Então agora, se eu vir aqui com o BCTL, get all, eu tenho aqui os meus quatro serviços, eu tenho aqui os meus pods e aqui no caso os deployments e os replicasets. Esse aqui é o setup padrão, sem nada, não tem isho, não tem nada aqui. O que a gente está rodando aqui agora é Kubernetes nativo.

**[06:16]** Vou só testar esse cara para a gente ver ele funcionando. Aqui, no caso, o Surface utiliza a porta 9080, o Product Page. Como eu estou utilizando aqui o Product Page, eu vou acessar aqui direto por ele, que vai ser o meu front-end, certo? No caso aqui, como eu estou utilizando o KIND, e você pode estar utilizando aí também, eu vou criar aqui o kubectl port forward. Deixa eu aumentar aqui um pouquinho. Port forward service barra product page e aí foi 90 80 né 90 80 a beleza deixou abrir aqui navegador pra gente acessar e testar esse cara, se eu vir aqui localhost 2.9080 aqui no caso é o serviço e mostra que está tudo funcionando e me dá aqui o status de tudo e aí eu posso botar aqui o product page Vou entrar aqui em Product Page, e aí eu tenho aqui a aplicação, ele fala sobre o livro William Shakespeare, e aqui tem os Reviews, então aqui ele está pegando o Detail, são os detalhes aqui do livro, e aí está populando aqui as informações, e aqui embaixo eu tenho os Reviews, isso aqui é um Review, isso aqui é um outro review e percebe que aqui eu tô com a estrelinha vermelha então ele tá acessando a versão 3 da minha aplicação de reviews e aí ele tem aqui também o comentário aqui no caso é o review e aqui no caso o rating então ele tá chamando o rating

**[07:57]** Se eu ficar aqui atualizando, olha lá, ele foi para a versão 2, que é com a estrelinha preta, mas está acessando o rating. Em algum momento, se eu chamar aqui de novo, ele provavelmente, olha lá, não apareceu aqui o rating, não apareceu aqui a classificação, só o review. Então, essa é a aplicação justamente utilizando todos os componentes. Você percebe que o tráfego aqui do Reviews, ele está ainda aleatório. Não tem um controle sobre esse tráfego. Ele está fazendo ali esporadicamente. A gente vai trabalhar aqui com o Virtual Service. Nós vamos trabalhar também com o Destination Rule para você entender como fazer um controle do tráfego de toda essa uma aplicação um ponto muito importante que eu quero alinhar aqui com você como eu quero mostrar para você os conceitos básicos e eu quero mostrar para você tudo funcionando de forma isolada nesse momento depois a gente vai colocar em conjunto as próximas aulas eu vou abordar só aqui a parte de review ok eu vou mostrar para você o virtual service o Destination Look tudo rodando aqui no Review Service Depois a gente vai evoluir e colocar tudo isso pra trabalhar em conjunto. Fechado? Então, agora você já conhece a aplicação. Faz o deploy dela aí também. Vai estar disponível aqui pra você também. E vamos seguir aqui pro próximo vídeo.

---

← [Conceitos Básicos](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a03-conceitos-basicos.md) · [Istio Injection](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a05-istio-injection.md) →
