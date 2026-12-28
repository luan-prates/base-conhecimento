---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do CDC de Categoria"
aula: 6
titulo: "Compreendendo a biblioteca spring kafka"
duracao: "10:10"
status: transcrita
conteudo_id: 11819
video_id: "df16272a-af67-4bca-a393-2ea1d55374a3"
temas: []
---

# Compreendendo a biblioteca spring kafka

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do CDC de Categoria](f334-m09-kafka-listener-do-cdc-de-categoria.md)

← [Subindo os containers do kafka connect](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a05-subindo-os-containers-do-kafka-connect.md) · [Declarando o kafka listener de categoria com dlt e retries](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a07-declarando-o-kafka-listener-de-categoria-com-dlt.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai de fato implementar o listener do Kafka na nossa aplicação. O listener do CDC, que está sendo alimentado por um CDC. E antes de só sair codificando, achei que seria interessante dar um pequeno overview sobre a biblioteca e como a gente vai utilizá-la e como ela funciona um pouquinho por debaixo dos panos. E claro, eu deixo super aberto e super recomendo que vocês vão até a documentação, olhar com calma, ler direitinho para entender essa abstração, porque tem bastante coisa aqui. Então eu vou dar um panorama geral, mas que com certeza vai ser muito melhor do que só mostrar o código para vocês.

**[00:48]** Então vamos lá, vamos falar sobre o Spring Kafka. A gente vai utilizar o KafkaListener, a annotation, lá no nosso, abre aspas, como se fosse um Relativo Controller, o nosso CategoryListener, por exemplo. No método principal a gente vai colocar um arroba KafkaListener, ler o que acontece por debaixo dos panos. Esse KafkaListener a gente vai apontar para um Concurrent KafkaListenerContainerFactory. Ela é uma Factory responsável por criar os diversos, os N ConcurrentListenerContainers. Então ela é basicamente uma fábrica de Concurrent KafkaListenerContainers.

**[01:38]** Que por sua vez, o que é esse tal de Concurrent KafkaListenerContainer? Ou então Concurrent MessageListenerContainer, que é a abstração. É uma outra abstração que gerencia múltiplos containers que ficam buscando informação do Kafka. Por isso que é ConcurrentListenerContainer. Não é com esse nome, mas se fosse só MessageListenerContainer, que na verdade é esse de baixo aqui, isso é um container individual que fica fazendo um pool, que fica obtendo informação do Kafka. Um só. O Concurrent MessageListenerContainer é o cara responsável por gerenciar N containers que estão ouvindo um ou mais tópicos, um ou mais partições. Então o Concurrent gerencia N listeners.

**[02:36]** O Listener aqui, por sua vez, é basicamente uma thread, single thread, consumer do Kafka. Que ele tem uma inner class chamada ListenerConsumer, que por sua vez é quem de fato faz uma adaptação, como se fosse um adapter da própria biblioteca oficial da parte Kafka, que é a classe Consumer da Liga Oficial. Então é toda essa jornada aqui por debaixo dos planos que está sustentando aquela annotation. E aí esse cara aqui é basicamente uma thread que fica num for, num while infinito, obtendo informações do Kafka para despachar e serem processadas, records do Kafka.

**[03:28]** Ok, então isso aqui é importante. E aí como que a gente configura esse KafkaListener? Acho que também é importante que vocês tenham conhecimento. E aí acho que vai ficar mais claro aqui. Eu até vou tirar isso aqui, grupo de consumidores. Na verdade é o seguinte. Então imagine que a gente tem o nosso cluster aqui. Então eu estou simulando bem parecido com o local host mesmo. É por isso que não tem any brokers. Idealmente em produção você vai ter uma redundância de broker, um replication factor, etc. Mas simulando local host, para vocês entenderem o que a gente vai fazer, vai ser um único cluster, vai ser um cluster composto por um único broker, o broker local. E no caso ele vai ter um tópico que a gente vai consumir chamado admvideosmysql.admvideos.categories, que é basicamente o nome do banco, o esquema e a tabela.

**[04:24]** E no nosso exemplo local do Kafka Connect, ele cria para a gente tópicos que tem apenas uma partição. Então por isso que na prática vai se dar desta maneira, com essa configuração que eu estou tentando ensinar para vocês. O que significa isso aqui? Uma única seta, tenho três threads abertas e uma única seta consumindo esse tópico. Isso se dá porque esse cara é apenas uma única partição. Então deixa eu fazer o seguinte, partição, deixa eu pôr uma legenda aqui que talvez eu ache que fique mais claro.

**[05:14]** Então esse pop-up dessa cor significa uma partição. Então aqui no caso admvideosmysql.admvideos.categories, vamos colocar, sei lá, 1. Então aqui, partition 1, para ficar mais claro. Então esses parâmetros aqui, app, groupid, concurrency, outofset, reset, container, factory, são propriedades que a gente vai setar lá na annotation da listener. E qual que é a sacada? O groupid, como eu já ensinei aqui, é um parâmetro em comum para dizer qual grupo pertence à nossa aplicação. E como a nossa aplicação pode ter N threads ouvindo um mesmo tópico, uma mesma partição, um mesmo tópico, até que tem uma mesma partição também se eu tivesse um outro grupo, mas no caso aqui é agrupado por grupos.

**[06:14]** Então como essa minha aplicação pode ter mais de um consumer, é importante a gente ter esse groupid. E esse mesmo groupid é replicado entre a redundância da minha aplicação. Então a gente consegue ter redundância em dois níveis. Redundância dentro da aplicação, que é esse cenário, então é mais de uma thread consumer, e redundância a nível de aplicação. Então eu poderia executar uma segunda instância da minha app aqui que não haveria problema algum. Então, inclusive, deixa eu até colocar aqui mais para o centro para ficar mais claro. Então, aplicatálogo, vamos colocar aqui, por exemplo, instância 1, instância 2, tá vendo?

**[07:10]** E por que nesse caso eu ainda tenho apenas uma única seta, e não mais setas aqui? Isso se dá porque eu tenho apenas uma única partição nesse tópico. Se eu tivesse mais, aí sim eu teria mais consumidores e consumiria em paralelo as mensagens. A gente tem que sempre lembrar da regra, a gente só pode ter o número de consumidores, paralelizar, concorrentizar, o número de consumidores igual ao mesmo número de partições.

**[07:59]** A gente nunca vai conseguir conectar mais consumidores do que partições. Então esses consumidores aqui, eles todos vão ficar ociosos. Agora como eu adicionei mais partição, a gente poderia entender que ficaria algo assim. E é aleatório, é feito um rebalance e aí não tem uma regra específica, mas ficaria tipo assim. Agora, o contrário pode funcionar, ou seja, eu tenho mais partições do que consumidores. Vou dar um exemplo aqui, vou excluir isso aqui, e depois eu volto. E aí nesse cenário eu tenho um consumidor, então ele seria responsável por receber de todas as partições.

**[08:50]** A quantidade de partições tem que sempre ser igual ou maior que a quantidade de consumers, senão você vai ter consumer ocioso. Bom, acho que isso era importante falar, os parâmetros aqui. Concurrency é o que dita quantos consumidores a gente vai ter por aplicação. Então na nossa prática lá, eu vou criar um outro tópico para mostrar para vocês isso funcionando na prática, mas no tópico do Kafka Connect, o concurrency faz sentido ser apenas um. A não ser que a gente tune isso. AutoOffsetReset a gente usa o earliest, porque basicamente earliest é reprocessar desde a primeira, latest é começar já pela última e ignorar o resto.

**[09:44]** Então no caso a gente vai configurar sempre como para reprocessar tudo. E a última propriedade, o containerFactory, é que a gente vai expor um bin, KafkaListenerFactory, que é basicamente um bin desse cara aqui, e a gente vai associar ele aqui para utilizar ele como uma factory. Combinado? Bom, é isso né, um pouquinho do teórico, vamos para a aula prática.

---

← [Subindo os containers do kafka connect](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a05-subindo-os-containers-do-kafka-connect.md) · [Declarando o kafka listener de categoria com dlt e retries](../m09-kafka-listener-do-cdc-de-categoria/f334-m09-a07-declarando-o-kafka-listener-de-categoria-com-dlt.md) →
