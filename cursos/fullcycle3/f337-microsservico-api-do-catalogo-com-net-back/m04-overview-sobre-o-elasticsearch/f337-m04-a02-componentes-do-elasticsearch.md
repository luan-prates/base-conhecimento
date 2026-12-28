---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Overview sobre o ElasticSearch"
aula: 2
titulo: "Componentes do ElasticSearch"
duracao: "04:50"
status: transcrita
conteudo_id: 11449
video_id: "1584258c-ea6a-48fb-ac13-ede70b5f6156"
temas: []
---

# Componentes do ElasticSearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Overview sobre o ElasticSearch](f337-m04-overview-sobre-o-elasticsearch.md)

← [Introdução](../m04-overview-sobre-o-elasticsearch/f337-m04-a01-introducao.md) · [Índices e documentos](../m04-overview-sobre-o-elasticsearch/f337-m04-a03-indices-e-documentos.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós iremos falar um pouco sobre os componentes básicos de um cluster do Elasticsearch. Nós temos aqui uma imagem que ilustra muito bem isso. Eu escolhi essa imagem porque eu acho que ela é uma imagem simples e que traduz muito bem os componentes principais de um cluster. Nós temos aqui dentro do cluster três nós e um nó nada mais é do que um servidor rodando o Elasticsearch. Pode ser um servidor físico ou pode ser também um container caso nós estejamos trabalhando com docker. Eu imagino o nó como se fosse uma instância ali da instalação do Elasticsearch. E o componente principal, nós iremos falar muito sobre ele, é o índice e o índice nada mais é do que o agrupamento lógico de documentos relacionados que nós estamos querendo persistir. Bom, parece um pouco abstrato né mas eu vou tentar traduzir pra você. Em uma analogia o índice é como se fosse uma tabela do banco de dados relacional ou não relacional.

**[01:01]** Então imagina que nós estamos persistindo as informações do CodeFlix dentro do Elasticsearch, nós podemos ter ali dentro uma tabela para armazenar as informações relacionadas ao catálogo, aos filmes propriamente ditos e nós podemos ter um outro índice para armazenar simplesmente as categorias e que nós podemos ter ali um use case que nós queremos listar simplesmente as categorias. Então nós podemos pesquisar diretamente no índice de categorias. Quando nós quisermos montar o catálogo dos vídeos ou dos filmes nós vamos pesquisar dentro do índice de filmes. Então essa divisão lógica parece muito com a ideia de uma tabela e aqui no Elasticsearch nós chamamos isso de índice. E aqui nós podemos visualizar também que dentro de um índice nós temos vários shards. O índice ele é dividido em shards. E o shard nada mais é do que uma partição física mesmo onde os dados são de fato armazenados dentro de um nó.

**[02:02]** Nós temos dois diferentes tipos de shards como nós podemos visualizar aqui na imagem. Nós temos um shard principal ou um shard primário e nós temos um shard réplica. Então como o próprio nome já diz nós podemos ter partições de dados nos nossos nós e são partições réplicas. E um ponto bastante interessante é que nós não temos a réplica de uma partição dentro do mesmo nó. Nós podemos visualizar aqui que no nó 1 nós temos a partição primária 0, porém a réplica dessa partição está no nó 2. Ou seja, quando nós salvarmos alguma informação dentro desse shard P0, o Elasticsearch automaticamente irá salvar também essa informação dentro da réplica shard R0 no nó 2. Dessa forma caso a gente perca o nó 1, aconteça algum problema com esse nó aqui, nós temos as mesmas informações salvos na réplica desse shard. Então nós podemos ver aqui que o Elasticsearch é uma ferramenta bastante exiliante. Como ele tem essa divisão, essa partição das informações, ele também é bastante performático. E claro, pode gerar dúvida, mas como ele sabe em qual nó está armazenada uma determinada informação? Caso nós precisemos fazer uma busca de um item específico pelo ID, caso nós estejamos buscando pelo ID, que seria a chave do documento, que é uma chave única, através de hash. Através de hash o Elasticsearch sabe onde está armazenado aquele documento. É um mecanismo de hashing normal. Caso nós estejamos fazendo uma busca mais ampla,

**[03:47]** onde nós estamos buscando por um campo que não é o ID, ele simplesmente roda a mesma query em todas as partições, em todos os nós, e depois ele faz um join ou um union. Na verdade ele vai unir, vai concatenar todos esses documentos e vai nos devolver esses documentos concatenados. Bastante simples essa parte de hashing e de como ele organiza os dados. Ele vai balancear de uma forma correta, nós não precisamos se preocupar com isso, de forma que sempre os documentos estarão balanceados entre todos os nós. Nunca você vai ter uma quantidade muito grande de documentos no nó 1 e uma quantidade bem pequena de documentos no nó 2. Ele vai procurar balancear esses documentos para você. Beleza? Então a ideia de um cluster, a ideia básica dos componentes dentro do cluster do Elasticsearch é essa. Espero que você tenha entendido e na próxima aula nós iremos falar um pouco sobre como o Elasticsearch indexa os documentos.

**[04:48]** Vejo você lá!

---

← [Introdução](../m04-overview-sobre-o-elasticsearch/f337-m04-a01-introducao.md) · [Índices e documentos](../m04-overview-sobre-o-elasticsearch/f337-m04-a03-indices-e-documentos.md) →
