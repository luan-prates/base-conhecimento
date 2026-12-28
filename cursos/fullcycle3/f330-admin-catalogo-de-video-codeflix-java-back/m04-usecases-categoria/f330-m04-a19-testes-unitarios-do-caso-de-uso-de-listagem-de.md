---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 19
titulo: "Testes unitários do caso de uso de listagem de categorias"
duracao: "10:06"
status: transcrita
conteudo_id: 8353
video_id: "57a59d98-a21d-4d32-aaf9-88fbdee0660d"
temas: []
---

# Testes unitários do caso de uso de listagem de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Implementando o caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a18-implementando-o-caso-de-uso-de-get-de-categoria.md) · [Implementando o caso de uso de listagem de categorias](../m04-usecases-categoria/f330-m04-a20-implementando-o-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá seja bem-vindo a mais uma aula e agora a gente vai começar o nosso último caso de uso aqui do CRUD de categoria que é o caso de uso de listar as categorias, que vai ser utilizado principalmente pelo front-end na listagem aberta. Então vamos lá, como os outros a gente vai começar pelos testes praticando o TDD eu vou vir aqui criar um package novo chamado list dentro de retrieve, atente-se bem. Aqui vai ser o listCategoriesUseCaseTest Então novamente, não canso de repetir, que é a nossa receitinha de bolo MoquitoExtensions, vamos criar aqui então o nosso, vou copiar aqui em cima PrivateDefaultUseCase, então ele é o cara que a gente vai injetar os mocs e que mocs são esses? O moc da categoria Gateway, então arroba moc aqui depois disso a gente vai criar aquele nosso métodozinho de cleanup, pra garantir que a gente vai limpar todos os mocs depois de cada um dos testes beleza, e agora sim a gente começa a trabalhar nos testes. Então, quais testes eu vejo aqui que a gente pode fazer também? O primeiro deles é um teste onde a gente retorna uma informação, ele foi na camada de persistência no Gateway e retornou uma listagem de categorias, um segundo teste é onde retornou vazio e um terceiro teste

**[01:45]** é onde o Gateway lançou uma exception. Combinado? Bom, vamos lá então Public void given a valid query when calls listCategories, then should return categories Beleza, primeiro teste aqui, segundo teste vamos lá Public void given a valid query when has no results, then should return empty categories, ok? E o último que é, deixa eu fechar aqui né pra focar, e o último que é Public void given a valid query when Gateway throws exception, should return Ok, já é suficiente. Beleza, então o que a gente vai fazer aqui agora em cada um deles?

**[03:32]** Primeiro de tudo, a gente tem que mocar a entrada do useCase, a entrada é um CategorySearchQuery, que ele recebe alguns parâmetros aqui. Vamos lá, quais os parâmetros? Pages, vamos colocar expectedPage de 0, então vamos criar aqui o finalVar expectedPage, beleza, expectedPage. Depois, vou colocar aqui o perPage, então finalVar expected perPage, que a gente vai colocar 10. Beleza, vamos por aqui. Depois, terms, expectedTerms, vamos deixar vazio, não vamos buscar por nada.

**[04:25]** Depois, sort, aqui a gente vai colocar createdAt, atributo sorteado por data de criação, e por último, onDirection, a gente vai colocar s. Então vamos por aqui, sort expectedDirection, então finalVar query. Ok, temos a nossa query aqui. Agora o que a gente tem que fazer? A gente tem que mocar a informação que vai ser retornada, que são de fato as categorias. Então vamos criar uma lista, off, e a gente vai criar as categorias aqui. Vamos colocar aqui, filmes, vamos deixar como nulo, aqui a descrição é indiferente, true, e a gente vai colocar aqui, séries.

**[05:18]** Beleza, então temos duas categorias aqui, finalVar, categories. Beleza. Agora, a gente tem que mocar, imagina que nosso caso de uso ele vai receber aquela e vai fazer ela trafegar, vai propagá-la para o gateway. Então a gente tem que mocar a chamada para o gateway. Então, moquito when categoryGateway.findAll, Ah, ele retorna uma pagination, então a gente também tem que fazer isso. Então, eq, vamos importar o estático, eq, equery, then return, e aí a expectedPagination.

**[06:16]** Então quem que é isso aqui? FinalVarExpectedPagination é um new pagination com as informações do expected, com as informações total aqui que vai ser categories.size e categories. Então, com as informações que a gente criou aqui, é o que a gente vai retornar nessa paginação. Beleza? E agora a gente, vamos colocar aqui também alguns atributos que é o que a gente vai usar para fazer o assert depois. Então, expectedItemsCount, a gente espera que tenha dois itens, e a gente pode colocar o expectedResult. Então vamos fazer o seguinte, vamos mover esses caras lá para cima, que é como se fosse um mockup, e o expectedResult, ele de alguma maneira vai ser as categorias. Talvez não essas ainda, mas vai ser as categorias. Por que eu estou falando isso?

**[07:28]** Porque a gente não vai retornar a categoria para o nosso client, a gente vai criar um novo output, que vai ser, por exemplo, a gente vai ter que fazer categories.string, ou melhor, como a gente vai usar o result, vamos mover esses dois caras aqui para baixo, e daí a gente vai usar essa paginação para fazer o result. Então a gente vai usar expectedPagination.map, esse cara ainda não existe, mas a gente vai precisar criar. Então, quem que a gente espera que ele vai converter?

**[08:14]** Vamos para categoryListOutput.responseFrom, ou melhor, vai ser isso por hora. E agora a gente vai chamar o nosso caso de uso, useCase.execute, passando a query, ele vai ter um finalVarActualResult, e aí aqui sim a gente vai fazer os assertions. Então assertEquals, expectedItemsCount, e aí vai ser actualResult.items.size, expectedResult igual a esse cara aqui, beleza?

**[09:12]** E expectedPage igual a actualResult.page, expectedPerPage, expectedItemsCount, no caso, ele vai ser categoriesExpectedTotal. Isso é o que a gente vai esperar do nosso caso de uso, beleza? Então vamos executar o testezinho aqui, ele vai falhar, obviamente, e aí na próxima aula, a gente implementa o nosso caso de uso e depois finaliza com os outros testes, combinado?

**[10:03]** Então te vejo na próxima aula.

---

← [Implementando o caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a18-implementando-o-caso-de-uso-de-get-de-categoria.md) · [Implementando o caso de uso de listagem de categorias](../m04-usecases-categoria/f330-m04-a20-implementando-o-caso-de-uso-de-listagem-de.md) →
