---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Traefik"
aula: 3
titulo: "Criando a Aplicação de Exemplo"
duracao: "08:57"
status: transcrita
conteudo_id: 198
video_id: "9d5b8027-a380-4018-94b6-304cc6c4607a"
temas: []
---

# Criando a Aplicação de Exemplo

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Traefik](dp15-m26-traefik.md)

← [Instalação](../m26-traefik/dp15-m26-a02-instalacao.md) · [Configurando Rota](../m26-traefik/dp15-m26-a04-configurando-rota.md) →

## Transcrição

**[00:00]** Antes de começar com a configuração, é bom entender quais são os elementos que a gente vai trabalhar aqui para criar essa rota no Traffic. O primeiro deles é o endpoint, que é onde entra a minha requisição. Aí eu posso ter um endpoint web, um websecure, que no caso vai ser um HTTPS, eu posso ter um UDP, eu posso ter um TCP, enfim, eu posso ter vários tipos de endpoints diferentes. Eu tenho o router, que vai conectar o endpoint aos services, e também vai fazer o tratamento das requisições no meio desse encaminhamento, e é o router que aplica os middles. Além disso, eu tenho os middles, que são tratamentos aplicados no router antes de encaminhar aos services.

**[00:48]** E eu tenho os services, que é o service do Kubernetes que a gente já viu no treinamento. Então agora, e como eu falei antes também, o Traffic Ingress Controller utiliza os Custom Resource Definitions para configurar as rotas, que até dá para usar os manifestos do Ingress, mas o interessante é utilizar os CRDs para evitar a quantidade de annotations lá no meu Ingress. E para a gente conferir se está tudo certo, se eu posso trabalhar com o CRD, eu vou dar uma verificada se eu já tenho eles registrados aqui no meu então eu executo aqui API executo aqui ó, eu tenho aqui os meus já a cada chave, aqui eu tenho o Ingress Router, eu tenho os Meadows, tá tudo aqui já tudo que eu preciso. Então a gente já pode partir para configuração, eu vou criar aqui o arquivo de Ingress Router, opa, vou botar aqui ó ingressRoute que representa a minha rota meu route e dentro dele eu vou ter o .container.us

**[02:28]** barra opa, v1 alfa1 agora vou botar aqui o kind que vai ser o ingress route metadata name vai aparecer o ingressRoute metadata name ingressRoute colocar aqui nome simples e aqui eu vou colocar a especificação a primeira coisa que eu vou colocar aqui na especificação é justamente o meu entry point certo os meus entry points não me engano aqui é mais certo entry points no caso aqui eu vou colocar web mas eu poderia ter outros, poderia ter websecure, poderia ter udp, tcp, eu posso ter aí uma porrada mas eu só vou ter aqui o entry point e agora eu vou colocar os routes que vai ser as regras de rota aí eu vou colocar aqui o match porque eu vou começar a criar aqui as regras e eu tenho aqui algumas funções que eu posso utilizar no caso para colocar minhas regras de rota no caso aqui eu vou criar uma rota simples onde eu vou ter aqui o meu host certo e o meu host vai ser veronese.net coloca aqui o meu kind vai ser uma rule isso aqui é uma regra e vou botar aqui os

**[04:12]** services que eu vou utilizar nessa regra e no caso é lá o meu nginx service a porta vai ser a 80 e beleza vou agora aplicar esse cara e o bcp l a pai f vou botar aqui o ingressRoute, apliquei ingressRoute deixa eu conferir aqui container, ah!

**[05:00]** traffic faz certo que dá certo route. Vamos dar um describe aqui. Describe, ingress route, está lá a minha regra e aqui os dados do meu ingress route. Ok, vamos dar uma olhada agora lá no meu browser. Vou colocar aqui veronese.net tá funcionando já o meu nginx a minha rota funcionando posso testar aqui também com um curl, abri aqui meu bash, tá funcionando também vamos lá, http://veronese.net, bateu aqui, tranquilo, welcome to Nginx e funcionou de boa, então consegui criar aqui a minha regra, só que como eu falei eu consigo fazer uma composição de regras ali incluir mais algumas coisas e o traffic tem várias funções que eu posso utilizar posso utilizar o host como coloquei ali posso colocar path eu posso colocar sei lá um

**[06:41]** método http eu posso colocar prefixo, posso colocar conteúdo de header, então eu vou alterar aqui o meu o meu ingress route para, por exemplo, aceitar apenas se eu tiver o host veronese.net e o meu header só aceitar caso tenha userKey, virgula, test.

**[07:32]** Então, eu só vou fazer o redirecionamento se tiver esses dois aqui, o host e o header. Eu vou colocar junto com o material da plataforma, junto com esse vídeo, junto com o material da plataforma, junto com esse vídeo, uma tabela com todas as funções que eu posso utilizar explicando direitinho o que eu posso utilizar como combinação. Então aqui no caso eu incluí essa regra, salvei aqui, vou aplicar, apliquei aqui, beleza, vou botar um describe aqui só para a gente dar uma olhada tá lá, já está aqui um header também se eu vier aqui no browser, olha lá, já não funciona porque eu não coloquei o header aqui mas se eu executar aquele mesmo comando do curl aqui sem nada também não recebe mas se eu colocar aqui o meu header ele já vai funcionar userKey test funcionou porque porque obedece a regra que está lá no meu ingress route eu tenho o host e tenho o dado no header, então eu posso fazer essa combinação aí, como eu falei a tabela vai estar aí junto na plataforma

---

← [Instalação](../m26-traefik/dp15-m26-a02-instalacao.md) · [Configurando Rota](../m26-traefik/dp15-m26-a04-configurando-rota.md) →
