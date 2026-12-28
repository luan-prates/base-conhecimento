---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 7
titulo: "Testes do caso de uso de listagem de categoria"
duracao: "11:07"
status: transcrita
conteudo_id: 11002
video_id: "704bc58c-63df-4bb5-8dd1-4b47ba677235"
temas: []
---

# Testes do caso de uso de listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Criando o caso de uso de persistência categoria](../m04-agregado-de-categoria/f334-m04-a06-criando-o-caso-de-uso-de-persistencia-categoria.md) · [Criando o caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a08-criando-o-caso-de-uso-de-listagem-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer o TDD, os testes do ListCategoryUseCase, então, bora lá. Eu já estou aqui no pacote de testes, eu vou dar aqui, Alt-Insert, Java Class, ListCategoryUseCase, esse cara extende de UseCaseTest, a gente vai injetar aqui o nosso querido ListCategoryUseCase, só que como ele não existe ainda, obviamente, a ideia vai ficar reclamando.

**[00:52]** Então, é muito simples, a gente vai construir um único testezinho, porque não tem muito segredo mesmo, aqui é um UseCase, não tem nenhum teste integrado, não tem muita lógica, então, GivenValidQuery, when calls ListCategoriesToReturnCategories, teste do jupyter, beleza, então vamos lá, Given, Final, Var, Categories, que a gente vai usar aqui como mockup mesmo, então vamos ter uma lista de categorias, Fixture, Categories.Lives e Categories.Aulas, final, var, expectedPage, aí começa aquilo que a gente já conhece bem, então vamos começar a página 0, Ctrl-D pra duplicar a linha aqui, e a gente mexe só no final, per page, colocar 10, Ctrl-D aqui, Terms, vamos deixar vazio mesmo, como vai ser mockado mesmo, whatever, então, algo, vamos deixar aqui qualquer coisa,

**[02:47]** Sort, então vai ser por Name, e Direction, a gente coloca Ask, beleza, deixa eu colar isso aqui pra gente focar no centro da tela, dá mais um Enter, então, NewCategoriesSearchQuery, a gente vai passar aqui, expectedPage, expectedPerPage, expectedTerms, expectedSort, expectedDirection, e finalVarEquals, igual, e eu vou usar o autoident aqui, Ctrl-Alt-L, pra identar automaticamente pra mim.

**[03:34]** Vamos agora criar, então, o finalVar, expectedPagination, igual, é newPagination, div, expectedPage, expectedPerPage, expectedCategories.size, que é o total, e as nossas categorias, perfeito, e agora por último, na verdade, vamos colocar aqui em cima, finalVarExpectedItemsCount, e finalVar, esse tem que ser mais embaixo, porque é o seguinte, expectedResults, na verdade, vamos fazer o seguinte, o expectedPagination, a gente vai precisar mapear esse cara, quer dizer, a gente pode usar até aqui fora .map, para listCategoryOutputs, dois pontos, dois pontos, from, esse é o nosso, essa é a nossa paginação, no caso, porque o nosso caso de uso vai retornar esse output, e não a categoria em si, então já vai retornar um output formatado, beleza, então, se bem que é o seguinte,

**[05:25]** o que acontece, a gente vai reutilizar o pagination, porque o pagination vai ser retornado, expectedOutputs, igual, a expectedPagination.map, por que? Porque a gente vai precisar usar aqui o moquito.when, que seria, dis.category.findAll, vamos usar aqui, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, importStatic, deixa eu ver se a gente consegue mover ele mais pra cima, até consegue mover ele mais pra cima né, mas aqui tá bom, então agora sim, Given when this use case executes a query finalVar actualOutput, e aí dentro aqui é assert equals expectedPage igual a actualOutput.meta.currentPage, a gente até pode usar o expectedOutput né, porque a gente já tá usando o expectedPage aqui ó,

**[07:27]** daria pra usar direto o expectedOutput, mas enfim, vamos aqui mesmo, expectedPerPage, actualMetaPerPage, actualExpectedOutput, actualOutput, itemsCount, expectedItemsCount igual a actualOutput.data.size, e, é, eu comparar esse expectedOutput com o resultado disso aqui, é injusto né, na verdade a gente nem precisa desse expectedOutput, a gente pode colocar aqui direto e aí já, já fica mais interessante, porque daí a gente acerta individualmente cada, cada, cada retorno aqui né, então, e, na verdade é o seguinte ó, gateway, é, o gateway retorna esse cara, o pagination, o pagination, ok, é, o gateway retorna o pagination,

**[09:18]** e aí a gente vai comparar o actualOutput.items igual a estes itens, só que na versão list, na versão list, então, aqui, ponto, data, aquele esquema de comparação que a gente já conhece né, então, é, vou colocar aqui ó, finalVar expectedItems igual a categories.map list, listOutput, listCategory, Output.from, toList, agora sim, fica mais coeso e cada qual no seu lugar, então, esse é o expectedItems, que a gente vai experimentar aqui ó, e aí como é lista, a gente usa aquela comparação que a gente já está fazendo, já está acostumado, então, ponto, size, igual, igual, actualOutput, ponto, data, ponto, size, e, e, containsAll, actualOutput, ponto, data, aí, agora sim, controlAltL para identar, controlAltO para ajustar autoimport, pagePerPageItemsCount, e comparando o data aqui corretamente.

**[10:56]** É isso aí, o nosso teste vai quebrar né, obviamente, mas, na próxima aula a gente vai fazer ele funcionar, então, é isso, vejo vocês na próxima aula.

---

← [Criando o caso de uso de persistência categoria](../m04-agregado-de-categoria/f334-m04-a06-criando-o-caso-de-uso-de-persistencia-categoria.md) · [Criando o caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a08-criando-o-caso-de-uso-de-listagem-de-categoria.md) →
