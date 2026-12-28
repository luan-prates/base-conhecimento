---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 2
titulo: "O Famoso KUBECTL"
duracao: "02:36"
status: transcrita
conteudo_id: 17761
video_id: "9691d364-5df4-402e-8ee2-e0ca23fda744"
temas: []
---

# O Famoso KUBECTL

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [Instalando o KIND](../m02-passos-praticos/f423-m02-a01-instalando-o-kind.md) · [Criando Clusters K8S](../m02-passos-praticos/f423-m02-a03-criando-clusters-k8s.md) →

## Transcrição

**[00:00]** Pensa o seguinte, a gente tem aqui o nosso Kubernetes. O Kubernetes tem vários conceitos que a gente não vai aprofundar sobre eles, seja, por exemplo, Node, Workloads, Deployments, Pods, Secrets, etc. Então, vários conceitos dentro aqui do Kubernetes. Mas como que eu gerencio isso? Então, pensando que o Kubernetes é um cluster que está composto por vários Nodes, várias máquinas, então como que eu vou gerenciar todos esses recursos? A forma de fazer isso é utilizando a ferramenta chamada kubectl. Eu já vou mostrar como instalar ela. Então, kubectl, fazendo a analogia aqui, a gente tem aqui o nosso kubectl. É o comando, é a CLI. É ele que vai controlar este cluster ou vários outros clusters.

**[00:51]** Então, é ele que controla tudo. Então, um kubectl aqui, eu posso gerenciar vários clusters. Lembrando que no próprio Kubernetes também eu posso ser um multi-cluster, ou seja, rodar dentro de diferentes nuvens. Posso rodar parte na GCP, outra parte na AWS, outra parte na UCI, e por aí vai. Enfim, o ponto é que a gente tem que ter essa ferramenta instalada na máquina que eu vou utilizar para rodar meus comandos, porque ela é o controle. Então, isso que é o controle que vai conectar ao meu Kubernetes, ao meu servidor, pensando que o Kubernetes é um servidor. Fazer essa analogia, então o meu controle é que vai controlar tudo aqui dentro, eu consigo ver todos os recursos, então consigo ver o próprio cluster, eu consigo ver os nodes e etc. Não só ver, eu consigo criar, remover, então todo o meu poder de fogo está definido através desse cara aqui.

**[01:45]** Então você vai precisar instalar ele, então acessa aqui, kubernetes.io/docs, tasks, tools. Ou simplesmente precisa aqui pôr kubectl. Aqui você faz a instalação de acordo com o teu sistema operacional. Então, por exemplo, aqui no Mac, você pode fazer aqui, ó, utilizando o próprio Brew. Então, ele mostra como você faz a instalação para, dependente da arquitetura aqui do teu CPU, certo? Então, você faz a instalação aqui e uma vez que tem ele instalado, você vai precisar rodar aqui esse comando. Deixa eu mostrar aqui, ó. É o meu terminal. Você vai ter o comando kubectl. Uma vez que você tem ele, tá tudo ok para a gente conseguir gerenciar os nossos clusters Kubernetes. Beleza? É isso aí e bora continuar.

---

← [Instalando o KIND](../m02-passos-praticos/f423-m02-a01-instalando-o-kind.md) · [Criando Clusters K8S](../m02-passos-praticos/f423-m02-a03-criando-clusters-k8s.md) →
