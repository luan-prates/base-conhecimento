---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Introdução ao RabbitMQ"
aula: 8
titulo: "Modelo de comunicação do protocolo AMQP"
duracao: "02:40"
status: transcrita
conteudo_id: 15876
video_id: "49546ce6-627d-4b82-86fc-c69ff86a73ea"
temas: []
---

# Modelo de comunicação do protocolo AMQP

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Introdução ao RabbitMQ](f418-m02-introducao-ao-rabbitmq.md)

← [Dinâmica do fluxo de mensagens](../m02-introducao-ao-rabbitmq/f418-m02-a07-dinamica-do-fluxo-de-mensagens.md) · [Configuração do ambiente de desenvolvimento](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a01-configuracao-do-ambiente-de-desenvolvimento.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre o modelo de comunicação do protocolo AMQP. Aqui estão os quatro pilares ao qual esse protocolo é implementado. Vamos começar pelos canais. Uma vez que esse protocolo utiliza como base o tão famoso TCP, os canais são subconexões dentro de uma conexão estabelecida, ou podemos dizer também que são subconexões. Isso permite que produtores e consumidores façam suas tarefas de forma mais eficiente, sem abrir novas conexões. As mensagens, que são compostas por cabeçalhos, que são as propriedades, e o corpo com o payload, que é o conteúdo que é publicado na mensagem.

**[00:47]** As exchanges e filas, que são os pontos de entrada e fontes das mensagens. As exchanges roteiam as mensagens para as filas, como nós vimos na última aula. E os bindings, que é essencialmente essa ligação das exchanges com as filas. Vamos falar agora sobre as propriedades das mensagens e os seus metadados. As mensagens no ReptMQ possuem várias propriedades que podem ser utilizadas para controlar como são processadas. O delay remote define se a mensagem é persistente, ou seja, se o AppMQ for reinicializado, a mensagem continua armazenada, ou também se acontecer uma falha.

**[01:34]** O Content Type indica o formato da mensagem, Application JSON, Application XML, como o Content Type lá do protocolo HTTP. O Reply To especifica uma fila para respostas se estivermos utilizando o padrão RPC, que será visto mais para frente no curso. O Correlation ID é usado para correlacionar respostas com solicitações. O Expiration define um tempo de expiração para a mensagem. O Message ID e o Timestamp User ID são metadados adicionais que podem ser utilizados pelo ReptMQ e também pelos consumidores. E os Headers são mapeamentos de cabeçalhos personalizados que também podem ser utilizados pelo ReptMQ ou pelos consumidores. Esses metadados são poderosos para implementar padrões complexos como o próprio RPC, rastreamento de mensagens e sistemas de enfileiramento com prioridades.

**[02:35]** Entender isso faz total diferença no uso do WebChemQ.

---

← [Dinâmica do fluxo de mensagens](../m02-introducao-ao-rabbitmq/f418-m02-a07-dinamica-do-fluxo-de-mensagens.md) · [Configuração do ambiente de desenvolvimento](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a01-configuracao-do-ambiente-de-desenvolvimento.md) →
