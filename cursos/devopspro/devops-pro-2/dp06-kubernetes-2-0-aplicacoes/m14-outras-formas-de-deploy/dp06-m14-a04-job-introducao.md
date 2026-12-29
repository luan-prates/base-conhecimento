---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 4
titulo: "Job - Introdução"
duracao: "02:11"
status: transcrita
conteudo_id: 813
video_id: "5ea27803-eac3-4dca-baed-82eaa55efcba"
temas: []
---

# Job - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [DaemonSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a03-daemonset-pratica.md) · [Job - Prática Parte 01](../m14-outras-formas-de-deploy/dp06-m14-a05-job-pratica-parte-01.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre uma outra forma de execução de aplicações no Kubernetes, que é o job. O que é o job? O job é utilizado para execução de processos de forma pontual e controlada. O que é isso? Quando a gente trabalha com deployment e com o daemon set também que você viu, os pods estão sendo executados continuamente. Os pods estão sendo executados continuamente. Caso o processo seja encerrado com sucesso ou com falha, ele vai ser reiniciado. Você já viu isso lá atrás com o deployment e o Demon Set tem o mesmo princípio. Mas tem processos que nós vamos utilizar no nosso dia a dia que não precisa ficar reiniciando. nosso dia a dia, que não precisa ficar reiniciando um processo pontual, como por exemplo, um web scrap, onde você vai coletar uma informação de uma página web e armazenar em um banco de dados.

**[00:54]** Uma transformação de dados, onde você vai executar o processo, pegar de um banco de dados, levar para outro, fazendo uma transformação, um e tl da vida ou uma um serviço de mensagem e um worker de mensagem e onde você vai consumir e informações de um de uma fila de uma mensagem e acabou ea quantidade de mensagens acabou beleza você não precisa mais desse processo para Para esses cenários, você vai utilizar o job, onde você vai conseguir executar processos que têm um fim, têm um início e um fim, e ao mesmo tempo, caso ele não seja executado com sucesso, ele vai lá e cria outro processo para executar esse job, esse processo em bet então você vai utilizar o job bastante em rotinas em bet onde tem um início eo fim onde ele termina a execução com sucesso vai ser finalizado e tá tudo certo não vai ficar reiniciando assim como de appointment e o demon set, beleza? Então, vamos ver na prática como trabalhar com o job para executar processos de forma pontual.

---

← [DaemonSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a03-daemonset-pratica.md) · [Job - Prática Parte 01](../m14-outras-formas-de-deploy/dp06-m14-a05-job-pratica-parte-01.md) →
