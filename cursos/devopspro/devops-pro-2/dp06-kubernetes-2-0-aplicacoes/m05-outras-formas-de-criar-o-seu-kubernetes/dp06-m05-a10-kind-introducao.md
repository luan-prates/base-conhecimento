---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 10
titulo: "KIND - Introdução"
duracao: "03:09"
status: transcrita
conteudo_id: 669
video_id: "6cbb22b0-75e0-40d8-96ec-da4f6c30475b"
temas: []
---

# KIND - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubeadm - Destruindo o ambiente](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a09-kubeadm-destruindo-o-ambiente.md) · [KIND - Comandos Básicos](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a11-kind-comandos-basicos.md) →

## Transcrição

**[00:00]** Bom, então agora a gente vai falar sobre o KIND. O KIND é uma outra ferramenta para você criar o Cluster Kubernetes localmente na sua máquina utilizando o Container Dock. Ele tem ali a mesma ideia do K3D, mas tem ali algumas abordagens diferentes. Primeiro que o K3D é baseado no K K3S que é a distribuição de kubernetes é enxuta feita ali para rodar em uma máquina com menos de um mais ou menos aí um giga de ram uma vcpu criada lá pela rancher o kind ele já é diferente ele é criado baseado num setup de kubernetes com kube-adm então sabe esse setup que a gente fez aqui juntos com cluster kubernetes com kube-adm pegando as máquinas e fazendo todo esse processo então o kind ele simula esse tipo de setup mas utilizando containers docker aqui é a página do projeto kind inclusive o kind ele é mantido também pela mesma equipe na pelas mesmas pessoas ali que cuidam do projeto do kubernetes do kubadm você consegue rodar o kind é tanto com containers docker ou com o podman é mas aqui a gente vai trabalhar com o docker que é o mais comum de todo mundo ter certo então aqui é o link da página eu vou colocar aí embaixo na plataforma para você conseguir acessar também e para fazer a instalação do kind é muito simples você vem aqui ó em quickstart tem aqui a parte de instalação certo e aí você pode instalar utilizando tanto para mac os

**[01:46]** ou homebrew você pode utilizar o choco install se você tiver utilizando o windows ou você pode trabalhar aqui direto com o binário caso você esteja utilizando o linux deixa eu ver onde é que tá aqui você pode utilizar esse carinha aqui e aqui ó combinado você vai executar esse script aqui acabou que eu passei você pode também utilizar o binário com Mac OS ou com o Windows no PowerShell mas sinceramente eu recomendo que você utilize gerenciador de pacote vai ser muito mais simples não só você instalar o kind, mas você também atualizar, fazer o gerenciamento de versões do Kind, certo? Eu aqui, no caso, eu já tenho ele aqui instalado, certo?

**[02:34]** E, novamente, você tem que ter também o Docker como um pré-requisito e uma máquina que consiga rodar alguns containers, beleza? Recomendo 16 GB de RAM, se você estiver em um ambiente Windows ou Mac, 8 GB se você estiver em um ambiente Linux funciona, e é importante você ter esse setup, certo? Então, com esse setup montado, faz aí a instalação, seguindo aqui o passo a passo, para a gente ir para o próximo vídeo e começar a fazer aqui o uso do Kine, de criar o nosso cluster Kubernetes.

---

← [Kubeadm - Destruindo o ambiente](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a09-kubeadm-destruindo-o-ambiente.md) · [KIND - Comandos Básicos](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a11-kind-comandos-basicos.md) →
