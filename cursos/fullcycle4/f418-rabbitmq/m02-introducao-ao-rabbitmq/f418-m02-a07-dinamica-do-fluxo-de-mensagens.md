---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Introdução ao RabbitMQ"
aula: 7
titulo: "Dinâmica do fluxo de mensagens"
duracao: "00:55"
status: transcrita
conteudo_id: 15875
video_id: "62b9c0bc-b194-4f0e-8770-abd3b60e3b70"
temas: []
---

# Dinâmica do fluxo de mensagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Introdução ao RabbitMQ](f418-m02-introducao-ao-rabbitmq.md)

← [Arquitetura do RabbitMQtscproj](../m02-introducao-ao-rabbitmq/f418-m02-a06-arquitetura-do-rabbitmqtscproj.md) · [Modelo de comunicação do protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a08-modelo-de-comunicacao-do-protocolo-amqp.md) →

## Transcrição

**[00:00]** Vamos entender como uma mensagem flui através do ReptMQ. Tudo começa quando um produtor publica uma mensagem para uma Exchange específica, incluindo uma Routing Key. A Exchange avalia a Routing Key ou outras propriedades e determina para quais filas ou qual fila a mensagem deve ser enviada de acordo com os bindings. As mensagens são armazenadas nas filas até que sejam consumidas ou expirarem. Os consumidores se conectam às filas e vão recebendo as mensagens quando disponíveis. quando disponíveis. É importante notar que uma mensagem pode ser roteada para múltiplas filas ou para nenhuma fila, dependendo dos bindings configurados.

---

← [Arquitetura do RabbitMQtscproj](../m02-introducao-ao-rabbitmq/f418-m02-a06-arquitetura-do-rabbitmqtscproj.md) · [Modelo de comunicação do protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a08-modelo-de-comunicacao-do-protocolo-amqp.md) →
