---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Consumindo mensagens"
aula: 6
titulo: "Deserializers"
duracao: "04:11"
status: transcrita
conteudo_id: 17362
video_id: "acacc171-6415-4814-add9-f6ab81c85de2"
temas: []
---

# Deserializers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Consumindo mensagens](f419-m05-consumindo-mensagens.md)

← [Auto Offset Reset](../m05-consumindo-mensagens/f419-m05-a05-auto-offset-reset.md) · [Introdução](../m06-schema-registry/f419-m06-a01-introducao.md) →

## Transcrição

**[00:00]** Na sessão anterior, nós criamos um produtor que possuía um serializer customizado para os tipos de mensagens que ele produzia. Nós tínhamos ali o Customer, que possuía ID e Name, e nós criamos um serializer específico para ele. Nós vimos que esse cenário não é muito comum, eu falei ali das desvantagens, porém, em alguns cenários de micro-otimização, pode fazer sentido você ter ali o seu próprio serializer. Se nós temos um serializer no produtor, nós precisamos de ter um deserializer correspondente no consumidor. E é isso que nós veremos nessa aula. Então, eu tenho aqui um consumidor padrão, como nós vimos aí nas últimas aulas. Estou utilizando aqui o EnableAutoOffsetStore como sendo igual a false.

**[00:46]** Nós vamos utilizar aqui o tópico Serializer Test. Por enquanto, o nosso Consumer Builder aqui consome mensagens do tipo String, mas nós já vamos alterar isso, tá? Eu criei aqui uma classe Customer, que nada mais é do que uma cópia da classe Customer aqui desse Producer. Esse daqui é aquele mesmo Producer que nós criamos utilizando aquele Serializer customizado. A única diferença é que aqui eu tenho um ToString, tá, para nós exibirmos a mensagem. Bom, então já vamos aqui direto para o deserializer, eu já criei a classe, tá? E nós estamos aqui utilizando esse formato, 16 bytes para o id, 4 bytes para o tamanho do nome e n bytes de fato para o nome. Nós recebemos aqui, ou melhor dizendo, voltando aqui no começo, nós precisamos implementar iDeserializer de Customer. Claro, isso aqui é para a .NET, tá? Cada linguagem vai ter aí sua própria interface. E nós precisamos implementar, então, o método deserializer que retorna um Customer. Ele recebe data, que é um read-on-span, seria basicamente ali um array de bytes. E nós temos aqui uma flag indicando se aquela mensagem é nula e um serialization context.

**[01:59]** Bom, se for nulo, ou se nós não tivermos nenhum byte aqui nesse array, basta nós retornarmos NULL. Então, essa aqui é só um NULL check mesmo. Em seguida, nós fazemos a leitura. Nada de muito complexo aqui. Nós obtemos os primeiros 16 bytes do nosso array e transformamos ele num guide. Depois, nós obtemos aqui o tamanho do nome, Convertemos para int32. Aqui nós estamos pegando da posição 16 e pegamos 4 bytes a partir dessa posição. Então, fazemos aqui também um getString começando da posição 20 até nameLength, que foi justamente o tamanho que nós obtivemos aqui. Então, nós conseguimos criar um novo Customer e retornar. Basicamente, é isso, tá? Aqui no nosso consumidor, nós precisamos, então, alterar aqui o tipo da mensagem para Customer, lembrando que nós podemos criar um tipo customizado, podemos criar um des-realizer para aqui da mensagem também.

**[03:00]** Mas a ideia seria a mesma. Aqui nós vamos utilizar somente o value de Serializer. Então, nós passamos a instância de Customer de Serializer. Basicamente é isso, tá? Aqui no resto do código não muda, até porque nós não estamos trabalhando com essa mensagem, nós basicamente só exibimos o valor da mensagem. Quando nós colocamos aqui esse mensagem com ConsumeResultMaster de value, automaticamente ele já vai chamar aquele método TreeString. Então, vamos verificar se vai funcionar. Eu vou colocar aqui o nosso producer para rodar primeiro, e em seguida nós vamos colocar o nosso consumer. Então, o produtor já está produzindo, e agora nós vamos colocar aqui o consumidor. Beleza. Ele já está consumindo aqui. E observe que, aparentemente, tudo funciona. Nós temos aqui um ID, que é um UUID, e nós temos aqui os nossos customers. Então, novamente, não é algo tão utilizado. Você já pode perceber o porquê. É bem complexo manter consumidor e produtor sincronizados, tá? Porque qualquer alteração que nós fizermos, nós precisamos alterar nos dois lugares. Mas, em alguns cenários, pode fazer sentido.

---

← [Auto Offset Reset](../m05-consumindo-mensagens/f419-m05-a05-auto-offset-reset.md) · [Introdução](../m06-schema-registry/f419-m06-a01-introducao.md) →
