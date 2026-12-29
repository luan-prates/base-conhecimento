---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 3
titulo: "Docker Restart - on-failure"
duracao: "09:29"
status: transcrita
conteudo_id: 578
video_id: "7f76670c-1391-4618-9ad1-04dad66d00ed"
temas: []
---

# Docker Restart - on-failure

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Docker Restart - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a02-docker-restart-introducao.md) · [Docker Restart - unless-stopped](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a04-docker-restart-unless-stopped.md) →

## Transcrição

**[00:00]** Vamos começar com o onfail. O onfail é utilizado para reiniciar o container só se o container foi encerrado com erro, se teve falha no encerramento do container. Ou seja, se estourou uma exceção, se aconteceu algum erro no meu ambiente e aquele container foi encerrado, se eu determinar o restart no onfail, ele vai reiniciar o container para mim. E aí eu consigo ter esse nível de resiliência. Vamos ver aqui ele funcionando. Eu vou fazer o seguinte, eu vou limpar aqui o meu ambiente, eu vou executar o docker container rm menos f, nem precisava do menos f, mas beleza. Vou executar aqui o docker container rs que é a gente já utilizou isso aqui algumas vezes para matar os containers mas acabou que tinha aqui um em execução mas beleza limpamos docker container rs menos a tá lá matei tudo e agora eu vou executar aqui de novo. Docker container run, menos D, menos P, porta 8080, aqui com a 3000.

**[01:13]** Agora, antes de especificar a imagem e executar, eu vou colocar a regra de restart. E aí eu coloco aqui o restart on fail. Certo? E aí sim eu coloco a imagem. Kubedev. I.O. Barra. Simulador. Opa. Simulador. Do. Caos. V1. Executo. Beleza. Tá aqui executando, dou um clear, docker container ls, tá aqui, ó, rodando de boa. Agora eu tenho a minha aplicação aqui funcionando. E agora, o que que acontece? Se eu vir aqui e encerrar a aplicação com erro, ele tem que restartar. E aí, pra ficar melhor a gente verificar, eu vou botar aqui lado a lado o meu terminal, certo? Vou botar aqui o terminal lado a lado, vou dar um CLEAR, lado a lado aqui com a minha tela, né? E vou executar aqui o comando WATCH. Se você não conhece esse comando WATCH, no Linux, quando eu coloco aqui o WATCH junto com o comando, que no caso aqui vai ser o status de execução dos meus containers, a lista dos meus containers em execução e os encerrados, porque eu passei o "-a". Então, se eu executar aqui o encerramento, encerrar a aplicação com erro,

**[02:57]** ele tem que vir aqui e restartar o meu container. Aqui, ó, há mais ou menos... Ah, está aqui, ó, há a um segundo atrás a minuto atrás criado e aqui ó o status dele agora tá em execução tava vendo aqui no local errado antes até diminuir aqui um pouquinho ou aumentar para ficar melhor até aqui ó up é 19 segundos se eu encerrar aqui de novo, ele restartou, mostra, restart, e aqui, ele está up a 1 segundo, 6 segundos, ele vai aqui na quantidade de segundos, de 2 em 2 segundos, ele vai me mostrando o tempo up, o tempo em que ele está ativo. Se eu encerrar de novo, ele zera porque vai restartar, 1, 3 e por aí vai.

**[03:41]** porque vai restatar lá. Um, aí três e por aí vai. Mas, se eu encerrar aqui a aplicação com sucesso, ele não vai restartar. Olha lá, ó. Pá, beleza. Entrou aqui, exited, né? Tá aqui com status zero, encerrado com sucesso. E aí sim, putz, eu quero ali executar de novo, aí eu tenho que criar de novo o meu mas o onfail ele tem um recurso que é bem interessante digamos aqui que putz eu tenho meu processo sendo executado e aí tá reiniciando ali várias vezes na putz ele tá sendo encerrado com erro várias vezes pode ter algum problema e eu tenho que resolver esse problema então Então, junto com o onFail, eu consigo passar também a quantidade de vezes que ele vai restartar.

