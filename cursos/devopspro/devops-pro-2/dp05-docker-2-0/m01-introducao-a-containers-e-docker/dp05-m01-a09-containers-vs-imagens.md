---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Introdução a Containers e Docker"
aula: 9
titulo: "Containers vs Imagens"
duracao: "03:49"
status: transcrita
conteudo_id: 455
video_id: "250d5863-44db-43e4-9f4d-e90a338eeaeb"
temas: []
---

# Containers vs Imagens

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Introdução a Containers e Docker](dp05-m01-introducao-a-containers-e-docker.md)

← [LxD](../m01-introducao-a-containers-e-docker/dp05-m01-a08-lxd.md) · [Arquitetura do Docker](../m01-introducao-a-containers-e-docker/dp05-m01-a10-arquitetura-do-docker.md) →

## Transcrição

**[00:00]** Mas antes da gente falar sobre Docker, aprofundar na arquitetura do Docker e dar os primeiros passos com ele, eu quero falar com você sobre dois conceitos que são muito importantes que você entenda para que fique claro a utilização de containers e do Docker. Ele é o conceito de imagem e de container. Container, como eu disse, é a tecnologia, a forma de executar processos de forma isolada então quando eu falo de container é a execução desse processo mas antes do container eu tenho o conceito de imagem todo container ele tem como base uma imagem e o que que é essa imagem que é uma imagem de container que que é uma imagem docker que é uma imagem doc a imagem ela nada mais é do que todo o file system em todo o sistema de arquivo utilizado para criar o container ele funciona como se fosse o template do container lembra que eu utilizei lá o bootstrap com chroot para isolar o file system eu tive que utilizar o bootstrap para pegar todo o file system Eu tive que utilizar o Bootstrap Para pegar todo o file system Que eu ia utilizar para Isolar, para executar o meu processo Isolando o file system E também isolando Com o namespace É exatamente isso, a imagem Ela vai ter o file system Então ela é o template do container Como se fosse o Bl blueprint de um projeto.

**[01:27]** Então, toda vez que eu quero criar um container, eu vou ter aqui a imagem como base, porque eu preciso ter o file system justamente para executar o meu container. Da mesma forma que eu tenho que ter um blueprint para criar um prédio, para criar um projeto de um carro, para criar o que eu quiser. E a partir desse projeto, desse blueprint e desse file system que é criado com a imagem, eu posso criar não só um container, mas eu posso criar vários containers, vários prédios, vários carros e por aí vai. Então, sempre que eu falo em imagem em container, eu vou ter uma imagem que pode ser criada e depois vários containers como base.

**[02:17]** Então, o que vai ter dentro da imagem? Tudo que é necessário para executar o meu projeto é a dentro de um container então vai funcionar aqui ó mais ou menos dessa forma certo então a partir de uma imagem eu posso criar ó vários containers como base a gente vai estudar mais sobre essa construção da imagem, sobre a construção desse container, o que é esse file system que vai para a imagem, qual é a tecnologia utilizada para isso, mas é importante você entender esse conceito. A imagem vai ter tudo que é necessário para criar o container. Se você vem de programação, eu gosto de fazer uma comparação com programação orientada objeto, onde a imagem é como se fosse a classe da programação orientada objeto, onde eu tenho todos os métodos, todos os atributos, tenho lá especificado o comportamento e as características daquela classe e o container é o objeto, ele é a instância que eu utilizo para trabalhar, para manipular outros objetos.

**[03:31]** No caso aqui eu tenho o container executando a aplicação que pode se comunicar com outras aplicações ou não. O princípio é basicamente esse. Então entendido esse conceito de imagem e de container vamos agora entender finalmente a arquitetura do Docker.

---

← [LxD](../m01-introducao-a-containers-e-docker/dp05-m01-a08-lxd.md) · [Arquitetura do Docker](../m01-introducao-a-containers-e-docker/dp05-m01-a10-arquitetura-do-docker.md) →
