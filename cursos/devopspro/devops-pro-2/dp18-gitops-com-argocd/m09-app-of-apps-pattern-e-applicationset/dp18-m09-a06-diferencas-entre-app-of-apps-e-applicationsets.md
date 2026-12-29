---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "App of Apps Pattern e ApplicationSet"
aula: 6
titulo: "Diferenças entre App of Apps e ApplicationSets"
duracao: "01:31"
status: transcrita
conteudo_id: 1145
video_id: "98c447ee-c1c5-4101-840b-4ccde23c632b"
temas: []
---

# Diferenças entre App of Apps e ApplicationSets

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [App of Apps Pattern e ApplicationSet](dp18-m09-app-of-apps-pattern-e-applicationset.md)

← [ApplicationSet na Prática](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a05-applicationset-na-pratica.md) · [Introdução](../m10-blue-green-e-canary-deployments-com/dp18-m10-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, eu tenho certeza que a sua cabeça explodiu aqui em relação ao App of Apps e o Application Set. Mas só para a gente revisar um pouquinho, onde é que você vai utilizar um, onde é que você vai utilizar outro? Você deve utilizar o App of Apps principalmente quando você estiver trabalhando com uma estrutura hierárquica, quando você estiver trabalhando com várias aplicações que dependem uma das outras. E aí você vai criar uma application de orquestração, uma application pie que vai gerenciar todas as outras. Então principalmente em arquitetura de microserviços, onde você tem vários microserviços para gerenciar na sua solução, faz muito sentido você utilizar o app of apps. Você deve pensar sempre assim, cara, essas aplicações elas dependem uma das outras?

**[00:47]** Aí você utiliza o App of Apps. E aí você vai utilizar o Application Set, principalmente quando você tiver que fazer o mesmo deploy, criar a mesma aplicação para diversos ambientes diferentes, para diversos cenários diferentes, clientes diferentes e você pode utilizar isso simplesmente por parametrização. Então, se você quer replicar uma application em vários ambientes, você vai utilizar o Application Set. Se você quer gerenciar diversas aplicações diferentes que juntos formam a solução, que tem dependência, você utiliza o app of apps. Beleza? Então agora, parem um pouquinho, exercita bastante para ir para o próximo capítulo.

---

← [ApplicationSet na Prática](../m09-app-of-apps-pattern-e-applicationset/dp18-m09-a05-applicationset-na-pratica.md) · [Introdução](../m10-blue-green-e-canary-deployments-com/dp18-m10-a01-introducao.md) →
