---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - Single Control Plane"
aula: 1
titulo: "Introdução"
duracao: "01:25"
status: transcrita
conteudo_id: 1081
video_id: "a18bdeae-187c-429b-830e-04efb9ed7cb6"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - Single Control Plane](dp16-m02-kubernetes-com-kubeadm-single-control.md)

← [Algoritmo RAFT](../m01-introducao/dp16-m01-a04-algoritmo-raft.md) · [Material Complementar](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a02-material-complementar.md) →

## Transcrição

**[00:00]** Fala aí, galera! Beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui do nosso curso de Kubernetes Administração. O objetivo aqui desse capítulo é mostrar pra você como fazer o setup do zero de um cluster Kubernetes. Mas um detalhe muito importante aqui. Esse setup que eu vou mostrar pra você, ele não é um ambiente de alta disponibilidade. Não é um cluster Kubernetes HA, com high availability, meu inglês fantástico, que vocês já conhecem. Então isso significa o quê? Que esse setup aqui, você pode utilizar para o seu laboratório, para o seu ambiente pessoal, para o ambiente de desenvolvimento, para o ambiente de homologação, talvez, mas nunca para a produção.

**[00:48]** Por quê? Porque se tiver algum problema no control plane, o cluster Kubernetes não vai funcionar da forma adequada, ele não vai escalar e você vai ter sérios problemas. Mas, Fabrício, por que você está me mostrando esse setup? Porque para você começar a correr, você precisa andar. Então, eu preciso te mostrar aqui, primeiro, como fazer esse setup. A gente já vai ver o processo de instalação dos componentes. A gente vai ver os componentes sendo executados e depois a gente vai fazer aqui a execução do cluster Kubernetes com alta disponibilidade no capítulo seguinte, beleza? Então tem muita coisa pra gente fazer aqui nesse capítulo. Vamos lá.

---

← [Algoritmo RAFT](../m01-introducao/dp16-m01-a04-algoritmo-raft.md) · [Material Complementar](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a02-material-complementar.md) →
