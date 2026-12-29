---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Introdução a Containers e Docker"
aula: 10
titulo: "Arquitetura do Docker"
duracao: "06:42"
status: transcrita
conteudo_id: 456
video_id: "0f3b6220-9143-4aef-88a7-188b74afbdd8"
temas: []
---

# Arquitetura do Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Introdução a Containers e Docker](dp05-m01-introducao-a-containers-e-docker.md)

← [Containers vs Imagens](../m01-introducao-a-containers-e-docker/dp05-m01-a09-containers-vs-imagens.md) · [Arquitetura do Docker mais a fundo](../m01-introducao-a-containers-e-docker/dp05-m01-a11-arquitetura-do-docker-mais-a-fundo.md) →

## Transcrição

**[00:00]** Bom, show de bola, você entendeu mais sobre a evolução dos containers, o que é o LXC, o que é o LXD, como eles ajudaram a desenvolver mais esse conceito do doc, todo esse ferramental que ele nos dá, entendeu o conceito de imagens, de container, a base para se começar a trabalhar com containers e com Docker você já tem. Mas agora vamos entender melhor como funciona a arquitetura do Docker antes da gente começar a botar a mão na massa. Para começar, o Docker é composto de três elementos na sua arquitetura. Eu tenho aqui, deixa eu mostrar aqui a tela para você. arquitetura eu tenho aqui deixa eu mostrar aqui a tela para você eu tenho aqui o primeiro elemento que é o docker-demo certo também chamado de docker-d esse cara de container vão estar aqui no docker daemon o docker daemon é que vai trabalhar com esses caras quando eu falo também nos containers quem vai criar vai ser aqui é o docker daemon ele que vai gerenciar network volume todos os objetos que eu vou utilizar ali para criar os meus containers docker o docker da Moe é que vai criar e manipular beleza bom então esse é o docker da Moe é importante também falar que o docker de uma e vai rodar numa máquina na sua

**[01:44]** máquina local no servidor quando a gente falar de docker swon vai rodar numa máquina na sua máquina local no servidor quando a gente falar de docker swarm eu posso ter vários servidores rodando vários docker dimon e essa máquina que hospeda o docker dimon nós chamamos de docker host opa docker e cor ruim aqui docker host certo então o docker demon é o elemento do docker responsável por gerenciar os objetos do docker imagens containers networks volumes e o docker host é a máquina que hospeda o docker demon quando a gente está trabalhando aqui local o docker demon tá rodando local o docker host é a queda o docker-demon quando a gente está trabalhando aqui local o docker-demon tá rodando local o docker host é a minha máquina meu notebook no desktop por aí vai e eu também tenho o docker client o docker client é o elemento que vai interagir com o docker-demo então quando eu digito lá o comando docker container run ou docker run eu tô utilizando docker client para me comunicar com o docker-demo para criar o meu container no docker-demo certo por Fabrício mas o docker client ele é um elemento separado ali do docker da mão putz eu trabalho aqui local e tal executa os meus comandos tudo localmente sim ele pode funcionar dessa forma docker client docker da mão podem estar instalados no mesmo docker host certo mas você pode também ter o docker client instalado na sua máquina e você tá acessando um docker host remoto você pode estar acessando um

**[03:26]** servidor que tá executando ali o docker daemon ou você pode também utilizar uma API um SDK do docker que você vai acessar ali remotamente sim isso é possível também e eu vou mostrar aqui para você mas você vai utilizar o docker client para isso beleza bom entendido aqui é o docker client eu tenho um último elemento que é o docker registry o que que é o docker registry o docker registry ele é o repositório de imagens de container de imagens docker porque toda vez que eu preciso criar uma imagem que eu vou trabalhar ali com uma imagem que vai ser o template para criar o meu container eu quero distribuir essa imagem nada não quer ficar construindo ali o tempo inteiro que um projeto eu quero cara mandar para o meu cliente mandar para as pessoas da minha equipe para testar.

**[04:28]** E o Docker Registry vai servir justamente para isso. Como repositório para você enviar e disponibilizar as suas imagens de containers, suas imagens Docker, para você conseguir executar containers a partir dessa imagem de qualquer lugar. É claro que você pode ter um Docker Registry público ou um Docker Registry privado. Você consegue alternar isso tranquilamente. Hoje, quando a gente fala de Docker Registry, o principal Docker Registry que nós temos hoje é o Docker Hub, que está lá em hub.docker.com a gente vai visitar esse cara ainda mas é esse aqui, é o principal serviço de Docker REST é o principal serviço de repositório de imagens Docker mas você pode utilizar ele de forma pública ou privada, você pode pagar para utilizar ele com uma conta com imagens privadas, mas você pode também utilizar diversos outros serviços de Docker REST, cada Cloud Provider tem ali um serviço de agências privadas e mais você pode também utilizar diversos outros serviços de docker hash cada cloud provider tem ali um serviço de docker hash temos o AWS tem ali o Elastic container hash o Azure tem o ACR que é o Azure container hash tem diversas opções hoje no mercado. Mas o mais conhecido é o Docker Hub.

**[05:46]** Então, eu tenho esses três elementos aqui. O Docker Daemon, que vai gerenciar os objetos do Docker. Eu tenho o Docker Client, que vai fazer essa comunicação com o Docker Daemon. E eu tenho o Docker Registry, que vai ser o meu repositório de imagens Docker. Como se fosse o GitHub dos repositórios Git. Onde você vai trabalhar com código no GitHub. E aqui no caso, no Docker Registry, utilizando o Docker Hub, você vai utilizar imagens Docker. Esse aqui é um overview. Olhando assim de cima, a arquitetura do Docker funciona dessa forma. viu olhando assim de cima a arquitetura do dock funciona dessa forma mas eu quero que você entenda mais a fundo como funcionam esses componentes como é que a execução de containers é feita no dock pra gente ir pra prática então agora vamos fazer o seguinte vamos abrir o capô do docker da gemo entender como ele funciona por dentro

---

← [Containers vs Imagens](../m01-introducao-a-containers-e-docker/dp05-m01-a09-containers-vs-imagens.md) · [Arquitetura do Docker mais a fundo](../m01-introducao-a-containers-e-docker/dp05-m01-a11-arquitetura-do-docker-mais-a-fundo.md) →
