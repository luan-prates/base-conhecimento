---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - Single Control Plane"
aula: 5
titulo: "Instalação do Kubeadm, Kubelet and Kubectl"
duracao: "04:18"
status: transcrita
conteudo_id: 1084
video_id: "a14e4a71-edf6-4779-a7a6-4f6fd6121738"
temas: []
---

# Instalação do Kubeadm, Kubelet and Kubectl

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - Single Control Plane](dp16-m02-kubernetes-com-kubeadm-single-control.md)

← [Instalação do Container Runtime](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a04-instalacao-do-container-runtime.md) · [Iniciando o Cluster Kubernetes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a06-iniciando-o-cluster-kubernetes.md) →

## Transcrição

**[00:00]** Agora que a gente tem o container de instalado em todas as máquinas, vamos instalar o Kubectl, o Kubedm e o Kubelet. Só para a gente revisar qual é a função de cada um deles. O Kubectl é a ferramenta de linha de comando que eu vou utilizar para interagir com o cluster Kubernetes, para poder criar os meus pods, criar os meus deployments e gerenciar o meu cluster. O Kubelet é o responsável por garantir a execução do container, interagir com o container runtime e garantir a execução do meu container no meu node. O Kubelet é um processo que roda separado, ele roda como um daemon na minha máquina, então ele é instalado, por isso que ele é instalado separado.

**[00:47]** E o kubedm é a ferramenta para gerenciar e criar o meu cluster kubernetes, então eu tenho que instalar todos eles nas minhas máquinas. Vão ser em todos que eu vou criar o cluster? Não, os comandos são diferentes, mas esses três eu preciso ter em cada um, certo? E de novo, aqui eu vou executar os comandos e você vai pegar aí do nosso manual, do nosso documento, certo? Primeira coisa, o que eu vou fazer aqui? Eu vou executar aqui, certo? O comando para instalar os requisitos para fazer essa instalação. Eu vou instalar aqui o apt-transport-https, o seart-certificates e o co. Executo aqui, beleza?

**[01:34]** Ele vai fazer aqui a instalação dos pacotes em cada uma das máquinas, ok? Vamos lá. Beleza, aqui ó, terminou de fazer a instalação, no caso já tinha, mas tudo bem. Então aqui agora eu vou fazer o download da chave pública do repositório que eu vou adicionar aqui, onde tem esses pacotes, o Kubrat, o Kubedm e o KubCTL. No caso aqui, o repositório do próprio Kubernetes. Vou executar aqui. Adicionei aqui a chave. Agora, eu vou adicionar o repositório apt do Kubernetes. Adicionei aqui. E agora, o que eu vou fazer aqui?

**[02:21]** Eu vou atualizar a minha lista de repositórios com apt-get update. Pode ser o apt-update também. Então, beleza. Atualizei. E agora, eu vou fazer a instalação dos três. Lembrando, isso tudo nas três máquinas. Certo? Executo. Beleza. Vai fazer aqui a instalação dos três. No caso, eu tô pegando aqui a última versão e nesse momento de gravação é um ponto 31 mas você pode estar instalando uma versão mais atual ou forçar a instalação de uma versão específica não tem problema nenhum certo então vou colocar aqui beleza é aqui no caso ok vou fazer aqui o restart beleza lá e instalou e agora eu já tenho se eu vir aqui ó clube CTR tá lá instalado tem aqui ó o clube ADM, beleza, está aqui também instalado. Eu instalei aqui os três em cada um.

**[03:27]** Agora, eu vou fazer o seguinte, eu vou marcar esse cara aqui com um hold. Eu vou executar aqui o sudo apt-mark hold no kubelet, no kubedm, no kubectl. Para quê? Para garantir que eles não vão ter atualização ali, por engano, caso eu execute ali um upgrade, ou até dê um apt install aqui novamente, para poder garantir que eu só vou atualizar esses caras quando realmente for intenção minha fazer isso. Então, executo aqui. Beleza. E aí, agora, a partir desse momento, eu tenho já instalado todos os requisitos nas três máquinas para criar o cluster Kubernetes. Então, o próximo passo é iniciar o cluster Kubernetes, mas a gente vai fazer no próximo vídeo.

---

← [Instalação do Container Runtime](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a04-instalacao-do-container-runtime.md) · [Iniciando o Cluster Kubernetes](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a06-iniciando-o-cluster-kubernetes.md) →
