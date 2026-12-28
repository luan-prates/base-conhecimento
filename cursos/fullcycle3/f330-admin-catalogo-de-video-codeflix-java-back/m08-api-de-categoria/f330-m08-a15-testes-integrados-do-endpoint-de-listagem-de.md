---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 15
titulo: "Testes integrados do endpoint de listagem de categoria"
duracao: "09:16"
status: transcrita
conteudo_id: 8565
video_id: "3f26612c-c49e-4a18-8468-7008b1f8ec5e"
temas: []
---

# Testes integrados do endpoint de listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Implementando o endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a14-implementando-o-endpoint-de-delete-de-categoria.md) · [Implementando o endpoint de listagem de categoria](../m08-api-de-categoria/f330-m08-a16-implementando-o-endpoint-de-listagem-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste do último endpoint que está faltando, que é o endpoint de listar categoria. Então, vamos lá. Vamos abrir o nosso queridinho... cadê? Vamos fechar isso aqui. Vamos abrir o nosso queridinho Category API Test. E aqui nele a gente vai começar a trabalhar, né? Vamos criar, então, esse endpoint de listagem. Vamos primeiro copiar o nome do listCategoryIT. Vamos copiar este carinha aqui, ó. Esse testezinho feliz aqui, que ele retorna um endpoint, se eu não me engano. Ok, só que a gente não vai usar esse nome. A gente vai usar este aqui.

**[00:47]** Given a valid params. A gente não vai fazer nenhum tipo de lógica, de filtro, de paginação ou de ordenação. Aqui é simplesmente garantir que o que a gente está passando na requisição está sendo feito o bind no nosso controller, né? Então, given a valid params. Uncall listCategories to recurrent categories. Beleza, sem filtrar, sem nada. Então, expectedPage, zero. Beleza, a página primeira página. ExpectedPage, 10. ExpectedTerms, sei lá, movies. Esse aqui não tem problema, é só pra gente depois garantir que está chegando isso. SortName, Direction. Vamos mudar, vamos pôr SortDescription e DirectionDesk.

**[01:36]** Beleza. ExpectedItemsCount, zero. ExpectedTotal, vamos pôr ExpectedItemsCount, um. ExpectedTotal, um também. E, legal, agora vai começar a brincadeira aqui, então. Vamos copiar, né? Vamos copiar. A vida é nada segredo se copia esses caras aqui, esse dem. Então, vamos colocar aqui, ó. Given, isso aqui a gente apaga. Esse aqui a gente apaga também. Por que que a gente apaga isso? Porque a gente vai mocar, né, com o nosso querido when, que a gente já conhece, né? When, then return. Beleza? Só que quem que a gente vai mocar? A gente vai mocar o list que a gente ainda não importamos aqui, né? O quinto e último cara. Private, listCategories, use case, mockbin.

**[02:33]** Mockbin, show de bola, vamos lá pra baixo. Aqui, list, opa, listCategory, use case, execute any, then return new pagination. E é aí que a gente vai colocar, então, os nossos expectedPage, expectedPerPage, expectedTotal e expectedItems. Esse cara aqui, items, ainda não existe, né? Vamos criar aqui. Final var expectedItems. Vai ser um list.of de category, listOutput.fromACategory.

**[03:21]** E essa categoria, ela também não existe aqui. Vamos criar aqui, final var aCategory igual category.new. Vamos criar aqui. Movies, new e true de ativa. Beleza, então a gente já tá criando a nossa categoria ali, a gente vai passar ela pra cá e show de bola. Aqui é o nosso expectedItems. Bom, vamos lá, vamos passar agora esse query. Esse query, na verdade, a gente nem precisa, né? A gente nem precisa dele porque a gente vai fazer aqui o get sem id, vai ser só pra barra categories e aí aqui a gente vai tirar esse content type, né? Quer dizer, podemos deixar, mas nem precisava. E aí a gente vai colocar aqui o que importa aqui são os query params. Então vamos colocar um a um pra ficar fácil de enxergar. Então primeiro é o page. E aí a gente vai colocar string.valueOf expectedPage aqui. Depois a gente vai colocar o perPage e expectedPerPage aqui. Legal, agora a gente vai colocar o sort. E aí não precisamos do string, então expectedSort. Agora o dir de expectedDirection e por último o terms, que na verdade é search. Então expectedTerms, o parâmetro é search que o front-end vai mandar. Beleza, então feito isso, a gente

**[05:06]** vai pôr aqui o nosso throwsException. Beleza, agora a gente fez a requisição, printou, expectedIsOK. O que mais que a gente pode verificar aqui? Vamos verificar o retorno. Então, JSONPath, a gente vai esperar que .currentPage, que é assim que retorna, equal to expectedPage. Beleza, vou pôr o .view na próxima linha pra gente fazer vários aqui. Então, agora perPage, expectedPerPage. Quem mais que tem? Temos o total, expectedTotal.

**[05:58]** Temos também o items, que é o último cara que retorna a nossa paginação. E esse items, na verdade, a gente vai colocar aqui, em vez de ser esse cara, é um resSize de expectedItemsCount. Beleza, agora a gente pode ir, a gente só tem um item, então a gente pode ir nesse item e fazer umas verificações também. Então, por exemplo, id="expectedAcategory.id.getValue". Então, agora a gente pode verificar que o item que está sendo retornado tem as propriedades que a gente falou que deveria ter.

**[06:43]** Beleza. Updated e o Deleted. UpdatedGet, getUpdatedGet. Opa, agora sim. E o DeletedGet, vamos tirar porque esse cara é nulo, ele está ativo. GetDeletedGet. Ficou de bola. Além disso, o que mais que a gente pode verificar aqui? Então, vamos voltar o .view lá pra cima e vamos quebrar uma linha aqui, vamos lá. VerifyListCategoryUseCaseTimes1.executeArgDashQuery. Vamos verificar que a gente está passando por causa de uso, tudo aquilo que a gente realmente passou como parâmetro.

**[08:04]** Então, expectedPage="query.page"; e expectedDescription="perPage"; e expectedDirection="query.direction"; expectedSort="query.sort"; e por último expectedTerms="query.terms". Show de bola.

**[08:49]** Beleza, agora a gente verificou que foi passado por causa de uso, que está sendo um que a gente passou na requisição. Verificamos o retorno, que também está sendo um que a gente passou na requisição. E vamos executar o nosso teste. Obviamente, ele vai falhar. Primeiro passo do TDD. E na próxima aula, a gente implementa e faz esse teste passar. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a14-implementando-o-endpoint-de-delete-de-categoria.md) · [Implementando o endpoint de listagem de categoria](../m08-api-de-categoria/f330-m08-a16-implementando-o-endpoint-de-listagem-de-categoria.md) →
