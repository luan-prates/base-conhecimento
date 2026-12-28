---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Consumindo mensagens"
aula: 1
titulo: "Poll Loop"
duracao: "04:25"
status: transcrita
conteudo_id: 17357
video_id: "b12fc6c2-9176-4f23-840e-0578bd1f43f8"
temas: []
---

# Poll Loop

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Consumindo mensagens](f419-m05-consumindo-mensagens.md)

← [Compression](../m04-produzindo-mensagens/f419-m04-a07-compression.md) · [Heartbeats, Session Timeout e Max Poll Interval](../m05-consumindo-mensagens/f419-m05-a02-heartbeats-session-timeout-e-max-poll-interval.md) →

## Transcrição

**[00:00]** Pessoal, agora nós falaremos com mais detalhes sobre o consumo de mensagens do Kafka. Nós já havíamos criado antes um consumidor e nós temos aqui a estrutura básica de todo consumidor. Nós podemos observar que nós estamos criando uma instância aqui de consumer utilizando o Consumer Builder e nós em seguida fazemos o subscribe. Então nós sempre começamos aqui com esse subscribe, onde nós passamos um tópico, ou uma lista de tópicos, ou então nós podemos passar uma regex. Todo tópico que der match com aquela regex será inscrito aqui nesse consumidor. Logo em seguida, nós temos aqui o que nós chamamos de pole loop, que nada mais é do que um loop infinito. E dentro desse loop, nós vamos ter o nosso consume ou o nosso pole. A maioria das linguagens, ou a maioria das libs, implementam o método pole ao invés de consume, mas a ideia é exatamente a mesma.

**[00:51]** Nós podemos ter aqui depois do consumo da mensagem um commit, caso a gente esteja comitando de forma explícita ou então nós podemos deixar aqui o commit automático que é feito pelo próprio consumidor. E ao final nós fechamos o nosso consumidor para garantir que qualquer offset que não foi comitado ainda, que não foi salvo lá no broker, seja de fato comitado e que um rebalance também aconteça, né? Então, afinal de contas, o nosso broker precisa saber que nós não vamos continuar consumindo daqueles tópicos. Mas existem algumas coisas aqui que acontecem que não estão evidentes nesse código. Nós falaremos sobre elas, tá? Então... Nós temos aqui que o consumidor faz o subscribe, como eu já disse, e as partições são atribuídas ao consumidor e ele inicia o polling. Lembrando que quando nós fazemos o subscribe e começamos a consumir as mensagens, na verdade, nós estamos consumindo as mensagens das partições. Uma partição vai ser consumida exclusivamente por um único consumidor de um consumer group. Lembrando isso, eu nunca vou ter mensagens de uma partição sendo consumidas por vários consumidores do mesmo consumer group.

**[02:02]** Bom, uma nova thread começa a enviar heartbeats periódicos ao group coordinator. Então, nós não temos isso lá no nosso código. Isso acontece na própria implementação do consumidor. O consumidor, quando nós iniciamos o consumo de mensagens, ele inicia uma nova thread que começa a enviar de forma periódica, um tempo fixo, heartbeats, que são mensagens específicas, dizendo que, olha, Aquele consumidor está de pé, eu estou vivo, então não faço rebalance, eu vou continuar consumindo as mensagens. Então, esses short bits são como se fosse um health check para que o broker saiba que aquele consumidor ainda está de pé. Esse group coordinator aqui nada mais é do que um broker que funciona como um coordenador do grupo, como o próprio nome sugere. Então, ele que faz o disparo dos rebalance, que faz atribuição de partições e assim por diante.

**[02:56]** Esse broker que vai coordenar o grupo, ele é escolhido com base no grupo ID, com base no consumer group. Então, é feito um hash do grupo ID e é definido qual é o broker que vai atuar como um group coordinator a partir desse hash. Bom, se o consumidor parar de enviar os hotbeets ou então parar de consumir as mensagens, o Group Coordinator entende que aquele consumidor está indisponível, ou seja, ele caiu por algum motivo e inicia um rebalance. Agora, observe aqui que eu coloquei duas condições, né? Parar de enviar os hotbeets ou então parar de consumir mensagens, porque pode acontecer de nós termos essa thread enviando os hotbeets, Porém, por algum motivo, lá dentro do nosso loop, nós temos um bug que impede que as mensagens sejam comitadas, que as mensagens sejam consumidas. Então, se nós passamos muito tempo sem consumir novas mensagens, mesmo que a gente esteja enviando os heartbeats, o grupo coordinator vai entender que nós não estamos consumindo as mensagens, não estamos disponíveis e, portanto, ele vai iniciar um rebalance. Ele vai desconsiderar aquele consumidor e vai redistribuir as partições daquele consumidor para os outros consumidores. Bom, na próxima aula nós vamos entender como nós conseguimos ajustar esses parâmetros. Nós conseguimos alterar a frequência do envio dos heartbeats, alterar uma timeout e assim por diante.

---

← [Compression](../m04-produzindo-mensagens/f419-m04-a07-compression.md) · [Heartbeats, Session Timeout e Max Poll Interval](../m05-consumindo-mensagens/f419-m05-a02-heartbeats-session-timeout-e-max-poll-interval.md) →
