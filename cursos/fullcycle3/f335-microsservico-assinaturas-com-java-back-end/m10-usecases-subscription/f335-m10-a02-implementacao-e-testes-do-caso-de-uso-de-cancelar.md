---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases subscription"
aula: 2
titulo: "Implementação e testes do caso de uso de cancelar subscription"
duracao: "11:33"
status: transcrita
conteudo_id: 13222
video_id: "f389a98e-806a-491f-873c-22145dda0b89"
temas: []
---

# Implementação e testes do caso de uso de cancelar subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases subscription](f335-m10-usecases-subscription.md)

← [Implementação e testes do caso de uso de criar subscription](../m10-usecases-subscription/f335-m10-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) · [Implementação do caso de uso de cobrar subscription](../m10-usecases-subscription/f335-m10-a03-implementacao-do-caso-de-uso-de-cobrar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Dando continuidade aos casos de uso de Subscription, agora a gente vai fazer o CancelSubscription, né? Então, bora lá! Deixa eu ver aqui, CreateSubscription, vamos inserir uma nova classe aqui que é CancelSubscription, ela é abstrata e ela estende de UseCase, que vai receber um Input e o Output aqui, Output. Então, a interface de entrada do nosso caso de uso é basicamente String SubscriptionId e AccountId, e a interface de saída é basicamente String SubscriptionStatus e SubscriptionId, Output, e aqui basicamente é o CancelInput e o CancelOutput. Beleza, então, dentro de INC, vamos criar aqui o... deixa eu até copiar, talvez a gente aproveite... não, vamos criar o zero, vai!

**[01:29]** Default, CancelSubscription, estende de CancelSubscription aqui e vamos implementar o Input e o nosso Output. O que a gente precisa aqui? A gente precisa basicamente do SubscriptionGateway, final, vamos precisar de CancelSubscriptionGateway, beleza, final, Object.RequiresNumNo, e aqui Cancel, né, só para correr risco de types. Então, o que a gente vai fazer aqui? Bom, a gente já sabe que vai ter que ter um cara que implemente isso aqui, né, então, Record, STD, Output, Implement, isso aqui, e precisa ter SubscriptionId, StringSubscriptionStatus, beleza. Então, vamos lá! Primeiro de tudo, if Input == NULL, já acaba por aqui, new IllegalArgumentException, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input == NULL, If Input

**[03:37]** Beleza, agora a gente precisa buscar a Subscription, então dis.subscription-gate.subscription.id subscription.filter each.accountid == new accountid.in.accountid or else domainexception.notfound.subscription.subscriptionid a gente sabe que depois a gente vai ter que armazenar esse cara, então já vou colocar aqui o subscription return new stdoutput, eu até posso criar um construtor aqui pra facilitar que chama asubscription.id, asubscription.status.value e por fim, a gente vai aplicar o comando de asubscription.newcancelsubscription e o cancelsubscription dos comandos, então se aplicar com sucesso, ele vai alterar internamente cancelsubscription, que é modificar o status para cancelamento, disponibilizar aqui um evento novo de cancelado e a gente vai salvar esses caras, então é isso, nosso cancelsubscription está pronto

**[05:21]** e eu vou agora criar um teste pra ele, então extends unit-test a gente tem o subscription-gateway, que é o mock, a gente tem o default-cancelsubscription, que é o nosso target public void given active-subscription when calls cancel subscription should cancel it é bastante simples e direto, então given when done e vamos lá, a gente vai precisar de uma subscription prévia uma subscription existente, a gente vai precisar de um plano, a gente até pode ir lá nos testes do plano vamos no do account, remove, esse cara aqui vai ser útil pra gente, a gente pode colocar aqui também então, new-subscription-with-account-id-plan-status-data, a data e o status não vai fazer diferença pra gente, o status vai

**[07:01]** então var expectedPlan igual a fixture.plans.plus, var expectedAccount igual a fixture.accounts.join new-subscription-with-expectedAccount.id-expectedPlan, aí ela vai estar em active e localDate.now.-10, vou colocar menos 29 dias ou então na verdade é diferente, 15 dias, coloquei qualquer coisa expectedSubscriptionId igual a expectedSubscription.id, beleza, então a gente sabe que vamos precisar do record cancelSubscriptionPastInput, implementCancelSubscription.input, stringSubscriptionId, stringAccountId

**[08:49]** então, diz .target.execute new par expectedSubscriptionId.value e expectedAccount.id.value e aí agora assertions, assertEquals expectedSubscriptionStatus igual a actualOutput, que a gente não tem ainda, finalVar, então só var actualOutput igual a isso, e a gente garante que é o status aqui, expectedSubscriptionId, show de bola, e não é só isso né, falta uma das coisas subscriptionGated na hora de listar e o save, a gente precisa criar o mo que precisa dos dois caras aqui, então mokito.when subscription.subscriptionId="n", then return optional of expectedSubscription, e save any then answers returns first arg, beleza, é isso que a gente precisa

**[10:31]** tá bom, tá bom, a gente vai garantir que modificou aqui corretamente, que o status vai voltar cancelado, e boa, é isso que a gente precisa garantir só show de bola, nosso teste passou, o que significa que de fato ele aplicou o comando de cancelar, modificou a subscription por status correto, e retornou a subscription aqui no status correto, que é o que a gente queria, a gente não precisa ficar fazendo assertions de tudo dentro da subscription, não faz sentido, o nosso escopo é este, para este caso de uso então, novamente, recomendo que faça o teste para isso aqui, teste para caso não bata esse cara, teste para se a subscripção estivesse em outro status, não sei se é necessário, mas vale pelo menos um testezinho, e é isso, combinado, show de bola, vejo vocês na próxima aula

---

← [Implementação e testes do caso de uso de criar subscription](../m10-usecases-subscription/f335-m10-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) · [Implementação do caso de uso de cobrar subscription](../m10-usecases-subscription/f335-m10-a03-implementacao-do-caso-de-uso-de-cobrar.md) →
