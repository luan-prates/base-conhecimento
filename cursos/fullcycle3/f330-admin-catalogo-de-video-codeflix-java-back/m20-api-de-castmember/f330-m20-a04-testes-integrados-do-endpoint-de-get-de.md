---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 4
titulo: "Testes integrados do endpoint de get de castmember por id"
duracao: "08:25"
status: transcrita
conteudo_id: 9273
video_id: "271ff749-f9e3-4b0c-9526-23bdcec4ce70"
temas: []
---

# Testes integrados do endpoint de get de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Implementando o endpoint de criação de castmember e corrigindo as sealed classes](../m20-api-de-castmember/f330-m20-a03-implementando-o-endpoint-de-criacao-de-castmember.md) · [Implementando o endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a05-implementando-o-endpoint-de-get-de-castmember-por.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje nós vamos fazer o teste integrado, o TDD, do GetById, aqui dos testes de Cast Member API. Então, bora lá, vamos scrollar lá pra baixo do arquivo e aqui a gente vai criar um novo teste. Vamos começar com aquela receitinha de bolo, public void t, vou colocar a notation aqui, e agora vamos lá, given a valid id when calls get by id should return it.

**[00:58]** Então, receitinha aqui, given when then, bacana. Agora, vamos lá, final var expectedName igual a fixture.name, expectedTypes igual a fixture.castMember.types, bacana. Como é um get por id, a gente vai precisar de já criar o nosso castmember.newMember, passando o expectedName, passando o expectedType, final var aMember, bacana.

**[01:53]** Vamos afinalar o id do membro, final var anId.getValue. Beleza, já temos o membro, já temos o id, agora a gente pode ir pro mock. Então, a gente vai ter que mockar aqui a chamada pro getCastMemberById, executeNThenReturnCastMemberOutput. Beleza, então já estamos mockando aqui, quando bater aqui nesse cara ele vai sempre retornar esse valor.

**[02:39]** Agora vamos criar a request, então mock.mvc.requestBuilders.castMembers.id, vamos colocar aqui expectedId, substituir a variável por este nome pra ficar mais claro do que é. AcceptedMediaType.application.json e é isso, final var aRequest. Agora, vamos performar a request, então perform aRequest, final var aResponse, performar a request e colocar o resultado dela, aResponse, dentro de uma variável.

**[03:40]** A gente precisa falar que o nosso método lança uma exception, e aí com a resposta sim que a gente vai trabalhar os expected. Então vamos esperar que retorne ok, o statusCode200, vamos esperar que tenha um header que é do tipo string chamado contentType, Opa, aqui vai ser MediaType.application.jsonValue, beleza, and expectedJsonPath, então quando for pra, o caminho do jsonId vai ser equalToExpectedId E aí a gente vai ter pra name, pra type, pra createdAt e pra updatedAt.

**[05:02]** GameMember.getUpdatedAt.toString, bacana, e pra finalizar, o verify, de que o nosso getCastMemoryById passou uma única vez com o id="expectedString", bacana. Bom, esse aqui foi o teste caminho feliz, agora a gente tem que fazer o teste caminho infeliz. Exists should return not found, bacana.

**[06:03]** Então agora o caminho feliz é onde vai retornar uma mensagem de erro. Então aqui o expectedName, esses caras a gente nem precisa, expectedErrorMessage, que vai ser castMemberWithId123 was not found, beleza. Vamos gerar um gênero, um castMemberId.from123, então um id aleatório, vamos tirar isso aqui. CastMember, pá pá pá, a gente vai retornar uma exception, not found, exception.with, castMember.class e o expectedId aqui, beleza.

**[07:07]** Aqui o em ficou com espaço, deixa eu tirar esse espaço aqui. Bom, então já estamos retornando not found exception, vamos fazer aqui, agora aqui, isNotFoundException, contestApplication.json, ok, e aí a mensagem aqui, message="expectedErrorMessage", e o resto a gente sai fora. E aqui a gente espera que ele também só tenha batido uma única vez com esse cara. Bom, provavelmente esse aqui do not found, ele não vai passar porque ele não vai bater no verify, e esse aqui também não vai passar porque ele nem tem a rota, então ele já vai falhar antes. Mas, beleza, então os nossos dois métodos já falharam aqui, justamente porque ele nem tem a rota, então deixa eu só verificar aqui se bateu antes, é perfeito, então é isso mesmo.

**[08:21]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o endpoint de criação de castmember e corrigindo as sealed classes](../m20-api-de-castmember/f330-m20-a03-implementando-o-endpoint-de-criacao-de-castmember.md) · [Implementando o endpoint de get de castmember por id](../m20-api-de-castmember/f330-m20-a05-implementando-o-endpoint-de-get-de-castmember-por.md) →
