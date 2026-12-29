---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - HA - ETCD no Control Plane"
aula: 5
titulo: "Instalação ContainerD"
duracao: "04:31"
status: transcrita
conteudo_id: 1092
video_id: "339139ed-b86c-4027-92e1-cc8effd462fe"
temas: []
---

# Instalação ContainerD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - HA - ETCD no Control Plane](dp16-m03-kubernetes-com-kubeadm-ha-etcd-no.md)

← [Instalação do HAProxy](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a04-instalacao-do-haproxy.md) · [Instalação Kubectl, Kubeadm, Kubelet](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a06-instalacao-kubectl-kubeadm-kubelet.md) →

## Transcrição

**[00:00]** Bom, agora que a gente tem o HProxy já instalado e configurado, eu preciso começar as etapas de construção do Cluster Kubernetes. E a primeira coisa que eu tenho que fazer aqui é a mesma coisa que eu fiz na instalação do Cluster Kubernetes no modo simples, ter o container runtime configurado, para poder executar os containers com os comandos do Kubelet, ter o container runtime que implementa o CNI, ou melhor, o CRI, o Container Runtime Interface. E aqui eu vou utilizar o container de como eu fiz antes. Então, essas etapas aqui, ou melhor, essa etapa aqui agora, ela é muito parecida com o que eu fiz no capítulo anterior. Mas eu vou fazer tudo de novo aqui explicando passo a passo mas eu recomendo que você veja também o capítulo anterior construindo o Cluster Kubernetes do modo simples sem alta disponibilidade e aqui eu não vou fazer a instalação do Container Runtime no HProx, na máquina que tem o HProx não faz sentido porque ele não vai fazer parte do cluster Kubernetes, ele vai ficar ali só fazendo o balanceamento de carga então vou pegar aqui as outras máquinas as seis máquinas que eu vou utilizar aqui para criar o cluster acho que são o control plane e também o worker nodes e eu vou fazer aqui o processo de instalação, vou utilizar aqui o multiezeque também para executar os comandos tudo de uma vez e você vai fazer isso em todas as máquinas que vão fazer parte do cluster então vamos lá, primeiro eu vou habilitar aqui o overlay

**[01:40]** e o brnet filter beleza, vou colocar aqui a configuração do kernel as definições de kernel executar aqui também e aqui agora eu vou executar o comando para atualizar os repositórios adicionar na verdade aqui o repositório com o container.g, adicionar a chave, atualizar e fazer a instalação aqui do container.g. Então vou executar igualzinho eu fiz ali no capítulo anterior e vai estar aí no documento. Então vamos lá, ele vai fazer aqui todo o processo. Deixa ele terminar aqui. Ele é rapidinho, aqui no caso a internet vai estar boa.

**[02:25]** Porque eu estou aqui na nuvem. Essa configuração aqui. Provavelmente não vai aparecer para você. Aparece na máquina da DigitalOcean. Ou se você estiver usando a DigitalOcean. Vai aparecer. É só você dar ok ali. Beleza. Ele vai terminar de fazer a execução. Deixa ele terminar aqui. Ok. Beleza. Ele vai terminar de fazer a execução. Deixei terminar aqui. Ok. Beleza. Vamos dar aqui um ok também. Beleza. E aí ele vai finalizar. Foi. Beleza. Agora o que eu vou fazer aqui? A parte de configuração. Vou executar aqui para ele carregar a configuração padrão. Adicionar no arqu parte de configuração. Vou executar aqui para ele carregar a configuração padrão. Adicionar no arquivo de configuração. E agora eu vou executar também o comando para alterar a configuração.

**[03:15]** Definindo o meu Cgroups. E também atualizando o resto do meu PauseContainer. Que vai ser executado ali dentro do meu pod, que é executado em todos os pods para manter o pod em execução então eu vou copiar aqui vou colar aqui com o multipaste também beleza vou pegar aqui o outro comando ok, tudo isso vai estar na documentação que eu vou passar para você, que está aí, e também está na aula anterior. Ok, executei aqui, agora eu vou restartar o container.g, executo, beleza, agora eu vou conferir se está realmente o container.g funcionando. Vou executar aqui o systemctl status container D. Executo e olha lá, beleza, está funcionando corretamente. Então, é assim que eu vou fazer a instalação do container D e agora que eu tenho o container D em todas as máquinas, eu preciso instalar também o kubedm, o kubelet e o kubectl.

**[04:28]** Mas isso eu vou fazer no próximo vídeo.

---

← [Instalação do HAProxy](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a04-instalacao-do-haproxy.md) · [Instalação Kubectl, Kubeadm, Kubelet](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a06-instalacao-kubectl-kubeadm-kubelet.md) →
