---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Configurando ElasticSearch"
aula: 8
titulo: "Configuração de testes integrados do elasticsearch com testcontainers"
duracao: "13:38"
status: transcrita
conteudo_id: 11167
video_id: "e58dec48-b295-4975-b030-ad7f004aab82"
temas: []
---

# Configuração de testes integrados do elasticsearch com testcontainers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Configurando ElasticSearch](f334-m06-configurando-elasticsearch.md)

← [Atualizando para spring boot 3.1.1 e adicionando testcontainers](../m06-configurando-elasticsearch/f334-m06-a07-atualizando-para-spring-boot-3-1-1-e-adicionando.md) · [Criando o document da categoria](../m07-gateway-de-categoria/f334-m07-a01-criando-o-document-da-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer a configuração base do nosso teste de Elasticsearch e vocês vão ver que vai ser legal porque vai ser uma forma de configurar diferente das que eu já ensinei aqui, inclusive é uma forma até meio antiga, os mais antigos vão conhecer, vão ver, vão bater o olho e vão saber do que se trata, mas a gente vai fazer a configuração dos testes com base em Basic Classes, Abstract Basic Classes, diferente da forma como a gente veio trabalhando até agora que foram com interfaces, que é um jeito mais moderno do Spring de configurar, mas não invalida esse método que eu vou ensinar para vocês, inclusive ainda é muito melhor para este tipo de configuração que a gente vai fazer agora, tá?

**[00:52]** Bom, vamos lá, o que a gente vai fazer, a gente vai vir aqui, quer dizer, antes de configurar o Basic Class, primeiro de tudo a gente vai configurar, a gente vai criar uma interface chamada ElasticsearchContainer, como ele vai conflitar com o mesmo nome, vamos colocar ElasticsearchContainerTestContainer aqui, beleza, assim já não conflita o nome. Então aqui dentro a gente vai criar uma classe chamada CatálogoElasticsearchContainer que de ElasticsearchContainer, esse ElasticsearchContainer é a classe padrão de um generic container do Elasticsearch, de configuração do Elasticsearch, e a gente vai utilizá-lo só para poder fazer algumas configuraçõezinhas que por padrão ele vem e a gente vai mudar, a gente vai fazer umas modificaçõezinhas para deixar um pouco mais clever.

**[02:18]** Então o que a gente vai fazer aqui primeiro, a gente vai sobrescrever o construtor e aqui nessa sobrescrita do construtor a gente vai adicionar as modificações, então a primeira delas é a imagem a qual a gente vai utilizar, e a imagem vai ser, vamos colocar aqui, private static final image, e é a imagem elasticsearch2.7.17.9, então vamos passar aqui para ele parciar, e a gente vai adicionar aqui o as compatible substitute for, e aí aqui vamos colocar aqui em cima também, compatible, porque é um nome bem grande, e eu vou até copiar para não deixar margem de erro aqui, então vou colocar aqui, beleza, e a gente vai utilizar esse cara aqui, beleza, então fizemos a versão hardcoded aqui do nosso elasticsearch, agora o que a gente vai fazer, a gente vai customizar o password, deixa eu colocar aqui, pwcluster underline pwd, que vai ser elastic, this.withpassword, e o user, que também é elastic, o user por

**[04:07]** padrão ele já é elastic mesmo, a gente não vai precisar configurar aqui agora, e a gente vai customizar o logger, então this.withLoggerConsumer, que é new SqlLoggerConsumerLoggerFactory do sl4j.getLogger passando a nossa classe aqui, beleza, agora vamos customizar também o setWaitStrategy, httpWaitStrategy, a gente vai criar esse método aqui, private static httpWaitStrategy, return new, httpWaitStrategy, e aí for port 9200, for path, barra, for status 200, with readTimeout, a gente vai passar um duration of 5, e aí timeUnit.minutes.chronoUnit que é o que ele espera, e aí with basicCredentions, que é clusterUser, clusterPassword, e allowInsecure, beleza, e aí agora deixa eu só ver se ele já por padrão customiza isso, discoveryTypeSingleNode,

**[05:51]** ok, ele já faz essa configuraçãozinha, ele já tem algumas outras configurações, já configura o exposedPorts, tá, o que a gente agora precisa adicionar aqui é o seguinte, a gente vai pegar dis.envmap, e colocar finalvar envmap, e a gente vai, .put, a gente vai customizar es-java-opts, então a gente vai customizar as java options aqui, e eu vou copiar também esse cara, porque pra errar é muito fácil, eu recomendo que vocês vão até aqui a página do GitHub da aula e copiem, mas tá aqui.

**[06:40]** E por último eu vou customizar também o cluster.name, e a gente vai utilizar aqui o clusterName, vamos criar aqui essa stringinha, que vai ser codelics, show de bola. Então, é quase isso, agora a gente só instancia aqui ela, elasticSearchContainer, container, elastic, igual a new catálogo elasticSearchContainer, e aí coloca a notation aqui, container do teste unit jupyter. Legal, então já estamos com a nossa configuração do container pronto, tá.

**[07:28]** Agora, o que a gente vai fazer, a gente vai criar a base class que eu comentei pra vocês, então ela vai se chamar abstractElasticSearchTest, e como o próprio nome já diz, ela é uma classe abstrata, ou seja, ela não pode ser instanciada por si só, ela sempre precisa ter uma filha, e a filha vai usar ela. O que a gente vai colocar aqui de annotation? Só pra encurtar, vamos copiar isso aqui do integrationTest, a gente traz pra cá, a gente tira esses aqui, porque a gente não tá usando, não vai usar. Então, ActiveProfileIntegrationTest, isso aqui sai fora, a gente vai adicionar aqui um ComponentsCam, BasePackages, que é justamente aqui, o ConfulCycleCatalog, o nosso base total.

**[08:25]** UseDefaultFilters false, e aí includeFilters, a gente vai adicionar um filtrozinho que vocês já sabem, a gente já fez isso em outras aulas, que é do tipo regex, e o pattern é justamente ponto asterisco elasticSearchGateway, e é isso. Esse é o filtro adicional que a gente quer. Esse Spring Boot a gente não vai usar, a gente vai usar o DataElasticSearchTest, a gente vai utilizar o ImportTestContainers, essa annotation aqui, ela vem com o Spring Boot TestContainers que a gente adicionou na outra aula, e a gente vai passar o TestContainer aqui, elasticTestContainer, que é a interface que a gente acabou de trabalhar. E depois aqui, a gente vai colocar o TestContainers, show de bola.

**[09:33]** E agora, como é uma classe abstrata, a gente consegue adicionar também algumas coisinhas que a gente quer que se proliferem para todas as subclasses. Então, quem que a gente quer adicionar aqui? A gente quer adicionar um auto-alided na collection de elasticSearchRepository, interrogação, interrogação, porque pode ser qualquer coisa, e são os repositories aqui. Por que que a gente quer adicionar esses repositories aqui? Porque a gente vai criar um void cleanup aqui mesmo, que executa beforeEach, e aí ele vai fazer o que? Ele vai diz, .repository, .forEach, elasticSearch, deleteAll, elasticSearchRepository, .deleteAll, show de bola. E é isso que a gente precisa, a gente já tem a nossa Basic class aqui bem feita para a gente utilizar. Então, vamos fazer um teste nela? Eu vou criar um package aqui dentro de Infrastructure chamado Category, e eu vou inserir uma classe chamada CategoryElasticSearchGatewayTest, que estende de Abstract ElasticSearchTest, e aí eu vou só injetar aqui o CategoryRepository, que a gente já tinha criado numa outra aula, e agora ele deve funcionar perfeitamente. Ele deve conseguir injetar, deve conseguir se conectar lá no nosso elasticSearch

**[11:20]** que vai estar executando via TestContainers. Então, assertions.assertNotNullCategoryRepositoryTestInjection. Beleza, então vamos rodar aqui o nosso teste, não se esqueça de startar o seu Docker, olha o TestContainer funcionando aqui bonitão. Não se esqueça de startar o seu Docker, e aí a gente vai ver se esse cara vai passar aqui bonito, ou seja, ele vai iniciar o nosso Container, e, opa, alguma coisa falhou. Conexão recusada. Ah tá, vamos ver só, esqueci de mexer na configuração aqui, ele tá como Elastic Elastic, aqui Elastic Elastic também, vamos ver aqui como é que ele tá, Elastic Elastic, tá certo, será que, será que pode ser a porta, vamos aqui, o ifFixed, cadê, idExposedFixedPort, 9200, 9200, vamos testar de novo aqui.

**[12:46]** Adicionei essa linha aqui pra garantir que ele tá expondo a porta 9200, 9200, 9200, beleza, tá iniciando aqui o nosso Cluster, ok, enquanto isso, ah, passou já, é, o problema era da porta, engraçado porque eu achei que ele tava configurando aqui, ExposedPort, ah, 9300, ok, então acho que poderia ter sido isso que tava errado. Beleza, então o nosso querido teste passou, o setup já tá pronto pra gente começar a construir os nossos testes e implementar o nosso Gateway Elasticsearch de categoria. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Atualizando para spring boot 3.1.1 e adicionando testcontainers](../m06-configurando-elasticsearch/f334-m06-a07-atualizando-para-spring-boot-3-1-1-e-adicionando.md) · [Criando o document da categoria](../m07-gateway-de-categoria/f334-m07-a01-criando-o-document-da-categoria.md) →
