---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 5
titulo: "Docker Restart - always"
duracao: "04:04"
status: transcrita
conteudo_id: 580
video_id: "80c49c48-5990-4796-9cd9-8d7790f4adc8"
temas: []
---

# Docker Restart - always

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Docker Restart - unless-stopped](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a04-docker-restart-unless-stopped.md) · [Docker Restart - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a06-docker-restart-docker-compose.md) →

## Transcrição

**[00:00]** Agora, vamos ver como é que funciona o Always. O Always, ele vai restartar sempre. Se você executar e ele encerrar com sucesso, se ele encerrar com erro, se você parar o container e reiniciar o Docker, ele vai funcionar também. É claro que ele não vai restartar caso você pare o container simplesmente. caso você pare o container simplesmente. Vamos ver como é que funciona aqui na prática. Eu vou parar aqui o watch, eu vou maximizar aqui o meu terminal, e vou fazer o seguinte, vou executar o docker container rm-f, deletando aqui, docker container rs-qa, e aqui, beleza, matei o container, vamos executar aqui de novo.

**[00:47]** Só que agora, docker container run, deixa eu pegar aqui o history, né? Vou pegar aqui o docker, opa, vou botar aqui ó, history, history, passar aqui como um grep o run, e aí a gente pega aqui o comando docker container run aqui ao invés de usar o unless stopped, deixa eu pegar aqui, pego aqui o comando e aí ao invés de colocar o unless deixa eu aumentar aqui mais um pouquinho, aqui o unlesslet stop eu vou colocar always certo dessa forma aqui executo diminuir aqui mais um pouquinho deixa eu ver aqui o watch dock container ls, menos a certo? botando aqui ó, ele vai instar aqui, né? novamente deixa eu botar aqui, ó, up 25 segundos, e aí eu encerro a aplicação com sucesso ele vai vir aqui, ó, um segundo aí depois, encerrar a aplicação com erro aí tá aqui, ó, 5 segundo. Aí depois, encerrar a aplicação com erro.

**[02:06]** Aí tá aqui, ó, cinco, beleza. Ele tá restartando, beleza. Um segundo, três segundos, cinco segundos e por aí vai. E agora, eu vou fazer o seguinte. Eu vou pegar aqui o ID e vou executar o stop. Dock container stop. E vou colocar aqui o container id. O que vai acontecer? Vamos ver. Ele vai parar. Beleza. Vamos ver aqui. Ele vai parar. Cadê? Parou. E agora eu vou fazer ali o teste de parar o dock e reiniciar ele. Iniciar ele novamente. Quando eu utilizei o unless stopped ele não restartou. Quando eu utilizei o onfailed ele restartou, mesmo assim. Então é aí que está a parada. O always vai restartarcesso, com erro ou reiniciando o docker. Vamos lá? sudo systemctl stop docker botar aqui a minha senha do root. Olha lá, e parou. Se eu botar aqui ó, ele parou aqui também, cadê? opa, systemctl stop, ah eu estou com o watch aqui ligado e ele não parou a parada aqui, stop aqui vamos lá agora vamos ver se ele parou parou agora, se eu botar aqui o start aqui, start a gente até viu que ele volta então o always

**[03:51]** aí vai funcionar sempre não importa se eu parei ou não se eu reiniciar o dockerd ele vai restartar todo container que tá com restart always não importa o estado anterior se estava parado ou

---

← [Docker Restart - unless-stopped](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a04-docker-restart-unless-stopped.md) · [Docker Restart - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a06-docker-restart-docker-compose.md) →
