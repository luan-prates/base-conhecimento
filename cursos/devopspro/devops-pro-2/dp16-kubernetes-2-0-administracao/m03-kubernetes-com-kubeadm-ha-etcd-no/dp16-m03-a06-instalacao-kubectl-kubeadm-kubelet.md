---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - HA - ETCD no Control Plane"
aula: 6
titulo: "Instalação Kubectl, Kubeadm, Kubelet"
duracao: "02:31"
status: transcrita
conteudo_id: 1093
video_id: "c0eaf5a8-ec75-470d-b8e4-3f6f83072db8"
temas: []
---

# Instalação Kubectl, Kubeadm, Kubelet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - HA - ETCD no Control Plane](dp16-m03-kubernetes-com-kubeadm-ha-etcd-no.md)

← [Instalação ContainerD](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a05-instalacao-containerd.md) · [Iniciando o Cluster Kubernetes](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a07-iniciando-o-cluster-kubernetes.md) →

## Transcrição

**[00:00]** Agora vamos instalar aqui o Kubedm, o Kublet e o Kubectl. Revisando aqui um pouquinho, o Kubedm é a ferramenta utilizada para criar, inicializar e gerenciar o cluster Kubernetes, para eu poder administrar o meu cluster Kubernetes, juntar os worker nodes e tudo mais. O Kublet é o processo que vai ser responsável por executar o meu container, junto com o container runtime e garantir a execução dele no meu worker node. E o kubectl vai fazer a comunicação com o kubernetes utilizando o kube api server. Então agora vamos fazer a instalação dele. Eu vou primeiro adicionar aqui os pacotes de dependência, certo? Beleza. Agora, já foi aqui? Não, está indo.

**[00:50]** Depois eu vou adicionar aqui a chave pública do repositório do Kubernetes. Deixei terminar aqui de executar, beleza? Vou adicionar aqui agora. Tudo está aí no documento, no nosso manual, e agora eu vou adicionar aqui o repositório, isso precisa ser executado em todas as máquinas que vão fazer parte do cluster Kubernetes igualzinho o container runtime beleza, e agora eu vou executar aqui o update e o install das ferramentas Beleza, ok Ele vai fazer aqui Toda a instalação E depois eu vou Executar aqui O mark hold Para garantir que ele não vai atualizar Ali Sem o meu controle Esses pacotes, lembrando aqui Eu estou executando a instalação da última versão.

**[01:47]** Que no momento que eu estou gravando é a 1.31. Mas você pode rodar qualquer versão. Pode rodar versões mais recentes sem problema nenhum. O processo aqui é o mesmo. Se mudar, eu vou atualizar esse vídeo. Certo? Então, beleza. Terminei aqui de instalar, vou executar aqui o hold, ok, e aí agora a gente vai ter aqui instalado o kubedm, o kubelet e o kubectl. Agora eu vou começar a inicializar o cluster kubernetes, e eu fiz isso no vídeo, no capítulo anterior, mas tem alguns detalhes aqui que são diferentes e eu vou mostrar pra você no próximo vídeo.

---

← [Instalação ContainerD](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a05-instalacao-containerd.md) · [Iniciando o Cluster Kubernetes](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a07-iniciando-o-cluster-kubernetes.md) →
