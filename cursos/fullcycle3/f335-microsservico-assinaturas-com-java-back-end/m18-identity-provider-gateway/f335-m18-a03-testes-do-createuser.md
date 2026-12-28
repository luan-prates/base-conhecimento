---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Identity provider gateway"
aula: 3
titulo: "Testes do createuser"
duracao: "15:09"
status: transcrita
conteudo_id: 13442
video_id: "aa21210b-3b07-433d-a960-11a49e807d13"
temas: []
---

# Testes do createuser

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Identity provider gateway](f335-m18-identity-provider-gateway.md)

← [Implementação do createuser](../m18-identity-provider-gateway/f335-m18-a02-implementacao-do-createuser.md) · [Testes e implementação do addusertogroup](../m18-identity-provider-gateway/f335-m18-a04-testes-e-implementacao-do-addusertogroup.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Então, na última aula a gente fez o nosso, iniciou o nosso KeyCode Client e Provider Client, agora tá na hora de a gente fazer um testezinho pra ele, né? Então vamos lá, extends abstract restClientTest, vamos ver como é que tá o nosso restClientTest o arimoc, objfMapper, beleza, então public void givenValidPatterns, when calls createUser shouldReturnUserId, bacaninha, então given, when, then, pro given a gente precisa basicamente de um user, né?

**[00:54]** newUser aqui, então a gente vai ter um newAccountId, acesse123, var expectedAccountId, expectedAccountId, que é mais o que a gente precisa, deixa eu até colocar aqui na lateral, então a gente precisa da PasswordId, name, e-mail e password, então expectedName, newName, john, dou, var expectedEmail, newEmail, john, arroba, dou, ponto, com, e var expectedPassword igual a 123, então expected, expected, expected, var, user, beleza, aí a gente também tem, vamos ter que injetar aqui o nosso private, que colou, que identityProviderClient, afirmClient, autolighted, aí a gente vai chamar basicamente o nosso disco, a gente createUser, var actualResponse, o response é um userId, então a gente pode acertar

**[02:40]** o que a gente está esperando aqui, expectedUserId, newUserId igual a user123, a gente vai retornar isso aqui, beleza, e aí para fazer isso funcionar, na verdade, a gente precisa dos nossos stubs, então, wiremoc.stubform, vou até importar ele aqui, wiremoc.stubform, basicamente a gente vai ter um post, url, equal to, barra admin, barra realms, barra test, barra users, eu tenho quase certeza que é isso, a gente nem configurou aqui o timeout especial, mas eu acho que é isso, barra realms e teste, boa, ponto, withHeader, autorization, matching, matching não, vamos ver se a gente tem um, withHeader, stringValuePattern,

**[04:23]** empty, deixa a gente verificar isso aqui, um post para esse cara, ponto, willReturn, aResponse, ponto, withResponseBody, que vai ser basicamente, a gente pode criar aqui um JSON, não, na verdade, como este é um caso de sucesso, ele não tem body, ponto, withHeader, location, deixa eu até pegar o mesmo location que tem ali, createUser, que a gente já fez, vamos fazer aqui assim, vamos pegar um real aqui, um relocation, isso aqui, test, e por enquanto é isso, então vamos rodar o nosso teste, e o nosso teste falhou, claro, porque eu esqueci de injetar o private getCountPredentions, SpyBeam, e que a gente precisa no quinto, ponto, do return, token, when, isso aqui, ponto, retrieve,

**[06:33]** e esse cara, expectedAuthorization, beleza, então vamos rodar de novo, ai eu erro no postRequest, endOfReachedByReading, será que é porque aResponse, será que é porque tem que especificar um body aqui? vamos ver, exchange, retrieve, tá bom, tá usando um HTTP2 connection, entendi o problema aqui, a gente vai precisar fazer um pequeno ajuste ali no restClientConfig, porque aqui, a gente precisa especificar pra ele, .client, jdbcClient, ah, ele recebe um HTTPClient, tá vendo, e aqui quando não recebe, ele cria um novo,

**[08:18]** e ai durante o processo de criação, ele acha que em algum momento ele tá pegando um HTTP2, e o AirMock, principalmente, não suporta isso, ponto, newBuilder, ponto, version, version1, ponto, build, vamos fazer o teste, vou dar o nosso teste de novo, opa, agora passou hein, agora passou, response, pa, pa, pa, unexpectedResponse, 202, é porque na verdade eu coloquei errado né, AirResponse, withHeader, ponto, withStatus, 201, que a gente espera né, e ai a gente nem precisa mais disso aqui, então bora lá de novo, e ai vamos ver aqui certinho, 201 created, vamos ver quando solicita de novo aqui, vamos pegar o Unauthorized, o conflito né, na verdade, 409 conflito, e ele volta isso aqui ó, vamos fazer esse teste então, assertUser23, tá perfeito, isso realmente já é o esperado, agora vamos fazer aqui o do conflito, givenUserWithConflict,

**[10:09]** vai o ponto é o seguinte, agora ele vai retornar o IfBody, vai retornar esse cara, e não vai ter esse carinha aqui, aqui vai ser 409, aqui é a mesma coisa né, esse identificador aqui ó, na verdade tem que ser esse aqui, vamos só copiar e usar o mesmo valor autêntico ali, aqui 409, então aqui a gente vai esperar um domain exception na verdade, então assertRole, assertDomainException, vou tentar fazer isso aqui, actualError.getErrors.first.message, e ai vai ser, na verdade a gente está tratando né, então vamos lá, o que a gente está colocando de message, invalidUserName, então expectedError, e ai a gente pode tirar esse userId, porque a gente não espera o userId algum, beleza, então vamos lá, vamos rodar os dois,

**[11:54]** porque agora os dois devem passar né, o primeiro e o de baixo, bom, um passou, que é o do valid, e esse aqui não passou, vamos ver só o porquê, expected, mas retornou vazio, matched, 409, ele deu o match do 409, só que, tá bom, peraí ó, estou contente com isso aqui, beleza, agora vai, ai agora passou, show de bola, e ai, aqui no de cima a gente consegue fazer várias verificações, tanto aqui quanto lá embaixo, então aqui por exemplo, a gente consegue verificar, postRequested, o rel="true", o mesmo esquema aqui ó, agora não lembro quantos, quantos, ah, o count antes, e ai aqui a gente consegue colocar mais coisas né,

**[13:38]** então, ifRequestBodyContentPattern="json", e qual o JSON que a gente espera né, então, vamos criar o JSON aqui, que é, na verdade, vamos pegar isso aqui ó, só que a gente está passando basicamente, json.username, isso aqui, tanto username quanto email, verifyEnabledTrue, esse aqui não, accountId, acess123 e o password123, accountId123, password123, temporary false, vamos rodar pra ver se ele vai dar o match certinho nesse JSON, e ó, passou né, então a gente está verificando aqui de fato, ainda os valores corretos, e depois ali a gente verificou o conflito, e é isso né, já estamos muito bem testado ai, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementação do createuser](../m18-identity-provider-gateway/f335-m18-a02-implementacao-do-createuser.md) · [Testes e implementação do addusertogroup](../m18-identity-provider-gateway/f335-m18-a04-testes-e-implementacao-do-addusertogroup.md) →
