---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 12
titulo: "Readiness Probes - EXEC"
duracao: "03:36"
status: transcrita
conteudo_id: 715
video_id: "90e8c064-efc6-405e-9f0e-d2f237919d23"
temas: []
---

# Readiness Probes - EXEC

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Readiness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a11-readiness-probes-http.md) · [Readiness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a13-readiness-probes-tcp.md) →

## Transcrição

**[00:00]** Para rodar o Readiness Probe utilizando o EZEK, também é da mesma forma do Readiness Probe, só que ele vai executar o comando, caso dê erro, ele vai considerar que a aplicação não está pronta e vai fazer ali o mesmo processo que o HTTP GET. Então vamos abrir aqui o nosso projeto, abrir aqui o manifesto, e agora eu vou fazer o seguinte seguinte eu vou trocar aqui o HTTP GET por exec, deixa eu botar aqui o exec command certo? e aqui vai ter a mesma coisa que tinha lá no liveness, eu vou ter o comando e aí eu vou executar aqui um catch certo? e vou verificar aqui o temp barra, aí no caso aqui eu vou botar o ready.

**[00:51]** E aqui eu vou trocar a imagem pelo registry.k8s.io barra busybox, certo? barra busybox certo? e aqui eu vou mudar também para colocar um comando específico deixa eu botar aqui vou botar aqui o command vou botar aqui o barra barra sh certo? e aí aqui eu coloco os argumentos onde eu vou definir aqui o "-c", e vou colocar aqui touch deixa eu botar aqui touch barra temp barra ready, vou criar aqui o arquivo, vou dar um sleep de 30 segundos, para ele ficar 30 segundos como ready, e depois eu vou rem um sleep aqui de 600 segundos certo então o que vai acontecer aqui eu vou criar o arquivo assim que iniciar vou dar um sleep de 30 segundos depois eu removo ou seja depois de 30 segundos a aplicação vai deixar de ficar pronta vai ficar como not ready e aí vai ficar pronta ela vai ficar como not ready e aí vai ficar até o final certo só para ver aqui como é que vai funcionar então eu venho aqui dou um apply kubectl apply-f deployment e configurou

**[02:39]** e aí eu faço aqui a mesma coisa vou vir aqui kubectl get pods e o endpoint e ele vai fazer aqui todo o processo, deixa eu botar aqui só com uma réplica só, que vai ser melhor, senão com muita réplica assim vai acabar confundindo, beleza, aí vai começar aqui a rodar. Já está rodando aqui. E aí quando bater aqui uns 30 segundos. Ele vai começar a ficar como Not Ready. Vai deixar de ficar pronto. Aí o Endpoint aqui vai sumir. Esse Endpoint vai sumir. Já sumiu. E aí depois a aplicação vai ficar aí por 600 segundos. E depois vai ser eliminada.

**[03:26]** Mas já fica claro aqui como fazer a configuração com o ESEC e como esse cara funciona. Agora vamos ver com o TCP.

---

← [Readiness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a11-readiness-probes-http.md) · [Readiness Probes - TCP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a13-readiness-probes-tcp.md) →
