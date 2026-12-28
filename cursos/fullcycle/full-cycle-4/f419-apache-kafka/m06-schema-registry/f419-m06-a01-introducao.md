---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Schema Registry"
aula: 1
titulo: "Introdução"
duracao: "03:53"
status: transcrita
conteudo_id: 17496
video_id: "1d6e288a-fcf9-4803-8e77-f8893e8959e7"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Schema Registry](f419-m06-schema-registry.md)

← [Deserializers](../m05-consumindo-mensagens/f419-m05-a06-deserializers.md) · [O que é o Schema Registry](../m06-schema-registry/f419-m06-a02-o-que-e-o-schema-registry.md) →

## Transcrição

**[00:00]** Pessoal, nós começaremos agora a falar sobre o Schema Registry. E antes de trazer qualquer definição, eu gostaria de mostrar para vocês as motivações para a adoção do Schema Registry no seu projeto. Bom, nós já sabemos, e é algo bastante óbvio, que os produtores e consumidores precisam concordar quanto ao formato e esquema das mensagens. Bom, é claro que se um produtor produz uma mensagem no formato JSON, eu não posso ter ali um consumidor que espera uma mensagem no formato Avro. Ou ambos produzem e consomem no formato Avro, ou então no formato JSON. A mesma coisa quanto a schema. E o schema nada mais é do que os campos e os tipos desses campos que estão presentes em cada mensagem, certo? Então, se o consumidor ele espera o campo Customer ID, é preciso que o produtor envia a mensagem com o campo Customer ID e não com ID, por exemplo. Bom.

**[00:58]** Nós temos aqui um exemplo onde eu coloquei uma mensagem aqui qualquer que representa um pedido, foi uma mensagem produzida pelo nosso produtor, hoje nós temos o ID do pedido, o ID do cliente... o valor total do pedido, a moeda e a data de criação. Bom, nós temos também um consumidor que ele espera uma mensagem nesse esquema aqui, tá? Eu estou utilizando aqui o JSON Schema, mas não é algo que o consumidor precisaria ter ali do lado dele, esse esquema aqui dessa forma. Não, bastaria ele tentar descerilizar a mensagem com uma classe que possui essa representação. E bom, nesse esquema nós temos aqui o WORDER ID do tipo STRING, o CUSTOMER ID do tipo STRING e o TOTAL AMOUNT do tipo NUMBER. Observe que nós não temos aqui o CURRENCY e o CREATED AT, porém não tem nenhum problema, porque esse esquema é compatível com essa mensagem que foi enviada. E isso é algo bastante comum, porque muitas vezes nós vamos evoluir o nosso esquema adicionando novos campos, à medida que as regras de negócio evoluem, que nós temos mais informações, nós podemos adicionar novos campos sem nenhum problema, tá?

**[02:03]** nós precisamos simplesmente tomar cuidado com a compatibilidade, porque os consumidores que ainda não foram adequados, eles ainda precisam conseguir consumir aquelas mensagens. Então, se nós temos um cenário como esse daqui, não tem nenhum problema. Nós ainda vamos conseguir ler aqui o ID do pedido, o ID do cliente e o valor total do pedido, certo? Então, nós temos aqui um esquema compatível e à medida que passa o tempo, nós vamos ajustando os nossos consumidores para ler essas informações adicionais, caso seja necessário. Acontece que o Kafka, por si mesmo, por si só, não impõe um formato. Para ele, as mensagens nada mais são do que um array binário. Nós falamos sobre isso. Então, o Kafka recebe esse conjunto de bytes e, para ele, o formato não interessa. Ele não consegue impor um formato específico. Ou seja, nada vai impedir que o meu produtor comece a enviar mensagens incompatíveis com o esquema esperado pelos consumidores.

**[03:01]** Ou seja, eu poderia aqui criar um produtor que ao invés de enviar o total amount como um valor numérico, envie como uma string. Eu poderia também criar aqui um produtor que ao invés de enviar o campo ORDER ID, envia aqui o ID do pedido como ID somente. E bom, nada vai impedir que ele produza essas mensagens, porém nós não vamos conseguir ler essas mensagens, certo? Então, nós temos aí um problema de incompatibilidade. E bom, o Schema Registry se propõe a resolver esse problema. Ele se propõe a garantir que o produtor vai enviar a mensagem sempre no formato compatível, com esquema compatível, e que o consumidor vai fazer a desserialização, ele vai ler essa mensagem utilizando o esquema que foi utilizado para a produção da mensagem.

---

← [Deserializers](../m05-consumindo-mensagens/f419-m05-a06-deserializers.md) · [O que é o Schema Registry](../m06-schema-registry/f419-m06-a02-o-que-e-o-schema-registry.md) →
