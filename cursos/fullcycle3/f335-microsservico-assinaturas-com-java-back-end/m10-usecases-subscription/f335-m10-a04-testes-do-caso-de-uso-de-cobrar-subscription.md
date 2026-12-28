---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases subscription"
aula: 4
titulo: "Testes do caso de uso de cobrar subscription"
duracao: "23:43"
status: transcrita
conteudo_id: 13224
video_id: "04c77589-f6e2-410d-97d7-7e050b7aa274"
temas: []
---

# Testes do caso de uso de cobrar subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases subscription](f335-m10-usecases-subscription.md)

← [Implementação do caso de uso de cobrar subscription](../m10-usecases-subscription/f335-m10-a03-implementacao-do-caso-de-uso-de-cobrar.md) · [TDD do endpoint de signup](../m11-rest-api-account/f335-m11-a01-tdd-do-endpoint-de-signup.md) →

## Transcrição

**[00:00]** Bom, vamos aqui então começar os testes desse nosso caso de uso de cobrar, né, de cobrar subscription. Nele é importante a gente fazer os testes com mais calma. Então vamos lá. Vou criar o teste aqui, stands de UnitTest, vamos colocar aqui todas as dependências, então Account Gateway, Subscription Gateway, Private Plan Gateway, a gente vai ter também Account, Plan Gateway, Subscription Gateway, deixa eu lá colar, Clock e o Payment, beleza.

**[00:55]** Opa, Private Payment Gateway e o Private Clock, então coloca aqui, aqui, aqui, aqui, e o Private Default Charge Subscription como nosso Target e com o InjectMox, beleza. Então vamos lá, Public, Void, Given, vamos ver a primeira validação que a gente faz. Given Subscription, Given Subscription, with, Given Subscription, Ouch, não realize, ChargeOfChargePeriod, when false, Charge Subscription should skip charge.

**[02:10]** Ou seja, se não estiver no período ainda de cobrar, a gente não deveria fazer nada, é a primeira verificação lá. Então, Given, When, Then. Vamos ver o que a gente precisa aqui. A gente vai precisar de bastante coisa, deixa eu splitar para a direita, para a gente conseguir ver aqui as duas coisas. Então, Account ID e Subscription ID, então a gente sabe que a gente vai ter que ter um Input aqui, deixa eu já criar esse nosso Input, então Record, Charge, Subscription, Test Input, Implement, e aí ele tem aqui o String Account ID, String Subscription ID.

**[03:03]** O que mais que tem? Tem mais coisa. Payment Type e Credit Card Token, tá bom. Então, String Payment Type e String Credit Card Token. Beleza, o Input está correto agora. Primeiro de tudo, a gente busca a Subscription. A gente vai precisar de um fixture.subscriptions.join. Como a gente vai mexer bastante com a manipulação do Subscription, vai ser mais interessante a gente fazer a mesma coisa do Cancel ali, que a gente tem esse New Subscription With.

**[03:57]** Isso aqui vai ajudar bastante a gente, beleza. Mas a gente vai precisar do fixture.accounts.join, fixtureplans.plus. var expectedPlan, var expectedAccount, var expectedSubscription igual a New Subscription With expectedAccount.id, expectedPlan. Ela vai estar no status active, então, subscription status.active e localDate, time.

**[04:52]** Esse aqui vai ser a data do doidate, deixa eu lembrar qual que era a regra aqui, data to localDate. Perfeito, esse é o doidate basicamente. Então se a gente falar que o doidate é hoje, não é o que a gente quer, porque a gente quer que o doidate seja pra frente, ou seja, ele está fora ainda do período de cobrança. Então, plus 2. Beleza, deixa eu fechar aqui pra vocês poderem enxergar. Então o que eu fiz? Criei uma subscription com esse plan, com esse account, e o doidate dele está daqui dois dias, então plus 10. Então ele vai estar fora desse período.

**[05:38]** Agora a gente precisa mocar as coisas. Deixa eu já importar a estática aqui, porque a gente vai precisar de bastante. Deixa eu explicar de novo. O primeiro é o clock, na verdade. Clock.instant, then return instantUtils.now. Então ele vai retornar a data de hoje mesmo. Próximo. SubscriptionGateway, subscription.id.m, vai retornar, optional.off.expectedSubscription. Beleza. E por enquanto é só isso que a gente precisa mocar. Dis.target.execute.new aquele cara.

**[06:26]** A gente vai devolver, então, expectedAccountId.value, expectedSubscriptionId.value, payment.px e nulo. E aí aqui é var actualOutput, ou seja, passando tudo aquilo ali. Beleza, então. Assertions, assertEquals. O que a gente espera? Vamos lá ver. A gente espera que o subscriptionId volte ativo, o status volte ativo, o dueDate volte a mesma data que tinha. Então, o dueDate, deixa eu colocar esse cara aqui, é dueDate.var.

