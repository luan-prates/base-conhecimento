---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Schema Registry"
aula: 6
titulo: "Consumindo mensagens Avro + Schema Registry"
duracao: "02:48"
status: transcrita
conteudo_id: 17501
video_id: "3f606321-80c0-42a3-aaa4-ec3455192c4b"
temas: []
---

# Consumindo mensagens Avro + Schema Registry

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Schema Registry](f419-m06-schema-registry.md)

← [Produzindo no formato Avro + Schema Registry](../m06-schema-registry/f419-m06-a05-produzindo-no-formato-avro-schema-registry.md) · [Compatibilidade Backward](../m06-schema-registry/f419-m06-a07-compatibilidade-backward.md) →

## Transcrição

**[00:00]** Pessoal, agora ficou simples de nós alterarmos o consumidor porque as alterações são basicamente as mesmas que nós fizemos na aula anterior. Nós iremos aqui criar a configuração do schema registry e criar um client também. Precisamos aqui realizar os imports. Estamos utilizando aqui o client que já faz o cache automático. Além disso, nós precisamos também... instalar aqui os packages, o Confluent Schema Registry, o Confluent Schema Registry Serds Avro, que eu já havia instalado. Agora nós vamos alterar o consumidor passando esse value de serializer. Então, vamos setar aqui value de serializer. Beleza. A única alteração que nós fizemos aqui, que nós precisamos fazer, é utilizar esse async over async. Por quê? Porque o nosso método consume aqui é um método síncrono, ele é um método bloqueante, ele bloqueia thread. E, por padrão, esse deserializer é assíncrono. Então, nós precisamos de um encapsulador, um wrapper para esse deserializer assíncrono.

**[01:05]** transformando ele, assim, no método síncrono, tá? Nós não precisamos fazer isso aqui no nosso produtor, porque nós estamos utilizando o método que não bloqueia a thread, que é o produceAsync. Se nós utilizássemos o produce sem o async, aí sim nós precisaríamos daquele mesmo método aqui, tá? Daquela chamada aqui também no produtor. Bom, nós precisamos agora alterar aqui o nosso ConsumerBuilder, porque agora ele não é mais um ConsumerBuilder de ignore string, mas sim de ignore e order created. Nós agora vamos só ajustar o nosso log. Deixa eu só remover aqui esse log, nós não precisamos dele. E eu vou colocar aqui informações relacionadas ao nosso pedido. Então... Eu vou criar aqui uma variável order, order é igual a consumeResult, messageValue, beleza. E aqui nós vamos logar alguma coisa da mensagem, do pedido. Vai ser o orderId, o customerId e o amount. E é basicamente isso. Eu acho que nós não precisamos alterar aqui mais nada. Eu vou colocar o produtor para rodar.

**[02:13]** E eu vou colocar aqui também o consumidor. Beleza, as mensagens já estão sendo enviadas. Vamos agora consumir essas mensagens. E perfeito, as mensagens estão sendo consumidas aqui sem nenhum problema, o que significa que tanto o serializer quanto o deserializer estão funcionando corretamente. Agora, imagina que nós precisamos aqui evoluir o nosso esquema, né? O negócio evolui, nós precisamos adicionar campos, remover campos. Qual é a forma segura de nós fazermos isso? Quais são as operações permitidas? Bom, nós veremos isso na nossa próxima aula.

---

← [Produzindo no formato Avro + Schema Registry](../m06-schema-registry/f419-m06-a05-produzindo-no-formato-avro-schema-registry.md) · [Compatibilidade Backward](../m06-schema-registry/f419-m06-a07-compatibilidade-backward.md) →
