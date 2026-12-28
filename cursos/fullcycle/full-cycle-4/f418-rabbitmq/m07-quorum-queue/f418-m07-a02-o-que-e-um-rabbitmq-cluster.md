---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 2
titulo: "O que é um RabbitMQ Cluster"
duracao: "01:36"
status: transcrita
conteudo_id: 16076
video_id: "b8db296e-3467-4ebb-bb2b-d922e10f1194"
temas: []
---

# O que é um RabbitMQ Cluster

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [Introdução ao capítulo de quorum queue](../m07-quorum-queue/f418-m07-a01-introducao-ao-capitulo-de-quorum-queue.md) · [Anatomia das classic queues](../m07-quorum-queue/f418-m07-a03-anatomia-das-classic-queues.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o conceito de cluster no RabbitMQ. O RabbitMQ permite trabalhar com uma arquitetura horizontal. Então nós podemos ter vários nós para aumentar a disponibilidade do serviço. Como essa foto que está aqui, então eu posso ter o nó 1, o nó 2, 3, 4, quantos nós forem necessários, e esses nós em conjunto são chamados de cluster, então quando nós mencionamos um cluster de ReptMQ, é o conjunto desses nós que acabam conversando uns com os outros para que eles possam replicar dados, permitir a escrita de mensagens na fila quando tenho um producer publicando ou mandar mensagens para os consumidores. Uma vez que tanto eu estou publicando eu estou consumindo, eu estou diluindo essas filas através dos nós, elas vão precisar trocar a informação.

**[01:07]** Então, isso monta o cluster do ReptMQ. Esses nós podem estar em máquinas totalmente distintas. Então, o cluster é um conceito lógico, é o conjunto desses nós que vão formar o meu cluster. Esse conceito tem que ficar claro para que a gente possa entender o que o RabbitMQ vai fazer em relação ao gerenciamento das filas.

---

← [Introdução ao capítulo de quorum queue](../m07-quorum-queue/f418-m07-a01-introducao-ao-capitulo-de-quorum-queue.md) · [Anatomia das classic queues](../m07-quorum-queue/f418-m07-a03-anatomia-das-classic-queues.md) →
