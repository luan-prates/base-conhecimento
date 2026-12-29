---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Montando o seu primeiro ambiente Kubernetes"
aula: 4
titulo: "Montando o seu primeiro ambiente Kubernetes"
duracao: "03:51"
status: transcrita
conteudo_id: 635
video_id: "d2cc2531-6b36-4a2d-97a4-29935eb99ae5"
temas: []
---

# Montando o seu primeiro ambiente Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Montando o seu primeiro ambiente Kubernetes](dp06-m02-montando-o-seu-primeiro-ambiente.md)

← [Kubectl](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a03-kubectl.md) · [Criação do Kubernetes com K3D](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a05-criacao-do-kubernetes-com-k3d.md) →

## Conteúdo

K3D
 [https://k3d.io/](https://k3d.io/v5.6.0/)

## Transcrição

**[00:00]** Agora que você tem o Kubectl instalado na sua máquina, você precisa ter o Cluster Kubernetes. E para criar o Cluster Kubernetes, a gente vai utilizar o K3D. Eu já falei sobre o K3D um pouquinho lá atrás, mas o K3D é uma ferramenta utilizada para criar o Cluster Kubernetes utilizando containers doc então cada nó cada máquina né entre aspas que vai formar o seu cluster kubernetes na verdade vão ser containers doc e como ele trabalha com setup local é comum também você ter um cluster kubernetes com um nó apenas com uma máquina só como eu disse né isso aqui é para ambiente local quando a gente fala em ambiente de produção homologação seguindo a arquitetura do kubernetes aí a gente precisa de outras máquinas até também para você ter a resiliência a contingência para executar os seus containers Bom, como eu disse antes, o cluster Kubernetes criado aqui com o K3D, ele é baseado na distribuição K3S, que é uma distribriedade da SUSE, a SUSE adquiriu o Rancher.

**[01:26]** É um projeto da CNCF, então é Open Source, você pode utilizar sem problema nenhum, tanto o K3S quanto o K3D. O K3S eu recomendo que você coloque em um ambiente menor, que você tenha ali algumas pequenas máquinas para executar, ou aí um dispositivo Raspberry Pi e o K3D você pode utilizar quando você tá trabalhando com um ambiente já local aqui onde você quer só simplesmente testar é por Fabma, a gente vai ver outros ambientes Kubernetes também, mas para os primeiros passos, para você começar essa jornada, eu sugiro muito o K3D, como eu disse, ele é uma ferramenta leve, consegue criar um cluster Kubernetes com pouquíssimo recurso computacional e para você dar os primeiros passos é excelente.

**[02:25]** Então instala aqui o K3D inicialmente e depois a gente vai ver outras formas de setup. A instalação do K3D é muito simples também, você pode utilizar script no caso do Linux. Eu vou até pegar aqui e vou executar aqui a instalação para você ver como é que é simples eu já até tenho aqui ele instalado mas eu executo aqui de novo aqui no caso ele já diz aqui que eu já tenho instalado você pode fazer a instalação aqui dessa forma se você estiver utilizando o Linux no meu caso aqui eu estou utilizando o Linux e você pode também fazer aqui as outras instalações utilizando o Brill no caso do Mac ou do Linux também aqui no caso do Arc Linux ele também mostra e caso do Windows você vai utilizar o Chocolatay executando o Choconstall K3D, então faz a instalação do K3D aí agora e no próximo vídeo eu vou mostrar os comandos e como fazer pra criar o nosso Cluster Kubernetes utilizando ele, no meu caso aqui eu já tenho aqui ele, opa aqui ó, K3D, eu já tenho ele instalado então instala e vamos próximo vídeo ver como trabalhar com ele

---

← [Kubectl](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a03-kubectl.md) · [Criação do Kubernetes com K3D](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a05-criacao-do-kubernetes-com-k3d.md) →
