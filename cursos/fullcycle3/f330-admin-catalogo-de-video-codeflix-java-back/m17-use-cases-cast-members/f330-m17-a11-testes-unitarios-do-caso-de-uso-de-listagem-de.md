---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 11
titulo: "Testes unitários do caso de uso de listagem de castmembers"
duracao: "10:22"
status: transcrita
conteudo_id: 9047
video_id: "5266d35b-2691-4311-a796-a806f0169ffe"
temas: []
---

# Testes unitários do caso de uso de listagem de castmembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Implementando o caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a10-implementando-o-caso-de-uso-de-get-de-castmember.md) · [Implementando o caso de uso de listagem de castmembers](../m17-use-cases-cast-members/f330-m17-a12-implementando-o-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje vamos começar com o teste unitário do nosso novo e último caso de uso de Cast Member, que é o de listar o Cast Member. Então, bora lá. Eu vou aqui na parte de testes, a gente tem aqui o nosso retrieve com o get, eu vou criar um pacote novo aqui, só que na raiz, no retrieve e não no get, chamado list. Aqui, então, será listCastMembersUseCaseTest, com o S aqui, então listCastMembersUseCaseTest, bacana.

**[00:45]** Esse cara estende o useCaseTest, ele tem o getMogs aqui, deixa eu colapsar pra gente focar no centro da tela. Então, private default listCastMembersUseCase, esse aqui é o nosso caso de uso target, injectMogs, e aí vamos precisar do nosso Cast Member Gateway com o moquizinho aqui. E aí vamos retornar aqui, então, list.offCastMemberGateway, bacana. Vamos lá, então, criar o nosso primeiro cenáriozinho de teste aqui, o cenáriozinho mais feliz, receitinha de bolo, public void t, e anota como um teste.

**[01:41]** Então vamos lá, given a valid query, when calls listCastMembers should return all, beleza. Então, pra gente não esquecer, given, when, them, e agora vamos começar aqui com o que esperamos do nosso testezinho. Então primeiro vamos mocar os membros já que teoricamente estariam previamente criados, então list.offCastMember.newMember, e aí vamos usar o fixture também, por que não? Então fixture.type aqui, vamos gerar mais uma instância, beleza, e assinalar para uma variável, então finalMembers, legal.

**[02:40]** Agora, vamos para os expected da vida, então final, var, expectedPage, expectedPerPage, que são 10, expectedTerms, que é uma string vazia. Ou então, na verdade a gente pode até colocar alguma coisa, então sei lá, vamos colocar algo, expectedSort, que é o padrãozinho, createdAt, e o direction, que vai ser ask. Além disso, a gente vai ter um outro cara que é o expectedTotal, o total que no caso serão 2.

**[03:27]** Beleza, bom, agora vamos converter estes membros aqui para o output de verdade, que é o querido castMember, list, output, from, e aí toList aqui. Então final, var, expectedItems, a gente espera que estes itens sejam retornados. Como a gente ainda não fez a implementação, estamos apenas no TDD, então este cara, obviamente, não existe. Beleza, então agora moquito.en, então deixa eu importar estaticamente já este cara, castMember.findAll, com qualquer parâmetro, then return expectedPagination, e a gente vai retornar os itens paginados e fotocriados aqui agora.

**[04:31]** Final var, expectedPagination igual a newPagination, expectedPage, expectedPerPage, expectedTotal e expectedItems. Legal, então já estamos quase lá. Agora o último passo é de fato gerar a nossa query, então a query igual a newQuerySearchQuery, expectedPage, expectedPerPage, expectedTerms, expectedSearch, expectedDirection, deixa eu quebrar uma linha aqui para ficar tudo bonitinho. Beleza, então when useCase.execute a query, final var actualOutput, legal.

**[05:31]** Agora vamos para os nossos assertions, então assertions.assert="expectedPage == actualOutput.page"; assert="expectedPerPage == perPage"; assert="expectedPerPage == currentPage"; assert="expectedTotal == actualOutput.total"; assert="expectedItems == actual.items"; bacana, e por último apenas o verify, que foi chamado uma única vez, o findAll com os AQuery, com um parâmetro igual a esse AQuery aqui, porque daí aqui ele já vai fazer o match dos outros caras, então aqui recebeu corretamente o sort e o direction e o terms também, porque eles não voltam aqui.

**[06:36]** Legal, então esse foi o cenário feliz com valores, agora vamos para um outro cenário feliz, mas que é um teste onde retorna vazio. Então, given a valid query, when calls listCastMembers and isEmpty should return. Beleza, aqui vai ser uma lista vazia, então aqui sede uma lista vazia de membros, expectedItem na real vai ser uma lista, listOf isso aqui, beleza.

**[07:28]** Pagination, ele obviamente ainda não existe, porque ele não sabe inferir, mas ele vai inferir o tipo corretamente aqui, beleza. Quando vier expectedPagination, findAll, execute, totalItems, o total é zero, hyperpage, ok, ok, ok, esse cara aqui a gente nem precisa. Então, show de bola. E por último, vamos fazer aquele testezinho que é o testezinho do gateway lançando alguma exception, uma exception genérica.

**[08:15]** Então, given a valid query, when calls listCastMembers and gateway throws random exception should return exception. Então, aqui basicamente a gente não precisa disso, disso, disso. Item está aqui no when findsAll, ele na verdade vai ser o thenThrow, new IllegalStateException, gatewayError. A search query, então assertions.assertThrows, IllegalStateExceptions.class, e aqui a implementação, actualException, aí, cadê, expectedErrorMessage, actualException.getMessage, e esse cara na verdade é findAllValidExpectedErrorMessage, é isso aqui.

**[09:39]** Beleza, a gente até deve utilizá-lo aqui. Bacana, pagination não existe mais, item não existe mais, isso aqui tudo não existe mais, e o findAll corretamente existe. Porque a gente vai verificar, né, se a query foi passada devidamente. Então, beleza, é isso, fizemos aqui todos os nossos testezinhos, ele vai estar quebrando por um problema de compilação, e na próxima aula vamos fazer a implementação de fato. Então, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a10-implementando-o-caso-de-uso-de-get-de-castmember.md) · [Implementando o caso de uso de listagem de castmembers](../m17-use-cases-cast-members/f330-m17-a12-implementando-o-caso-de-uso-de-listagem-de.md) →
