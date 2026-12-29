---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Tráfego de Rede - Primeiros Passos"
aula: 6
titulo: "Destination Rule"
duracao: "10:10"
status: transcrita
conteudo_id: 1397
video_id: "f0a78296-0dfd-43d4-9e12-e8078cb4005e"
temas: []
---

# Destination Rule

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Tráfego de Rede - Primeiros Passos](dp22-m02-trafego-de-rede-primeiros-passos.md)

← [Istio Injection](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a05-istio-injection.md) · [Virtual Service - Configuração baseada em peso](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a07-virtual-service-configuracao-baseada-em-peso.md) →

## Transcrição

**[00:00]** Agora sim, agora que a gente tem aqui definido o Issue Injection, vamos começar a fazer a configuração aqui do nosso tráfego de rede, utilizando os componentes aqui do Issue. Vamos começar pelo Destination Rule, certo? Como eu disse aqui antes, O Destination Rule, ele vai criar os meus grupos, os meus agrupamentos de destino. Ele vai pegar diversos pods, que tem versões diferentes, que tem comportamentos diferentes, features e por aí vai, mas que são da mesma aplicação, e vai fazer o agrupamento em versões diferentes. Vai definir os destinos que eu vou poder trabalhar.

**[00:45]** Ok? Mas para a gente criar aqui corretamente o Destination Rule, vamos antes analisar aqui o manifesto Kubernetes que a gente está utilizando aqui para a aplicação. Vamos dar uma olhada aqui nos três deployments da minha aplicação de review, certo? Eu tenho ali o service, que vai ser ali o meu ponto de comunicação, o meu ponto de acesso a esses pods, e eu tenho três deployments diferentes, um com o Reviews versão 1, outro com 2 e o outro com 3, ok? E o service que vai fazer a concentração de todos. Por que ele faz a concentração de todos? Como é que está configurado esse service e os pods? Se a gente olhar no deployment, cada versão da minha aplicação de review, ela tem aqui duas labels definidas. Eu tenho a label app reviews e eu tenho a label versions v1, v2 e v3. Então, cada deploy tem a label app de reviews e tem também a versão que vai ser a versão do meu deploy da aplicação reviews.

**[01:54]** Certo? Se a gente olhar aqui o service, o service utiliza como seletor, como selector, o app reviews. Então não importa qual é a versão, ele vai colocar todos ali como o ponto de acesso desse service. E aí, conforme eu for fazendo a requisição, ele vai fazendo o balanceamento de uma forma descontrolada, como a gente já viu aqui no diagrama, quando eu expliquei lá a configuração original, certo? Só que eu não quero isso. Eu quero agora criar grupos de versão dessa aplicação. Eu quero ter um review onde só a versão 1 vai ser um destino. Eu quero ter um grupo onde só a versão 2 vai ser o destino e a versão 3 vai ser o destino. Não importa a quantidade de réplicas que eu vou ter em cada um.

**[02:48]** O que importa é a versão da aplicação. Então, o que eu vou fazer? Eu vou adicionar aqui o meu destination rule, ok? Então, eu vou vir aqui e vou criar o meu primeiro manifesto, que vai ser o manifesto da Destination Rule, destinationrule.yml, certo? Legal. Então, eu já tenho aqui o meu YAML, o YAML do Destination Rule, que eu vou colocar aqui e vai ficar disponível para você aí na plataforma, vai estar aí embaixo. E vamos entender o que tem aqui de configuração, como é que está configurado aqui esse Destination Rule.

**[03:34]** Primeiro, a estrutura inicial aqui é a mesma de qualquer manifesto. Eu tenho aqui o API version, eu tenho o kind, eu tenho o metadata e eu tenho o spec. O que vai mudar aqui, claro, é o API version, porque eu vou trabalhar com o API version do issue, networking issue.io barra v1. Esse é o API version atual. O kind, eu vou definir qual é o tipo, que no caso, DestinationRule, eu estou criando aqui os meus destinos, o metadata eu estou definindo aqui o nome, vou definir aqui o name desse DestinationRule, o spec já tem aqui a especificação desse meu objeto, o primeiro campo que eu vou colocar aqui é o campo host, o que é esse campo host? Ele define o nome do host que vai ser o meu endereço de destino. Pô, Fabrício, não entendi. Vamos lá, deixa eu desenhar aqui no gráfico. Deixa eu puxar aqui para o lado e vamos lá. Aqui eu tenho o meu service, certo? E qual é o nome do meu service?

