---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Reprocessamento de mensagens com Kafka"
aula: 1
titulo: "Sobre o reprocessamento de mensagens com o Kafka neste capitulo"
duracao: "02:00"
status: transcrita
conteudo_id: 15359
video_id: "e186fb16-62c4-4cd9-8831-fb48da41f9c9"
temas: []
---

# Sobre o reprocessamento de mensagens com o Kafka neste capitulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Reprocessamento de mensagens com Kafka](f345-m12-reprocessamento-de-mensagens-com-kafka.md)

← [Implementando consumer com confluent javascript client](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a15-implementando-consumer-com-confluent-javascript.md) · [Como o KafkaJS implementa reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a02-como-o-kafkajs-implementa-reprocessamento-de.md) →

## Transcrição

**[00:00]** E aí, beleza? Continuamos a saga que é a nossa API do catálogo. Agora nós vamos trabalhar nesse capítulo com reprocessamento de mensagens, tratamento de erros. É um assunto muito importante, vai ser interessante trabalhar com isso no Kafka, porque nós vimos no microserviço anterior como que se trabalha isso com o WebChemQ. Lá no WebChemQ são filas, é outro contexto. No Kafka é streaming de dados, partições com tópicos ordenados ali pelos offsets, então vai ser um pouquinho diferente. Então vai ser interessante ver essa diferença entre as duas ferramentas. Mas no final das contas o objetivo é o mesmo, nós vamos consumir mensagens, nem sempre nós vamos conseguir consumir corretamente, vão acontecer erros e nós vamos ter duas categorias de erros. Erros que nós vamos tentar reprocessar essa mensagem até que a gente consiga, mas às vezes eu faço algumas retentativas eu não vou conseguir, então tem que mover essa mensagem para algum lugar para depois poder fazer uma auditoria e já tem erros que não são reprocessáveis.

**[01:05]** Se eu estou recebendo uma mensagem ali do Kafka num formato não aceitável, eu fiz aquela validação ali logo de cara e não está ok, não tem por que eu reprocessar, a gente vai mover essa mensagem para outro lugar. Mas a ideia aqui é trabalhar sempre com as duas bibliotecas. A gente não sabe para onde vai o Kafka.js, apesar dele estar sendo utilizado ainda pela comunidade, então vou mostrar como fazer isso com o Kafka.js e também com a nova biblioteca da Confluent. Ela está adequada ao contrato do Kafka.js, então vai ser o mesmo conceito. Então nós vamos trabalhar dessa forma no nosso capítulo, vai ser bem interessante, vai amplificar mais o conhecimento de como fazer isso utilizando o Node.js e enfim.

**[01:56]** Então vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Implementando consumer com confluent javascript client](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a15-implementando-consumer-com-confluent-javascript.md) · [Como o KafkaJS implementa reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a02-como-o-kafkajs-implementa-reprocessamento-de.md) →
