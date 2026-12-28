---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases subscription"
aula: 1
titulo: "Implementação e testes do caso de uso de criar subscription"
duracao: "19:06"
status: transcrita
conteudo_id: 13221
video_id: "c3f051bf-9958-4350-a6bd-2b284ef9b407"
temas: []
---

# Implementação e testes do caso de uso de criar subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases subscription](f335-m10-usecases-subscription.md)

← [Implementação e testes do caso de uso de modificar plan](../m09-usecases-plan/f335-m09-a02-implementacao-e-testes-do-caso-de-uso-de.md) · [Implementação e testes do caso de uso de cancelar subscription](../m10-usecases-subscription/f335-m10-a02-implementacao-e-testes-do-caso-de-uso-de-cancelar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, vamos agora começar os casos de uso de Subscription. Nós já fizemos o do Plan, já fizemos o do Account, agora é o Subscription. Então, vamos lá, vamos começar aqui criando uma nova pastinha aqui dentro do módulo Application, que é onde ficam os casos de uso, chamada Subscription. E nela, a gente vai criar o nosso primeiro caso de uso, que obviamente é o Create Subscription. O nosso Create Subscription, como todo caso de uso, vai ser abstrato e ele vai estender de Use Case.

**[00:48]** Ele vai ter basicamente o seu input na sua interface de entrada pública e a sua interface de saída pública também. Aí a gente vai precisar receber aqui o Account ID, de quem é a Subscription, e vamos precisar também do Plan ID, ou qual Plano ele está querendo se inscrever. E o Output vai ser, se tudo é certo, uma Subscription ID. Show de bola. Vamos criar então aqui a pastinha INP, e vamos começar a criar o nosso primeiro caso de uso de Subscription, que é o Default Create Subscription.

**[01:43]** O nosso Default Create Subscription estende-se de Create Subscription. A gente ainda não colocou, para não esquecer aqui, Input Output. Agora sim, vamos implementar. CREATE, CREATE, BELEZA, FINAL, IN. E aí, o que a gente vai fazer? A gente vai trazer as dependências. Obviamente, a gente precisa do Subscription Gateway, vamos precisar do Plan Gateway, e também do Account Gateway.

**[02:31]** Account Gateway. Se bem que o Account Gateway a gente vai precisar, sim, vamos precisar. Vamos precisar validar para ver se de fato existe aquela conta que está querendo ser criada. Beleza, então, o Account Gateway também, na verdade, depende do contexto da empresa, pode ter essa validação, pode não ter essa validação, porque o Account não existir também não vai ser um problema, vai ser só uma Subscription.

**[03:17]** Quer dizer, vai ser um problema para o ecossistema como um todo, mas não necessariamente que precisaria ter essa validação aqui e tal, depende do contexto da empresa. Vamos lá. Então, basicamente, a gente tem aqui, inclusive até esqueci de fazer essas validações nos casos de usos anteriores de Plan, é super importante a gente fazer. Throw new IllegalArgumentException, porque se já vier nulo, é alguma coisa errada. Input of should not be null.

**[04:02]** O que a gente vai começar a fazer então? Destructuring. Basicamente, a gente vai ter o new AccountId, ponto AccountId, e vamos ter o new PlanId. Então, temos aqui o new PlanId, que é o PlanId. Beleza. Ah, e o PlanId eu esqueci de novo, eu fico insistindo em mapear como String, mas ele é Long. Vamos validar, primeiro, se existe uma Subscription para esse usuário, porque se existir uma Subscription, a gente não pode criar uma nova.

**[04:49]** Então, diz.SubscriptionGatewayLatestSubscription, a gente nem tem esse método ainda, mas a gente vai precisar. Chama LatestSubscriptionOfUser, e ele recebe um AccountId. Ele vai ter um OptionalSubscription. Deixa eu até colocar ele mais pra cá. Beleza. Ah, ele não é OfUser, é OfAccount. Beleza. IfPresent, Sub.

**[05:40]** If Sub, ponto, isCancelled, negado. Ou seja, se não tiver cancelado, throwDomainException.withAccount%asArrayAsActiveSubscription FormattedIn.AccountId Então, a gente vai fazer essa validação pra não deixar o cara ter duas Subscriptions ativas para uma mesma conta. Não faz muito sentido.

**[06:25]** Então, pra esse cenário. ValidateActiveSubscription Deixei encalcelado aqui embaixo, tá? A gente não precisa ter essa lógica aqui em cima, a gente pode deixá-la ali. Beleza, validou. Não tem? Então, vamos pra próxima linha. PlanGated.PlanOfId Então, PlanOfId Or else throw NotFound Passando o Plan, vamos fazer o mesmo esquema de agregado. Plan e PlanId aqui. Vamos criar o NotFound. Papapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapapap A gente não precisa ter ele aqui, por exemplo, ele tem aqui.

**[07:42]** Muito fácil, né? Não sei porque a gente não tinha feito isso antes. Reficar e copiar e colar, isso não faz sentido. Então, final var, a plan, beleza, temos o plano válido aqui. Final var, vamos buscar a conta do usuário. UserAccount é igual a dis.account.account.ofid Or else we throw, novamente, domain exception.not found.account.account.ofid aqui. E o plan, a gente vai adicionar um filtro aqui também. Vamos filtrar para plan.active.

**[08:35]** Vamos devolver que o plan tem que estar ativo. Se não estiver ativo vai retornar not found também, plano não encontrado. Beleza, temos o plan, temos o user account, agora a gente pode dis.newsubscriptionwith Passando basicamente o user account, o plan, final var, a new subscription. Dis.subscriptiongate.save a new subscription. E return new stdoutput passando em newsubscription.id E aí o stdoutput, no caso, a gente vai criar uma record class aqui dentro.

**[09:33]** Opa, opa, opa, não. Aqui, public record stdoutput que implementa no create.subscription.output E ele tem basicamente o subscription.id, subscription.id aqui. Beleza, e esse newsubscription a gente vai criar aqui agora que ele retorna uma subscription. Subscription.newsubscription.dis.subscriptiongate.nextid E aí a gente passa o account e o plan, se não me engano. E aí o nextid também tem que estar na interface.

**[10:20]** Show de bola, não é isso? Ah, o account é só o identificador do account, né? Userid aqui, não, id. Show de bola. Final, final aqui. E é isso. É isso. Bacana. Vamos criar então o nosso testezinho do create.subscription. Então, create test, create aqui, extends unit test, public void given, valid given, valid account, and plan, when calls, use case, então when call create subscription, should return new subscription.

**[11:35]** Beleza. Já viram que para nome é complicado, às vezes você vai para uma ideia, vai para uma outra ideia, é difícil, mas o ideal é manter a consistência. Default create subscription, target, e a gente precisa do account gated, como private, a gente precisa do subscription gated, e vamos precisar do plan gated. Mock, mock, mock, e esse por fim é inject mocks. Bacana, então temos todas as dependências aqui. Vamos lá.

**[12:22]** Given, when, then. Então, a gente precisa de um plano e de uma conta, a gente vai usar o do fixture, então plans.plus, var expected plan, e o account também, expected account, então accounts.join. Beleza. A gente sabe também que a gente tem que ter o nosso input aqui, então record, create, plan, test, input, implement, create, subscription.input, coloquei o nome errado ali, create, subscription, test, input, e se eu não me engano ele recebe o plan id e o account id, e o plan id along.

**[13:25]** Beleza. Então, dis.target.execute, new, create, expected plan id, expected account id, o que ele está reclamando aqui? Ah tá, .value, .value, final var, actual output, e a gente sabe que vamos construir aos poucos, então, when, dis.subscription.nextid, then return, expected, subscription.id, var, expected.subscription.id, var.sub123, beleza.

**[14:21]** Então aqui a gente consegue até colocar o assertion aqui, assert equals expected.subscriptionid, actual.subscriptionid, beleza. Então, já temos o básico. Temos que mocar o account gated para retornar o opcional de account, an account of id, n, e o plan gated também, então, plan of id, expected plan. Temos que mocar também o latest subscription, latest.subscription, n, then return, optional.empty.

**[15:15]** E é isso, deixa eu ver, esse tá mocado, esse tá mocado, esse tá mocado, esse tá, esse não. Então, save, n, na verdade a gente não vai fazer nada aqui, do nothing, .then answers returns first arg. Beleza, agora sim, agora sim. E na ordem é essa, primeiro valida aquele, depois busca o plan, depois busca o account, depois o nextid, depois o save. Show de bola. E aqui a gente também pode ter o captor, então, arg.captor de subscription, captor, arroba captor.

**[16:08]** E aqui, verify, subscription gated, times one. Save, captor, captor. Captor get value, find over actual subscription. E aí, usa searches, search equals expected subscription id, actual subscription id. Novamente, que é mais, que a gente pode verificar aqui, subscription.plan id, expected plan.id, expected account.id, que é igual a account id.

**[17:05]** Podemos verificar aqui, o doidate, tem que ser pra local date, se bem que essa regra a gente não precisa ter aqui, porque não interfere com o input do use case pra cá. Então, a gente pode só, sei lá, assert not null aqui do doidate, que ele vai ser uma nova subscription. A gente pode colocar aqui, assert true, actual subscription.trial, ou seja, ela está no período de teste.

**[17:55]** Que é mais, que esse new subscription acaba impactando, deixa eu ver. O id, o plan, beleza. Acho que, na verdade, é isso que importa pra gente. Então, vamos executar o nosso teste. E, o nosso teste passou com sucesso. Temos a nossa nova subscription, o nosso caso de uso de criar uma subscription funcionando com sucesso. Recomendo, novamente, que finalize os testes, implemente todos os testes. Implementa um teste onde o plano é falso, o arquivo é falso. Implementa um teste onde não encontra o caso de uso, onde não encontra o plano, além do plano ser falso.

**[18:43]** Implementa um teste onde encontra uma subscription com status que não pode ter mais uma. Implementa esse nulo. É super importante ter uma boa cobertura, mas pra otimizar o tempo aqui das aulas, eu ensinei um teste, um caminho das pedras. Já fizemos bastante testes aqui nesse curso, então tenho certeza que vocês vão conseguir fazer por conta. Depois mandem pra gente revisar. Abraços.

---

← [Implementação e testes do caso de uso de modificar plan](../m09-usecases-plan/f335-m09-a02-implementacao-e-testes-do-caso-de-uso-de.md) · [Implementação e testes do caso de uso de cancelar subscription](../m10-usecases-subscription/f335-m10-a02-implementacao-e-testes-do-caso-de-uso-de-cancelar.md) →
