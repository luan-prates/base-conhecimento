---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Resiliência e Alta Disponibilidade"
aula: 7
titulo: "Node Selector - Introdução"
duracao: "02:25"
status: transcrita
conteudo_id: 828
video_id: "c9c4483e-2116-49ae-8e07-5a2bfff6fce1"
temas: []
---

# Node Selector - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Resiliência e Alta Disponibilidade](dp06-m15-resiliencia-e-alta-disponibilidade.md)

← [Distribuição dos Pods no Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a06-distribuicao-dos-pods-no-kubernetes.md) · [Gerenciamento de Labels em Nodes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a08-gerenciamento-de-labels-em-nodes.md) →

## Transcrição

**[00:00]** Como funciona o Node Selector? O Node Selector é a forma mais simples de você distribuir os seus pods, criar regras de distribuição dos seus pods no Cluster Kubernetes. Basicamente, você vai especificar no seu pod as labels que aquele nó precisa ter para ser executado, para o seu pod ser executado no worker node. Sim, os nós também possuem labels e a gente vai ver no próximo vídeo. Então, basicamente, que que vai acontecer? Eu vou ter labels nos meus worker nodes, como por exemplo aqui eh storage type, certo? Pra especificar um tipo de e aqui eu vou botar SSD, né? Esse aqui vai ser um SSD. N nesse aqui eu vou botar um disco comum vou botar aqui um hd comum certo e esse outro aqui ele não vai ter nenhuma label não vou especificar e aí caso eu crie um node selector por meu pod onde ele só seja executado aqui em histórias de type ssd ele só vai ser executado nesse carinha aqui então só vou ter os meus podes sendo executados nesse worker node caso eu tenho um outro worker node com essa label ele vai ele vai poder ser agendado vai poder ser executado lá também então o node selector é a forma mais simples de você especificar essa distribuição. E onde é que você vai utilizar ele? Principalmente quando você quer especificar perfis de máquinas para que ele pode ser executado. Por exemplo aqui um storage type SSD, se você tiver rodando um banco de dados ou uma aplicação que precisa de

**[01:45]** gpu precisa de ter processamento baseado em placa de vídeo tem uma placa de vídeo uma gpu ali pra processar informação você pode determinar isso também adicionando essa label ou mais labels e aí o pod só vai ser executado nesse worker node. Essa é a forma mais simples, a gente vai ver as próximas depois, mas se você quiser fazer aqui de uma forma simples e rápida, você vai utilizar o node selector. Então vamos lá primeiro, antes de utilizar o node selector na prática, entender como trabalhar com as labels dentro dos nossos nós e nos worker nodes.

---

← [Distribuição dos Pods no Kubernetes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a06-distribuicao-dos-pods-no-kubernetes.md) · [Gerenciamento de Labels em Nodes](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a08-gerenciamento-de-labels-em-nodes.md) →
