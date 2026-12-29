---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 5
titulo: "Kubeadm - Instalação do kubeadm, kubelet and kubectl"
duracao: "02:41"
status: transcrita
conteudo_id: 664
video_id: "fa15d622-fbab-4b1a-bb9b-a5fd34a9159c"
temas: []
---

# Kubeadm - Instalação do kubeadm, kubelet and kubectl

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubeadm - Instalação do Container Runtime](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a04-kubeadm-instalacao-do-container-runtime.md) · [Kubeadm - Iniciando o Cluster Kubernetes](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a06-kubeadm-iniciando-o-cluster-kubernetes.md) →

## Conteúdo

```text
    Páginas do KubeAdm:
    https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/

    https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/

    Link para cadastro na Digital Ocean com créditos:
    http://m.do.co/c/38c0942c6570

    Link do manual de instalação:
    [https://highfalutin-vulture-304.notion.site/Instala-o-com-Kubeadm-8ce4f709872342ff848a4df77e53618d?pvs=74](https://www.notion.so/8ce4f709872342ff848a4df77e53618d?pvs=21)
```

## Transcrição

**[00:00]** Bom, legal. Então, agora que a gente já instalou o container D, nós temos o container runtime, agora vamos instalar o kubectl, o kubelet e o kubedm. O kubedm vai ser a ferramenta que vai ajudar a gente a fazer a instalação do cluster kubernetes. O kubelet é o componente do kubernetes que vai fazer a criação e o gerenciamento dos containers. Kubernetes que vai fazer a criação e o gerenciamento dos containers. Ou melhor, ele vai se comunicar com o Container Runtime para fazer a criação e o gerenciamento dos containers. E o Kubectl é a ferramenta que vai fazer a conexão, vai fazer o meio de campo entre a gente e o Kubernetes, onde a gente vai poder utilizar e executar os comandos. Então, aqui a gente vai fazer todo o processo de instalação.

**[00:46]** Eu vou executar aqui um comando para instalar as dependências, para poder fazer a instalação. Se você já instalou aqui o container de dia, provavelmente você já tem esses pacotes, mas eu gosto de executar novamente. Não tem problema nenhum. Não leva tanto tempo assim. É rapidinhoinho só para garantir e agora eu vou fazer o que o download da chave pública do repositório do kubernetes então eu vou executar aqui o comando novamente todos esses comandos vão tá aí no material complementar não precisa se preocupar então aqui, ó. É legal você verificar a versão que você vai fazer aqui a instalação do Kubernetes. No caso, a gente vai fazer a instalação do 1.29, certo? Então, dependendo da versão, aqui vai mudar, mas vai estar aí na documentação no material complementar, certo? Fiz aqui, né, o download da chave.

**[01:44]** Agora eu vou adicionar aqui o repositório na então executa aqui o comando e agora eu faço aqui a instalação na faixa atualização do meu repositório e a instalação do cublet do cubedm do kubectl executo ele vai fazer aqui a instalação lembrando, aqui eu também tenho que fazer essa instalação, esse processo em todas as máquinas tanto que eu estou aqui fazendo com todos os terminais habilitados certo? então beleza ele vai estar aqui executando deixa ele terminar ah lá, foi terminou aqui a instalação e agora eu posso encerrar que a execução dos múltiplos nós certo que agora é a partir de inicialização do meu cronista cobernet eu vou iniciar o cronista cobernet lá no control plane

---

← [Kubeadm - Instalação do Container Runtime](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a04-kubeadm-instalacao-do-container-runtime.md) · [Kubeadm - Iniciando o Cluster Kubernetes](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a06-kubeadm-iniciando-o-cluster-kubernetes.md) →
