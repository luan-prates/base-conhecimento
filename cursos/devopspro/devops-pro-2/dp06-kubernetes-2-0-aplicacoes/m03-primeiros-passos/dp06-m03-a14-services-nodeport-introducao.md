---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeiros passos"
aula: 14
titulo: "Services Nodeport - Introdução"
duracao: "02:23"
status: transcrita
conteudo_id: 651
video_id: "ff4a3fa5-2fb4-44ec-a47a-a37a21698835"
temas: []
---

# Services Nodeport - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeiros passos](dp06-m03-primeiros-passos.md)

← [Services ClusterIP - Prática](../m03-primeiros-passos/dp06-m03-a13-services-clusterip-pratica.md) · [Services Nodeport - Prática](../m03-primeiros-passos/dp06-m03-a15-services-nodeport-pratica.md) →

## Transcrição

**[00:00]** Show de bola! Então agora que você já aprendeu como utilizar o Cluster IP, vamos utilizar agora o NodePort. O NodePort tem um comportamento diferente. O NodePort expõe externamente o meu pod, o meu serviço que está rodando ali dentro do pod, para fora do Kubernetes, mas ele tem um detalhe muito importante sempre que eu faço isso utilizando aqui o serviço do tipo node port ele vai expor o serviço e para você acessar ele você vai ter que utilizar o ip de alguma máquina que faz parte do cluster kubernetes então digamos aqui que eu tenha algumas máquinas aqui no meu cluster tenho aqui três máquinas vamos dizer que seja a 192.168.0.5 e aqui depois seja a mesma coisa que eu tenho mais sei lá mais uma aqui na 6 e aqui 7 certo isso aqui são números aleatórios tá mas digamos que eu tenho aqui é três máquinas que fazem parte do meu cluster kubernetes sempre que eu quiser acessar esse serviço do meu pod, eu vou ter que utilizar o IP de alguma dessas máquinas aqui.

**[01:28]** Tá beleza isso para saber qual o IP utilizar, mas e a porta? Aí é que tá a parada. O NodePort quando ele é criado, ele utiliza uma das portas dessas máquinas. Ele elege o uso de uma porta e replica também em todas as máquinas do cluster kubernetes e como é que você sabe qual é a porta que ele vai utilizar por padrão o service do tipo node port ele elege uma das portas que ficam entre a porta 30000 e a 32767 então quando eu crio um CES do tipo NodePort ele vai pegar aqui uma dessas portas entre 30 mil e a 32.767 certo vamos ver na prática como utilizar ele e como a gente vai acessar aqui no nosso ambiente Kubernetes

---

← [Services ClusterIP - Prática](../m03-primeiros-passos/dp06-m03-a13-services-clusterip-pratica.md) · [Services Nodeport - Prática](../m03-primeiros-passos/dp06-m03-a15-services-nodeport-pratica.md) →
