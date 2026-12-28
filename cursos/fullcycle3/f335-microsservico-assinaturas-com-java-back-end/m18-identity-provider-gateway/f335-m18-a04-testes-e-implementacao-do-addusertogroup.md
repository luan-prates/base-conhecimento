---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Identity provider gateway"
aula: 4
titulo: "Testes e implementação do addusertogroup"
duracao: "14:51"
status: transcrita
conteudo_id: 13443
video_id: "49c8c16e-70ea-4db6-8e4c-1a135443a90f"
temas: []
---

# Testes e implementação do addusertogroup

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Identity provider gateway](f335-m18-identity-provider-gateway.md)

← [Testes do createuser](../m18-identity-provider-gateway/f335-m18-a03-testes-do-createuser.md) · [Testes e implementação do removeuserfromgroup](../m18-identity-provider-gateway/f335-m18-a05-testes-e-implementacao-do-removeuserfromgroup.md) →

## Transcrição

**[00:00]** Olá pessoal, dando continuidade aqui então, a gente agora precisa fazer o add to group e o remove from group Então vamos lá no nosso Keycloak Identity Provider, e aí vamos fazer aqui o add e o remove Então bora lá, o add ele é bastante simples, então vamos fazer muito parecido com o que a gente fez aqui O que a gente fez aqui é fazer esse destructuring aqui, a gente vai ter o unid.value e o group, então user id Bom, se bem que a gente nem precisa disso né, porque ele nem é tão grande assim Então, adding user to group, e aí vamos ter o user id e vamos ter o group id O id tá meio ruim né, vamos colocar aqui o user id e o group id A gente vai ter basicamente a mesma coisa que a gente tem aqui né, muito parecido, a gente vai só reduzir um pouco o escopo dele Então aqui ele é, na verdade a gente tem um put, aqui a gente pode usar o admin e só somar basicamente um restante de rota que é add user to group

**[01:58]** Admin, Helm, Users, é esse restante aqui que a gente precisa, tá vendo E aí a gente vai somar o user id.value e o group id.value Accept, não precisamos desse accept, não precisamos do content type, vamos passar autorization, não tem body E é basicamente isso, e aí a gente espera que a resposta seja .getStatusCode.is200, qualquer 200 já nos satisfaz E se não for 200, a gente vai lançar uma exception E aí no final a gente só vai logar, não temos retorno, também não temos conflict aqui, não temos esse tipo de tratativa, não precisa Vamos deixar assim mesmo E aí, então, user added to group Vamos tirar essa quebra de linha também E aí, vamos colocar aqui, user added to group E aí a mesma coisa aqui, a gente vai colocar erroResponseObservedFromKeyCloak

**[03:40]** E aí a gente vai ter aqui só basicamente o user id, e aqui a gente tem também o user id.value, e aí é o que veio de resposta Bom, acho que é basicamente isso, e aí vamos lá no KeyCloakIdentProviderTest, então, e vamos copiar aqui esse teste E vamos colocar aqui Então, we have basically the token here, the user id, and this here we don't have, we only have the group id here GG123 Beleza, não temos isso aqui stub for, vai ser um stub para put, users, test users, aí vem o id Então, é mais expectedUserId.value, mais, barra, groups, barra, mais expectedGroup.value

**[05:29]** E aí vai responder com um status 200, agora não lembro qual é o status, vamos verificar já já Então, status 200 e não tem header, é só isso mesmo Add user to group, user id, group id, não tem response, que foi, e aí também não temos isso aqui Basicamente é só verificar que foi feito o postrequest aqui para barra users, barra esse id, barra groups, barra isso aqui Então, vamos rodar aqui o nosso teste, e enquanto a gente roda o nosso teste, deixa eu fazer o get, fazer essa mesma request via post para a gente ver o status Abrir o que coloque aqui, e aí, admin, admin, fc3, clientes, groups, eu tenho o grupo aqui dos subscribers, é esse id que a gente vai precisar Então, vamos fazer um teste aqui, grupo, e aí um user id, a gente pode pegar o fulaninho aqui, user id dele, colocar aqui e vamos chamar, opa não, autorizado, faz login

**[07:22]** No content chamar 204, tá bom, então 204 E aí vamos ver o que retornou aqui de erro, no request exactly matched, most similar, post but was put, put requested for, claro, agora sim Agora passou, show de bola, ah, e uma outra coisa que eu queria comentar com vocês, aqui tem como fazer também de uma maneira diferente, talvez até um pouco melhor Que é fazer splitado aqui, usando matching jsonPath, e aí, por exemplo, .firstName="true", e aí expectedName.firstName Vou mudar esse cara aqui de novo Tá vendo, passou, então, acho até que seria interessante fazer justamente um para cada um das propriedades aqui, dessa maneira, que eu acho que vai ficar melhor a alternativa de erro E aí só simulando aqui então, uma última parada, se a gente não passar aqui, a gente vai retornar um erro, vamos fazer esse teste simulado aqui, que eu acho que é interessante

**[09:14]** Given empty authorization, when calls are answered, return error Então, se vai ser 401, with body E aí, não vamos passar um token vazio aqui, por exemplo E aí, quando isso acontecer, addUserTrueGroup, a gente tem um render aqui, e ele vai cair naquele internal error E aí, uma outra coisa que a gente pode adicionar aqui também, para cada um desses caras, a gente pode colocar WithHeaderAuthorization="bidder-expected-authorization", que a gente tem que ter esse header, né Aqui a gente pode colocar aqui mesmo, withHeader, ah não, aqui é na response, equal to, withHeader, já validou ali em cima mesmo, não tem problema

**[11:04]** Aqui a gente tem o Verify, então a gente pode validar no Verify, e aqui a gente pode validar aqui também, não tem problema E aí, o que ele retornou só? Claro, a gente retornou uma exception, então ele retornou internal error, 401, end of lines Tá meio ruim isso aqui, então vamos só mudar, ao invés de ser getMessage, vamos deixar uma mensagem mais genérica mesmo Unexpected error was observed from identity when trying to add user to group Vamos deixar uma mensagem mais genérica mesmo, e aí depois tem que ver no log, né O importante é que o log tem o userId e tem a response do que aconteceu E aí esse cara aqui é basicamente assertions, assertThrows, domainException, isso aqui var actualError, assertEquals, actualError.getMessage

**[12:54]** E a gente vai pegar esse message e colocar aqui, var expectedMessage Show de bola, então vamos mudar todos os testes, porque a gente foi mudando tudo pra adicionar aquela verificação de authorization header Então a gente já rola todos os testes aqui, e todos praticamente passaram, ah, não é domainException, eu esqueci, é o internalErrorException Mas todos praticamente passaram, verify, putRequested putRequested, com aquele header, authorization, ué, authorizationBidder, bidder, mas foi Foi a mesma coisa, tá vendo, um tem um espaço, um não tem, aqui tem um espaço, mas aqui não tem Será que tá fazendo um trim em algum lugar, vamos ver

**[14:42]** Agora foi, fez um trim aqui, mas boa, então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Testes do createuser](../m18-identity-provider-gateway/f335-m18-a03-testes-do-createuser.md) · [Testes e implementação do removeuserfromgroup](../m18-identity-provider-gateway/f335-m18-a05-testes-e-implementacao-do-removeuserfromgroup.md) →
