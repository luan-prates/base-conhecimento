---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 5
titulo: "Método sendToQueue e exchange default"
duracao: "03:53"
status: transcrita
conteudo_id: 15914
video_id: "649111b5-c9c2-4d01-9c09-997ac6fe7ed1"
temas: []
---

# Método sendToQueue e exchange default

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Bindings e routing keys automatizados](../m05-exchange/f418-m05-a04-bindings-e-routing-keys-automatizados.md) · [Fanout exchange](../m05-exchange/f418-m05-a06-fanout-exchange.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos conhecer um novo tipo de exchange que na verdade já foi visto aqui no curso, mas nós vamos entender aquele método send to queue, que a princípio parece que nós estamos publicando numa fila, mas na verdade não. A gente precisa entender que nunca nós vamos conseguir publicar diretamente numa fila com o ReptMQ. Toda publicação passa por um Exchange. Mas e o método SendToQueue? Olha só. Na verdade, ele apenas está sendo um oper, está envolvendo o método Publish. Ele publica na Exchange, o primeiro parâmetro é o Exchange vazio, a RoutingKey é o nome da própria fila, que é o segundo parâmetro, e aí depois tem o conteúdo e o Options.

**[00:58]** Então, isso aqui faz com que se publique na... só de passar essa fila, se publique nela. Mas como que isso funciona na prática? Funciona porque nós temos a Exchange Default, ou a MQP Default, que é o nome mais oficial. Essa Exchange é criada por padrão, como as outras, mas é a única Exchange do ReptMQ que não é possível excluir. Você não pode chegar aqui e fazer o delete dela. Nas outras, se pode. Toda fila, sem exceção no ReptMQ, tem um binding com aquela Exchange default. Então, vou pegar a fila de logs. Aqui na parte de bindings, eu posso ter inúmeros bindings, mas o primeiro deles é o binding com a exchange default.

**[02:05]** Essa exchange é do tipo directing. Então, o que o ReptMQ faz é realizar um binding que a routing key vai ser o próprio nome da fila, então seria logsKeyway. Portanto, se eu publico na exchange vazia que é a default, com a routingKey usando o nome da própria fila, ela vai cair na fila. Interessante isso, né? Em outras stacks, você vai encontrar esse método aqui com nome diferente, mas publishKeyway ou algo assim, mas nunca nós publicamos na fila. Agora sabendo disso, eu posso pensar assim, poxa, mas então você vai publicar diretamente nela, não vai ter cópia para outras filas.

**[02:56]** Mas podem existir momentos que o Send to Queue cabe muito bem, se eu estiver trabalhando com work queueing que eu quero publicar diretamente ali numa fila, não vou replicar isso pra nenhum lugar, uso send to queue, também se eu estou utilizando o request reply, send to queue também porque nós vamos publicar exatamente numa fila pra que seja processado, depois noutra fila vem a resposta, então pense muito bem na hora de usar esse send to query para não depois criar um acoplamento que se torne difícil mudar, porque daqui a pouco essa mensagem tem que ser recopiada para várias outras filas e aí se torna mais difícil de ser utilizado. Mas esse conhecimento aqui é crucial. Eu tenho certeza que isso aqui agora vai abrir a cabeça. Todas as mensagens têm que passar sempre por uma dessas exchanges.

---

← [Bindings e routing keys automatizados](../m05-exchange/f418-m05-a04-bindings-e-routing-keys-automatizados.md) · [Fanout exchange](../m05-exchange/f418-m05-a06-fanout-exchange.md) →
