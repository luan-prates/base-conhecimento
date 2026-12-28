---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 9
titulo: "Implementando GetGenresByIds no repositório"
duracao: "06:49"
status: transcrita
conteudo_id: 12326
video_id: "8e61dcae-e1c3-4818-b242-e6753262c5e5"
temas: []
---

# Implementando GetGenresByIds no repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Testes de integração do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a08-testes-de-integracao-do-use-case-getgenresbyids.md) · [Atualizando o schema GraphQL para os testes](../m11-api-graphql-genero/f337-m11-a10-atualizando-o-schema-graphql-para-os-testes.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. Na última aula nós implementamos o teste de integração para o GetGamesByIds, porém, para que esse teste passe, nós precisamos implementar um método aqui no JamRepository, que foi o método GetGamesByIds, que nós declaramos na nossa interface na última aula. Então, nós faremos o seguinte, vamos primeiro pensar no que nós precisamos pesquisar aqui nesse método. Nós temos algo semelhante ao operador IN, quando nós estamos trabalhando com o SQL, quando nós estamos trabalhando com o SQL. Então, imagina que nós temos uma lista de IDs e nós queremos fazer uma busca em uma determinada tabela lá no MySQL, onde nós queremos retornar todos os documentos, ou todos os registros, melhor dizendo, que possuem aquela ID. Uma das opções seria nós utilizarmos o IN, o operador IN. E para nós utilizarmos um operação semelhante a essa aqui no Elasticsearch, nós temos uma forma específica. Então, nós vamos primeiro declarar aqui uma variável response, nós vamos trabalhar, claro, com o Elastic Client, deixa eu só declarar esse método como assíncrono. Então, vamos chamar aqui o nosso client, vamos utilizar a Search API, nós vamos aqui retornar uma lista de model e que nós vamos utilizar o nosso seletor.

**[01:26]** E claro, nós teremos aqui .query, nós queremos fazer uma query, porém essa query é do tipo específico, ela é uma query booleana, uma query onde nós utilizamos esses operadores booleanos. Então, nós vamos declarar aqui que deixa eu declarar aqui certinho, que .bool. Vamos colocar um .b aqui de booleano e nós vamos fazer um filtro. Então, se nós darmos uma olhada aqui, nós temos a opção de fazer filtro. E o filtro que nós queremos fazer, ele é um filtro que compara os termos de um documento, ou que compara um documento com determinados termos. E nós especificamos dessa forma, nós temos aqui terms, onde nós vamos ter um T de terms, beleza? E nós vamos passar o nosso campo, o campo que nós queremos utilizar como comparação, como base de comparação, é o campo id. Então, nós teremos aqui generic.id e nós passamos os termos que estão sendo buscados, chamando novamente terms e nós passamos os ids aqui. E beleza, nós já temos aqui a nossa implementação, deixa eu só ajustar a alimentação, agora sim, e nós podemos aqui simplesmente dar um return response.documents, vamos projetar a nossa lista como uma lista de gêneros, então nós podemos fazer o seguinte, para cada documento chame o método toEntity, já transforma esse documento em uma entidade, em seguida nós damos um toList, beleza? Nós temos um erro aqui, vamos verificar qual é o

**[03:12]** problema, ah sim, é porque eu acabei removendo o task aqui da assinatura do método, e agora nós já não temos mais nenhum erro, temos aqui simplesmente uma sugestão, um warning, que é para nós colocarmos um cancellation token, né? Repassarmos o cancellation token. Então, vamos fazer isso, vamos passar aqui o cancellation token, e agora nós já não temos mais nenhum warning. Porém, apesar dessa forma aqui dar muito certo, ser uma forma correta, uma forma válida, quando nós trabalhamos com buscas pelo ID, nós temos uma forma mais específica de nós fazermos essa consulta. Então, vou fazer o seguinte, eu vou comentar essa parte de termos aqui, e eu vou fazer a forma mais fácil, que é chamando .ids e passando uma expression aqui, onde nós informamos os valores dos IDs, que são IDs. Então, nós conseguimos simplificar toda essa busca aqui, com o Terms, com a API Terms, através das buscas diretas pelo campo de ID, dessa forma. Então, nós conseguimos aqui fazer a busca pelos IDs, mas eu também gostaria de deixar comentado esse trecho aqui, porque é a forma como nós vamos fazer uma busca em um outro campo, que não seja um campo de ID, certo? Então, nós já temos o nosso repositório implementado, eu acho que eu não tenho o meu Elasticsearch rodando aqui, então eu vou subir o container do Elasticsearch, vou executar os testes, e logo em seguida eu volto com a gravação.

**[04:47]** Já subi o container, já executei os testes, e nós temos aqui um erro, nós temos uma falha na execução do teste, e eu imagino que o problema seja por conta de algo que nós deveríamos ter executado aqui nos nossos testes. Se nós dermos uma olhada em um outro cenário de teste, o Delete, deixa eu verificar aqui, na verdade o Save, vamos verificar o Save, deixa eu verificar aqui o Search, beleza. No Search, nós temos o Refresh Async. O que acontece? Muitas vezes nós temos aí uma consistência eventual quando nós salvamos os documentos no Elasticsearch, quando nós fazemos o índice desses documentos, indexamos os documentos no Elasticsearch. Para garantir que nós vamos obter todos os documentos salvos, todos os documentos indexados, após uma operação de índice, nós precisamos utilizar esse Refresh Async. Então, eu vou copiar aqui, da forma como nós temos para o Search, tá? Eu vou voltar aqui no nosso GetGermsByDistestes, e aqui depois de indexar, eu já vou dar um Refresh. Vou importar aqui a namespace que eu preciso importar, e beleza. Agora eu vou executar novamente esse teste, e vamos verificar se agora nós corrigimos o problema.

**[06:08]** O teste está executando, beleza. Executou e passou com sucesso, né? Passou com sucesso é uma redundância. Ele executou e foi executado com sucesso, executou e passou. Então, beleza. Nós temos agora o nosso Use Case, temos os testes unitários para o Use Case, temos o repositório, temos os testes de integração. Agora o que nos resta é começar a trabalhar com os testes em Trend, e fazer a implementação do nosso, da nossa API GraphQL, utilizando, claro, os Data Loaders, que é o objetivo de nós termos criado todas essas classes e esse Use Case GetGermsByDistestes. Eu espero que você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Testes de integração do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a08-testes-de-integracao-do-use-case-getgenresbyids.md) · [Atualizando o schema GraphQL para os testes](../m11-api-graphql-genero/f337-m11-a10-atualizando-o-schema-graphql-para-os-testes.md) →
