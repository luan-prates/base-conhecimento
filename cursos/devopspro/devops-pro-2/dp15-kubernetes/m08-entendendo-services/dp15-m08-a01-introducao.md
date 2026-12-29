---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo Services"
aula: 1
titulo: "Introdução"
duracao: "01:27"
status: transcrita
conteudo_id: 103
video_id: "a1ca4813-39cc-4382-b1c4-357cd51fa0f8"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo Services](dp15-m08-entendendo-services.md)

← [Deployment](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a05-deployment.md) · [ClusterIP](../m08-entendendo-services/dp15-m08-a02-clusterip.md) →

## Transcrição

**[00:00]** Agora você já sabe como criar o seu deployment da maneira correta. Mas de nada adianta você criar um deployment se você não consegue acessar os seus processos. E como os pods são muito efêmeros, eles nascem e morrem muito rápido, e as instâncias são muito dinâmicas no Kubernetes, eu preciso de um elemento que gerencie esses endpoints para mim, Eu preciso de um elemento que gerencie esses endpoints para mim, para que eu consiga acessar os meus serviços e ter ali a relação deles de forma atualizada. Eu preciso de um Service Discovery. O Service Discovery é um ponto único onde os pods são registrados e sempre que você quiser acessar algum pod, você não vai diretamente no pode você vai no cfdiscover e fala cara olha eu quero algum pode que reprocessa essa API aqui essa chamada dessa API ele vai te fornecer o IP de algum deles e você vai consumir normalmente então além de cadastrar todos os pontos que você pode acessar aquele pode ele também vai fazer o balanceamento para que você não tenha lá um pod muito sobrecarregado com workload e outro lá ocioso o objeto service cumpre exatamente esse papel eu tenho alguns tipos diferentes de objetos service cada um tem uma particularidade vamos passar por cada um deles agora e ver na prática como cada um deles funciona

---

← [Deployment](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a05-deployment.md) · [ClusterIP](../m08-entendendo-services/dp15-m08-a02-clusterip.md) →
