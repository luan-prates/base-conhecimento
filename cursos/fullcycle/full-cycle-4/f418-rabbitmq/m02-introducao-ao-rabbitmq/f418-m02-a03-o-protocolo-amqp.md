---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Introdução ao RabbitMQ"
aula: 3
titulo: "O protocolo AMQP"
duracao: "02:24"
status: transcrita
conteudo_id: 15871
video_id: "ce98fdac-253c-49e7-8908-8d2adea69937"
temas: []
---

# O protocolo AMQP

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Introdução ao RabbitMQ](f418-m02-introducao-ao-rabbitmq.md)

← [O que é o RabbitMQ](../m02-introducao-ao-rabbitmq/f418-m02-a02-o-que-e-o-rabbitmq.md) · [Comparação do RabbitMQ com outras ferramentas](../m02-introducao-ao-rabbitmq/f418-m02-a04-comparacao-do-rabbitmq-com-outras-ferramentas.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre o protocolo AMQP. O ReptMQ implementa o AMQP091, que é uma variação do próprio protocolo AMQP, que significa Advanced Message Queuing Protocol. Na verdade, ele é um protocolo em camada de aplicação que aproveita o tão famoso protocolo TCP para ser um protocolo aberto para message brokers utilizarem. Dentre as suas principais características estão ser orientado a mensagens, porque ele é desenhado para troca de mensagens entre as aplicações, ter um roteamento flexível, definindo o modelo de publicação e assinatura, ou publish-subscribe, com regras de roteamento flexível, definindo o modelo de publicação e assinatura ou publish-subscribe com regras de roteamento poderosas.

**[00:49]** Também ser confiável, incluindo recursos para garantir entrega de mensagens, como confirmação e transações dessas mensagens que estão sendo manipuladas. Segurança, permitindo autenticação e autorização, além de criptografia com o TLS, e ter interoperabilidade. Como ele é um protocolo aberto, ele permite que diferentes implementações se comuniquem entre si. É importante destacar que, embora o RAPT-MQ tenha sido originalmente projetado com esse protocolo AMQP, hoje ele suporta múltiplos protocolos de mensageria, como MQTT, STOMP e HTTP, tornando-o extremamente versátil.

**[01:37]** Esta imagem que está na tela ilustra muito bem como é o funcionamento do protocolo AMQP. Quando um publish publica uma mensagem, ela não vai diretamente para a fila, ela vai para uma exchange que vai rotear essa mensagem de acordo com algumas regras para as filas que querem receber essa mensagem. Então essa mensagem pode ser duplicada em várias filas diferentes que terão consumidores para consumir essas mensagens. Então esse trecho é o protocolo AMQP, ele define essas exchanges, queues e outras coisas que nós vamos estudar mais profundamente durante o nosso curso.

---

← [O que é o RabbitMQ](../m02-introducao-ao-rabbitmq/f418-m02-a02-o-que-e-o-rabbitmq.md) · [Comparação do RabbitMQ com outras ferramentas](../m02-introducao-ao-rabbitmq/f418-m02-a04-comparacao-do-rabbitmq-com-outras-ferramentas.md) →
