---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 5
titulo: "Self Healing - Introdução"
duracao: "01:41"
status: transcrita
conteudo_id: 708
video_id: "e2a9b78d-6809-44f8-9cb7-db66920e6ee7"
temas: []
---

# Self Healing - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Command e args](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a04-command-e-args.md) · [Liveness Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a06-liveness-probes-introducao.md) →

## Transcrição

**[00:00]** Bom, então agora está na hora da gente falar sobre self-healing no Kubernetes, ou seja, ensinar o Kubernetes a entender mais o comportamento da aplicação para ele auto-recuperar, caso uma aplicação não esteja funcionando corretamente, caso ela não esteja saudável, para ele preservar uma aplicação caso ela ainda não esteja pronta para executar a carga de trabalho, para executar os processos que ela foi construída para ser feita e também para saber qual o momento que ele deve esperar a inicialização da aplicação. E para isso eu tenho no Kubernetes os probes. Os probes são recursos que eu determino no meu pod para que o Kubernetes verifique a saúde da minha aplicação com o readiness probe, para que ele verifique se a minha aplicação está pronta com o readiness probe e para verificar se a minha aplicação já foi inicializada, você já teve o start da minha aplicação com o Startup Probe.

**[01:05]** Ou seja, são comandos ou endpoints que eu vou especificar ali no meu pod para o Kubernetes ficar sempre ali disparando, para ele ficar sempre verificando o status da minha aplicação. Então, eu vou ter o leave-ness para ver a saúde, o read-ness para saber se minha aplicação está pronta, eu vou explicar mais depois sobre o que é esse conceito de estar pronto e o startup para verificar se a minha aplicação já inicializou. Agora, a gente vai ver cada um deles, como você pode especificar isso e você vai ver toda a diferença que vai fazer na sua aplicação.

---

← [Command e args](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a04-command-e-args.md) · [Liveness Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a06-liveness-probes-introducao.md) →
