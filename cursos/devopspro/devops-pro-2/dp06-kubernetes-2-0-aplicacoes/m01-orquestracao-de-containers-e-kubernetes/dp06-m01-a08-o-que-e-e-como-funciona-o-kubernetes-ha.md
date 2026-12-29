---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Orquestração de Containers e Kubernetes"
aula: 8
titulo: "O que é e como funciona o Kubernetes HA?"
duracao: "02:57"
status: transcrita
conteudo_id: 630
video_id: "cb6791b8-b005-44b0-a342-403051b5cac5"
temas: []
---

# O que é e como funciona o Kubernetes HA?

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Orquestração de Containers e Kubernetes](dp06-m01-orquestracao-de-containers-e-kubernetes.md)

← [Flexibilidade e Interfaces do Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a07-flexibilidade-e-interfaces-do-kubernetes.md) · [Formas de criar um Cluster Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a09-formas-de-criar-um-cluster-kubernetes.md) →

## Transcrição

**[00:00]** Um ponto muito importante aqui para você entender da arquitetura do Kubernetes que eu mostrei aqui para você, é a questão da alta disponibilidade da resiliência do cluster Kubernetes. Porque o cluster Kubernetes, ele consegue nos trazer escalabilidade e resiliência para as nossas aplicações, mas quando a gente faz o setup de um cluster Kubernetes, cria ali do zero, eu preciso me preocupar com isso também, a escalabilidade, a resiliência do cluster Kubernetes. Então, nesse cenário aqui que eu te mostrei, onde eu tenho um control plane e dois worker nodes, esse cenário aqui, ele não tem alta disponibilidade, ele não vai ter resiliência. Por quê? Vamos fazer aqui a mesma comparação que eu fiz em relação a uma orquestra.

**[00:48]** Os worker nodes vão ser os músicos, vão estar ali tocando os instrumentos conduzidos pelo maestro. Quando eu tenho vários worker nodes, ou quando eu tenho vários músicos na minha orquestra, claro que tendo vários que tocam ali o mesmo instrumento, se um passar mal ali no meio do processo, no meio da apresentação, tiver que sair eu consigo continuar a apresentação porque sei lá, vai que eu tenho lá 10 caras que tocam flauta, né? e outros que tocam sei lá, trombone, 10 e 10 se um sair ali quecam flauta né e e outros que tomam tocam sei lá trombone 10 e 10 se um sair ali que toca flauta e sair ali da apresentação eu ainda consigo tocar ainda consigo continuar com a apresentação porque vai uma menos vai ter uma diferença ali vai mas o impacto vai ser pequeno. Já o maestro, que é quem conduz, caso ele passe mal, já era, porque ele está conduzindo a apresentação, ele está conduzindo a orquestra.

**[01:55]** É a mesma coisa que no Cluster Kubernetes. Quando eu estou com o meu Cluster Kubernetes rodando com um control plane apenas, se esse cara morrer ou eu perder comunicação com ele, já era, brother. Por quê? Porque ele que está gerenciando o cluster Kubernetes. Então, para cenários de alta disponibilidade, eu tenho que colocar aqui mais de um control plane no meu cluster Kubernetes. O ideal é que, no mínimo, você tenha três clusters Kubernetes. Isso por conta do algoritmo que é utilizado para eleger control planes e para eleger quem vai orquestrar. Mas esses detalhes a gente vai entrar quando for lá no curso de Kubernetes administração. Só é importante você ter isso em mente aqui para você não criar ali um cluster Kubernetes com um control plane apenas e achar que está pronto para produção, porque não está.

**[02:52]** Ele não vai ter alta disponibilidade. Se tiver qualquer problema ali no control plane, já era.

---

← [Flexibilidade e Interfaces do Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a07-flexibilidade-e-interfaces-do-kubernetes.md) · [Formas de criar um Cluster Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a09-formas-de-criar-um-cluster-kubernetes.md) →
