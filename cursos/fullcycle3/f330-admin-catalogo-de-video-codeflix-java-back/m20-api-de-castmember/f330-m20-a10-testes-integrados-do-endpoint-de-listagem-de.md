---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 10
titulo: "Testes integrados do endpoint de listagem de castmember"
duracao: "09:17"
status: transcrita
conteudo_id: 9279
video_id: "fea9f97f-3672-496a-9fc8-2c845736017f"
temas: []
---

# Testes integrados do endpoint de listagem de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Implementando o endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a09-implementando-o-endpoint-de-delete-de-castmember.md) · [Implementando o endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a11-implementando-o-endpoint-de-listagem-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste integrado, o TDD do último método que é o de listar um Cast Member. Então, bora lá para os testes. Então, vamos abrir aqui os nossos testes infrastructure.api.castMember.api.test. Vamos criar um método novo aqui, então, arroba test public void given valid params when call list castMembers should return it. Legal. Então, esse aqui é o primeiro teste e aí a gente vai declarar já, a gente vai fazer o outro teste também, que é o seguinte given empty params when call list members should use default and return it.

**[01:12]** Então, é basicamente fazer um teste para os parâmetros do default, que a gente vai declarar lá nos nossos request parameters, nos default values. Então, bacana. Vamos começar aqui com o primeiro. Então, given when then. E, bom, nem preciso escrever pra baixo porque depois eu vou copiar a grande maioria do corpo desse método aqui. Então, vamos começar criando o nosso newCastMember do domenio. NewCastMember.fixture.name.fixture.castMember.type e esse aqui é o nosso aMember. Legal. Então, final var expectedPage, expectedPerPage, vou colocar 10 aqui, expectedSort, que vai ser name, expectedDirection, ask e expectedTerms, vamos citar por alg. Beleza. Além disso, na verdade, esse cara aqui, vamos colocar uns dados customizados. Então, vamos colocar aqui, expectedPerPage, sei lá, 20, alg, type e desk. Beleza. Agora, vamos colocar aqui final var expectedItemsCount igual a 1 e final var expectedTotal igual a 1 também.

**[03:02]** List.off.castMember.listOutput.from aMember e esse aqui vai ser o final var expectedItems. Vamos só devolver um carinha só. Show de bola. When list.castMember.useCase.execute.com N dentro, then return newPagination com expectedPage, expectedPerPage, expectedTotal e expectedItems. Show de bola. Agora, vamos lá para request, de fato. Então, get, quando for um get para a barra, castMembers e os parameters, então, page, expectedPage, perPage, esses caras, como eles são inteiros, preciso de um valueof aqui, string.valueof, perPage, isso aqui é perPage. Beleza.

**[04:21]** Agora, a gente pode tirar esses caras, expectedTerms, na verdade é search. Beleza. Então, tem também o sort e tem também o dir, dir de direction e o accept aqui. Beleza. Então, expectedSort, expectedDirection. E essa é a nossa request, finalVarARequest. Agora, como a gente já conhece, então, finalVarResponse igual a dismvc.performARequest. Esse cara lança uma exception e a gente pode propagar a exception.

**[05:09]** Beleza. Agora, aqui, response.andExpectedStatus is ok, andExpectedJsonPath, vamos começar agora a acertar as propriedades. Então, currentPage equal to expectedPage. Beleza. Duplicar essa linha, vamos duplicar ela várias vezes, porque a gente vai modificando. Então, currentPage, agora é o perPage, expectedPerPage, total, expectedTotal, items, expectedItems, e aí dos itens, na verdade, expectedItems, vamos fazer o seguinte, resizeExpectedItemsCount, e agora sim a gente vai pegar o primeiro item, zero, e fazer um assert nas propriedades dele. Então, id equal to amember.getId.getValue.

**[06:41]** Deixa eu deletar essa linha e duplicar três vezes essa aqui, porque daí vai ser uma pro name, uma pro type, e createdAt. Bacana. Então, name, getName, simples, type, getType.name, e o getCreatedAt.toString. Foi de bola. Agora, pra último, a gente vai verificar de que o ListCastMemberUid foi chamado uma única vez com o argumento que a gente vai verificar aqui agora.

**[07:41]** expectedPerPage, beleza. Então, vamos garantir que foi a página certa, ou seja, fez o bind correto dos parâmetros da request. expectedPerPage, expectedTerms, expectedSort, e por último, expectedDirection. Bacana, show de bola. Antes de rodar, vamos copiar esse cara e colocar aqui pra baixo. Agora, a ideia é a seguinte, a gente testar os parâmetros default. Então, expectedPage 1, ou melhor, 0, que é o padrão, 10, Terms, vazio, Sort, Name, e Ask. Vai retornar esses mesmos itens, aqui a gente não vai passar parâmetro nenhum.

**[08:43]** troux, beleza, beleza, beleza, beleza, beleza, beleza. Ou seja, a ideia é não passar parâmetro nenhum e a gente verificar que os parâmetros default foram utilizados com sucesso. Agora sim, a gente pode rodar os nossos testes pra ver eles quebrando e depois corrigi-los. Excelente. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o endpoint de delete de castmember por id](../m20-api-de-castmember/f330-m20-a09-implementando-o-endpoint-de-delete-de-castmember.md) · [Implementando o endpoint de listagem de castmember](../m20-api-de-castmember/f330-m20-a11-implementando-o-endpoint-de-listagem-de-castmember.md) →