**[07:20]** Então, é o melhor. Vamos colocar aqui como referenceDate, a data de referência. var expectedDueDate é igual a referenceDate.toLocalDate. Agora a gente consegue dar esse cara. Então, expectedDueDate, actualOutput.dueDate. expectedStatus é igual a esse aqui, expectedStatus.var. expectedStatus.subscriptionStatus.

**[08:10]** expectedId, que é basicamente expectedSubscription.id é igual a SubscriptionId. E assertEquals, vamos colocar aqui um assertNull mesmo, actualOutput.paymentTransactions. Beleza, vamos rodar esse nosso primeiro teste. E ele passou, show de bola, bastante simples. Tá vendo aqui como a gente usou o clock? É como se fosse, de fato, uma factory para relógio. E aí você consegue mocar a data que você quer, sem você ter que, de fato, adicionar complexidade, como mocar, método estático do instant.null, sabe? Então, fica bem mais fácil.

**[08:57]** É que a gente acabou não precisando, não tinha nenhuma complexidade do tipo, mas tá aí uma forma de fazer. Beleza, fizemos o primeiro teste, vamos para o segundo. O segundo teste é givenSubscriptionNeeding, melhor, SubscriptionWithPastDate when callChargeSubscription should charge successfully.

**[09:42]** Vamos fazer esse caso de sucesso. Beleza, na verdade é assim, givenSubscription when callChargeSuccessfully should save as active. Beleza, agora sim, tá um given andando correto. Então, já temos tudo aqui. O que a gente precisa agora é referenceDate, vamos diminuir, ou seja, está um dia atrás. A gente vai buscar esse cara, vai passar daqui, então vamos ter que buscar o plan e o account.

**[10:32]** Vamos lá, vamos mocar o plan. E o account. Beleza, mocamos o plan e o account. Vai gerar, vamos mocar o payment agora. Então, payment, processPayment, then return, transactionalSuccessTR123. Esse aqui, na verdade, é o expectedTransaction. Então, esse aqui cobrou com sucesso.

**[11:22]** E aí, se cobrar com sucesso, ele vai cair aqui, vai pôr a subscription como active e vai salvar. Beleza, então, o que a gente deve fazer aqui agora? Vamos mudar essa subscription aqui. Bom, a gente pode mudar ela para incomplete, para garantir que ela foi para active, já que o do Idate está passado, na verdade. Então, expectedStatus incomplete, mas ela está em, expectedStatus active, mas ela está em incomplete. Por quê? Porque o do Idate, o referenceDate está menos 1, ou seja, ele já deve ter tentado ter cobrado, mas não conseguiu.

**[12:08]** Então, agora a gente vai esperar que ela saia do incomplete e que vá para o active e que seja retornado esse status. Então, vamos até rodar com o debug aqui para a gente ver. Então... Opa! Alguma coisa... Cannot invoke zip code... Ah, o zip code, claro! Isso é uma parada que possivelmente pode ter uma validação depois, mas o que acontece? Aqui no fixture, a gente não está colocando o endereço para o John, vamos colocar o endereço para o John. Na verdade, a gente pode chamar, ao invés de ser isso, a gente pode chamar com o if, version e o address.

**[12:59]** Então, 0 e aqui é new address. Passando o zip code 1, 2, 3, 1, 2, 3, 1, 2, 1, 2, 3. 1, 2, 3, acho que é isso. Zip code number 1, 2, 3, complemento vazio e country Brasil. Beleza! E a gente vai retornar esse cara. Show de bota! Vou rodar com o debug de novo. Caiu aqui, cobrou, cobrou com sucesso. Opa! Não cobrou com sucesso.

**[13:45]** Pera aí! Opa! Deu algum erro, deixa eu só ver. Unable to obtain local date from of type. Unable to obtain local date. Days between. Unable to obtain local date. Ah, tá! Pera aí! Deixa eu fazer o seguinte. localDate.ofInstanceZoneOfSet.utc Beleza!

**[14:39]** Então, cobrou com sucesso. Esse tá duvidoso, porque ele não tá retornando o que tá cobrando com sucesso. Deixa eu ver aqui. Evaluate. IsSuccess? Falso? Por que falso? ErrorMessage? Ah! ErrorMessage igual a nudo, né? Claro! Não é diferente. Agora sim! Cobrou com sucesso, vai aplicar o newRenewSubscription, salvou, retornou. E bum! Deixa eu só ver aqui. Opa! SubscriptionDueDate. Claro! Como cobrou com sucesso? O DueDate. Na verdade, expectedDueDate.

**[15:25]** Plus um mês. Tá esperando daqui um mês. Que é quando vai cobrar de novo. E expectedNull, mas retornou um transactionId. Ah! Óbvio! assertEquals expectedTransaction. Aí! Agora sim, hein! Show de bola! Então, passou! Vamos lá! Vamos continuar! Agora, GivenSubscriptionWith... Ao invés de ser um PassDueDate, vai ser WithDueDateNull.

