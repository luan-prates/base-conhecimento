---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Troubleshooting"
aula: 8
titulo: "Docker exec"
duracao: "02:15"
status: transcrita
conteudo_id: 575
video_id: "866c71ad-1287-4355-82dc-638a9d1ce0bb"
temas: []
---

# Docker exec

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Troubleshooting](dp05-m24-troubleshooting.md)

← [Docker Stats](../m24-troubleshooting/dp05-m24-a07-docker-stats.md) · [Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, por último eu quero mostrar aqui para você o comando docker exec. O docker exec a gente já utilizou aqui. Ele serve para você executar um comando dentro do container. Mas eu também posso utilizar ele para habilitar o terminal e interagir direto com o container. Deixa eu mostrar aqui um exemplo. Se eu executar aqui, docker container ls. Eu vou ter aqui os meus containers. Pego aqui o id docker container ls eu vou ter aqui os meus containers, pego aqui o id do container e se eu executar aqui ó, docker no caso não é container né, docker exec, colocando aqui o id do container e depois o comando, ele vai pegar o comando ls e executar dentro do container no diretório que ele estiver no momento no caso aqui, o conversão temperatura, eu criei ele definindo o workdir, o barra app.

**[00:49]** Então, ele vai executar direto lá no barra app. Aí vai estar os arquivos e diretórios que estão dentro do diretório barra app. Só para a gente confirmar, eu posso colocar aqui o pwd e aí mostra aqui para mim, barra app, que é o diretório ali que eu tô nesse momento no container mas eu posso utilizar também o docker exec passando aqui o it para entrar em modo interativo e habilitar o tty e passando aqui o id do container eu também consigo passar qual terminal que eu quero utilizar no caso aqui eu quero utilizar o Bash mas poderia utilizar o SH também inclusive dependendo da distribuição que você utilizou como base com a imagem que você utilizou como base aqui você não vai ter o Bash então é importante você saber também se eu colocar eu eu vou ter aqui o terminal habilitado para trabalhar com o meu container.

**[01:47]** Eu consigo acessar o meu container tranquilamente. Se eu sair, eu saio do meu container. Se eu vir aqui e colocar SH, ele vai habilitar aqui o terminal SH. Então, dessa forma, eu consigo executar comandos direto de dentro do meu container ou abrir tal terminal e trabalhar aqui direto e aí eu tenho diversas possibilidades aqui para fazer alguns testes aqui com meu container

---

← [Docker Stats](../m24-troubleshooting/dp05-m24-a07-docker-stats.md) · [Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a01-introducao.md) →
