---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 2
titulo: "Bind Mount"
duracao: "07:05"
status: transcrita
conteudo_id: 524
video_id: "bf75f862-15e0-4b40-a8f6-174f8f893702"
temas: []
---

# Bind Mount

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Introdução](../m17-docker-volume/dp05-m17-a01-introducao.md) · [Particularidades do Bind Mount](../m17-docker-volume/dp05-m17-a03-particularidades-do-bind-mount.md) →

## Transcrição

**[00:00]** O primeiro tipo de volume de storage que eu posso trabalhar aqui no Docker é o volume do tipo bind. Como é que funciona esse cara? Aqui eu tenho a minha máquina, o meu host. E aqui eu tenho o container em execução. O volume, o storage do tipo bind, ele trabalha da seguinte forma. Eu tenho aqui o file system, o sistema de arquivos da minha máquina certo e aí o que que eu faço com o tipo bind eu pego o diretório do container e vinculo com um diretório aqui do meu file system direto do diretório da minha máquina do meu host certo então dessa forma eu vou ter o diretório da minha máquina mapeado em um diretório da minha máquina, do meu host. Certo? Então, dessa forma, eu vou ter o diretório da minha máquina mapeado em um diretório do container.

**[00:49]** Parecido vai ali com o bind de porta, né? Onde eu pego ali uma porta e vinculo com a porta do container. Aqui eu estou fazendo algo parecido. Estou pegando um diretório do meu computador aqui, do meu host, e mapeando com o do container e para trabalhar com o volume com o storage do tipo bind eu vou fazer da seguinte forma eu vou abrir aqui o meu terminal e vou fazer o seguinte eu tô aqui no meu diretório se eu der um ls não tem nada aqui no meu diretório e aí eu vou fazer o seguinte eu vou criar uma pasta aqui no meu diretório e aí eu vou fazer o seguinte eu vou criar uma pasta aqui no meu diretório aula e eu vou mapear esse diretório no container que eu vou criar então vou criar aqui mkg aula underscore vol dessa forma aqui e aí eu vou fazer o seguinte agora que eu tenho esse diretório botar aqui um ls eu vou criar o meu container e mapear esse diretório direto lá como um volume.

**[01:49]** Então, para isso, eu vou executar aqui o comando docker container run, menos it, para entrar em modo iterativo. Se criar um container no modelo normal, sem mapear nada, eu colocaria aqui, né? O Ubuntu, barra bin, barra bash. Dessa forma aqui. Mas, como eu vou fazer aqui o bind, eu vou vincular esse diretório com o container, eu tenho que passar um parâmetro aqui que vai ser o mount, onde eu vou montar um diretório dentro do meu container e aí aqui eu tenho alguns parâmetros que eu tenho que passar o primeiro é o type qual é o tipo de montagem qual é o tipo de mount que eu vou utilizar aqui no caso vai ser o bind porque eu vou pegar um volume vou pegar um diretório e vou mapear com o meu container, mapear como um diretório no meu container.

**[02:48]** Então, vou utilizar aqui o bind. Depois disso, eu tenho que passar o source, que é o diretório que vai ser utilizado como source, como fonte no meu container, que no caso aqui, o source vai ser o quê? Vai ser o diretório aqui local da minha máquina. Então, eu vou vir aqui e vou colocar, no caso, esse diretório aula vol. Então, aqui para me ajudar, facilitar aqui a minha vida, eu vou botar aqui um pwd, que ele vai pegar, vou botar aqui um dólar, abre parênteses, PWD, fecha parênteses, onde eu vou executar aqui o comando PWD, aqui no meu terminal, onde ele me dá o diretório que eu estou atualmente e vou concatenar aqui com o aula underscore vol, para poder pegar aqui o diretório aula vol, que foi o que eu acabei de criar. Definido aqui o source, eu vou colocar o target, que é justamente o diretório que eu vou apontar lá no container. Qual o diretório no meu container vai ser aqui o meu diretório aula vol.

**[04:00]** E aí eu vou botar aqui o barra app. Que a gente já está cansado de utilizar aqui na então dessa forma eu tô montando um diretório utilizando o volume utilizando o Stories do tipo bind onde o Sassi vai ser o meu diretório aula vol que eu defini aqui e o target não diretório aula vol, que eu defini aqui, e o target, o diretório do meu container vai ser o barra app. Esse cara funciona bem parecido com o bind de porta, onde eu coloco o número da porta da minha máquina com o número da porta do container. Então, agora eu vou executar. Aqui, no caso, eu estou com o docker limpo, não tem nada aqui. Eu vou baixar aqui a imagem do Ubuntu e beleza, executei aqui.

**[04:48]** Eu estou com o container em modo interativo aqui no meu terminal. E aí eu tenho aqui, olha aqui, o barra app está aqui criado. Se eu entrar aqui no barra app, um é essa ó tá vazio se eu vir aqui deixa eu abrir aqui um outro terminal vir aqui ó ceder aula é aula vol aqui ó vazio também né e agora eu viro aqui e sei lá, vou botar aqui, echo, sei lá, teste, aula, volume, tá? Vamos botar aqui dentro de um arquivo, né? Aula.txt, vou botar aqui em minúsculo, aula.txt, executo, tá lá, ó, o arquivo aula.txt, se eu der um cat aqui, tá lá aula.txt e se eu vir aqui, der um ls, tá lá aula.txt também.

**[05:53]** Se eu executar aqui sem problemas o meu container, utilizando aqui o volume, persistindo aqui as informações, todas lá no diretório AulaVol, utilizando o recurso de bind, pegando aqui e fazendo esse vínculo. Agora, o que acontece se eu, eu por exemplo criar um arquivo aqui eu aqui de fora eu criar um arquivo vou vir aqui vou fazer a mesma coisa novo arquivo arquivo certo dessa forma poderia fazer aqui dessa forma assim também fazendo aqui o append e eu vou botar novo arquivo.txt executo dou um ls tá aqui ó se eu vir aqui agora ls tá lá o novo arquivo aqui ó da mesma forma então dessa forma eu consigo pegar e vincular o diretório da minha máquina local do meu host com o meu container

---

← [Introdução](../m17-docker-volume/dp05-m17-a01-introducao.md) · [Particularidades do Bind Mount](../m17-docker-volume/dp05-m17-a03-particularidades-do-bind-mount.md) →
