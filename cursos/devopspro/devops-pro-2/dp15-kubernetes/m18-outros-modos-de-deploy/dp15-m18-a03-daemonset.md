---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Outros modos de deploy"
aula: 3
titulo: "DaemonSet"
duracao: "00:38"
status: transcrita
conteudo_id: 134
video_id: "6f9fe17f-b7e6-45cd-9a9b-089469d5a158"
temas: []
---

# DaemonSet

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Outros modos de deploy](dp15-m18-outros-modos-de-deploy.md)

← [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a02-statefulset.md) · [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a04-daemonset.md) →

## Transcrição

**[00:00]** Uma outra forma de fazer deploy no Kubernetes é com o daemon set. Ele garante a replicação de pods baseado no número de nós que eu tenho no meu cluster Kubernetes. Então, se eu tenho três máquinas no meu cluster, eu vou ter três réplicas desse cara sendo executado. E um em cada nó. O daemon set é muito utilizado em processos auxiliares de coleta de dados, infraestrutura, coleta de métrica, coleta de log, ele é muito utilizado nesses casos. Bora dar uma olhada em um exemplo onde eu crio um exporter do Prometheus coletando as métricas do nó do meu cluster.

---

← [StatefulSet](../m18-outros-modos-de-deploy/dp15-m18-a02-statefulset.md) · [DaemonSet](../m18-outros-modos-de-deploy/dp15-m18-a04-daemonset.md) →
