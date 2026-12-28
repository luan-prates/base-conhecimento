---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do CDC de Categoria"
aula: 3
titulo: "Conectando a aplicação para consumir do kafka"
duracao: "17:02"
status: transcrita
conteudo_id: 11806
video_id: "442ada37-1e22-44a7-9c63-aeed8ed0e911"
temas: []
---

# Conectando a aplicação para consumir do kafka

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do CDC de Categoria](f334-m09-kafka-listener-do-cdc-de-categoria.md)

← [Incluindo a biblioteca do kafka no projeto](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a02-incluindo-a-biblioteca-do-kafka-no-projeto.md) · [Configuração de testes integrados com embedded kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a04-configuracao-de-testes-integrados-com-embedded.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai conectar a nossa aplicação ao Kafka, né? Então, para isso a gente precisa basicamente subir o Kafka antes de mais nada, não é mesmo? Então, deixa eu ver, vou abrir o meu Docker aqui. Eu já estou na pasta do projeto, dentro de sandbox e dentro de Kafka, aonde eu iniciarei aqui o Kafka, né? Que a gente já tinha configurado o Docker Compose aqui nas outras aulas, justamente para configurar junto do Kafka Connect, né? Então já estava tudo pronto aqui. Então a gente vai dar um Docker Compose up-d, deixa eu só ver se eu tenho alguma coisa aqui, deixa eu deletar essas coisas que eu já tinha. Vou deletar três meses atrás. Bom, deixa eu deixar algumas coisas aí só para facilitar. Então vamos dar um Docker Compose up-d, ele vai iniciar a stack aqui do Kafkazinha. Opa, exitou, vamos ver. Shutting down, keeper exception, node exists. Vamos ver, acho que o slowkeeper estava subindo. Vamos dar um restart nele. Bom, aparentemente, agora foi. All ports, beleza.

**[02:01]** Então agora aqui já estamos tudo rodando bonito, né? Docker ps, tinha até um cara aqui rodando, mas já está tudo funcionando bonito. Beleza. Então vamos lá, o que a gente vai fazer aqui na nossa aplicação? Vamos primeiro mexer no properties. Aqui, Application.yml. Beleza, a gente vai adicionar as configurações do Kafka aqui. Vamos lá, como a gente já conhece, eu vou configurar o Kafka como uma propriedade raiz do YAML, depois exportar para onde for necessário para configurar o Spring. Kafka, o que eu vou colocar aqui? Autocreate topics, vou deixar como falso. Bootstrap servers, localhost 9092, porta padrão. E aí, bootstrap, agora sim. E eu vou configurar os consumers aqui também.

**[03:16]** Então, consumer número 1, categories. Ele vai ter auto offset, reset, qual é o tipo que eu quero do offset toda vez que conectar esse meu consumidor ao tópico. Então, eu vou colocar aqui, earliest. Eu quero sempre o mais recente. Concurrence, ou seja, quantos consumidores eu quero em paralelo. 3. ID, qual é o identificador desse tipo de consumidor?

**[04:06]** Consumer, Kafka, listener, categories. Quais os tópicos que eu quero escutar para esse consumidor que eu estou declarando? ADM, underline videos, underline mySQL, ponto. Tem um ADM, underline videos de novo, porque é a base, o esquema, e agora a tabela de categories. E para o último, qual é o groupID desses meus consumidores que eu estou iniciando, dessa minha instância. Todos eles vão no groupID catálogo service. E aí a gente vai copiar aqui, e eu vou colar aqui embaixo, e eu vou, não, na verdade, por enquanto vamos deixar só esse, vamos configurar apenas esse, depois a gente configura para as outras entidades. Então, beleza. Consumidor aqui semi-configurado, agora a gente vai fazer uma parte dessas configurações lá para o Spring. Então, vamos lá. O que a gente vai fazer?

**[05:25]** Vamos aqui dentro de configuration, e vamos alt-insert, javaclass, Kafka, config. Beleza, então esse cara é um configuration, e não só ele, como a gente também vai precisar de um property aqui, vou adicionar um package, properties, e a gente vai adicionar uma classe chamada KafkaProperties. Fechou. Vamos lá, vamos lá. Vamos colocar aqui, então, para o property. Arroba configuration, para fazer uma alt-inserção deste bin, e arroba configuration property, com o prefixo Kafka. Show de bola. Quem que a gente vai ler aqui então?

**[06:29]** Spring Bootstrap Servers, e o private int pullTimeout, e o private boolean autocreateTopics. O pullTimeout, inclusive, faltou aqui. Consumers, ele em teste seria ali embaixo, mas vamos colocar aqui, pullTimeout. E aí, qual é o tempo de timeout que eu quero que o meu consumidor dê ao tentar buscar as novidades, então, vamos deixar aqui, mil. Beleza. Alt-insert, getters, insetters, para esses três caras.

**[07:34]** Agora a gente vai utilizar esse nosso property aqui. Final, props, igual a props. Beleza, inicializado. E quem que a gente vai exportar de bin aqui, então? Vamos lá, vamos começar com o KafkaListenerContainerFactory, do tipo ConcurrentKafkaListenerContainerFactory de string, string, string, string, string.

**[08:29]** ConcurrentKafka, não. ConcurrentMessageListenerContainer. Beleza. Cujo nome é KafkaListenerFactory. Beleza. E a gente vai exportar aqui, basicamente, então vamos lá. FinalVarFactory igual a new ConcurrentKafkaListenerContainerFactory de string, string, Factory.setConsumerFactory, e a gente vai já já criar esse cara, e Factory.getContainerProperties.setPullTimeout, e aí vamos pegar aqui, properties.getPullTimeout. Beleza. E aqui a gente vai instanciar, então, o ConsumerFactory, vamos criar um método private que retorna esse cara, e aí, basicamente, vamos retornar new DefaultKafkaConsumerFactory, e aí vamos passar aqui, consumer.configs, que vai retornar, basicamente, um mapa de string para object.

**[10:14]** Mapa de string para object, e aqui, string object. O que ele está reclamando aqui? Maybe new, claro, né. Vamos fazer a mudança agora, então, finalVar, props igual a new, hashMap, de string object, return props, e aí, props put ConsumerConfig.keyDeferralizerClass config string Deferralizer do Kafka, props.put ConsumerConfig, bootstrapServersConfig, então, é basicamente, properties.bootstrapServers.

**[11:24]** Agora, a gente vai precisar do value DeferralizerClassConfig, também é o string Deferralizer, e, por último, mas não menos importante, consumer.allowAutocreatetopics, e é properties.autocreatetopics, e retorna esse cara, perfeito, e aqui retorna o Factory, e aqui em cima tem o arroba bem. Perfeito, esse cara é um configuration, a gente vai adicionar aqui também o arroba EnableKafkaRetryTopics, para ele configurar os tópicos de retry, automaticamente, e aqui a gente vai colocar o arroba Profile, para os profiles de Production, e Sandbox, e TestEndToEnd, perfeito galera, perfeito.

**[12:36]** Vamos rodar a aplicação e ver se está consumindo corretamente, na verdade, eu acho que para a gente rodar a aplicação, vai precisar de algumas coisas aqui, deixa eu pensar, vai precisar do Elasticsearch de pé, no perfil Sandbox, a gente pode rodar com o perfil Development, que daí ele faz a exclusão desses caras, vamos rodar aqui, e por tempo limitado, vamos rodar aqui e ver. Porque daí a gente tira as outras dependências, e verifica só a parte do Kafka, que ele reclamou aqui, InternalKafkaTestScalerBeamIsRequired, ok, vamos desabilitar por enquanto, e já a gente habilita, para fazer a próxima configuração.

**[13:52]** Beleza, vamos ver antes também, Control Center, 9021, vamos aqui, localhost, 9021, beleza, vamos ver aqui, se já tem consumidores, ainda não tem consumidores, né, obviamente, então, vou dar um F9, vamos liberar o cracking, beleza, estartou, restclient, acho que ele não, deixa eu ver se ele apareceu aqui, porque como não tem nenhum KafkaListener, acho que é por isso que ele já não iniciou o consumidor, não fez a conexão de fato, vamos fazer só um teste aqui, vamos fazer o seguinte, PackageListeners, e aí vamos criar o CategoryListener, Component, e vamos criar aqui um public void mock, e só colocar aqui um KafkaListener,

**[15:36]** vamos colocar algumas configuraçõezinhas mais basiquinhas aqui, ID, e aí a gente pode já pegar daquele que a gente criou, então Kafka, Consumers.categories.id, e tópicos aqui também, né, tópics, vamos ver se só assim já é suficiente, olha lá, agora sim ele iniciou o consumidor, vamos ver aqui, já temos o consumidor do nosso Kafka aqui, então está conectando corretamente ao Kafka, e muito bem feito, e aí nas próximas aulas a gente volta aqui para fazer isso corretamente, tá bom gente, vou deletar isso aqui, foi só para um pequeno teste, perfeito?

**[16:52]** Então é isso, e mais pra frente também a gente volta para falar só especificamente do retry, então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Incluindo a biblioteca do kafka no projeto](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a02-incluindo-a-biblioteca-do-kafka-no-projeto.md) · [Configuração de testes integrados com embedded kafka](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a04-configuracao-de-testes-integrados-com-embedded.md) →
