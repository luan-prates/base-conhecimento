---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Overview sobre o ElasticSearch"
aula: 6
titulo: "Client do ElasticSearch para .Net"
duracao: "03:38"
status: transcrita
conteudo_id: 11453
video_id: "fe5e8ad5-80d7-4b26-afde-7b304fbcfe3f"
temas: []
---

# Client do ElasticSearch para .Net

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Overview sobre o ElasticSearch](f337-m04-overview-sobre-o-elasticsearch.md)

← [Operações básicas](../m04-overview-sobre-o-elasticsearch/f337-m04-a05-operacoes-basicas.md) · [Criando o projetos de infraestrutura e de testes de integração](../m05-gateway-de-categorias/f337-m05-a01-criando-o-projetos-de-infraestrutura-e-de-testes.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula anterior eu mostrei para você alguns dos comandos que nós conseguimos executar no Elasticsearch utilizando a sua API REST. Nesse momento nós já poderíamos passar para o nosso projeto, já poderíamos começar a criar as classes dos nossos repositórios e ali instanciar o HTTP Client e começar a fazer as chamadas no servidor do Elasticsearch. Porém, imagine o problema que nós teríamos, imagine a dificuldade que nós teríamos, pois nós teríamos que entender muito bem o contrato de cada uma das APIs, de cada um dos Endpoints, implementar ali os Request Models para cada uma das requisições, também implementar os Models para os nossos Responses e nós teríamos que nos preocupar também com desserialização dos objetos, desserialização dos Requests, nós teríamos que também nos preocupar com resiliência, implementar retries nas nossas chamadas e assim por diante.

**[00:56]** Então nós teríamos aí um grande trabalho. Felizmente nós temos alguns Packages aqui, alguns Clients que podem nos ajudar. Os principais deles, na verdade, talvez os que são mais utilizados, são o Elasticsearch.net e o Nest. Ambos esses Packages fazem parte do mesmo projeto, só que esse Elasticsearch aqui, ele é utilizado para operações de mais baixo nível, onde nós temos um controle maior, porém nós temos mais complexidade nas nossas operações. E nós temos também o Nest, que ele nos oferece uma API de mais alto nível e nos permite trabalhar com uma sintaxe mais fluent, que nos ajuda bastante. Eu vou mostrar para você um exemplo da utilização desse Client.

**[01:45]** Nós temos aqui, por exemplo, o método SearchAsync, onde nós passamos o tipo genérico Person, então nós podemos criar os nossos Models e simplesmente passar esse tipo genérico aqui e o Client vai fazer a desserialização do Response. E nós podemos passar aqui em uma FluentSyntax os parâmetros, todas as configurações para essa chamada. O Size, Query, nós conseguimos fazer agregações de uma forma bem mais simples. Enfim, utilizar o Client aí fornece uma série de vantagens que vão, de fato, otimizar o nosso tempo. E o interessante é que caso nós queiramos um controle maior, nós queiramos especificar uma Query com mais controle, com cada uma das propriedades da forma como nós quisermos especificar, nós podemos utilizar também o Low-Level que está dentro do Client High-Level.

**[02:41]** Então o pessoal aqui do Elastic realmente disponibilizou todas as operações nesse único Package. Então nós conseguimos utilizar aquilo que nós temos disponível naquele Package do Elasticsearch.net, através do Nest, simplesmente chamando o Client.Low-Level. Então nós temos aqui a união dos dois mundos nesse único Package e é por isso que faz muito mais sentido sempre utilizar esse Package Nest dentro do nosso projeto. Então é isso. A ideia da aula de hoje foi simplesmente mostrar as opções que nós temos. Então às vezes pode ser confuso, porque às vezes nós vamos procurar por um Package, por um Client do Elasticsearch. Faz sentido nós utilizarmos esse Elasticsearch.net, porém o mais alto nível, na verdade, é o Nest.

**[03:32]** Beleza? Nós iremos começar a implementação na próxima aula. Espero que você esteja animado. Vejo você lá!

---

← [Operações básicas](../m04-overview-sobre-o-elasticsearch/f337-m04-a05-operacoes-basicas.md) · [Criando o projetos de infraestrutura e de testes de integração](../m05-gateway-de-categorias/f337-m05-a01-criando-o-projetos-de-infraestrutura-e-de-testes.md) →