**[04:31]** Quando eu não coloco nada, ele vai restartando, cara, infinito. Mas, se eu vir aqui, deixa eu colocar aqui. Se eu vir aqui e utilizar no mesmo comando aqui no on-fail passar aqui deixa eu botar aqui na tela inteira mas se eu colocar aqui ó no on-fail junto tá aqui depois um dois pontos sei lá três né ele vai restartar até três vezes então Então, na quarta vez, ele não vai recriar. Então, vamos lá. Executo aqui. Vou botar aqui o watch de novo. Deixa eu botar aqui de novo lado a lado.

**[05:17]** Deixa eu ver aqui de uma forma que fique legal. Para ver e eu não me confundir aqui de novo. Está aqui, up, beleza. Deixa eu atual me confundir aqui de novo. Tá aqui, ó. Up, beleza. Deixa eu atualizar. E eu vou fazer o seguinte, ó. Encerrar a aplicação com erro. Uma vez. Ele foi lá, ó. Um segundo. Se eu encerrar de novo, ele vai lá. Pá, beleza. Um segundo. Já foram duas vezes. Deixa eu passar mais um tempinho. Ah, beleza Beleza, 5, 7, 9 Beleza, vou encerrar aqui de novo Pá! Ele vai lá e... Beleza, 3 vezes Na quarta vez, ele não vai fazer Tá 5, 7 Se eu encerrar, ele vai sair Aqui, status 1 E, cara, vai ficar Por quê? Porque eu botei o contador E ele vai obedecer o contador.

**[06:05]** É claro, encerrou a aplicação com sucesso, ele também não vai restartar, porque é só caso ele falhe, certo? Então, agora vamos ver o próximo modo de restart do Docker. Ah, mas antes da gente ver o próximo, tem um ponto muito importante. Aqui, no caso, eu só encerrei com erro aqui, com sucesso. Vamos fazer um outro teste eu vou ver aqui certo e deixou limpar aqui né e agora eu vou executar aqui de novo restart on fail certo eu tenho aqui o meu contém e eu executar aqui de novo não não, não foi por causa da porta, mas se eu executar aqui de novo, aqui ó, eu tô com o meu processo rodando, minha aplicação rodando, e agora eu vou fazer um teste, eu vou ver aqui, e deixa eu maximizar pra ficar melhor, né, tá aqui criado, tá aqui rodando, 18, 20, agora eu vou fazer o seguinte, eu vou matar o Docker. Vamos ver o que vai acontecer.

**[07:05]** Eu vou vir aqui. sudo systemctl stop docker. Fazer aqui o processo simulando como se o Docker tivesse tido problema. Deu algum erro lá e tal. Aqui, ele vai matar aqui o Docker. No no caso eu tenho que matar aqui esse watch, senão ele vai restartar o dock, ele vai dar ruim, no caso deixa eu vir aqui, estopar de novo, se eu rodar aqui, se atualizar, aí ainda tá em execução, deixa eu ver aqui, ainda tá, ó, agora foi. Se eu tentar aqui, ó, rodar, ah lá, ó, morreu, meu container morreu, mas se eu vir aqui, docker container rs, ele vai agora reiniciar aqui, ó, beleza, unless stopped, né, aqui, aqui ó less than a second o que aconteceu aqui?

**[08:07]** se eu executar aqui, ó sudo system ctr stop, ou melhor status, status docker, né, agora o docker voltou, ou seja se o docker parar e ele voltar, com o start, o meu container vai ser restartado também. Então, o onfail só vai deixar de restartar o meu container caso a execução do container tenha sido encerrada com sucesso, retornando lá o status zero, ou caso eu defina lá algum problema com o dock e ele volte o meu dockerdj volte ao normal e volte a execução ele vai restartar o container também então consigo ter resiliência caso tenha erro na execução e caso tenha problema no meu ambiente docker e ele volte a funcionar então o onfail ele vai funcionar nesse cenário vamos ver agora o outro tipo de restart

---

← [Docker Restart - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a02-docker-restart-introducao.md) · [Docker Restart - unless-stopped](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a04-docker-restart-unless-stopped.md) →
