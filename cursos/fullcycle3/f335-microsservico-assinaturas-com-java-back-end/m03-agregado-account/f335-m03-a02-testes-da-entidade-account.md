---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Account"
aula: 2
titulo: "Testes da entidade account"
duracao: "16:30"
status: transcrita
conteudo_id: 12833
video_id: "eb3cd648-e285-4e7a-87a1-d3c3b8c8dcbc"
temas: []
---

# Testes da entidade account

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Account](f335-m03-agregado-account.md)

← [Revisitando conceitos do DDD](../m03-agregado-account/f335-m03-a01-revisitando-conceitos-do-ddd.md) · [Criando a entidade account e seus value objects](../m03-agregado-account/f335-m03-a03-criando-a-entidade-account-e-seus-value-objects.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, vamos começar agora, depois de ter dado uma reavaliada aqui na nossa implementação de DVD, a gente vai começar já a construir o nosso agregado de accounts. Mas antes de começar codando ele, vamos começar com o DVD. Minha proposta é essa, então vamos criar aqui um package account, dentro dos testes do domémio, e a gente vai criar aqui um novo cara que é account-tests. Esse cara ele tem de unit-test, e aqui a gente vai começar a codificar. Então, o que a gente vai fazer? Vamos fazer basicamente três testes.

**[00:47]** O primeiro deles é o caminho feliz de um novo agregado. O caminho feliz da restauração do agregado. E vamos fazer caminho feliz da criação, caminho feliz da restauração. Ah, e aí depois a gente pode fazer basicamente os caminhos tristes, caminho de validação.

**[01:42]** E aqui na verdade vai ter mais de um, mas vamos passo por passo. Então, o primeiro deles é public void givenValidParam, whenCallsNewAccount, shouldInstantiateTest. E aqui é o que a gente já conhece, given, when e them, não tem novidade. Então, o que a gente vai precisar? FinalVar, recentemente eu comecei a ser um pouquinho menos chato com o lance do final nos testes.

**[02:34]** Então, eu vou começar a utilizar daqui agora. Então, expectedName, a gente não precisa mais ficar utilizando o finalVar nos testes. Me custa um pouco ainda não ir direto para o finalVar, finalVar, finalVar, mas realmente fica menos coisa para codificar, dá mais agilidade, a gente digita uma palavra só. Então, a gente vai precisar de um name, expectedVersion, uma versão para esse cara, porque todos os nossos agregados a gente vai implementar com optimisticLocking, expectedName. Então, na verdade o name é o seguinte, na conta a gente tem o firstName e o lastName, só que a gente vai utilizar os conceitos de objeto de valor, certo?

**[03:41]** E esses objetos de valor, eles vão ter já os seus atributos. Então, vamos começar aqui com o primeiro objeto de valor, que é o name, que ainda não existe, mas ele vai ter o firstName e o lastName. Então, John Doe, esse vai ser o nome esperado. A versão inicial inteira, ele não é um objeto de valor, está tudo bem. E vou colocar a versão primeira aqui. E também vai ter o id, expectedId, que a gente já vai passar, que vai ser um newAccountId, e a gente pode utilizar o idUtils aqui. Na verdade não vai fazer muita diferença, a gente pode colocar aqui, acc123. idVersionName, agora a gente tem o email, expectedEmail, que é também um objeto de valor.

**[04:37]** Então, vai ser aqui, john.email.com. A gente tem o documento, expectedDocument, que vai ser basicamente um documento do tipo cpf. Então, document.create, a gente vai passar aqui cpf e o valor dele. Então, na verdade, se eu não me engano, pode ser o tipo mesmo e depois o valor. Então, 123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.

**[05:51]** 123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.12 123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.

**[06:51]** 123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.123.12 Name, Expected, Email, Expected Name e o Expected Document, e o Expected User ID também, a gente já passa ele logo no upfront, e o Expected Document

**[08:43]** O Endereço, vou até comentar, a gente não vai usar o Endereço ainda, e o Version a gente vai, o Endereço não, a gente vai poder criar o usuário antes de ter propriamente o Endereço, o ponto é isso Document, beleza, e agora a gente vai fazer as verificações, então assertions.assertNotNull assertEqualsExpectedIDActualAccount.id, ExpectedVersion, ExpectedUserID, ExpectedName, ExpectedEmail E por fim o ExpectedDocument, na verdade o Document a gente vai esperar que o ponto value dele seja, não, o Document está certo, a gente vai comparar Document com Document E a gente vai ter também um assertNull do ActualAccount.BillingAddress, que é justamente esse endereço aqui que a gente tem, beleza, então o primeiro teste é isso, não tem muito segredo, é isso Ah, e na verdade, quando a gente for implementar events de domínio a gente vem e ajusta os testes, então beleza, o primeiro teste é isso, o segundo teste, GivenValidParamsWhenCallsWithFieldInstantChange

**[10:37]** A diferença é que o if vai ser completo com todos os parâmetros, então o if é ExpectedID, ExpectedVersion, ExpectedUserID, ExpectedEmail, ExpectedName, ExpectedDocument e ExpectedAddress E eu vou até colocar uma outra ID aqui, então NotNull, ID, Version, UserID, Email, Name, Document e aí agora a diferença é que a gente tem o endereço aqui para comparar e deveria ser esse cara Beleza, então os dois testes, caminho feliz correto, agora vamos fazer o caminho triste, então GivenValidIDWhenCallsWith, tanto faz o if ou o new aqui agora, ShouldReturnError Então, vamos começar aqui testando só o ID, a gente vai passar basicamente o que eu chamava de var aqui e a gente vai chamar no ExpectedID, quando eu chamar o if, na verdade esse cara aqui vai ser AssertionsAssertThrows

**[12:21]** AssertThrows, se não me engano, do DomainException, beleza, e aqui eu só vou quebrar uma linha para ficar assim, deixa eu até, beleza, agora sim ActualError, e aí a gente vai ter aqui basicamente o Message e ExpectedMessage A mensagem é ID ShouldNotBeNull Beleza, agora vamos só copiar e colar, GivenInvalidVersion não vale porque ele é um primitivo do tipo int, GivenInvalidUserID, então vou mudar isso aqui para var NewAccountIDAssertion23, deixa eu só copiar esse cara aqui e colar aqui para usar como exemplo, então GivenInvalidUserID, então agora o UserID que é nulo

**[14:03]** Então aqui é UserIDShouldNotBeNull, agora vamos para o próximo, vou até colar várias vezes aqui porque a gente vai fazer esse teste várias vezes GivenInvalidID, GivenInvalidUserID, próximo, GivenInvalidName, então agora é o Name que é nulo, NameShouldNotBeNull GivenInvalidEmail, GivenInvalidDocuments, Documents é aqui nulo E por fim Address, aqui o Address pode ser nulo, então tá tudo bem GivenInvalidVersion, beleza, a gente até pode colocar aqui, Given, no Address, então a diferença é que a gente vai passar um endereço nulo

**[15:45]** E Assert DoesNotThrow Show, de bola, então é isso, esse é o TDD, fizemos os caminhos felizes e os caminhos de validação, tá aqui eu até posso já remover Tá tudo quebrando, eu sei que tá um pouco difícil de entender, mas é importante esse passo de construir o TDD como a gente imagina antes de de fato codificar Porque vai ser mais fácil na hora do teste depois, então bora lá para a implementação

---

← [Revisitando conceitos do DDD](../m03-agregado-account/f335-m03-a01-revisitando-conceitos-do-ddd.md) · [Criando a entidade account e seus value objects](../m03-agregado-account/f335-m03-a03-criando-a-entidade-account-e-seus-value-objects.md) →
