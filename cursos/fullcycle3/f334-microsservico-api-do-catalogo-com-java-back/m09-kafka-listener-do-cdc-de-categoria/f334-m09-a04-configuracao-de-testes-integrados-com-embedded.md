---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do CDC de Categoria"
aula: 4
titulo: "Configuração de testes integrados com embedded kafka"
duracao: "12:45"
status: transcrita
conteudo_id: 11807
video_id: "33db4c10-d457-4517-bd0d-29d64acf2a12"
temas: []
---

# Configuração de testes integrados com embedded kafka

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do CDC de Categoria](f334-m09-kafka-listener-do-cdc-de-categoria.md)

← [Conectando a aplicação para consumir do kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a03-conectando-a-aplicacao-para-consumir-do-kafka.md) · [Subindo os containers do kafka connect](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a05-subindo-os-containers-do-kafka-connect.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje eu vou ensinar para vocês a como fazer a configuração dos testes integrados com o Kafka, o Kafka embedado, tá? Então, vamos lá. Tô com o projeto aberto aqui, a gente vai abrir aqui na parte dos testes e o primeiro que a gente vai mexer, na verdade, é aqui, o test-integration. Nele, a gente vai adicionar, tem aqui umas coisas de Cloak, vamos tirar por enquanto, a gente não tem nada configurado. Kafka bootstrap servers localhost 9092, sem segredo.

**[00:46]** Por hora é só, mas a gente também pode adicionar aqui, na verdade, já colocar o Spring Kafka bootstrap servers, apontando para ele Kafka. Deixa eu copiar aqui, porque eu vou ficar digitando isso aqui toda hora. Opa, bootstrap servers, ok? Beleza, depois disso a gente vai adicionar aqui então uma nova classe chamada abstract Kafka test, igual a gente fez aqui para o Elasticsearch, a gente vai ter um para o Kafka também, porque a gente vai ter algumas configurações aqui que a gente quer reaproveitar. O primeiro deles, Embedded Kafka, tá? A gente até poderia colocar aqui, Abstract Kafka IT e o Abstract Kafka End-to-End, talvez fique mais claro, deixa eu só ver como é que tá aqui. Esse aqui a gente tá usando o container runner, então talvez, acho que vai ficar um pouco menos confuso, porque aqui a gente tá usando Embedded Kafka, acho que fica menos confuso, porque esse aqui tá usando o testcontainers, então aqui a gente tá usando o Embedded Kafka. Partitions, vou colocar uma só, Active Profiles, Test Integration, vamos colocar

**[02:38]** aqui, Enable Autoconfiguration, e aí a gente vai dar um Exclude no Elasticsearch Repositories Autoconfiguration, a gente não quer nada de configuração de Elasticsearch aqui, Spring Boot Tests, deixa eu até ver se tem algum tipo, Kafka test, não tem, Spring Boot Tests, e a gente vai fazer algumas configurações aqui, classes, vamos trazer o WebServer Config e o Integration Test Configuration. Beleza, dá até pra deixar numa única linha, vamos colocar aqui uma tag, então é a mesma tag, Integration Test, e a gente vai colocar aqui o testinstance.lifecycle.perclass. Beleza, protected, producer, não, eu quero um producer do Kafka mesmo, Kafka Properties, Producer, deixa eu ver se é esse cara, não, não é esse cara, deixa eu ver qual é o cara certo, é o producer padrão, producer aqui, agora

**[04:25]** vamos colocar o string, e ele vai se chamar producer mesmo, esse cara até pode deixar privado, e a gente adiciona um getter aqui pra ele, só pra ficar semanticamente interessante, como quem tá chamando, e aqui a gente pode deixar claro protected. Beleza, quem mais? Protected Embedded Kafka Broker, Kafka Broker, esse cara ele vai ser na verdade injetado, a gente vai ter um init, que é um before all, e é inicializar esse producer com o new default KafkaProducerFactory, e aí a gente vai passar as props aqui, producer props, e vamos passar aqui um newStringSerializer do Apache Kafka, e o terceiro parâmetro que é newStringSerializer do Apache Kafka de novo, e por último createProducer, e aí basicamente esse producer props aqui, um createMethod, ele vai devolver um, cadê, ele vai devolver um, ele não vai

**[06:09]** devolver um nada, na verdade esse producer ele já é um método Kafka, cadê, Kafka, testUtils aqui, producer props passando o broker, agora sim, deixa eu colapsar pra vocês enxergarem melhor aqui então, instanciando o producerFactory, vai passar as properties com base no broker que foi embedado, que foi injetado aqui, e passar os serializers que a gente quer, string, string, e aí no fim a gente chama o createProducer, beleza, show de bola, agora o que a gente precisa também, a gente precisa também um void down, arroba after all, producer.close, e a gente, bom, e por hora, por hora é só, agora pra gente testar esse cara, a gente pode criar um simples teste dummy aqui só pra ver se tá funcionando né, então vamos criar aqui a lente de infrastructure, vamos criar um insertPackage Kafka, insertCategoryListenerTest, extendsAbstractEmbedKafka, e basicamente acho que é isso que a gente precisa, então public void testDummy,

**[07:55]** e a gente pode verificar, assertions, assertNotNull, producer, podemos verificar que o producer não é nulo, vamos rodar esse nosso teste para ver o que acontece, pode ter um breakpoint aqui, um breakpoint aqui, adoro breakpoints, para garantir que tudo está ocorrendo, opa, olha lá, Kafka, pá pá pá, ah, pera aí, eu acho que eu já sei o que pode estar acontecendo, ah não, keycloak host, onde tá esperando esse cara, keycloak realms, deixa eu voltar isso, acabei estragando o teste por conta de besteira, e uma coisa na verdade que eu acho que faltou aqui é a configuração das propriedades, seguinte, aqui a gente precisa colocar os Nuke Custom Properties, uma propriedade que é Kafka.bootstrapServers="interpolation", e a gente vai utilizar o Spring.embedded.kafka.brokers, beleza, e aí na real, acho que a gente nem precisa disso aqui,

**[09:57]** esse aqui obviamente não precisaria mesmo, deixa eu pensar se, bom, vamos aí, vamos rodar para ver, em tese, em tese isso aqui também nem precisaria, porque o Spring já tem aqui embedado né, opa, apertei o botão errado, não, F9, F9, tá vendo, o teste passou, ele gerou um producer para o cluster que inicializou embedado, ou seja, essas configurações de fato elas não precisam, mas como podemos rodar o embedado, deixa eu pensar, não é, vamos fazer o seguinte, por enquanto vamos tirar elas, quando precisar a gente coloca, por enquanto não está precisando, justamente porque o Spring ele, como a gente está subindo embedado, ele mesmo já injeta o embedado aqui e é com base nisso aqui que a gente constrói tudo, se bem que na verdade a gente vai precisar aqui, como a gente está colocando aqui, do properties, a gente vai precisar justamente desse cara aqui, perfeito, esse cara precisa ser setado justamente para ter aqui e inicializar o consumer, que justamente não falhou o teste por conta disso, porque a gente não está com nenhum casca listener lá e ele não tentou consumir desse broker embedado, porque senão ele teria quebrado, olha a importância né, mas tranquilo, a gente vai fazer esses testes já já, por enquanto é só o setup da classe e já está pronto aqui o setup da classezinha,

**[11:58]** espero que vocês tenham gostado, inclusive esse listener dummy aqui, já vou excluir, depois a gente vai criar ele com força, então é isso, configuração do Kafka embedado para integration test, com o Kafka embedado, eu acho que até a gente pode colocar aqui no nome né, test, Abstract Embedded Kafka Test, ok, ficou até do mesmo tamanho que o de cima, gostei, depois a gente vai fazer o Abstract Test Container Kafka Test, sei lá, ou só Kafka Test e é isso, então espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Conectando a aplicação para consumir do kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a03-conectando-a-aplicacao-para-consumir-do-kafka.md) · [Subindo os containers do kafka connect](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a05-subindo-os-containers-do-kafka-connect.md) →
