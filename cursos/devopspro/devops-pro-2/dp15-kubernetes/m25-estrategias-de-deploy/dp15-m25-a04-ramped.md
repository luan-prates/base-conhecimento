---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Estratégias de Deploy"
aula: 4
titulo: "Ramped"
duracao: "01:19"
status: transcrita
conteudo_id: 190
video_id: "5d2ca048-8a20-47b9-b862-a0b5451e3b4c"
temas: []
---

# Ramped

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Estratégias de Deploy](dp15-m25-estrategias-de-deploy.md)

← [Exemplo de Recreate](../m25-estrategias-de-deploy/dp15-m25-a03-exemplo-de-recreate.md) · [Exemplo de Ramped](../m25-estrategias-de-deploy/dp15-m25-a05-exemplo-de-ramped.md) →

## Transcrição

**[00:00]** A estratégia Rampage é baseada na troca gradativa da versão atual pela nova, removendo uma réplica da versão corrente e colocando uma réplica da nova versão no lugar. Essa troca pode ser controlada configurando a quantidade máxima de réplicas da minha versão que eu posso excluir simultaneamente, no caso Max Unavailable, e também a quantidade de réplicas novas que eu posso criar acima da quantidade que eu tenho como réplicas desejadas para aquele deployment, o Max Surge. E todo esse comportamento eu posso configurar no meu manifesto do deployment, assim como usado no recreate. Usar essa estratégia é fácil de configurar, mas o processo pode levar mais ou menos tempo.

**[00:49]** Depende tudo de como eu configuro o max unavailable e o max surge. Lembrando que se eu coloco um max unavailable muito alto, posso acabar comprometendo o processamento das requisições. E exagerando no max surge surge eu posso acabar consumindo muito recurso extra do meu cluster então analise caso a caso como você vai fazer agora vamos ver como é que eu consigo trabalhar com um rampage deployment no kubernetes

---

← [Exemplo de Recreate](../m25-estrategias-de-deploy/dp15-m25-a03-exemplo-de-recreate.md) · [Exemplo de Ramped](../m25-estrategias-de-deploy/dp15-m25-a05-exemplo-de-ramped.md) →
