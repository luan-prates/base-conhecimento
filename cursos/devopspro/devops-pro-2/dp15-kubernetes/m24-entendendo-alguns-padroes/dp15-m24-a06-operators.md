---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Entendendo alguns padrões"
aula: 6
titulo: "Operators"
duracao: "01:08"
status: transcrita
conteudo_id: 186
video_id: "bd191ea6-12da-42d8-8393-3671fd46e1b5"
temas: []
---

# Operators

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Entendendo alguns padrões](dp15-m24-entendendo-alguns-padroes.md)

← [Controllers](../m24-entendendo-alguns-padroes/dp15-m24-a05-controllers.md) · [Introdução](../m25-estrategias-de-deploy/dp15-m25-a01-introducao.md) →

## Transcrição

**[00:00]** O Operator utiliza um recurso chamado Custom Resource Definition, que permite criar outros parâmetros e outros dados além do que já existe no Kubernetes. Um uso muito comum para o Operator é a criação de processos antes executados por profissionais de operação para uma forma automatizada, como backup de banco, escalabilidade automática de processos e por aí vai. Muitos produtos de mercado possuem o seu Operator. Prometeus, MySQL, enfim. Tem uma porrada de opções. E hoje ainda existe o OperatorHub.io, um portal onde eu consigo encontrar vários Operators criados por empresas e comunidades. Além de também ser possível publicar o seu próprio Operator. E caso você queira criar o seu próprio Operator, existem ferramentas como o Kudo e SDKs como o HubBuilder e o Operator SDK, que ajudam nesse processo de criação. Mas você vai perceber que é muito mais comum você consumir os Operators de terceiros do que você criar realmente o seu Operator.

---

← [Controllers](../m24-entendendo-alguns-padroes/dp15-m24-a05-controllers.md) · [Introdução](../m25-estrategias-de-deploy/dp15-m25-a01-introducao.md) →
