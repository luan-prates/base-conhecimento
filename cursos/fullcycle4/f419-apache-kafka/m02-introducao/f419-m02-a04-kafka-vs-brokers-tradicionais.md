---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 4
titulo: "Kafka vs Brokers tradicionais"
duracao: "05:00"
status: transcrita
conteudo_id: 17304
video_id: "78bbdcf9-18fa-4483-959c-3d0ac36be24b"
temas: []
---

# Kafka vs Brokers tradicionais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Introdução](f419-m02-introducao.md)

← [Casos de Uso](../m02-introducao/f419-m02-a03-casos-de-uso.md) · [Instalando o Kafka](../m02-introducao/f419-m02-a05-instalando-o-kafka.md) →

## Transcrição

**[00:00]** Pessoal, nessa aula eu vou trazer aqui para vocês algumas características que distinguem o Kafka dos brokers tradicionais de mensageria que nós conhecemos. Conceitualmente, nós temos uma diferença. O Kafka, ele é um log distribuído, basicamente isso. E eu coloquei aqui entre parênteses apend-only porque nós somente adicionamos mensagens, nós não excluímos, nós não... reescrevemos as mensagens, tá? Já nos brokers tradicionais, nós temos sistemas baseados em filas. Então, nós criamos várias filas ali de forma a desacoplar o produtor do consumidor. No Kafka, as mensagens, elas são persistidas no broker. Enquanto nos brokers tradicionais, nos sistemas de filas, nós temos que as mensagens, elas são removidas após o consumo, tá? E esse daqui é um ponto muito importante porque ele vai interferir em como nós consumimos as mensagens. Porque aqui do lado dos brokers tradicionais, como a mensagem é removida, é tranquilo. O broker sabe o que já foi processado e o que não foi processado. Já o Kafka, ele não tem esse controle. Quem controla o processamento das mensagens no Kafka é o próprio consumidor. Nós veremos mais adiante como isso funciona.

**[01:09]** Como as mensagens são persistidas no Kafka, melhor dizendo, o replay dessas mensagens é possível. Já nos brokers tradicionais, não, porque eu excluí a mensagem, portanto, a mensagem não está disponível. Lembrando que aqui eu estou falando realmente de brokers tradicionais. Hoje, se nós pegarmos, por exemplo, o RabbitMQ, nós temos o RabbitMQ Streams. Então, muitas dessas limitações aqui que eu estou listando em brokers tradicionais Alguns desses brokers já estão implementando até para competirem com o Kafka. Bom, o Kafka é um sistema pull-based, ou seja, o consumidor pede pelas mensagens. Já nos brokers tradicionais, nós temos um sistema push-based, ou seja, o próprio broker envia as mensagens e nós temos ali um handler de eventos no nosso consumidor que recebe essas mensagens.

**[01:58]** O Kafka já é preparado para escalar de forma horizontal, o que não acontece nos brokers tradicionais de forma geral. Geralmente nós vamos escalar de forma vertical. Nós temos vários grupos de consumidores no Kafka, então uma mensagem vai ser enviada para vários grupos diferentes, enquanto nos brokers tradicionais os consumidores competem pelas mensagens. Ou seja, se eu tenho vários consumidores ali recebendo mensagens de uma determinada fila, cada mensagem vai ser manipulada por um determinado consumidor. até porque eu não quero duplicar o processamento de uma determinada mensagem. Então, todos eles estão competindo, todos os consumidores competem pela mensagem. Na hora que o broker entrega a mensagem, um desses consumidores vence, ganha e recebe a mensagem. Já no Kafka, nós podemos ter vários grupos de consumidores que vão processar a mesma mensagem. Dentro de cada um desses grupos, nós podemos ter consumidores que estão competindo, mas nós vamos entrar em detalhes aqui para que isso fique bem claro.

**[03:04]** Nós temos aqui também que no Kafka o roteamento é bem simples, nós não temos muita flexibilidade quando nós falamos em roteamento de mensagens. Já nos brokers tradicionais nós temos um roteamento mais complexo, mais flexível, nós podemos pensar ali nos bindings que nós conseguimos criar no RabbitMQ. onde nós fazemos roteamento de mensagens recebidas em uma determinada exchange para uma ou mais filas. No Kafka, a escrita dos dados é sequencial em disco. Já nos outros brokers, a escrita geralmente é randômica. Então, isso você já... Nesse ponto aqui você já consegue perceber o porquê que o Kafka é mais performático. Uma das características que o deixa mais performático é justamente essa escrita sequencial em disco. O Kafka possui o seu próprio protocolo de comunicação, Kafka Wire Protocol. Já os brokers tradicionais geralmente trabalham com a MQP e MQTT. Existem outros protocolos, porém esses dois aqui são mais comuns.

**[04:03]** Bom, e o Kafka, ele é ideal para processamento de stream. Eu acho que a palavra-chave aqui é stream. O Kafka, ele é perfeito para que você trabalhe com stream, já os brokers tradicionais, geralmente, eles não suportam processamento de stream de dados, tá? Novamente, o ReptMQ, por exemplo, agora já permite processamento de stream, porque ele tem o ReptMQ Streams, porém, tradicionalmente, nós não temos esse suporte. Bom, essas características aqui foram bem de alto nível só para que você tenha alguma ideia, caso você já tenha trabalhado com esses outros sistemas de filas, né, para que você pegue aqui em alguns pontos as diferenças principais, porém nós vamos entender mais a fundo essas diferenças aí com as aulas e aí vai ficar muito mais tranquilo para você perceber quando você Deve utilizar o Kafka quando o Kafka é o ideal para uma determinada situação ou quando você deveria escolher talvez uma ferramenta, um broker de mensageria tradicional.

---

← [Casos de Uso](../m02-introducao/f419-m02-a03-casos-de-uso.md) · [Instalando o Kafka](../m02-introducao/f419-m02-a05-instalando-o-kafka.md) →