**[16:11]** É que null é standard também, né? WithDueDate... Vamos deixar null, né? Como se fosse o último dia de cobrança. Beleza! OneChargeSuccessful should save as active. Ou seja, a única diferença mesmo é que ela vai estar ativa e ela vai retornar ativa. Então... Ah tá! E aqui, ó! ReferenceDate é null. Ou seja, o WithDueDate vai ser agora, não vai estar... Beleza!

**[16:56]** Tá certinho! Agora, vamos lá! Vamos usar esse cara pra fazer o próximo. GivenSubscriptionWithDueDateNull, OneChargeFailure should save as incomplete. Ou seja, o reference é null, expected status incomplete, a gente vai passar como active, e o próximo, o DueDate, na verdade, vai ser o mesmo que o referenceDate. Não vai ter alterado, não vai ser alterado. E o transaction vai ser paler com esse aí de transação e uma mensagem not funds, no funds.

**[17:42]** Ou seja, não tem fundos no cartão de crédito. É isso? Deixa eu pensar. Os dias de lambuja vai estar ok, então ele vai marcar como incomplete. E beleza! Vamos rodar o nosso teste. Show de bola! Passou! E por fim, o último if lá, que é quando vai cancelar direto. Então, SubscriptionWithPastDueDate, ou DueDatePast, como é que eu coloco ali em cima? PassedDueDate, OneChargeFailure should save as CanceledPastDueDate, OneChargeFailure, and MaxIncompleteDays should save as Canceled.

**[18:59]** Ou seja, o dia de referência vamos colocar como menos 4 dias. Ele vai esperar que finalizou com Canceled. Ele já estava em Incomplete. Ele continuou com essa transação aqui falhando. E o referenceDate não deve alterar. Beleza! Ou seja, vamos dar uma olhadinha aqui como é que vai ficar. Ele deu falha. Ele tem dias toleráveis? Não tem, então vai cancelar. Show de bola! Bacana, hein? Fizemos uma cobertura bem interessante aqui. Ah, e uma coisa que a gente pode verificar, claro, é verify, por exemplo, aqui a gente pode já ler.

**[19:49]** SubscriptionGateway times 1.SaveN Ou então a gente pode capturar esse cara e garantir que ele salvou. Não vai fazer muita diferença verificar o que está lá dentro. Mas a gente pode garantir que de fato caiu uma única vez no método save aqui que a gente não faltou chamar save. Ah não, esse cara aqui não tem save. Beleza! Show de bola! Inclusive aqui nos verifies a gente pode já ler. A gente pode colocar o verify de tudo.

**[20:34]** Então, time is 1. Subscription. EQ. Expected. Subscription.id. Plan. PlanGateway times 1. PlanOfID. Expected. PlanID. AccountGateway times 1. AccountOfID. Expected. AccountID. E o ProcessPayment. O ProcessPayment é interessante a gente validar. O ProcessPayment pode ser interessante a gente verificar.

**[21:19]** Então vamos colocar uma captura pra ele. ArgumentCapture. Payment. PaymentCapture. Capture. Então aqui por exemplo. Verify. PaymentGateway times 1. ProcessPayment. Capture. GetValue. Var ActualPayment. E aí. Assertions. AssertEquals por exemplo. Actual.

**[22:10]** Melhor. AssertInstanceOf. A gente vai esperar que o Payment que a gente está passando aqui. É PIX. Então. PIX. Payment. ActualPayment. A gente pode verificar aqui. O que mais. O Amount e o OrderID. Beleza. AssertNotNull. ActualPayment. OrderID. AssertEquals. Amount. Que é igual ao do Expected. Plan. Price. Amount. Show de bola.

**[22:55]** Vamos rodar ele aqui. E aí. Esses. Isso aqui tudo a gente pode colocar aqui. É. Colocar aqui. Depois a gente vê se algum deles vai quebrar. Mas eu acho que todos eles. Daria certo. Vamos rodar todos os testes então. E aí agora a gente já garante. Já tem uma boa cobertura aqui no nosso ChargeSubscription. Que é uma classe bem importante. Tem que ter uma boa cobertura de testes. E. Recomendo que execute coverage. E veja tudo que não está coberto. E faça testes recentes para isso. Mas eu acho que já deu para dar uma ajuda. Aí sobre como cobrir com qualidade. Então é isso.

**[23:40]** Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementação do caso de uso de cobrar subscription](../m10-usecases-subscription/f335-m10-a03-implementacao-do-caso-de-uso-de-cobrar.md) · [TDD do endpoint de signup](../m11-rest-api-account/f335-m11-a01-tdd-do-endpoint-de-signup.md) →
