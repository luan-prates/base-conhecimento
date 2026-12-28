---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Introdução ao RabbitMQ"
aula: 2
titulo: "O que é o RabbitMQ"
duracao: "02:25"
status: transcrita
conteudo_id: 15870
video_id: "a2402399-ae5e-47be-91d1-7b9619ab00b2"
temas: []
---

# O que é o RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Introdução ao RabbitMQ](f418-m02-introducao-ao-rabbitmq.md)

← [Boas vindas e apresentação do curso](../m02-introducao-ao-rabbitmq/f418-m02-a01-boas-vindas-e-apresentacao-do-curso.md) · [O protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a03-o-protocolo-amqp.md) →

## Transcrição

**[00:00]** Vamos falar nessa aula o que é o ReptMQ e a sua importância. Antes de mergulharmos no ReptMQ especificamente, vamos entender o que é um Message Broker. Um Message Broker é um intermediário de software que permite que aplicações, sistemas e serviços se comuniquem entre si e troquem informações. Ele funciona como um mediador que recebe mensagens de um remetente, que chamamos de producer, e as encaminha para um ou mais destinatários, que são os consumidores ou consumers. Os message brokers resolvem vários problemas críticos em sistemas distribuídos. Desacoplamento permitindo que serviços se comuniquem sem conhecer detalhes uns dos outros, escalabilidade, gerenciando filas de mensagens quando destinatários estão ocupados ou offline, resiliência, garantindo que mensagens não sejam perdidas quando há falhas, sejam perdidas quando há falhas, e flexibilidade, permitindo padrões de comunicação diversos, como point-to-point ou publish-subscribe.

**[01:17]** O RaptMQ foi inicialmente desenvolvido pela Rapt Technologies Ltd., uma startup do Reino Unido fundada em 2007. Seu objetivo era criar uma implementação de código aberto do protocolo AMQP ou Advanced Message Queuing Protocol, que estava sendo desenvolvido por um consórcio de empresas liderado pelo famoso J.P. Morgan Casey para padronizar a comunicação entre aplicações. Em 2010, a Rapt Technologies foi adquirida pela Spring Source, a criadora e mantenedora do framework Spring do Java, que posteriormente foi adquirida pela VMware. Em 2013, o projeto passou para a Pivotal Software e, mais recentemente, com a aquisição da VMware pela Broadcom, o ReptMQ continua sendo mantido como um projeto de código aberto com suporte comercial.

**[02:11]** Hoje, o ReptMQ é um dos message brokers mais populares do mundo, usado por empresas de todos os tamanhos e setores, desde startups até organizações da Fortune 500.

---

← [Boas vindas e apresentação do curso](../m02-introducao-ao-rabbitmq/f418-m02-a01-boas-vindas-e-apresentacao-do-curso.md) · [O protocolo AMQP](../m02-introducao-ao-rabbitmq/f418-m02-a03-o-protocolo-amqp.md) →
