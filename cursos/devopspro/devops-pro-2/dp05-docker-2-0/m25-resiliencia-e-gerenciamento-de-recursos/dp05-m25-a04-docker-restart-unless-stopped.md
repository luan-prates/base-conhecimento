---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 4
titulo: "Docker Restart - unless-stopped"
duracao: "05:22"
status: transcrita
conteudo_id: 579
video_id: "5d3720e9-6bc2-45d5-9feb-00c533d8e75b"
temas: []
---

# Docker Restart - unless-stopped

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Docker Restart - on-failure](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a03-docker-restart-on-failure.md) · [Docker Restart - always](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a05-docker-restart-always.md) →

## Transcrição

**[00:00]** O segundo tipo de restart que eu posso colocar aqui é o unless stopped. O unless stopped vai restartar o meu container, a não ser que eu tenha parado ele de forma proposital. A não ser que eu tenha executado aqui o docker container stop. Então, vamos ver esse carinha aqui. Eu vou executar aqui de novo, docker container rm-f, passando aqui o docker container rs-qa, beleza? Aqui matei os meus containers. E eu vou executar aqui de novo o docker container run-d-p 8080 3000. E deixa eu aumentar aqui um pouquinho esse cara beleza show e aqui eu vou botar o restart restart igual a é a unes stop stop certo e aqui Stopped Stopped, certo? E aqui no caso Eu vou inserir aqui a minha imagem Kubedev I.O Barra Simulador Do Caos Vou botar aqui o V1, executo E aí, beleza Executo aqui o docker container rs vamos ver agora o que vai rolar agora deixa eu botar aqui o watch para a gente fazer aqui o mesmo esquema docker container rs-a ok, venho aqui vamos botar lado a lado, novamente

**[01:43]** e agora eu vou fazer o seguinte. Eu vou encerrar a aplicação com sucesso. Eu já tenho aqui 27 segundos up. Deixa eu botar aqui para não confundir de novo. Aí eu encerro. Ele encerrou, mas foi lá, restartou. Beleza. E isso executando a aplicação com sucesso. Se eu encerrar a aplicação aqui com erro Executo, pá, beleza Olha lá, 1 segundo, 3 segundos, 5 segundos e por aí vai Então ele restartou Encerrando com sucesso, encerrando com erro Agora vamos fazer o seguinte Vou parar aqui um pouquinho Eu vou vir aqui agora e vou executar o systemctl stop docker para parar aqui o docker e sim se eu atualizar aqui ó meu container ele não está mais rodando e agora eu vou executar aqui o start cadê o start cadê botar aqui o stop de novo e aí eu boto aqui ó start certo? vou iniciar aqui de novo o meu Docker.

**[03:06]** Se eu vir aqui, agora o meu Docker está funcionando. Docker container hrs-a está funcionando de boa. Então, o que acontece? Nos três cenários, encerrando a aplicação com sucesso, encerrando a aplicação com erro, e tendo algum problema ali com o meu dockerd voltando, funciona utilizando o unless stopped mas se eu vir aqui e executar docker container ls, pegar aqui o id, primeiro e executar aqui docker container stop botar aqui e ó. Docker container stop. Botar aqui e encerrar. Parei aqui. Vamos lá. Ele vai parar o meu container.

**[03:55]** Vamos ver aqui, ó. Tá aqui, up 51, ó. Saiu, né? Não tá funcionando. Ele parou. Então, agora, nada vai fazer ele voltar, a não ser que eu execute o start. Se eu pegar aqui e executar o systemctl stop e executar aqui o start de novo, não importa. de novo, não importa. Ele vai continuar aqui, ó. Ele vai continuar encerrado, porque eu botei para ele ser executado ali, para ele só restartar caso eu tenha ali o unless stopped, ou seja, a não ser que eu tenha executado o stop. então não vai funcionar então se eu vir aqui agora docker container start aí sim o restart vai voltar a funcionar eu dou o start e aí aqui ó ele vai estar executando e aí funciona aí novamente a gente vê que ele vai funcionar aqui a resiliência então o unless stopped você vai utilizar para ele restartar o container a não ser que você mesmo faça isso, faça o encerramento dele manualmente. Se você encerrar ele manualmente ele vai parar e cara não importa o que aconteça no ambiente ele não vai restartar.

---

← [Docker Restart - on-failure](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a03-docker-restart-on-failure.md) · [Docker Restart - always](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a05-docker-restart-always.md) →
