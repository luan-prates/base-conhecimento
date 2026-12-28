---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de Categória"
aula: 7
titulo: "Implementando a query de categoria"
duracao: "08:55"
status: transcrita
conteudo_id: 11059
video_id: "04abc185-1e1d-4904-9ae2-6354e5bf171c"
temas: []
---

# Implementando a query de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de Categória](f334-m05-api-graphql-de-categoria.md)

← [Testes integrados da query de categoria](../m05-api-graphql-de-categoria/f334-m05-a06-testes-integrados-da-query-de-categoria.md) · [Polimento dos testes e das configurações](../m05-api-graphql-de-categoria/f334-m05-a08-polimento-dos-testes-e-das-configuracoes.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o nosso querido Resolver. Finalmente o nosso querido Resolver aí. Então, vamos lá. O que a gente vai fazer aqui agora? Eu vi que a gente ficou esses dois carros aqui, vamos limpar antes que a gente esqueça, mas vamos lá. Agora a gente vai lá para o Package Main Java, temos o Category aqui e a gente vai inserir um novo pacote aqui. Deixa eu limpar para a gente enxergar melhor. Dentro de Infrastructure, um novo pacote chamado GraphQL. O cara que a gente até criou o teste aqui. Eu vou até copiar esse nome grande aqui para facilitar. OutInsert Java Class Category GraphQL Controller. O GraphQL, ele não é um REST Controller, ele é um Controller. Então, eu vou colocar aqui arroba Controller.

**[00:56]** A gente vai injetar o ListCategoryUseCase. Esse cara a gente vai criar o nosso construtor Objects.RequiresNoneNull. E aí sim a gente vai expor o nosso primeiro método que retorna uma lista de ListCategoryOutput. E esse método vai se chamar Categories. Tem que se chamar igual ao nome da query que a gente está expondo. A gente lá não está expondo aqui. Categories. Então é assim que tem que ser. O que a gente vai colocar aqui? QueryMapping. Ao invés de ser um GetMapping, a gente tem um QueryMapping. Bacana, né? E a gente também vai ter aqui os argumentos. Vamos lá. FinalStringSearchArgument. FinalStringPageArgumentFinalIntPerPage. FinalStringSearchArgumentFinalIntPerPage.

**[02:17]** FinalStringSearchArgumentFinalIntPerPage. E por último, vou até duplicar a linha aqui. Direction. Show de bola. O que a gente vai fazer aqui então? Vamos instanciar. FinalVarAQuery igual a new CategorySearchQuery. Quebrar uma linha aqui. E aí a gente vai passar então o SearchPagePerPageSortDirection. Ah não, Terms é depois, né? Então aqui é o Search. É lá. E a gente colocou o Search aqui, só que a gente usa normalmente o Terms, né?

**[03:04]** É que eu acho que talvez o front-end esteja com o Search. Então vamos deixar o Search aqui, não tem problema. E a gente vai retornar a this.listCategories.executeAQuery. O que ele está reclamando aqui? Claro, que a gente retorna o pagination. Então vamos devolver o data. E depois a gente tem que também declarar o pagination lá no nosso GraphQL pra ficar um suporte bem bonito e bem faceiro. Então vamos lá. Vamos agora lá no testezinho que a gente criou. Vamos executar. Ver se está passando corretamente. E ó, não é que passou? Bonito e bem feito? Show de bola, né?

**[03:52]** Bom, esse testezinho aqui, ele dá um teste bastante simples, né? Ele é um teste ListDefault. Então a gente até pode usar esse nome, né? GivenDefaultParameterWhenCallsListCategoriesShouldReturn. E agora sim a gente pode verificar aqui, verificar. Fazer a parte mais completa aqui, né? TimesOne. Execute. E aí a gente pode fazer o esquema do nosso querido FinalVarCapture.ForClassCategorySearchQuery.

**[05:06]** Aí aqui a gente vai Capture.Capture. E aí Capture.GetValueFinalVarActualQuery. E a gente adiciona o resto dos asserts, os asserts equals, né? Então, ExpectedPageActualQuery.Page. ExpectedPerPageActualQuery.PerPage. E aí faltou aqui aqueles que eu acabei removendo, né? Então vamos trazer aqui de novo. Direction. O valor default do sort é name, o do direction é ask. Então aqui expectedSort, expectedDirection, direction.

**[06:00]** E tem mais coisa. Terms. Nosso querido Terms. É uma string vazia, que na verdade é o search. Então vamos aqui, expectedSearchTerms. Beleza, vamos editar de novo nosso teste aqui, como teste integrado. E aí eu já vou copiar esse cara e eu já vou mostrar pra vocês como faz o teste completo, né? Com os parâmetros de default que é passando aqui, ó. A gente vai passar. Deixa eu ver se esse cara suporta. Não suporta ali. Então vamos passar aqui direto, ó. Search. Porcentagem s. Page. Porcentagem s. E aí precisa tá numa string aqui. Não, o page não precisa. O search que precisa tá.

**[07:00]** Beleza. Per page. Porcentagem s. Aí vem o sort, que tem que tá em string. Porcentagem s. E o direction, que também tem que tá em string. E o porcentagem é essa aí. Beleza. Aí agora a gente passa aqui, ó. Formatted, expectedSearch, expectedPage, expectedPerPage, expectedSearch, expectedDirection. O que que ele tá reclamando aqui? Malformado. Ah tá. É isso aqui que ele tá reclamando? Deixa eu ver.

**[07:53]** Porcentagem. Ah, isso aqui ó. Faltou esse cara aqui. Beleza. Aí a gente vai passar um dado customizado. Vou passar 2, 15, id, desk e asd. Given. Custom. Na verdade não tem nem parâmetros, né? Arguments. E aqui, givenDefaultArguments. Beleza. Vamos mudar todos os testes de novo. IntegrationTest. Então agora aqui a gente passou argumentos customizados e lá no primeiro a gente não passou. Então agora também a gente tá testando isso.

**[08:44]** Agora sim um cenário bem completinho. Fizemos o dd, implementamos e agora completamos o cenário. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados da query de categoria](../m05-api-graphql-de-categoria/f334-m05-a06-testes-integrados-da-query-de-categoria.md) · [Polimento dos testes e das configurações](../m05-api-graphql-de-categoria/f334-m05-a08-polimento-dos-testes-e-das-configuracoes.md) →
