---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 5
titulo: "Tópicos"
duracao: "07:21"
status: transcrita
conteudo_id: 7185
video_id: "d6f071b8-722c-4ac5-b3ae-a24f83b11496"
temas: []
---

# Tópicos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Dinâmica de funcionamento](../m01-introducao/f327-m01-a04-dinamica-de-funcionamento.md) · [Partições](../m01-introducao/f327-m01-a06-particoes.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente falou um pouco sobre a dinâmica de funcionamento do Kafka, mas obviamente uma visão bem ali em alto nível, né? Agora a gente tem que começar a entender como é que funciona esse envio dessa mensagem, por onde que ele envia, como é que essas coisas funcionam. Então vamos começar a dar um zoom pra gente entender esses conceitos super importantes que o Kafka tem aí pra gente. Legal? Então vamos lá, meu povo! A gente vai começar a falar agora aqui sobre tópicos, ou topic, que é muito comum você ver por aí, em toda a parte litera por inglês, quando a gente está falando sobre Kafka é topic. Eu estou escrevendo em português, mas saiba que quando a gente for ver, se você for ver algum tutorial, qualquer coisa assim, é topic. Legal?

**[00:49]** Então o que é um topic? Um topic é o canal de comunicação responsável por receber e disponibilizar os dados enviados para o Kafka. Então, quando eu estou falando com o produtor, vai enviar uma mensagem para o broker, essa mensagem ela vai ser enviada para um topic. Legal? É assim que a gente chama. Wesley, topic é a mesma coisa que fila, né? Eu acho que quem está acostumado aí, por exemplo, com o RabbitMQ da vida, o RabbitMQ a gente tem fila, tem as exchanges, então somente pra você entender, tá? Não! O Kafka não trabalha igual ao RabbitMQ, por exemplo. O RabbitMQ você tem várias filas plugadas em uma exchange para as mensagens serem roteadas. O Kafka não trabalha dessa forma. As filas, entre aspas, do RabbitMQ é mais ou menos como se fossem os tópicos do Kafka. Então você quer mandar uma mensagem, você vai mandar essa mensagem para um topic. Legal? E quando um consumidor quiser ler as mensagens, o que ele vai fazer? Ele vai ler essas mensagens, adivinha de onde?

**[01:54]** De um topic. Então o topic é o local onde a gente envia as mensagens. Show de bola? Então vamos lá, eu tenho meu producer, eu tenho o Kafka, eu tenho um consumer e eu tenho um outro consumer. Eu posso ter diversos sistemas lendo, inclusive, o mesmo topic. Então eu vou mandar uma mensagem para um topic, o consumidor 1 está lendo esse topic, o consumidor 2 também está lendo esse topic. Show? Então isso aí é um ponto importante para você entender. Eu posso ter um topic e esse topic pode ser lido por quantos sistemas eu quiser. É diferente do RabbitMQ que uma vez que alguém lê a mensagem em uma fila, foi embora esse cara. Não dá pra você pegar dois sistemas lendo exatamente a mesma mensagem na mesma fila. Quando um leu e deu um hack na mensagem, a mensagem vai embora, o outro cara não consegue ler.

**[02:54]** No caso do Kafka, eu posso ter diversos sistemas diferentes lendo o mesmo topic e as mensagens, entre aspas, podem ser lidas por esses mesmos caras. Então, por exemplo, eu mandei a mensagem ABC para o topic, o consumer 1 vai ler a mensagem ABC, o consumer 2 também vai ler a mensagem ABC, ok? Isso que você tem que entender, não tem essa, aquele cara leu primeiro, o outro não vai receber. Não, eles conseguem ler, legal? Então isso é um ponto importantíssimo para você entender. Agora, uma coisa que também é importante você entender é que como que funciona o tal do topic ali no Kafka. O topic é mais ou menos como se fosse um log. O que é um log no final das contas? É um local onde você pega uma informação e vai colocando uma atrás da outra, isso é um log. Então, olha só que interessante, vamos imaginar que eu tenho um topic de vendas, legal? E você está lendo uma palavrinha, inclusive, chamada partição do topic de vendas. Segura a onda com essa palavra partição, porque a gente vai ouvir bastante essa palavra por aí, legal?

**[04:08]** Vamos lá, o que acontece aqui? Cada mensagem que a gente enviar para um topic, essa mensagem ela vai sendo armazenada uma atrás da outra, legal? E essa mensagem, quando ela é armazenada, ela ganha como se fosse uma espécie de um ID, que a gente chama de offset. Então, o registro 0, registro 1, registro 2, registro 3, até o infinito, legal? Então, eu tenho esse offset, que é o local, a posição, basicamente, onde está cada mensagem. Então, o primeiro offset é o 0, e aqui o que pode acontecer? Vamos imaginar que eu tenho dois consumidores, pode ser que em um momento o consumidor A está lendo a mensagem 3, e o consumidor B está lendo a mensagem 7, e está sendo, nesse momento, adicionado uma nova mensagem ali no final do log. Então, não tem problema nenhum de um consumidor estar mais adiantado que o outro na leitura.

**[05:16]** Inclusive, pode ser que um consumidor comece a ler uma mensagem hoje, e o outro comece a ler essa mensagem daqui 10 dias. Não tem problema nenhum. O Kafka vai estar lá, servindo as mensagens da mesma forma. Então, isso é um ponto importante. Inclusive, o Kafka permite que a gente consiga reprocessar essas mensagens. Vamos imaginar que a PPA começou a ler as mensagens, e ela falou, sabe aquela mensagem número 2 que eu li? Eu tinha um bug no meu sistema, e eu não consegui processar ela direito. Eu vou fazer o seguinte, Kafka, eu quero voltar naquele tópico no offset 2, por favor. Ele vai lá, e como se fosse rebobinar uma fita, volta lá na mensagem 2, e ele consegue ler novamente uma mensagem. Então, pensa que o tópico tem o log dele, as mensagens são enfileiradas, e elas ficam armazenadas.

**[06:18]** Elas não ficam na memória. Por exemplo, o RabbitMQ trabalha muito com memória. O Kafka salva em disco essas mensagens, e essas mensagens podem ser lidas e relidas por um ou pelo mesmo sistema. Então, essa que é a ideia principal quando a gente está falando sobre o log. Agora, o grande ponto de tudo isso é o seguinte, é que esse registro, o offset 0, 1, 2 da mensagem, ele tem todo um esquema para quando a gente mandar a mensagem, o Kafka conseguir entender, e que o consumidor consiga ler e saber entender o que tem naquele registro que ele está lendo do Kafka.

**[07:04]** E o que a gente vai fazer? No nosso próximo vídeo, a gente vai aprender exatamente isso, como que é a anatomia de um registro, de uma mensagem que fica guardado ali no Kafka. Então, vamos lá, até o nosso próximo vídeo.

---

← [Dinâmica de funcionamento](../m01-introducao/f327-m01-a04-dinamica-de-funcionamento.md) · [Partições](../m01-introducao/f327-m01-a06-particoes.md) →
