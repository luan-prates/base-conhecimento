---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 9
titulo: "Testes unitários do caso de uso de delete de genre por id"
duracao: "06:01"
status: transcrita
conteudo_id: 8708
video_id: "2b56e4cb-ef8e-42f1-a0f0-1bf3a3f6cf7b"
temas: []
---

# Testes unitários do caso de uso de delete de genre por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Criando classe base de testes usecasetest](../m11-usecases-de-genre/f330-m11-a08-criando-classe-base-de-testes-usecasetest.md) · [Implementando o caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a10-implementando-o-caso-de-uso-de-delete-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TDD, né, vamos começar pelos testes do nosso caso de uso de deleção de gênero. Então vamos lá, vamos no packagezinho de gênero aqui, vamos criar um novo package chamado delete, né, pra ficar no mesmo padrão que o da categoria. Agora a gente vai criar aqui o delete-genera-use-case-test. Bacana. Como a gente criou na aula anterior, a nossa classe base, a gente vai então stents-use-case-test, vamos implementar o nosso métodozinho aqui, que por hora ele vai retornar uma lista vazia, porque a gente ainda não tem, né, a gente vai colocar agora aqui.

**[00:48]** Então vamos lá, private, default, delete-genera-use-case, né, então esse é o use-case-target que a gente vai testar. Quem que a gente vai precisar de dependência? General Gateway, dessa vez apenas, a gente apenas vai precisar do General Gateway aqui, ou a gente pode passar pro GetMox também. Legal, então vamos lá. Primeiro métodozinho aqui que a gente vai fazer de teste, né, então teste. Given a valid genera ID, when calls delete-genera should be OK.

**[01:44]** Should be OK, né, ou então should delete-genera. Legal. Então vamos lá, given, quem que a gente vai ter aqui de given? Vamos instanciar um novo gênero, né, então ação ativo pro finalvar-a-genera. Legal. Agora desse cara a gente tem o getID, então finalvar-expectedID. Legal, então agora a gente vai fazer simplesmente o do-nothing, moquita, né, a parte do moque, do-nothing, when, general-gateway, delete-by-ID, e aqui a gente já pode colocar o expectedID aqui mesmo, como essa aqui não vai ser tanta coisa, a gente pode deixar daqui direto.

**[02:51]** Então não faça nada ao receber esse cara, não, só pra manter a consistência vamos colocar um N aqui, tá, então não faça nada nunca. When, então agora sim, when, useCase.executeExpectedID.getValue, e a gente até pode colocar aqui um assertions, assertDoesNotThrow, então garante que não vai lançar nenhuma exceção aqui, e agora vem o when, moquito.verifyGeneralGatewayTimes1, delete-by-ID, e o expectedID aqui a gente vai verificar esse cara.

**[03:39]** Legal, então como esse teste é muito simples, já vamos fazer todos os cenários aqui, então vamos pôr mais um aqui, given, and, invalid, generalID, given, causeElite, shouldBe, ok, então não existe o gênero, aqui a gente vai colocar, melhor, aqui a gente nem precisa ter um gen, vamos pôr aqui generalID, 1, 2, 3, beleza, ele vai executar esse cara, times1, e ok, simplesmente não vai ter moque algum, não vai fazer nada, então beleza. Agora o último cenáriozinho de teste, é só para garantir, então, given, a, valid, when, causeElite, general, and, gateway, throws, unexpected, error, should, receive, exception, legal, então a gente vai mocar aqui, doThrow, new, illegalStateException, então uma exception qualquer aqui, e a gente já até pode usar o moquezinho aqui para parecer que é um cenário real, mas é claro que não faz tanta diferença na prática, beleza, mas a gente espera que ele tenha chamado uma única vez recebendo o expectedID aqui.

**[05:29]** Vou até quebrar uma linha aqui, legal, então é isso, vamos executar todos os testes aqui da nossa classe, ele vai quebrar, porque a gente ainda não tem implementação, e na próxima aula a gente vai fazer a implementação juntos. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando classe base de testes usecasetest](../m11-usecases-de-genre/f330-m11-a08-criando-classe-base-de-testes-usecasetest.md) · [Implementando o caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a10-implementando-o-caso-de-uso-de-delete-de-genre.md) →