**[04:43]** No caso aqui, o nome do meu service é justamente Reviews, beleza? Dessa forma aqui. E aí, é claro, aqui para cá, ele vai estar agrupando os meus pods. Versão 1, versão 2, versão 3 e por aí vai, certo? Deixa eu colocar aqui bonitinho. Legal, aqui, botei aqui mais bonitinho os pods. Versão 1, versão 2, versão 3. E aí, o service está dessa forma. Quando eu coloco aqui o meu destination rule, vou botar aqui o destination rule, e eu preciso definir aqui o meu host, eu vou utilizar o nome do host que vai ser utilizado para chegar nesse destination rule. Como eu estou trabalhando aqui com service, qual vai ser esse host? Vai ser, no caso, reviews.

**[05:42]** Por quê? Como é que eu faço para acessar essa aplicação aqui, para poder acessar esse serviço, não importa que a quantidade de versões, mas como é que eu faço para acessar os pods desse serviço? Eu vou utilizar o Host Reviews. Eu preciso colocar o nome do meu serviço, eu tenho o DNS interno do Kubernetes, ele vai fazer a resolução e vai chegar no meu serviço aqui, que vai ser o Reviews. e aí ele vai fazer o direcionamento. Então, quando eu vou definir o host no meu destination rule, eu preciso me atentar a isso. Eu vou, basicamente, pegar aqui o nome do meu service, ok? E esse host, ele funciona tanto para o domínio simples, aqui no caso o nome do service, Ou eu posso colocar o domínio completo aqui no caso do Kubernetes. Posso colocar aqui, no caso, reviews.default.svc.cluster.local. Eu posso colocar o full name aqui para ele resolver também.

**[06:51]** Então, mesmo que você tenha hosts iguais ou em namespaces separados, você pode definir o host dessa forma, certo? Se você quiser colocar um host em outro namespace, você consegue fazer dessa forma, certo? de uma forma geral a gente acaba colocando assim host reviews e tá de boa ok legal então aqui é o meu host vou colocar aqui reviews que basicamente vai ser o nome do meu service agora vem a parte mais importante Não que o roxo não seja, mas o roxo vai identificar o meu service. Mas o subset vai ser a parte mais importante porque eu vou começar a fazer o meu agrupamento. Então, como é que eu faço para configurar o meu subset?

**[07:42]** Você vai definir o nome do seu subset, que no caso aqui vai ser V1, V2 e V3, porque eu estou trabalhando com versões diferentes, então eu decidi colocar dessa forma. E junto com o nome, você vai colocar as labels que definem esse subset, as labels que definem esse agrupamento. que no caso é a versão de cada pod. Então, no service, eu vou ter aqui selecionado, vou voltar aqui no arquivo, eu vou ter aqui selecionado pelo nome da aplicação, appreviews, certo? No caso aqui do destination rule, eu vou colocar a versão. Ah, por que eu não preciso colocar ali o nome da aplicação WebReviews? Porque, cara, eu já tô referenciando aqui pelo host. Então, tá tudo certo. Aqui, então, eu tô criando três versões diferentes, três agrupamentos diferentes, subsets diferentes.

**[08:43]** onde eu vou separar aqui pela versão utilizando o elemento chave version e o valor, no caso, reveal. Certo? Então, isso aqui define o destination rule. Fabrício, tem mais coisa para eu colocar aqui? Tem. Depois a gente vai ver, mais para frente, questões de balanceamento de carga, algoritmo de balanceamento e tudo mais. Mas, agora, isso aqui já vai atender. Com o BCTL, apply. coloco aqui ó no caso o DestinationRule executo beleza lá ele criou se eu olhar aqui agora cubectl get destination rule eu vou ter ali ó o meu DestinationRule criado posso até fazer aqui no caso um describe cubectl describe Destination Rule vai ter aqui a configuração que eu fiz, onde eu tenho os subsets, os meus agrupamentos, baseado aqui na chave valor version v1, v2 e v3.

**[09:49]** Beleza, então até aqui eu consegui criar os meus agrupamentos de destino e criei ali os destinos que eu quero enviar às minhas rotas. Agora eu vou fazer as regras de redirecionamento utilizando o Virtual Service. Então, bora lá!

---

← [Istio Injection](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a05-istio-injection.md) · [Virtual Service - Configuração baseada em peso](../m02-trafego-de-rede-primeiros-passos/dp22-m02-a07-virtual-service-configuracao-baseada-em-peso.md) →
