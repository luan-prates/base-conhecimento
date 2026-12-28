---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 10
titulo: "Testes integrados do endpoint de listagem de gênero"
duracao: "07:48"
status: transcrita
conteudo_id: 8874
video_id: "3b40a0bb-f47f-4533-895e-d837d0d7c24f"
temas: []
---

# Testes integrados do endpoint de listagem de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Implementando o endpoint de delete de gênero por id](../m14-api-de-genre/f330-m14-a09-implementando-o-endpoint-de-delete-de-genero-por.md) · [Implementando o endpoint de listagem de gênero](../m14-api-de-genre/f330-m14-a11-implementando-o-endpoint-de-listagem-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar o TDD do último método que está faltando a gente implementar, que é o do listar paginado. Então vamos lá no nosso General API Test. A gente tem que ir lá no topo antes para trazer o caso de uso. private listGeneralUseCase, ele é um mockbin. E agora vamos lá para baixo fazer o nosso último teste, a lista paginada. Então, given valid params, when calls listGenerals, should return Generals.

**[00:50]** return, e aí a gente põe o nosso teste, vamos colocar o nosso given, when, then, e vamos começar a desertar aqui e criar os nossos mocks. Então vamos começar a criar um new general, nome ação, e vamos falar que ele é ativo falso. Beleza, então já temos esse cara, vamos começar agora com os parâmetros, então expectedPage, lembra desses queridinhos? expectedPairPage, expectedTerms, movies, ou melhor, movies não né, então ac de ação, sorte, o sorte vai ser name e o direction vai ser ask.

**[01:54]** Agora, por último, vamos retornar quantos items, então itemsCount que vai ser 1, e o total que vai ser 1 também. Legal, então agora vamos criar a nossa lista de resultado, então list.off, general, list, output, from, a, general, final, var, expectedItems. Legal, e agora vamos mockar, então list.generalUseCase.execute, passando um N, then return new pagination, expectedPage, expectedPairPage, expectedTotal, expectedItems.

**[02:51]** Excelente, mock pronto, então agora vamos fazer a nossa request, então get, barra, general, a gente vai passar os parâmetros, então queryParamPage, temos que converter para string, valueOf, valueOfPage, a mesma coisa aqui para o pairPage, expectedPairPage, agora o sort, então o sort não precisa do string, então expectedSort, expectedDirection, é dire apenas, e o sort que a gente coloca como terms, show de bola, e aí a gente pode falar que a gente aceita MediaTypeApplicationJson, bacana.

**[03:55]** Então essa aqui é a nossa request, final, var, aRequest, e agora a gente vai performar a nossa request e atrelar a um result, e aí a gente precisa do throwsException aqui em cima, throwsException, belezinha, então agora a gente vai para o them, que é basicamente os expect da vida e temos bastante coisa aqui também, então vamos lá, status.isOk, unexpectedResponse, vamos mudar para response para ficar com o mesmo tamanho da identação aqui, aí vamos começar com o JSONPath, então currentPage equal to expectedPage, deixa eu duplicar já um monte para facilitar, então depois do currentPage a gente tem o pairPage, vamos pôr só o dollar sign aqui nesses caras, então pairPage, expectedPairPage, temos o total, expectedTotal, e agora sim a gente começa a brincar com os itens, então, hasSizeExpectedItemsCount, items, 0, vamos pegar o primeiro, vamos começar, id equal to aGeneral.getId.getValue,

**[05:43]** vou fazer o seguinte, vou deletar os de baixo e duplicar esses aqui de cima, depois do id a gente tem o name, esse aqui é a listagem, então ele tem menos parâmetros, então name, isActive, createdAt, deletedAt, esse de baixo não tem, legal, então isActive, isActive, getCreatedAt, getDeletedAt, show de bola, temos 1, 2, 3, 4, 5, vamos ver se é isso mesmo, aqui, 1, 2, 3, 4, 5, tá o output, beleza, mas não necessariamente no response, o response não tem, e por último vamos verificar também o list, vamos verificar que os parâmetros estão chegando corretamente, então, query, e aí a gente vai começar aqui, objects.equals, expectedPage igual equals query.page, ee, expected, então expectedPerPage igual perPage, expectedDirection, expectedSort, e por último expectedTerms, que é o nosso queridinho Terms, show de bola.

**[07:34]** Então, vamos executar o nosso teste, ele não vai passar, o primeiro passo do CDD, para que na próxima aula a gente implemente de fato o nosso método de listar. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o endpoint de delete de gênero por id](../m14-api-de-genre/f330-m14-a09-implementando-o-endpoint-de-delete-de-genero-por.md) · [Implementando o endpoint de listagem de gênero](../m14-api-de-genre/f330-m14-a11-implementando-o-endpoint-de-listagem-de-genero.md) →
