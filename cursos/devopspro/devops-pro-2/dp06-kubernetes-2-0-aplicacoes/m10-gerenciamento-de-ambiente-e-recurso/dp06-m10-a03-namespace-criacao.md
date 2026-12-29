---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 3
titulo: "Namespace - Criação"
duracao: "02:02"
status: transcrita
conteudo_id: 728
video_id: "51d13242-c009-40d0-bb70-7f793daabc59"
temas: []
---

# Namespace - Criação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Namespaces - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a02-namespaces-introducao.md) · [Namespace - Criando objetos no namespace](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a04-namespace-criando-objetos-no-namespace.md) →

## Transcrição

**[00:00]** Bom vamos lá vamos começar aqui então a criar os nossos namespace eu tenho duas formas de criar namespace eu posso utilizar a forma imperativa via linha de comando ou a forma declarativa utilizando o manifesto para criar via linha de comando da forma imperativa eu venho aqui ó cubctl create namespace e coloco aqui vamos botar aqui produção por exemplo né criar aqui um namespace de produção executa e vai mostrar aqui que criou e eu executo aqui Kubectl get namespace a gente tem opa a botei get duas vezes get namespace tá lá. Eu tenho aqui o meu namespace de produção. Pra criar de forma declarativa, eu vou criar um manifesto. E aí eu abro aqui o meu VS Code, vou criar aqui um arquivo, namespace.yaml e aí eu vou criar aqui utilizando o API version, botando aqui o v1, vou colocar aqui o kind como namespace, certo?

**[01:13]** Botar aqui agora o metadata, e aí eu especifico aqui o name, que é o nome, e aí eu coloco homologação. Simples assim. Pô Fabrício, mas não tem spec nada disso não o nome espécie a forma mais é cara o manifesto mais fácil que você vai utilizar cara eu nem aqui é o eu amo mais fácil de você criar e aí eu executo aqui o clube ctr a pai menos f nem me espécie tá deploy-f namespace, tá lá, criou também, ó, ctrl, get namespace, ou ns, que é o short name dele, tá lá, ó, aqui, ó, homologação e produção. Agora, no próximo vídeo, vamos ver como criar os nossos objetos, os nossos deployments, pods e services em cada namespace.

---

← [Namespaces - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a02-namespaces-introducao.md) · [Namespace - Criando objetos no namespace](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a04-namespace-criando-objetos-no-namespace.md) →
