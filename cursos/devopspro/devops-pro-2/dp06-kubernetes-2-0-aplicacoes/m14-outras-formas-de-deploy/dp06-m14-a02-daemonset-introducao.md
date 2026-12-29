---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 2
titulo: "DaemonSet - Introdução"
duracao: "02:28"
status: transcrita
conteudo_id: 811
video_id: "0c9d396b-5437-4d7b-bec4-9e8504c77a38"
temas: []
---

# DaemonSet - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [Introdução](../m14-outras-formas-de-deploy/dp06-m14-a01-introducao.md) · [DaemonSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a03-daemonset-pratica.md) →

## Transcrição

**[00:00]** Bom, vamos começar pelo Demon Set. O que é o Demon Set? O Demon Set, ele cria um pod para cada nó do seu Cluster Kubernetes, para cada node, para cada máquina do seu Cluster Kubernetes. Então, vamos supor que você tenha aí um Cluster Kubernetes com seis máquinas. Eu tenho ali seis nodes ali no meu Cluster Kubernetes, três como o Control Plane e três como o control plane e três como o worker nodes. Eu vou ter, no total, seis pods sendo executados com o meu processo criado pelo daemon 7. Lá no meu control plane e no meu worker nodes. Não vai ter diferença. Então, diferente do deployment que vai trabalhar baseado na quantidade de réplicas que você quer no seu cluster e ele vai fazer isso de forma aleatória nos worker nodes, agendando lá nos worker nodes, o da monstera, ele vai garantir que um pod seja executado em cada nó.

**[00:57]** E onde é que você vai utilizar o da monstera? Principalmente em processos de coleta de informação do cluster Kubernetes, como monitoramento, coleta de logs ou ferramentas de manutenção do cluster Kubernetes. Por exemplo, digamos que eu esteja trabalhando com uma estrutura de log centralizado, utilizando, por exemplo, o grafana lock eu vou ter ali em cada nó do meu cluster um processo com o prontail que a ferramenta que coleta os logs para enviar para o grafana lock para pegar todas as informações de log do nó do cluster kubernetes e enviar para o grafana lock ou eu posso ter um processo de exportação de métricas do prometheus para expor as métricas ali e o prometheus coletar certo é inclusive o exemplo que eu vou mostrar aqui pra você vai ser com o exporter do prometheus pra gente coletar as métricas de cada nó desse meu cluster kubernetes e ver a criação ali dos dos meus pods em cada nó em cada worker node em cada control plane certo então vamos fazer isso agora aqui com exemplo prático criando o cluster kubernetes e executando aqui o exporter do prometheus como um da mon set

---

← [Introdução](../m14-outras-formas-de-deploy/dp06-m14-a01-introducao.md) · [DaemonSet - Prática](../m14-outras-formas-de-deploy/dp06-m14-a03-daemonset-pratica.md) →
