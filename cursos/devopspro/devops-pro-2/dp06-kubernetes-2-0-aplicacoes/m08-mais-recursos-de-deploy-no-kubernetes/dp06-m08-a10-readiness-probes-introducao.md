---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 10
titulo: "Readiness Probes - Introdução"
duracao: "01:47"
status: transcrita
conteudo_id: 713
video_id: "11336a0a-895e-472e-aa0b-0b382a1c7a1b"
temas: []
---

# Readiness Probes - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Liveness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a09-liveness-probes-tcp.md) · [Readiness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a11-readiness-probes-http.md) →

## Transcrição

**[00:00]** Bom, então agora a gente vai falar sobre o Redness Probe. O Redness Probe, ele verifica se uma aplicação está pronta. Mas qual é a diferença da aplicação estar saudável e dela estar pronta? Quando a aplicação não está saudável, que é o que o Leaveness vai identificar, significa que aconteceu um erro na aplicação, que a aplicação não está funcionando da forma correta, que tem um bug. Ou seja, ela não pode processar mais nenhuma requisição e isso não vai acontecer mais. Ela não está funcionando e precisa ser reiniciada. O Redness, que vai verificar se a aplicação está pronta, ele vai verificar se a aplicação pode processar a informação, se ela pode receber alguma carga de trabalho e se ela já pode, sei lá, rodar, ficar em ação.

**[00:52]** Ela não estar pronta não significa que ela não está saudável. A aplicação pode estar processando alguma informação, pode estar sobrecarregada, pode estar em um momento de aprendizado, quando a gente fala em aplicações de machine learning, ela está inativa, ela está inoperante por algum momento, e vai ficar ali até ela realmente se recuperar ou se resolver lá com o processamento. Então, a diferença é que o Redness, ele precisa restartar realmente o container para recuperar a aplicação. E o Readiness simplesmente vai deixar a aplicação ali quietinha no cantinho até ela estar pronta para receber os seus workloads, as suas cargas e processar o que tem que processar.

**[01:38]** Então essa é a diferença. Então vamos ver na prática como fazer o uso do Readiness. Vai ficar mais claro para você o que acontece.

---

← [Liveness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a09-liveness-probes-tcp.md) · [Readiness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a11-readiness-probes-http.md) →
