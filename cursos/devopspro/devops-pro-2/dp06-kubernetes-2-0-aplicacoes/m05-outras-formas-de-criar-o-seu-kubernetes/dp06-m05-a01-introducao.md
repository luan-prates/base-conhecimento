---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras formas de criar o seu Kubernetes"
aula: 1
titulo: "Introdução"
duracao: "02:10"
status: transcrita
conteudo_id: 659
video_id: "efa66ed7-1baf-4809-b2fe-b7ec23c6dac5"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras formas de criar o seu Kubernetes](dp06-m05-outras-formas-de-criar-o-seu-kubernetes.md)

← [Kubernetes](../m04-primeira-aplicacao/dp06-m04-a03-kubernetes.md) · [Kubeadm - Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a02-kubeadm-introducao.md) →

## Conteúdo

```text
    Página do KIND:
    https://kind.sigs.k8s.io/

    Páginas do KubeAdm:
    https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/

    https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/

    Link para cadastro na Digital Ocean com créditos:
    http://m.do.co/c/38c0942c6570
```

## Transcrição

**[00:00]** Fala aí, beleza? Bom, nesse capítulo aqui a gente vai falar sobre outras formas de se criar um cluster Kubernetes. Eu já falei antes que dá para criar de diversas formas um cluster Kubernetes. Dá para criar no modelo on-premise, onde você vai gerenciar o cluster completo. No modelo as-a-service, onde você utiliza um serviço de cloud para rodar o seu cluster Kubernetes. E também o modelo local, que nós criamos lá, principalmente utilizando o Containers Dock. Você já montou um utilizando o K3D. E aqui a gente vai ver outras formas. Eu vou falar com você aqui sobre a criação de Cluster Kubernetes com o QBDM, no modelo on-premise, mas essa forma que eu vou mostrar aqui vai ser a forma mais simples de criação, onde você não deve utilizar em produção.

**[00:47]** Se você quiser entender mais sobre como montar um cluster Kubernetes on-premise, eu recomendo que você assista as nossas aulas de Kubernetes administração. Lá a gente vai falar muito mais sobre isso, vai ter um deep dive, onde você vai montar um Cluster Kubernetes modelo produtivo certo então aqui é só realmente o arroz com feijão para você entender como realmente funciona por debaixo dos panos é a outra forma que nós vamos trabalhar aqui vai ser o kind que é o modelo de Cluster Kubernetes local também utilizando, mas ele é um pouco diferente do K3G. A gente vai ver mais sobre ele. E, por último, nós vamos ver um modelo as a service, criando um serviço de Cluster Kubernetes na DigitalOcean.

**[01:37]** E aí você pode estar pensando, pô, Fabrício, mas eu quero ver no Azure, na AWS, no Google. Calma, a gente tem um módulo completo só sobre isso. Então, relaxa, a DigitalOcean é um excelente serviço, é um dos mais baratos para você conseguir dar os primeiros passos aqui e desenvolver, gastando pouco com serviço de nuvem. Então, a gente vai aprender ele, mas a gente também vai passar pelos serviços do Azure, AWS e do Google nos próximos módulos, beleza? Então, vamos lá.

---

← [Kubernetes](../m04-primeira-aplicacao/dp06-m04-a03-kubernetes.md) · [Kubeadm - Introdução](../m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a02-kubeadm-introducao.md) →
