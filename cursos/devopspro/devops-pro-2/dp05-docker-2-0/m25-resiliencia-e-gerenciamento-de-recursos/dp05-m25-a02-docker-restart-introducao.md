---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 2
titulo: "Docker Restart - Introdução"
duracao: "04:53"
status: transcrita
conteudo_id: 577
video_id: "c179f6cd-7028-4190-81e3-916c19925720"
temas: []
---

# Docker Restart - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a01-introducao.md) · [Docker Restart - on-failure](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a03-docker-restart-on-failure.md) →

## Transcrição

**[00:00]** O primeiro recurso que eu quero mostrar para você aqui é o Docker Restart. Por que isso? Você sabe o que acontece com o seu container, com o seu processo que está em execução? Se ele é encerrado no ambiente? E pode ser encerrado com sucesso ou não? Você sabe o que rola? Vamos ver aqui na prática o que rola nesse ambiente Docker quando acontece isso. Aqui no caso, eu tenho meu ambiente docker zerado, sem nenhum container, sem nenhuma imagem, e eu vou executar aqui o docker container run, menos d, menos p, e rodar aqui o nosso simulador do caos, 8080, 3000, usando aqui a imagem kubedev.io, você pode pode utilizar sua imagem caso você tenha criado e eu vou colocar aqui ó simulador do caos certo botando aqui a tag v1 executo aqui e ele vai ó justamente baixar aqui a imagem e rodar aqui no meu ambiente a aplicação beleza tá rodando se eu der um refresh aqui eu tenho aplicação rodando e eu vou fazer agora o seguinte eu vou dar um crie e executar aqui ó docker container s tá lá beleza funcionando como a gente espera agora eu vou executar aqui um comando na minha tela, onde eu encerro a aplicação com sucesso. Ou seja, eu vou parar a aplicação retornando em status zero.

**[01:32]** Execução, aqui o processo executado com sucesso. Encerro aqui, ele me avisa. Se eu tentar de novo, ele já diz que não consegue executar o endpoint, a API que eu tenho aqui simulando a aplicação sendo encerrada. Por quê? Porque se eu vir aqui, docker container ls, a minha aplicação, o meu container, ele foi encerrado com sucesso. Zero. Beleza. Ele foi encerrado, mas não aconteceu nada. A aplicação foi encerrada e acabou. Aí, para ter a aplicação novamente rodando, eu tenho que vir aqui e executar de novo, aqui criando um novo container. E se eu vir aqui novamente, dar um refresh e encerrar a aplicação agora com o erro, retornando um status code diferente de zero, retornando aqui, no caso, se não me engano, um, se eu vir aqui, docker container ls-a, está lá, retornando um, ele entrou em exit, ele não restartou, não fez nada, ele não recuperou aqui a execução do processo, simplesmente foi encerrado.

**[02:41]** Se eu vir aqui, está, beleza, tá lá, encerrado. Aí eu tenho que vir de novo e criar o container para poder lá ter a aplicação funcionando de novo. E aí, o que acontece, sendo mais caótico ainda, se o Docker parar, se o Docker da mão ser encerrado? Se eu vir aqui, por exemplo, executar sudo system ctr stop docker. Matar aqui o docker. Matei aqui o docker. Se eu vir aqui, ó, e der um refresh, cara, aqui por enquanto tá rodando. Deixa eu ver aqui o momento que ele vai ser encerrado. Já foi. Foi encerrado. Se eu tentar aqui agora, ó, ó, ó, o momento que ele vai ser encerrado, já foi, foi encerrado. Se eu tentar aqui agora, ó, o Docker, ele parou de funcionar, e aí o meu processo vai parar de ser executado, faz sentido, porque o Docker morreu, né, o Docker foi eliminado, mas se eu pegar aqui agora e der um start, né, no Docker, rodar aqui o Docker novamente, aqui, ó, minha aplicação, ela não volta.

**[03:48]** Eu tenho que vir aqui, ó, Docker container, container ls, menos a, eu tenho aqui, ó, a minha aplicação encerrada, eu tenho que vir aqui e executar esse cara de novo. E aí, eu tenho a minha aplicação rodando e aí que entra o doc restart doc restart eu consigo inserir políticas para ele reiniciar o container dependendo ali do que eu configurei ele vai tomar decisão se vai reiniciar ou não aí caso tenha falhado, caso eu não tenha estopado o container e reiniciar, ele vai reiniciar o container para mim. Então, agora, eu quero te mostrar as opções que eu posso utilizar do Docker Restart.

**[04:35]** Eu posso utilizar o unless stopped, eu posso utilizar o onfail e eu posso utilizar o always. Eu quero passar por cada um deles para que você entenda quando utilizar cada um deles vai fazer para garantir a resiliência da aplicação rodando no doc

---

← [Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a01-introducao.md) · [Docker Restart - on-failure](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a03-docker-restart-on-failure.md) →
