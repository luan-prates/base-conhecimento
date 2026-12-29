---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 7
titulo: "Kubeadm - Join do Worker Node"
duracao: "02:28"
status: transcrita
conteudo_id: 666
video_id: "733c9f8a-390a-4932-b6bf-3ffca7e43cb0"
temas: []
---

# Kubeadm - Join do Worker Node

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubeadm - Iniciando o Cluster Kubernetes](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a06-kubeadm-iniciando-o-cluster-kubernetes.md) · [Kubeadm - Instalação do CNI](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a08-kubeadm-instalacao-do-cni.md) →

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

**[00:00]** Bom, vamos lá, vamos fazer aqui agora o join dos meus dois worker nodes. Mas o que acontece? Como eu fiz antes no outro vídeo, eu perdi o comando de join, que é o comando que tem que executar aqui em cada uma das máquinas para poder unir no meu cluster Kubernetes. Mas não tem problema, para conseguir esse comando de novo eu posso ver aqui no meu control plane e executar aqui o comando kubadm certo token create e aí ele vai criar aqui o outro certificado para mim de join né e vai fazer aqui é o comando para mim vai pegar e me dar esse comando de join então posso pegar aqui colar aqui beleza opa fiz alguma coisa aqui errada deixa eu ver o que eu fiz aqui, ah, deixa eu ver, ah, deixa eu ver se eu fiz aqui, eu acho que eu copiei errado, tá, é, copiei aqui errado, deixa eu limpar aqui, né, faz certo, dá certo também, né, agora, acho que vai, agora foi, e aqui a mesma coisa, ele vai fazer todo o processo aqui também, né? Ele tem várias etapas. Você vê que o pre-flight ele sempre acontece.

**[01:28]** Ele dá o start no kubelet, mas, pô, são muito menos etapas porque ele tá se unindo ao cluster kubernetes já existente. Ele não tá criando ali do absoluto zero. Então, aqui ele já terminou, aqui ele já terminou. Então, agora, se eu vir aqui ó e executar um cubitr get no a aula já tá diferente eu tenho aqui o meu cusco é cobernet já com três nós e o todos eles com a versão 1.29.1 na um como contra contra o plane que foi que a gente executou o init e eu tenho aqui os dois worker nodes bom legal mas que que acontece aqui eles estão como not ready né e eu não posso executar nada no curso kubernetes que eu não tenho aqui os meus nós como ready que que acontece como é que eu resolvo isso vamos ver isso no próximo vídeo

---

← [Kubeadm - Iniciando o Cluster Kubernetes](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a06-kubeadm-iniciando-o-cluster-kubernetes.md) · [Kubeadm - Instalação do CNI](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a08-kubeadm-instalacao-do-cni.md) →
