---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API account"
aula: 5
titulo: "Testes do signup mediator"
duracao: "11:00"
status: transcrita
conteudo_id: 13229
video_id: "cd344e41-390c-4ad8-9aab-18f6b0fc7522"
temas: []
---

# Testes do signup mediator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API account](f335-m11-rest-api-account.md)

← [Implementação do signup mediator](../m11-rest-api-account/f335-m11-a04-implementacao-do-signup-mediator.md) · [Declarando os usecases e gateways para teste manual](../m11-rest-api-account/f335-m11-a06-declarando-os-usecases-e-gateways-para-teste.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos bem-vindos a mais uma aula, e bom, nessa aula a gente vai, basicamente, fazer os testes para o nosso mediator. Então, bora lá. Vou criar aqui, com a ajuda da IDEA, o signupMediatorTest, que se tem de unitTest. A gente vai precisar do createAccount, e vamos precisar do createIdpUser, e vamos precisar do signupMediator. Beleza, mock, mock, arroba, inject, mock. Beleza, então, void givenValidRequest, when signupSuccessfullyShouldReturnAccountId.

**[01:04]** Beleza, esse é o básico. Então, a gente vai precisar aqui, deixa eu até fazer uma busca no firstName, porque daí eu pego um teste que já tem isso aqui. Boa, isso aqui já me serve. Então, firstName, given, e a gente precisa de um cara a mais aqui, que é, na verdade, o password. Então, dois, três. When this.signupMediator.executeReq. O req, final, var req, ago, new, signupRequest, documentNumber, documentType, email, lastName, firstName, e o password aqui, eu acho, deixa eu ver.

**[01:56]** Password, email, lastName, firstName, é isso aí. Então, password, email, lastName, firstName. Beleza. Aqui temos a nossa request. Temos a chamada para o mediator. var actualoutput, aqui o var também. Then, assertions.assertEquals, expectedAccountId, igual accountOutput.accountId. Beleza. Agora, a gente tem que trabalhar os mocs. Então, moquito.when, vou colocar esse tático aqui, createDpUser, ponto, a gente está chamando com o presenter, né.

**[02:52]** Então, req, melhor, n, i, n, then, return, req, ponto, na verdade a gente vai retornar with. Vamos fazer o seguinte, vamos usar o answer, then, answer, e aqui a gente vai colocar isso, return, na verdade a gente pode... É, vamos fazer assim, para ficar mais semântico com como realmente é. return, ponto, get, argument, zero, signUpRequest, na verdade, return, isso aqui, ponto, with, expected, na verdade, peraí, a gente precisa retornar com...

**[04:03]** Esse cara, ele está acoplado ao output do caso de uso. Então, o ifUserId recebe o output, vou até mudar esse nome porque é um pouco estranho, né, ifUserId, e é um output. Então, o que a gente pode fazer? Esse cara, a gente não tem, a gente não tem a resposta dele, mas está tudo bem, porque se a gente, na verdade, se a gente mocar isso aqui, Ah não, ele vai estar mocado, eu acho que nem isso vai funcionar.

**[05:03]** Então, vai ter que mocar esses dois, porque são os dois métodos chamados, aí vai ser o if, new, createOutput, que vai ter basicamente esse cara aqui. É tipo isso mesmo, e aí a gente pode deixar assim só para ser mais syntax-jogar ainda. E, por fim, o createAccount.execute, ele também recebe um presenter aqui, vai retornar, opa, vai retornar, na verdade, um newSignUpResponse.

**[05:55]** Que recebe um accountId, né, a gente vai construir ele com um accountId, expecto.accountId.value. Vamos ver, vou dar com o modo debug aqui, até para o breakpoint ali, isso, não deu tempo, signUpMediator. Aí a gente dá para deslocar o breakpoint, que não faz sentido, né, mas ele parou lá, parou aqui. Então, o nosso T, que é o invocation, rawArgument, signUpRequest, com o userId vazio.

**[06:42]** Enfim, vamos reexecutar, e o nosso teste passou, tá vendo? É isso, o nosso teste passou. Esse cara, talvez, se a gente conseguisse, na verdade, capturar esse segundo argumento, que é o presenter, e devolver a execução dele, fosse algo bastante interessante, na verdade. Porque, na verdade, é o seguinte, esse aqui é o signUpRequest, é o argumento inicial, e aí a gente tem o argumento 1, que é um presenter, né, que é, na verdade, um presenter que receberia o createIdpUser.output e retornaria um signUpRequest a 2.

**[07:50]** É basicamente isso. E esse cara aqui é a mesma coisa, né, então, a1 e a2. Vamos fazer um teste, ó. Opa, a1 e a2. Aí, basicamente, a gente vai pegar o a2 e dar um apply no a1. É isso? Não, não, não. Na verdade, dar um apply no new createUser, que é basicamente o userId, assim, na verdade é isso aqui.

**[08:50]** E esse a1, pra gente, não importa. O a1 a gente poderia depois usar pra algum tipo de mecanismo, de verificação. E aí aqui, por exemplo, vamos executar agora de novo o nosso teste. Agora ele vai cair aqui, exatamente, porque a gente tá dando, é, a gente tá pegando o presenter e invocando. Então, esse teste me senti mais confortável com ele. Porque daí agora a gente tem certeza de que de fato tá chamando esse cara e de fato tá alterando o request original pra ter esse userId. E aí aqui a gente pode, claro, capturar, por exemplo, o privateArgumentCapture de createAccount.input Pra justamente fazer essa verificação, essa segunda verificação.

**[09:54]** Então, verify createAccount timeZoom.execute.capture e n, o n pra gente, porque não importa. capture.getValue.findValue.actual.input e aí assertions, assertEquals, expected, userId.value, actual, userId. Pronto. Agora sim, fica perfeito. Fica perfeito, porque a gente garante que de fato tá indo o userId pra dentro do caso de uso.

**[10:41]** Aqui a gente garante que de fato a gente tá chamando o presenter que a gente passou lá. E é isso. Então, agora sim o teste fica bem seguro. Ficou bem bacana, gostei bastante do resultado final. Então, vejo vocês na próxima aula.

---

← [Implementação do signup mediator](../m11-rest-api-account/f335-m11-a04-implementacao-do-signup-mediator.md) · [Declarando os usecases e gateways para teste manual](../m11-rest-api-account/f335-m11-a06-declarando-os-usecases-e-gateways-para-teste.md) →
