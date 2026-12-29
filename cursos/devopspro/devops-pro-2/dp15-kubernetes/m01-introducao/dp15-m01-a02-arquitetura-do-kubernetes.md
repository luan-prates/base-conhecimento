---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Introdução"
aula: 2
titulo: "Arquitetura do Kubernetes"
duracao: "04:01"
status: transcrita
conteudo_id: 65
video_id: "c5bd0e77-c752-433f-9c13-605cf91ba0c1"
temas: []
---

# Arquitetura do Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Introdução](dp15-m01-introducao.md)

← [Overview sobre container e Kubernetes](../m01-introducao/dp15-m01-a01-overview-sobre-container-e-kubernetes.md) · [Docker descontinuado, e agora?](../m01-introducao/dp15-m01-a03-docker-descontinuado-e-agora.md) →

## Transcrição

**[00:00]** Agora chegou a hora de entendermos quais são os elementos que compõem a arquitetura de um Cluster Kubernetes. O Cluster Kubernetes é formado por um conjunto de máquinas, e essas máquinas podem ter dois papéis diferentes no Cluster. Ela pode trabalhar como um Kubernetes Control Plane ou um Kubernetes Node. O Kubernetes Control Plane é responsável por orquestrar o cluster Kubernetes, por gerenciar todo o cluster. E o Kubernetes Node é responsável por realmente executar os containers, executar os meus workloads. É comum, claro, ter mais nodes, porque você precisa executar as cargas de trabalho, você precisa executar os workloads.

**[00:45]** Mas é uma boa prática ter sempre mais de um control plane gerenciando o cluster Kubernetes, porque caso um caia, o outro assume o seu lugar. Com isso, você tem resiliência no seu cluster. É através dele que eu me comunico com o cluster Kubernetes. Ou seja, quando eu estou digitando lá kubectl apply o meu arquivo de manifesto é com ele que o kubectl se comunica eu também posso me comunicar através de chamada rest mas isso é outro caso eu também tenho dentro do meu kubernetes control plane o etcd o etcd é um banco chave valor onde armazeno todos os dados do meu cluster Kubernetes. É nele que eu armazeno qualquer dado referente ao cluster.

**[01:30]** Vale lembrar uma coisa, eu não acesso o ETCD, nunca. Eu nunca vou acessar o ETCD diretamente. Eu sempre acesso ele utilizando o Kube API Server. Aí pelo Kube API Server eu consigo visualizar os dados do etcd outro componente muito importante do kubernetes control plane é o kubescheduler é no kubescheduler que o meu manifesto de deploy a especificação do que eu quero executar no meu kubernetes vai ser lida e analisada para decidir em qual nó vai ser executado, se ele vai ser executado, se o Kubernetes tem capacidade de executar. Tudo isso é o kubescheduler que gerencia. Então, qualquer processo que você quer executar dentro do Kubernetes passa pelo kubescheduler.

**[02:22]** O kubectroller manager é responsável por gerenciar todos os controladores do meu cluster Kubernetes, ou seja, replica set, admission controller, todos esses caras são gerenciados pelo kubectroller-manager. Inclusive os controles que você quiser criar posteriormente, quiser criar alguma otimização, também vai ser gerenciado pelo Kube Controller Manager. No Kubernetes Node, nós temos o Kubelet. O Kubelet, ele é responsável por se comunicar com o Kubernetes Control Plane, utilizando o Kube API Server e ele monitora, ele analisa o estado do nosso nó. É ele que é responsável por verificar o nó que ele tá sendo executado nós temos também o kubeproxy que é responsável pela comunicação entre os nós e um outro elemento que a gente tem é o container runtime responsável por executar os meus containers e vale lembrar normalmente nós utilizamos o docker mas isso não significa que o Docker é a nossa única opção.

**[03:27]** Nós temos também o RKT, que também é uma outra solução de container runtime, e uma solução que cada vez mais cresce no mercado, que é o Cryo. Então, o container runtime não necessariamente vai rodar docker, ele pode rodar o docker na verdade o container runtime ele trabalha baseado em uma interface que o kubernetes criou e por acaso o docker implementa, além de outros containers runtimes

---

← [Overview sobre container e Kubernetes](../m01-introducao/dp15-m01-a01-overview-sobre-container-e-kubernetes.md) · [Docker descontinuado, e agora?](../m01-introducao/dp15-m01-a03-docker-descontinuado-e-agora.md) →
