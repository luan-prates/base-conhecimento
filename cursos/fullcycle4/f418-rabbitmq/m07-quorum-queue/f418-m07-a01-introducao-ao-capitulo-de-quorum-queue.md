---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 1
titulo: "Introdução ao capítulo de quorum queue"
duracao: "01:50"
status: transcrita
conteudo_id: 16075
video_id: "125fcbba-507b-458b-9391-2a97b5f62974"
temas: []
---

# Introdução ao capítulo de quorum queue

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [QoS e Prefetch - Prática](../m06-confiabilidade-e-persistencia/f418-m06-a18-qos-e-prefetch-pratica.md) · [O que é um RabbitMQ Cluster](../m07-quorum-queue/f418-m07-a02-o-que-e-um-rabbitmq-cluster.md) →

## Transcrição

**[00:00]** Neste capítulo, nós vamos aprofundar mais nos sistemas de filas do ReptMQ. Até o momento, nós utilizamos sempre as filas clássicas, ou Classic Queues, todos os exemplos ali do curso. Mas existe um outro tipo chamado de Current Queue, ou Current Queue, que eu vou acabar chamando mais assim durante as aulas. ou quorum queue, que eu vou acabar chamando mais assim durante as aulas. Esse novo tipo é mais resiliente, faz com que a gente evite de perder mensagens, e aqui a gente continua falando de confiabilidade mais uma vez, e até faz com que o tanto consumo quanto a publicação sejam mais rápidos. Inclusive se você puder utilizar esse novo tipo no seu ReptMQ é interessante, não é uma obrigação, mas a tendência que a gente está utilizando aqui a versão 4 já foi avisado que as filas clássicas já estão sendo depreciadas, então vai chegar um momento que o RAPTMQ vai até deixar esse comportamento aí, mas futuramente, claro que isso não vai ser tão simples de remover, mas futuramente isso vai ser removido. Então a gente pode migrar para esse tipo de fila, existe uma documentação também, se você está usando fila clássica, tem como migrar para as filas quorum, mas a gente vai aprofundar nesse capítulo, nesse tipo de fila, entendendo os fundamentos, não só vendo a prática, porque é interessante entender o que foi mudado e como o Crab Team Q trabalha

**[01:42]** para que ele consiga fornecer essa alta disponibilidade, replicação e outras coisas também.

---

← [QoS e Prefetch - Prática](../m06-confiabilidade-e-persistencia/f418-m06-a18-qos-e-prefetch-pratica.md) · [O que é um RabbitMQ Cluster](../m07-quorum-queue/f418-m07-a02-o-que-e-um-rabbitmq-cluster.md) →
