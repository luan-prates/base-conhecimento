---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Gerenciando a distribuição dos Pods"
aula: 1
titulo: "Introdução"
duracao: "01:13"
status: transcrita
conteudo_id: 139
video_id: "c2992a55-524a-4302-967c-690ee6861791"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Gerenciando a distribuição dos Pods](dp15-m19-gerenciando-a-distribuicao-dos-pods.md)

← [Cronjob](../m18-outros-modos-de-deploy/dp15-m18-a07-cronjob.md) · [Node Selector](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a02-node-selector.md) →

## Transcrição

**[00:00]** Assim que eu faço a solicitação para executar um pod no meu cluster Kubernetes, lá com o Kube API Server, essa solicitação vai para o Kube Scheduler. O Kube Scheduler olha a especificação do pod e analisa qual nó que vai executar esse pod. Isso passa por dois processos. O processo de filtragem, hoje ele filtra todos os nós que tem a especificação necessária para executar esse pode então e analisa com requisitos de hardware requisito de obrigatoriedade o caso tem alguma regra para agendar esse pode algum nó e a regra depois de classificação, onde ele classifica os requisitos não obrigatórios para definir qual é o pod preferencial, ou melhor, qual é o nó preferencial para executar esse pod.

**[00:55]** Esse processo pode ser alterado utilizando alguns ferramentais que o Kubernetes nos dá, como o NodeSelector, NodeAffinity, PodAffinity, PodAntiAffinity, o Tent e o Togeration. Vamos dar uma olhada em cada um desses caras agora.

---

← [Cronjob](../m18-outros-modos-de-deploy/dp15-m18-a07-cronjob.md) · [Node Selector](../m19-gerenciando-a-distribuicao-dos-pods/dp15-m19-a02-node-selector.md) →
