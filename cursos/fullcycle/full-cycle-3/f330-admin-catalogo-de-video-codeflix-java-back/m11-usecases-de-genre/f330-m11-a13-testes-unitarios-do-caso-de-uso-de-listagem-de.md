---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 13
titulo: "Testes unitários do caso de uso de listagem de genre"
duracao: "12:28"
status: transcrita
conteudo_id: 8712
video_id: "3e7281e9-16f1-4df8-aa2c-8f01a6399863"
temas: []
---

# Testes unitários do caso de uso de listagem de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Implementando o caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a12-implementando-o-caso-de-uso-de-get-de-genre-por-id.md) · [Implementando o caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a14-implementando-o-caso-de-uso-de-listagem-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar o TDD, os testes unitários, do nosso find all, da listagem de gênero com parâmetros. Então, vamos lá. A gente está trabalhando ainda aqui na parte de application, que é a camada onde tem a application business rules, o enterprise é o domain. Vamos expandir aqui o teste java-genre-retrieve, e agora a gente vai ter um novo package aqui. É o list embaixo de retrieve, não de get. Aí a gente vai ter o nosso querido list-gn-genre-use-case-test. Vamos lá, vou colar isso aqui pra gente focar no centro da tela. A gente já sabe que agora a gente tem o nosso querido use-case-test. Ele nos pede getmox, então é uma maneira de a gente nunca mais esquecer o reset. Private-default, e aí eu vou até copiar isso aqui pra facilitar. Então, private-default use-case, use-case, esse card vai ter o injectmox, e aí a gente vai mocar o genregateway, legal, moque nele.

**[01:36]** Aqui a gente vai retornar, list-off, e por hora o genregateway apenas. Bom, vamos lá, a gente já pode começar a criar os nossos testes aqui, arroba-teste, public void, given a valid query, when calls list-genre, should return genres. Legal, então o que a gente vai fazer aqui? Como esse é um teste cenário feliz, a gente começa criando os nossos gêneros. Então, genr.ename, ação, e ativo o true.

**[02:33]** Vamos criar mais um aqui, então genr.aventura, beleza, e aí a gente coloca esse cara pra uma variável, genres, e dentro do código, show de bola. Agora a gente vai pros expected da páginação, então final var expectedPage igual a 0, expectedPerPage igual a 10, expectedTerms, vamos colocar aqui, como se tivesse filtrado pela palavra a, expectedSort createdAt, e o expectedDirection, de ascendente. Legal, então agora a gente tem que montar a nossa query, então a gente até já tem aqui o nosso querido pojo, o nosso objeto, que é searchQuery, legal, e aí ele recebe como parâmetro expectedPage, expectedPerPage, expectedTerms, expectedSort, expectedDirection, legal, show de bola, final var aQuery, legal, claríssimo.

**[04:10]** Agora, bom, agora a gente tem que criar o que a gente espera de retorno pra dar match também com o restante do expected, então a gente vai criar aqui em cima, final var expectedPagination, que é igual a newPagination de, vamos colocar aqui, quebrar uma linha pra facilitar, expectedPage, que é o currentPage, expectedPerPage, aí vai ter generous.size, que seria o equivalente ao total, e seria os próprios gêneros. Beleza, show de bola. Esse cara, expectedTotal, ele na verdade, pode vir aqui no lugar do generous.size, né, pra dizer um pouco mais sobre. Legal, show de bola.

**[05:16]** Agora, a gente vai fazer o seguinte, a gente vai criar aqui a chamada por useCase, então vamos pôr aqui given, when, useCase.execute, passando aí, query, final var actualOutput, legal, e aí a gente, agora a gente começa a fazer os assertions, então, then, assertions.assert="actualExpectedPage", actualOutput.currentPage, legal, vamos lá, expected, vamos só ver aqui o que o pagination retorna mesmo, currentPage, perPage, totalItems. Então, expectedPerPage igual a perPage, expectedTotal igual a totalItems.

**[06:42]** E por último, expected, tá, por último a gente vai ter que fazer aqui o seguinte, ou a gente compara essa lista aqui, né, de gêneros com esse cara, e formata esse cara, né, porque o pagination não vai ser retornado com gênero, ele vai ser retornado com gênero output, né, então, ou a gente converte este gênero pra output e compara, ou simplesmente a gente pode já criar aqui, ó, um outro cara chamado expectedGêneros, ou items, né, e aí vai ser gêneros.string.mapGêneroListOutput, dois pontos, dois pontos from, e aí toList, né, legal.

**[07:47]** Então esses são os itens de verdade que serão retornados aqui, e aí esses são os itens que a gente pode fazer a comparação aqui. Ficou de bora. Então, com tudo isso pronto, a gente precisa simplesmente fazer a comparaçãozinha, que é o seguinte, vamos mocar, moquito.when gênero.findAll com N, then return expectedGêneros.

**[08:33]** Vamos só ver o que ele retorna. Ah, ele já retorna um pagination, né, havíamos esquecido. Então é o seguinte, a gente vai retornar primeiro um pagination aqui com os gêneros, legal, e esse aqui a gente continua usando pra comparar aqui embaixo. Show de bola. Beleza, então já temos o nosso moque, agora a gente tem que só verificar o nosso moque, né, então moquito.verify.generalGateway.times1.findAll, e a gente até pode colocar um eqSearchQuery, né, eqEquery, legal.

**[09:22]** Bom, vamos rodar o nosso teste, ele não vai passar. Porque a gente ainda não tem as implementações, e a gente até pode aproveitar e já fazer os outros testes, né, que são mais simplesinhos, então vamos copiar e colar esse testezinho aqui, ó, colar aqui embaixo, e aí, given a valid query, and call this to general and result isEmpty, should return general, então esse cenário aqui é como se não tivesse nada no banco, general, não temos nada, então expectedItems vai ser justamente uma lista vazia, né, então list.off de generalListOutput, que ainda não existe, expectedPagination, beleza, ele vai retornar uma lista vazia, expectedTotal vai vir zero, e times1, beleza, então esse aqui agora é o resultado com uma lista vazia, vamos rodar todos os testes, quebrando ainda, obviamente, agora a gente vai fazer o último teste, que é simulando uma exception no Gateway, na hora de chamar a listagem, então, por causa da exception, a gente não vai precisar desse cara aqui, ou melhor, não vamos precisar desse cara, isso aqui a gente vai usar, o total também não vamos precisar, esses caras também não vamos precisar,

**[11:14]** aqui vai ser thenThrowNewIllegalStateException, é uma exception qualquer, então, GatewayError, e aí a gente pode criar os dois caras aqui, que é o expectedErrorMessage, e até lançar a exception com esse cara, e é isso, então, na hora de chamar aqui o nosso output, ele vai resultar numa exception, então a gente precisa do assertThrowsIllegalStateException, e passa a lambda com a execução, o output vai ser um IllegalStateException, então, expectedErrorMessage igual esse cara.getMessage, e o resto a gente, a gente simplesmente remove e deixa o nosso output do Gateway aqui, bom, eu vou executar todos os testes novamente, mas por parte do TDD, os testes estão quebrados, e na próxima aula a gente implementa, de fato, essas classes e faz o teste passar, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a12-implementando-o-caso-de-uso-de-get-de-genre-por-id.md) · [Implementando o caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a14-implementando-o-caso-de-uso-de-listagem-de-genre.md) →
