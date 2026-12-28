---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 10
titulo: "Testes integrados do método findAll do gateway de categoria"
duracao: "12:56"
status: transcrita
conteudo_id: 11177
video_id: "2bfd4271-25d8-4b2c-8311-df457a4cd61f"
temas: []
---

# Testes integrados do método findAll do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Implementando o método findById do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a09-implementando-o-metodo-findbyid-do-gateway-de.md) · [Implementando o método findAll do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a11-implementando-o-metodo-findall-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula e na aula de hoje a gente vai começar os testes do Find All, da listagem, da busca de categoria e como a gente já está acostumado os testes do Find All são bem extensos, são vários cenários diferentes que a gente precisa testar. Então, apertem os cintos e bora codificar. Vamos começar aqui criando o primeiro, que é o Given Empty Categories When Calls Find All Should Return Empty Lists, simples, testezão, Given When Then, e a gente vai colocar aqui Então, Find All var expectedPage igual a 0 ou 0, tanto faz, 0 ou 1, expectedPerPage, expectedTerms, termos de busca, vou colocar vazio, expectedSearch, vou colocar nó name,

**[01:46]** e expectedDirection, direcção, e vamos colocar aqui ask, e a gente também já coloca aqui o Find All var expectedTotal igual a 0, não deve voltar nada. Então, Find All var a query igual a newCategory, query, search query, expectedPage, expectedPerPage, expectedTerms, expectedSearch, expectedDirection, show de bola, aí a gente vai chamar o this category gateway, Find All, passando a query, e Find All var actualOutput, a gente vai verificar aqui, equals expectedPage igual a actualOutput.meta.currentPage, expectedPerPage, aí a gente vai expectedTotal, igual a meta.total, e o total ali de novo, para o igual a o data.size, aí show de bola, vamos lá,

**[03:34]** o que mais que a gente quer agora cobrir, agora a gente, vou copiar aqui só para facilitar, que agora vem os nossos ParameterizedTests, CSVSearch, então vamos colocar aqui, nesse aqui a gente vai fazer o teste de filtro por termos. Então vamos lá, GivenValidTerm, whenCallsFindAll, shouldReturnElementFiltered, e aí a gente vai receber os parâmetros aqui, então String expectedTerms, a gente vai ver Page, PerPage, ItemsCount, Total, e o Name, então Page, PerPage, vamos mudar aqui, String, String, Page, PerPage, vou até já deletar esse aqui, ItemsCount, Total, então vou colocar aqui o Total, e o ItemsCount, então, esse cara aqui é um Int, ExpectedItemsCount, esse aqui é um Long, ExpectedTotal, e por último, ExpectedName,

**[05:24]** esse aqui vai de Vala, beleza, ah claro, o ExpectedPageInt, PerPageInt também, beleza, o que que a gente vai passar aqui então, vamos fazer um filtro por All, a gente vai esperar da página 0, por página 10, ItemsCount 1, Total 1, e que retorne o elemento Aulas, a gente vai depois fazer também um outro filtro por Live, porque a gente vai esperar que retornem as Lives, e aqui vamos chamar o MockCategories, beleza, e aqui embaixo então, a gente vai criar o nosso Private Void MockCategories, que é basicamente Dis.CategoryRepository.SaveAll, SaveAll, Dis.Off, CategoryDocument.From, Fixture.Categories.Aulas, e Lives.

**[06:59]** Ah, a gente tem mais uma também né, que a gente pode persistir, que é a Aux, aí bacana, então estamos Mockando aqui as nossas categorias, estamos enviando o resto, Output, Ah, e aí por último, ItemsCount, agora a gente tem o ItemsCount aqui, que é esse, e a gente tem o Name, que é equivalente ao Data.Get0.Name, aí bacana, vamos então copiar isso aqui, colocar aqui embaixo, e aí agora a gente vai fazer um diferente, que é o porSort, e Direction, Given a valid sort and direction, when calls findAll should return elements sorted, então o que vai ter aqui, vamos primeiro fazer os parâmetros, depois a gente ajusta aqui em cima pra ficar mais claro né, então os parâmetros, a gente vai ter, vou passar esse pra baixo, que o Terms vai ficar vazio, e o Sort aqui pra cima, e também o Direction aqui pra cima.

**[08:26]** Sort, Direction, Page, PerPage, ItemsCount, Total, Expected, então tá certo. Sort por Name, Ask, vai retornar o primeiro as aulas, se a gente fizer Name, Desk, ele vai retornar o Talks. Então é o Talks, Created at, com underline, Ask, vai retornar o aulas, e Created Desk, o lives. Show de bola, e o Terms aqui vazio, legal. E agora por fim, por último, vamos copiar e colar de novo, esse último, ele é por paginação né, claro, a gente vai testar a paginação, Given, Valid, Paged, When calls find all, should return elements, Paged. A gente vai testar só 3 páginas, vamos fazer os parâmetros, depois a gente ajusta lá em cima.

**[09:48]** Então a diferença aqui agora é que não tem Sort, nem Direction, eles vão estar aqui embaixo, a gente vai deixar a Sort, Name mesmo, padrão, e de Direction, Ask mesmo, beleza. E aí Paged, Per Paged, Items, Counts, Total, Name. Então primeira página 0, segunda página 1, terceira página 2. Como a gente só tem 3 elementos na base, vamos paginar por 2, não vamos paginar por 1, a gente vai ter mais uma página aqui que é 3, que é a que vai voltar vazia.

**[10:37]** Então, página 0, retornando 1, a gente espera que tenha 1 item, no total de 3, e o primeiro seja aulas, esse aqui no total de 3, esse aqui no total de 3, esse aqui no total de 3. Página 1, a gente espera por página 1, Items Count de 1, e um total de 3, e que venha a Talks, e esse aqui que vem as Lives, opa, mentira, Talks e Lives, que está em Name, Ask. 2, 3, e é isso, e é só o seguinte, esse aqui é a única validação que a gente vai fazer o seguinte, se, e eu não gosto de colocar ifs aqui, mas, if expectedName, ponto, igual, igual, nulo, ou melhor, diferente de nulo, aí show de bola, agora eu só não sei se vem nulo ou vazio.

**[11:50]** Vou fazer o seguinte, string utils, ponto, hasLength, ponto, emptyIsNotEmpty, ou seja, se não vier vazio, e nem nulo, que é o que ele verifica aqui, a gente está bem, a gente faz essa verificação aqui. Belezinha, então, vamos aqui rodar todos os testes, os testes vão falhar, porque ele está aqui como unsupported, né, exceptionzinha, a gente vai codificar agora, e essas foram as adições, olha que legal que ele mostra em verde as adições, então a gente adicionou 4 testes e um métodozinho helper, que vão quebrar agora, e a gente vai codificar então.

**[12:51]** É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método findById do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a09-implementando-o-metodo-findbyid-do-gateway-de.md) · [Implementando o método findAll do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a11-implementando-o-metodo-findall-do-gateway-de.md) →
