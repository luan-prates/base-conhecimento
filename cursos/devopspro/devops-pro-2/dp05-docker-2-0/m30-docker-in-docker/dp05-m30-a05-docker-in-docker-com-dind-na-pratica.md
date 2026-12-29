---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker in Docker"
aula: 5
titulo: "Docker in Docker com DinD na prática"
duracao: "08:19"
status: transcrita
conteudo_id: 621
video_id: "6c063eff-6c69-4449-b9b3-30cbb5d8daa5"
temas: []
---

# Docker in Docker com DinD na prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker in Docker](dp05-m30-docker-in-docker.md)

← [Docker in Docker com DinD](../m30-docker-in-docker/dp05-m30-a04-docker-in-docker-com-dind.md) · [Nosso projeto rodando em container e criando containers](../m30-docker-in-docker/dp05-m30-a06-nosso-projeto-rodando-em-container-e-criando.md) →

## Transcrição

**[00:00]** Vamos lá, então vamos criar aqui o nosso container docker para criar containers docker. Um ponto muito importante aqui é que existe uma imagem específica para isso já criada lá no docker hub. Então eu vou vir aqui e vou entrar em hub.docker.com E se eu procurar aqui por docker, eu vou ver aqui, eu tenho aqui embaixo cadê cadê cadê aqui tá em docker deixa eu procurar mais aqui aqui ó eu tenho a o repositório do docker do projeto docker e aqui em tags eu tenho cadê aqui ó o docker em docker, o dind. No caso aqui, tem mais aqui embaixo o que eu vou utilizar.

**[00:48]** Deixa eu procurar aqui, melhor, procurar aqui, ó, dind. Cadê, cadê, cadê, cadê? Bom, ah, tá aqui, tá aqui, ó. Essa imagem aqui que eu vou utilizar, certo? Então, vamos lá. Primeira coisa que eu vou ter, certo? Então, vamos lá. Primeira coisa que eu vou ter que fazer é executar aqui o container. docker container run menos d. Eu vou colocar aqui o nome dele, eu vou botar um nome específico nele aqui de dindetest, certo? E um ponto aqui muito importante é que, como eu estou criando um ambiente isolado dentro dele, ele vai ter um daemon e vai ter o ambiente próprio, eu tenho que rodar, como eu disse antes, em modo privilegiado.

**[01:36]** Como eu disse também no capítulo de segurança, dessa forma aqui eu estou criando um container que tem praticamente todos os acessos às capacidades do Linux então cara esse esse container aqui ele é um ponto sensível em relação à segurança você tem que ter isso em mente e tomar todos os cuidados necessários para utilizar certo feito? Feito isso aqui, o que eu vou fazer? Eu vou utilizar aqui o Docker Dind, que é a imagem para criar esse ambiente. Lembrando que aqui, no caso, eu matei todos os containers no meu ambiente, matei aqui todas as imagens, eu estou com o ambiente Docker limpo.

**[02:25]** Agora, se eu vir aqui, eu tenho o meu container em execução e aqui no caso docker limpo, gls, eu tenho aqui só a imagem do docker. Certo? Então, aqui o meu container está criado. Se eu vir aqui, docker container run menos it, não precisa do menos it", mas o "-d", enginex. Eu criando aqui outro container, eu estou criando tudo isso aqui dentro do meu próprio docker-demon, docker-demon que está rodando aqui no meu ambiente, no docker-host, na minha máquina local. Se eu executar docker container ls, eu tenho os dois containers em execução. O indynex e aqui o docker que vai ser utilizado aqui, o docker dind, com docker em docker. Inclusive, se eu executar aqui um ps menos ef forest, ele mostra aqui para mim, inclusive, opa, deixa eu acertar aqui, ele mostra para mim a estrutura dos dois processos.

