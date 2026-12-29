---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Estratégias Avançadas de Implantação"
aula: 1
titulo: "Introdução"
duracao: "02:20"
status: transcrita
conteudo_id: 1119
video_id: "9e4a96ff-2b6d-4f54-adb0-9b410d3217db"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Estratégias Avançadas de Implantação](dp18-m05-estrategias-avancadas-de-implantacao.md)

← [Reconciliation Loop por WebHook](../m04-gerenciamento-de-sincronizacao/dp18-m04-a08-reconciliation-loop-por-webhook.md) · [Introdução a AppProjects](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a02-introducao-a-appprojects.md) →

## Conteúdo

##### Repositório Base

[https://github.com/KubeDev/web-color-deploy](https://github.com/KubeDev/web-color-deploy)

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui do nosso curso de GitOps e Argo CD. Nesse capítulo, eu vou mostrar para você estratégias avançadas de gerenciamento das suas applications. Até agora, você entendeu como criar application para gerenciar as suas aplicações, para garantir que o que vai estar lá no seu repositório Git vai ser o que vai estar sendo executado ali no seu ambiente. Mas tem muito mais coisa que você pode fazer para refinar e otimizar o comportamento das suas applications. Você pode, por exemplo, limitar quais são os repositórios que vão ser utilizados, você pode limitar os objetos que vão ser criados com o App Proje.

**[00:46]** Tem janelas de sincronização que você pode especificar. Você pode criar eventos dependendo do momento, do estágio que está sendo feita a sincronização. Tem ondas de sincronização. Tem muita coisa que você ainda vai ver aqui comigo. E esse capítulo já vai te dar uma enorme base nesses recursos avançados. Então, vamos lá. Mas antes, vamos fazer aqui a configuração do nosso ambiente. Eu tenho aqui, de novo, um cluster Kubernetes, rodando aqui, no caso, na nuvem, no ambiente Azure. E você pode utilizar qualquer cluster Kubernetes para ser utilizado nesse momento, você pode colocar local, EKS, AKS GKS, não importa eu estou utilizando aqui o AKS porque estou utilizando pode ser qualquer um, eu já tenho ele aqui, rodando eu fiz o setup simples, não trabalhei aqui com alta disponibilidade e eu vou fazer aqui um fork do nosso repositório aqui de exemplo, que é o repositório WebColor aqui na minha conta do Kubedev, eu vou fazer um fork para minha conta pessoal, você vai fazer a mesma coisa aí, provavelmente você já tem por conta dos outros capítulos. Se você já tiver, beleza, é só você seguir aqui com o repositório. Então vou fazer aqui o fork, vou botar aqui, beleza, criei o fork, a gente já pode começar a partir desse momento para as próximas aulas.

---

← [Reconciliation Loop por WebHook](../m04-gerenciamento-de-sincronizacao/dp18-m04-a08-reconciliation-loop-por-webhook.md) · [Introdução a AppProjects](../m05-estrategias-avancadas-de-implantacao/dp18-m05-a02-introducao-a-appprojects.md) →
