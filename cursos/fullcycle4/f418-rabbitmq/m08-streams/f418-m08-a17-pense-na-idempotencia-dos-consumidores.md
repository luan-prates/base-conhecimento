---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 17
titulo: "Pense na idempotência dos consumidores"
duracao: "04:26"
status: transcrita
conteudo_id: 16111
video_id: "4fcc4bd9-7695-4907-92f0-d5ad58d3bccd"
temas: []
---

# Pense na idempotência dos consumidores

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Offset Manual Tracking - Pratica](../m08-streams/f418-m08-a16-offset-manual-tracking-pratica.md) · [Single Active Consumer](../m08-streams/f418-m08-a18-single-active-consumer.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos discutir algo que serve não só para os streams, mas para as filas tradicionais também. Mas principalmente agora nesse momento, nós estamos discutindo formas de não armazenar o offset de mensagem em mensagem, armazenar depois de um tempo ou de um número de mensagens, ou baseados numa condição para que eu não tenha essa comunicação toda hora lá para poder fazer esse armazenamento, porque isso acaba influindo na performance, por questão de rede, ficar usando o RabbitMQ desnecessariamente. Nós temos que entender que num comportamento manual ou de auto-tracking pela própria biblioteca, ainda assim nós podemos falhar num determinado momento e receber mensagem, as mesmas mensagens que nós já tínhamos consumido anteriormente. Olha só, se eu tiver aqui um comportamento do Auto Tracking que eu só faço o Store do offset depois que eu tiver consumido 100 mensagens ou 10 segundos.

**[01:09]** E se eu falhar com 5 segundos? Eu consumi 50 mensagens. As outras 50 que estão aqui comigo, podem estar até, na verdade, mais, elas vão voltar. Elas vão chegar aqui no consumidor de novo. E aí nós podemos pensar assim, poxa, mas não tem como fazer com que esse comportamento não aconteça? isso é inerente a sistemas de filas. Você pode receber aquela mensagem ali pelo menos uma vez, é assim que é falado. At least once.

**[01:56]** Então, a questão é que nós temos que preparar aqui o nosso consumo, porque se você está processando aqui um pagamento, você não vai processar o pagamento duas vezes. E aí, como que nós podemos nos proteger disso? Tem várias formas. Nós podemos ter um ID da mensagem, armazenar esse ID da mensagem no nosso banco local. Nós podemos usar chaves únicas no banco de dados também. Tem várias formas. Eu não estou aqui para discutir nesse momento agora essas formas. A questão é que nós já temos que entender um conceito muito importante aqui para os streams, principalmente porque nós queremos muita performance, quanto para as filas tradicionais, que é o conceito da idpotência.

**[03:11]** Eu posso ter, inclusive no ReptimeQ eu tenho algumas plugins que ajudam a evitar que a mensagem seja entregue para o consumidor mais de uma vez. Mas o ponto, a idepotência é permitir que se essa mensagem duplicada, na verdade se essa mensagem chegar repetidamente para o consumidor mil vezes, ela vai ter sempre o mesmo resultado. Processou a primeira vez, teve o pagamento. Aí chegou às outras 999 vezes, então ele vai descartar. Aí a potência é justamente atingir o mesmo resultado. Então, independente se seja a primeira vez ou as outras vezes, o resultado é aquele único pagamento que foi feito. às vezes o resultado é aquele único pagamento que foi feito. Então esse comportamento aqui é um comportamento que faz parte desse ecossistema. Então nós temos que sempre lidar com ele, sempre esperar que ele possa acontecer.

**[04:07]** Pode ser que em determinados cenários, talvez você nem sabia disso e não está acontecendo nada com a sua aplicação. Agora, se eu duplico pagamentos, cobranças, gero negócios ali que não fazem nenhum sentido. Isso é um problemaço. Então, nós temos que evitar isso. Então, eu já vou deixar essa reflexão, porque nós vamos discutir isso mais tarde.

---

← [Offset Manual Tracking - Pratica](../m08-streams/f418-m08-a16-offset-manual-tracking-pratica.md) · [Single Active Consumer](../m08-streams/f418-m08-a18-single-active-consumer.md) →