**[03:32]** Aqui, o docker em doc, que inclusive tem um docker g sendo executado dentro dele, ele mostra aqui, e aqui no Nginx não, não tem nada. o centro dele aqui ó ele mostra aqui e aqui no endnex não ó não tem nada eu tenho o dockerd da minha máquina host sendo executado e aqui dentro do container eu tenho um outro dockerd então isso já me mostra que eu tenho um docker-demo dentro do meu container mas vamos começar a trabalhar com ele aqui vamos brincar aqui com ele né deixa eu abrir aqui um outro terminal e aí eu vou executar aqui o comando docker exec menos it opa menos it d a tá com o din de teste eu botei sem o s faz certo que dá certo beleza tá aqui a não tenho não tenho bash tem aqui o shell, mas ok, ó. Funcionou. Se eu executar agora aqui, ó, docker container ls, cara, eu tenho aqui o docker sendo executado, mas não tem nenhum container.

**[04:54]** Por quê? Porque dentro do container, eu realmente não tenho nada em execução ainda. Eu só tenho aqui no meu host. Se eu vir aqui, ó, e der um zoom doc container ls eu tenho esse cara sendo executado aqui tem os dois containers e aqui eu posso também doc container run menos d enginex ele vai fazer o processo, vai executar de enginex ele vai fazer o processo vai executar o enginex aqui no meu ambiente só que agora dentro do container beleza, docker docker container ls, tá lá eu tenho agora o enginex aqui eu quero criar outro docker container run hello world.

**[05:47]** Aí vai fazer aqui todo o processo. Mas tudo isso dentro do container. Tudo isso sendo executado aqui dentro desse dockerd que está dentro do container. Fora, eu não tenho nem a imagem, não tenho nem o container aqui do hello world. Docker container rs. Eu não tenho nem a imagem, não tenho nem o container aqui do Hello World. Aqui, ó. Dock. Opa. Dock container. É ES. Ah, não tem. Ah, tem que ser o menos A, né? Porque já executou. Ah, só tenho esses dois. E agora, olha que legal. Se eu executar aqui o PS menos EF, Forest, ele vai mostrar aqui o nginx, que está rodando aqui fora do meu container, que está rodando aqui junto com o próprio container com o docker-demon.

**[06:36]** E aqui, olha que bizarra a hierarquia. Eu tenho aqui, dentro do meu docker- docker de ao melhor dentro do meu container aqui é que tá sendo executado eu tenho o docker de e aí dentro dele eu tenho aqui ó o endnex eu tenho aqui um container também do endnex então se eu criar outro lá também vai ser a mesma coisa eu vou ter dois containers do NGX rodando poderia ser outro também é porque aqui o NGX é mais fácil assim de usar como exemplo mas a lá ó eu tenho processo dentro de processo dentro de processo tudo isso é como eu disse parecendo lá o filme do Leonardo DiCaprio né o Inception sonho dentro de sonho, várias camadas onde eu tenho esse isolamento, e se eu vir aqui eu não sei se ele tem aqui um PS, aqui tem um PS também aqui dentro do container eu só tenho o Docker G e aqui o Nginx, deixa eu até botar aqui PS-EF Forest opa, Forest aqui Opa, Forest.

**[07:46]** Aqui não mostra? Deixa eu ver aqui. O que houve aqui? Aqui não está me mostrando o Forest, mas beleza. Ficou claro aqui que eu tenho aqui os dois processos e eu não tenho os outros containers. Mas aqui eu consigo ver a hierarquia toda. Então, eu consigo trabalhar com o container sendo executado dentro de container, só que com isolamento muito maior. É claro, o problema é que eu tenho que rodar em modo privilegiado, então toma cuidado com isso.

---

← [Docker in Docker com DinD](../m30-docker-in-docker/dp05-m30-a04-docker-in-docker-com-dind.md) · [Nosso projeto rodando em container e criando containers](../m30-docker-in-docker/dp05-m30-a06-nosso-projeto-rodando-em-container-e-criando.md) →
