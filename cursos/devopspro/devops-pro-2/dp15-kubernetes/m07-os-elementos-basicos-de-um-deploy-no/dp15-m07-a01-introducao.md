---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Os elementos básicos de um deploy no Kubernetes"
aula: 1
titulo: "Introdução"
duracao: "00:54"
status: transcrita
conteudo_id: 98
video_id: "653999fc-8298-4786-8a47-ff2eb3d2b346"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Os elementos básicos de um deploy no Kubernetes](dp15-m07-os-elementos-basicos-de-um-deploy-no.md)

← [Azure App Services](../m06-seu-container-na-nuvem-sem-kubernetes/dp15-m06-a01-azure-app-services.md) · [Pod](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a02-pod.md) →

## Transcrição

**[00:00]** Chegou a hora da gente começar a trabalhar com o Kubernetes. O Kubernetes nos dá escalabilidade, resiliência e uma facilidade na hora de gerir as atualizações da nossa aplicação. Só que para fazer isso, nós temos que utilizar todos os elementos de maneira correta. Não adianta achar que vai utilizar qualquer objeto do Kubernetes e tudo vai funcionar automaticamente como se fosse Control Alt Aleluia. Isso não funciona. Para garantir que a nossa aplicação funcione com escalabilidade, resiliência e que eu consiga gerir as versões de maneira simples, eu preciso de pelo menos quatro objetos envolvidos nesse processo. Eu preciso do pod, eu preciso do replica set, do deployment e o service para expor os meus pods.

**[00:47]** E todos eles utilizam também o conceito de labels e selectors. E é isso tudo que a gente vai ver agora.

---

← [Azure App Services](../m06-seu-container-na-nuvem-sem-kubernetes/dp15-m06-a01-azure-app-services.md) · [Pod](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a02-pod.md) →
