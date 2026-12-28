---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 4
titulo: "Testes integrados do endpoint de get de gênero por id"
duracao: "09:12"
status: transcrita
conteudo_id: 8868
video_id: "701e9837-3c65-4559-8def-5e164ed9c7f6"
temas: []
---

# Testes integrados do endpoint de get de gênero por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Implementando o endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a03-implementando-o-endpoint-de-criacao-de-genero.md) · [Implementando o endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a05-implementando-o-endpoint-de-get-de-genero-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TDD, o teste integrado do GetById da API de Genre. Então, bora lá. Eu já estou aqui com a minha Genre API teste aberta. Então, eu vou lá até a parte de baixo do arquivo e vamos criar um novo testezinho aqui, que vai ser o GivenAValidId. When calls GetGenreById should return Genre. Show de bola. Então, ele é o testezinho aqui. Bacana. Given. When. Then. Show de bola.

**[00:50]** Então, vamos lá. FinalVarExpectedName. Ação. FinalVarExpectedCategories. Então, vai ser a lista de categorias aqui. Vamos criar duas categorias. Legal. FinalVarExpectedIsActive. Então, como true. Show de bola. Agora, a gente vai mocar um novo gênero pra usar como um cara pra criar o output. Então, Genre.NewGenreExpectedNameExpectedIsActive.AddCategories. Legal. Só faltou colocar como categoria id aqui.

**[01:53]** Então, vamos fazer o seguinte. String.Map.CategoryId. 2 pontos. 2 pontos from. 2 pontos to list. Show de bola. Vamos só quebrar uma linha aqui pra ficar melhor pra enxergar. A gente até pode quebrar duas aqui. Beleza. Então, temos o nosso gênero com as categorias criadas. FinalVarAgenre. Legal. Então, agora a gente vai mocar o output e também o id. Então, FinalVarExpectedId igual a Agenre.GetId.GetValue.

**[02:47]** E, por fim, o Mock do Mockito. Opa, a gente não colocou aqui a interface. Então, vamos criar. Private.GetGenreById.Mockbin.GetGenreById.ExecuteAnyThenReturnGenreOutput.FromAgenre. Show de bola. Simples assim. E aí, no nosso querido WHAM. Então, vamos começar a fazer a request. Então, Get.Generous.ExpectedId.AcceptMediaType.ApplicationJson. ContentType.MediaType.ApplicationJson.

**[03:52]** Legal. Então, FinalVarArequest. Agora, vamos performar a requisição. Então, FinalVarResponse igual a Dis.MVC.PerformArequest. Vamos colocar aqui o Trolls. TrollsException. Esse cara, nem vou colocar o do print, pra vocês verem como ele é opcional. E a gente vai começar aqui a colocar os Expect. Então, Status is OK. ExpectHeader.String.ContentType.MediaType.ApplicationJsonValley. E agora, os vários JsonPaths. Então, JsonPath.Id.EqualToExpectId.

**[04:58]** Vamos, 1, 2, 3, 4, 5, 6. Acho que isso aqui já dá. Então, Name.ExpectedName.Categories.ExpectedCategories.IsActive. Ah, é CategoriesId aqui, tá? Pra ficar igual ao do Get. Opa, cadê? É isso mesmo, CategoriesId. ExpectEdge. Beleza. Agora, o CreatedEdge. O UpdatedEdge. E o DeletedEdge. Show de bola.

**[05:46]** Então, Agenera.GetCreatedEdge.ToString. Agenera.GetUpdatedEdge.ToString. E Agenera.GetDeletedEdge.ToString. E pro Deleted funcionar, a gente precisa criar como ativo falso. Só pra garantir que está acertando o DeletedEdge corretamente, a gente vai criar isso aqui como falso. Show de bola. Agora, o último passo é verificar. Verify.GetById.ExecuteExpectedId.

**[06:32]** Então, a gente vai verificar que ele só executou apenas uma vez. Opa. E com o ExpectEdge. Bacana. Então, vamos rodar esse nosso teste. Ele vai falhar também porque ele não está criado. E aí, agora a gente vai duplicar esse cara pra criar o outro teste que é o com o ID Invalid. Então, GivenAnInvalidId, when callsGanttCurrent should return NotFound. Agora a gente vai fazer o cenáriozinho NotFound. Esse aqui é mais simples. Então, ExpectedErrorMessage. GeneraWithId123 was not found.

**[07:28]** Esse aqui não tem. ExpectedId. GeneraId. From123. Isso aqui a gente nem precisa criar. Aqui. GetById. Beleza. Então, esse cara aqui vai ser Troll. New NotFoundException. WithError. NewError. Opa. Na verdade. WithGeneral.Class. E ExpectedId. Show de bola.

**[08:16]** PerformarRequest. Aqui vai ser IsNotFound. ContentType. Ok. E aí agora os erros. Vamos mudar isso aqui. Vai ser Message. ExpectedErrorMessage. Show de bola. E aqui por último GetValue. Então a gente acerta de que pelo menos ele chamou o caso de uso com esse valor. Bacana. Vamos executar aqui o nosso teste então. Ele também deve quebrar. Provavelmente ele vai retornar 200 porque não tem implementação. Beleza. 200. Como eu previ. Então é isso. Esses foram os testes do GetById. Na próxima aula a gente vai implementar de fato o GetById. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de criação de gênero](../m14-api-de-genre/f330-m14-a03-implementando-o-endpoint-de-criacao-de-genero.md) · [Implementando o endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a05-implementando-o-endpoint-de-get-de-genero-por-id.md) →
