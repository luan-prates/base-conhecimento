---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API subscription"
aula: 4
titulo: "TDD e implementação do endpoint de charge subscription"
duracao: "19:32"
status: transcrita
conteudo_id: 13241
video_id: "fb0c2dd0-8ee9-49b0-8b37-4ef0fdb9b0ae"
temas: []
---

# TDD e implementação do endpoint de charge subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API subscription](f335-m13-rest-api-subscription.md)

← [TDD e implementação do endpoint de cancelar subscription](../m13-rest-api-subscription/f335-m13-a03-tdd-e-implementacao-do-endpoint-de-cancelar.md) · [Spring data jpa vs jdbc e adicionando jdbc ao projeto](../m14-gateway-account/f335-m14-a01-spring-data-jpa-vs-jdbc-e-adicionando-jdbc-ao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos bem-vindos a mais uma aula. Na aula de hoje a gente vai fazer o entry point de charge, ou seja, o entry point de cobrança de uma subscription. E esse entry point a gente de novo vai mexer em uma configuraçãozinha do nosso querido Spring Security para adicionar uma variaçãozinha extra de segurança, porque ele na verdade, a gente está expondo ele como entry point, mas ele pode vir de várias formas. Ele pode vir de um job, não necessariamente do entry point, mas como a gente vai fazer o teste mockado com o postman, é por isso que a gente vai fazer esse entry point. Então vamos lá.

**[00:55]** Primeiro de tudo a gente vai criar ele, depois a gente vai mexer nas outras coisas. Então, a gente vai verificar aqui o barra active e o barra charge. Beleza? Então a gente vai criar aqui o charge active subscription. E esse cara aqui a gente até poderia renomear para cancel active subscription, mas enfim, depois a gente vê isso. Ah, e aqui está errado, né? Cancel active subscription. Charge active subscription. Beleza. Charged successfully.

**[01:45]** Show de bola. E para cobrar a gente também não precisa de informação nenhuma. Deixa eu pensar. Quando a gente vai chamar o charge subscription, a gente precisa sim do account ID, do ID de subscription, do payment type e do credit card token. Então tem sim uma request e novamente aqui a gente está falando que a gente vai receber o subscription ID, mas talvez o interessante seja simplesmente buscar o subscription ID ativo. Eu acho que é mais interessante do que simplesmente receber por ID esse cara, né? Acho que é uma camada de segurança extra que a gente tem.

**[02:51]** Então vamos lá. A gente vai ter primeiro uma request. Então deixa eu criar aqui dentro de models a request. ChargeSubscriptionRequest. Inclusive, chargeSubscription.input e ele é um record class. Ele vai receber tudo isso aqui, né? Tudo isso aqui não, na verdade ele recebe payment type e credit card token. Então na verdade nem compensa a gente falar que ele implementa isso aqui, tá? String payment type, string credit card token. E aí a gente pode utilizar aqui, por exemplo, do not empty e esse aqui não vai fazer diferença pra gente, a gente não vai colocar validação nenhuma em cima, né? Então, por exemplo, not nu, not blank. Not blank acho que vai ser mais interessante.

**[04:08]** Beleza, temos o nosso cara. Então a gente vai falar que a gente vai receber esse request body, chargeSubscriptionRequest.req com o valid. Beleza, então a mensagem já tá boa, já tá boa. Então, aqui a gente vai criar o nosso novo cara. Vamos trazer, né, private final chargeSubscription. Opa, aqui ó, vamos usar até quebradinha. Quebradinha aqui, quebradinha aqui, quebradinha aqui.

**[04:58]** Object.requiresNumNum. E aí basicamente aqui a gente também já pode ter o record chargeSubscriptionInput implements chargeSubscription.input. Esse cara, ele precisa de algumas informações aqui, né? Então, stringAccountID, stringPaymentType e stringToken, creditCardToken. O subscriptionID a gente vai sacar. Então, creditCardToken. Basicamente, então agora, dis.chargeSubscription.execute new chargeSubscription principal.accountID, rec.paymentType e rec.creditCardToken. Final var res, e aí res.okres.

**[06:18]** Só que a gente fala que a gente tem uma resposta a parte, que é na verdade subscriptionID e subscriptionResponse. E deixa eu só ver o que esse nosso cara retorna. Só pra eu me lembrar, ele retorna algumas informações aqui, né? Então, a gente pode justamente criar um res específico pra ele. Então, eu vou detectar essa aqui. chargeSubscriptionResponse, recordClass, colocar aqui essas informações, e aí eu vou substituir isso aqui por ponte, por vírgula, e tirar os parênteses.

**[07:12]** Beleza, agora sim. Então, temos todas as informações aqui. Essa informação aqui, stringPaymentTransactionID. E aí a gente vai ter basicamente um construtor chargeSubscriptionResponse que recebe chargeSubscription.output, que vai ser o nosso presenter, no caso, e retorna disso, passando out.subscriptionID.value, que inclusive aqui é string. E aqui no localDate até pode ser string, tá? Até pode ser string, porque daí a gente já formata aqui. Out.subscriptionStatus, out.bluedate.toString, não vou passar nenhum formato específico, mas poderia.

**[08:06]** Out.paymentTransaction.transactionID, e paymentTransactionErrorMessage.transactionID. Ficou de bola. Então aqui, na verdade, a gente vai ter, a gente vai passar o nil, e aí aqui vai ser basicamente esse cara, e aqui em cima a gente tem que mudar para o charge também. Cortar aqui, fechei, aqui já parou de dar pau, né, já tá funcionando, já até pode quebrar uma linha para esse cara aqui, beleza.

**[09:05]** E aí no nosso teste, vamos lá para o nosso teste, subscriptionRestAppTest, vou copiar esse cara, vou fazer um esquema de quebrar uma linha aqui, vou copiar esse cara e a gente vai chamar, vou até apagar aqui, e a gente vai chamar o charge, e precisamos mexer também no useCase de charge, né, giveEmbeddedAccountID when charged successfully should return new subscription status. Então, expected status active, expected subscription ID, enfim, isso aqui não vai fazer muita diferença para a gente, vamos trazer essas informações aqui, PrivateCharge, Subscription, MockBean, vou adicionar um captor para ele também, ChargeSubscription, ChargeSubscription, e aí lá embaixo, então a gente muda aqui para ChargeSubscription, aqui também, ChargeSubscription, ChargeSubscriptionResponse, aqui é CancelSubscriptionResponse, beleza, ChargeSubscriptionResponse, então a gente vai precisar desse nosso carinha, ChargeSubscriptionTestOutput, ChargeSubscription, que é basicamente SubscriptionID e Status, e esses dois caras aqui,

**[11:01]** então SubscriptionID, SubscriptionStatus, deixa eu até quebrar uma linha aqui, beleza, e a gente vai usar esse aqui em cima, show de bola, ele espera mais informação, status active, e aí espera o DueDate, na verdade, localDate.now, e o transaction.success aqui, expected transaction ID, expected transaction ID, então qualquer coisinha aqui, 1, 2, 3, e esse DueDate aqui é importante, na verdade, expected DueDate, expected DueDate, boa, na verdade esse cara aqui eu não vou nem deixar como Active, vou deixar como Incomplete, deu uma falha, então transactionError, notFund, noFund, e daí a gente consegue verificar que todas as informações estão voltando corretamente, putActiveCharge, AccountID, beleza, SubscriptionID, SubscriptionStatus,

**[12:55]** e aí tem outras informações como, por exemplo, o ChargeSubscriptionResponse, PaymentSubscriptionDueDate, PaymentTransactionID, e o Error, e aí vamos só arrumar aqui, DueDate, TransactionID, TransactionError, e aqui é basicamente expected DueDate.toString, expected TransactionID, expected TransactionError, show de bola, aqui é ChargeSubscription, ChargeSubscriptionInputCapture, ChargeSubscription, e a gente verifica o ID, e ele tem o Payload, não tem o Payload, deixa eu ver, ele tem o Payload aqui, então a gente precisa passar o Payload que tem PaymentType e CreditCardToken, então vamos lá no nosso teste, a gente precisa de Payload, aqui, JSON, PaymentType, e CreditCardToken,

**[14:39]** então, expected PaymentType, igual a PIX, ou melhor, CreditCard, e CreditCardToken, que é igual a 1, 2, 3, mais algumas coisas que só vamos repetir, esse cara, esse cara, o JSON, Content, e aí a gente verifica esses caras aqui, então, CreditCardToken, expected CreditCardToken, e PaymentType, expected PaymentType, show de bola, então vamos mudar o nosso teste, ah, claro né, a gente mudou isso aqui, então a gente, na verdade, busca por LatestAccountID, aqui no nosso DomainException, é ASubscription.id, aqui, ASubscription.id, e aqui, na verdade, é igual o CancelSubscription, trazer a mesma coisa, show de bola, então, rodando o nosso teste, e, opa, alguma coisa não saiu como planejada, mudei a URL, ActiveCharge, expected, cadê, uma verificação, ah, coloquei errado aqui, expected PaymentType,

**[16:42]** e eu já vou até rodar todos os testes da aplicação também, porque eu já vi que esse vai passar, mas como a gente mexeu no outro caso de uso, ó, passou, então, UnchargedSuccessful, e como a gente mexeu no outro caso de uso, eu vou rodar todos os testes, opa, ah, por isso aqui, Latest, deixa eu começar aqui em cima, EvenSubscriptionOutOfCharge, então, Latest, com N, eu vou até mudar para EQ, expectedAccount.id, a mesma coisa aqui, ah não, aqui não precisa, aqui eu só vou mudar para Latest, que aqui embaixo está verificando, SubscriptionLatestExpectedAccount, aqui, Latest, aqui, LatestExpectedAccount, LatestLatestExpectedAccount, LatestLatestExpectedAccount, show de bola, corrigido, então, todos os testes de DefaultChargeSubscription, que é o nosso UseCase para cobrança, né, agora ele leva em conta, ele leva em conta, GivenCreateSubscriptionNotBlankForPlanId,

**[18:37]** vou variar para o Default agora, NotBlank, ah tá, pera aí, esse cara é o PlanIdSubscriptionCreateSubscriptionRequest, NotNull, ChargeSubscriptionNotBlank, acho que tinha mudado o cara errado, será? NotBlank, NotNull, NotBlank, beleza, então, fechando tudo, rodando todos os testes de novo, e agora vai, já temos então o nosso Charge funcionando corretamente, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [TDD e implementação do endpoint de cancelar subscription](../m13-rest-api-subscription/f335-m13-a03-tdd-e-implementacao-do-endpoint-de-cancelar.md) · [Spring data jpa vs jdbc e adicionando jdbc ao projeto](../m14-gateway-account/f335-m14-a01-spring-data-jpa-vs-jdbc-e-adicionando-jdbc-ao.md) →
