---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 6
titulo: "Liveness Probes - Introdução"
duracao: "02:38"
status: transcrita
conteudo_id: 709
video_id: "bf921071-90d3-4be4-8ae7-8db2808ed635"
temas: []
---

# Liveness Probes - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Self Healing - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a05-self-healing-introducao.md) · [Liveness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a07-liveness-probes-http.md) →

## Transcrição

**[00:00]** Vamos lá, o primeiro que eu quero falar com você aqui é o Live Nesprobe. O que é esse cara? O Live Nesprobe é uma forma do Kubernetes verificar a saúde da sua aplicação. Porque é muito comum a aplicação estar sendo executada, mas mesmo assim ela está com problemas. E, putz, o que você faz nesse cenário? Porque a aplicação está em execução, então ela não vai ser encerrada, nem com sucesso, nem com falha, nada disso. Ela ainda vai estar sendo executada, mas ela não vai conseguir receber nenhuma requisição, não vai conseguir processar nada, não está funcionando. Como é que você faz para o Kubernetes entender que essa aplicação não está funcionando, não está saudável e faça alguma coisa ali para resolver esse problema?

**[00:50]** É aí que o Liveness Probe entra. Ele vai constantemente verificar a saúde da forma que você vai especificar aqui e caso não esteja saudável, ele vai lá e reinicia o container. Da mesma forma que o restart policy. Você pode definir o probe de algumas formas diferentes. Você pode utilizar chamadas HTTP e aí você vai criar um endpoint de health check na sua aplicação e ele vai fazer aquela chamada constantemente no endpoint para verificar se está retornando a resposta. Então, está vendo? Essa é a função de um endpoint de health check quando o arquiteto arquiteto de soluções chega para você e fala assim e aí deve você implementou aí o endpoint para verificar a saúde da aplicação você putz grilo porque que eu vou fazer essa parada e tal é por conta disso que você consegue especificar o livre Nesse Probe no Kubernetes e ele vai verificar a saúde da aplicação, se retornar um status de erro, ele vai lá e reestarta o container para você.

**[01:53]** Além disso, eu posso utilizar, além da requisição HTTP, eu posso utilizar porta TCP, se ele conseguir pingar ali na porta TCP, dá bom. Então, ele não vai reiniciar, porque ele vai verificar que está saudável a aplicação. Ou você pode utilizar um comando de verificação. Você pode utilizar o ESEC para ele executar uma instrução e verificar como está o funcionamento da aplicação. Então, essa é a função do Libness Probe. Então, essa é a função do Liviness Probe, garantir a saúde do seu container e restartar caso não esteja funcionando da maneira correta. Então, vamos ver as três formas de trabalhar com o Liviness Probe, utilizando HTTP, TCP e o ESEC.

---

← [Self Healing - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a05-self-healing-introducao.md) · [Liveness Probes - HTTP](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a07-liveness-probes-http.md) →
