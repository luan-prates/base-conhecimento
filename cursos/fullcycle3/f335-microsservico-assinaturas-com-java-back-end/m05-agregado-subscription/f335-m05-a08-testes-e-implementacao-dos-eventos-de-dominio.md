---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Subscription"
aula: 8
titulo: "Testes e implementação dos eventos de domínio"
duracao: "22:13"
status: transcrita
conteudo_id: 12891
video_id: "a22d6738-f3fd-47ee-9e99-5650410cf66d"
temas: []
---

# Testes e implementação dos eventos de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Subscription](f335-m05-agregado-subscription.md)

← [Testes e implementação do comando cancel](../m05-agregado-subscription/f335-m05-a07-testes-e-implementacao-do-comando-cancel.md) · [Criando a entidade payment e seus value objects](../m06-agregado-payment/f335-m06-a01-criando-a-entidade-payment-e-seus-value-objects.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, fizemos já o subscription, fizemos já as mudanças, os comandos de mudança de status. Implementamos a subscription status como o padrão state. Agora está na hora da gente despachar os comandos de eventos que vão nos ajudar a movimentar a máquina. Então, vamos lá. A gente tem bastante to-do para resolver. Então, vamos começar abrindo o subscription. Na verdade, eu vou clicar no account event e vou copiar e trazer aqui para baixo. Só que a gente vai substituir para subscription event. Ele é uma sida de interface. Esse cara é subscription.

**[00:47]** Aqui é subscription id, o aggregate. E aí a gente vai ter as nossas regrinhas aqui. Então, eu vou começar já com a primeira que é o subscription created. E o nosso subscription created implementa... Deixa eu ver o que ele está falando aqui. Ah tá, claro. O nosso primeiro carinha é o subscription created, que ele recebe basicamente subscription id. Ele recebe, deixa eu tirar os outros aqui.

**[01:35]** Ele recebe account id, string plan id e occurred on. É isso que o nosso colega, nosso amigo recebe. Então, deixa eu só substituir as validações ali. No construtor público, o construtor que a gente vai utilizar, ele recebe a instância de subscription e recebe o plano. Então, a subscription e recebe o plano. Então, plano, a plan. O unaccount é basicamente a subscription id value.

**[02:24]** O account é subscription.accountid.value e subscription.planid.value. E, por fim, o planid. Ah, o planid na verdade é long. Tinha esquecido que a gente mudou esse cara. A search not null. planid should not be null. E, na verdade, a gente não precisou do plano. A gente vai precisar desses caras mesmo. Deixa eu mover o implement pra baixo. Beleza. Então, vamos lá. Esse é o primeiro evento. Se a gente for lá na nossa subscription.

**[03:11]** Vamos abrir aqui a subscription. Lá no primeiro todo. Então, aqui. A new subscription. Renovar. A gente vai, basicamente, em new subscription.registerEvent. Subscription created. Então, agora a gente tem aqui o nosso evento sendo registrado. Se a gente for lá... O que ele tá reclamando aqui? Oh, diz não, né? Perdão, gente. É essa instância aqui. Se a gente for lá no nosso teste.

**[03:57]** E tirar aquele comentário aqui. Ele deve passar. Então, ó. Vou dar o nosso teste aqui. E ele passou. Beleza. Agora vamos pros outros. Então, a gente tem esse. Incomplete. Vamos criar essa nossa implementação de evento aqui. Vou duplicar esse record class. Subscription incomplete. Incompleted. Não, na verdade é incomplete mesmo. Incomplete. E a gente recebe o reason aqui, né?

**[04:43]** Para os que se perguntaram. Pô, onde que a gente recebe o areason? É justamente aqui. A gente nem armazena o reason. A gente só propaga como evento. O que a gente tem aqui então? SubscriptionId. AccountId. PlanId. String reason. E occurred on. E local date. Do it date. Tudo isso. Ah, e lembrando que esses parâmetros aqui de evento que eu tô colocando. Eles, pro nosso exemplo, não vai fazer diferença.

**[05:28]** Na vida real, quando for utilizar mesmo. Precisa ver o que de fato precisa passar pro evento. Aqui estamos colocando apenas. Algo que pode fazer sentido aqui pro nosso contexto. Mas a gente não pode usar pra nada. Poderia até não ter nada aqui. Só ter esses, sei lá, dois caras. Enfim. Opa, acho que eu peguei um bug aqui. SubscriptionId. A gente tem que fazer o teste pra cada um desses eventos depois. Então. SubscriptionId. SubscriptionAccount. AccountId. PlanId. Reason. Então. Reason should not be empty.

**[06:13]** Precisa ter uma desculpa. Por que não deu certo a transação. E should not be null. Do it date. Do it date sempre tem que ter. Beleza. Vamos lá no nosso incomplete command. Incomplete command. E disse. RegisterNews. Subscription. Incomplete. Passando disso. E passando. PMD. Reason. E aqui a gente basicamente. Falta ele. E executa. E já vê qual que é o próximo. Então. Renew. Boa. Mais um passou. Vamos pro Renew. Vou copiar isso aqui.

**[06:59]** Vou trazer aqui pra baixo. Subscription. Renewed. Né. Esse evento é sempre no passado. É algo que aconteceu. Então. SubscriptionId. AccountId. PlanId. A gente vai ter aqui um. TransactionId. E opa. Eu coloquei o Reason aqui. Não. Aqui é só Reason mesmo. Aqui não tem. DDD. Beleza. Não tem ubiquito dos languages. Renew. Então. TransactionId. Deixa eu até validar aqui já. Porque o TransactionId é obrigatório. Do Idate. Aí a gente vai colocar aqui. Por exemplo. Informações de preço. Então.

**[07:44]** Currency. Amount. Do tipo Double. Então. Currency. Should not be empty. Amount. Should not be Null. Opa. Amount. Should not be Null. E o RenewedAt. Renewed. At. Também não deveria ser Null. E aqui basicamente a gente recebe. A. TransactionId. Não mentira. A gente não precisa receber isso. Porque tem lá como parâmetro. Asubscription.LastTransactionId.

**[08:37]** Asubscription. Do Idate. Deixa eu ver. Do Idate. Aí agora é Concurrency. Asubscription. Get. Ah. Faltou o plano aqui. FinalPlan. A. SelectedPlan. Ponto. Amount. Ponto Price. Ponto Currency. Ponto Code. Price. Ponto Amount. Asubscription.LastRenewedAt. E aí é isso. Aqui. No.

**[09:23]** Renew. A gente vai publicar esse evento. Então asubscription.Renewed. E pegar do comando o SelectedPlan. E lá no teste. Vamos comentar. Vamos rodar nosso teste. E ele passou também. E o próximo agora é o do. Cancel. Então bora lá. O. Cancel. Deixa eu copiar esse evento aqui. E é. Asubscription.CancelIt. Ele vai ter a quantidade de PlanID do Idate.

**[10:10]** Mas não vai ter o resto. Então. Vamos tirar o resto todo aí. E isso aqui tudo a gente também tira. Isso aqui tudo. A gente tira. Isso aqui a gente tira. E aí aqui a gente tira também. Não tem isso. Asubscription.CancelIt. Vamos lá. Aqui a gente vai emitir o evento. Então. This. Asubscription.CancelIt. Passando só. This. E mais nada. E aí aqui. A gente vai tirar. Esse cara.

**[10:57]** E vamos rodar o nosso teste. Show de bola. Então. Passou também. Já temos todos os nossos eventos aqui. Se a gente virar para o Structure. A gente tem cada um dos nossos eventos. Se achou que ficou ruim de ver tudo aqui. Realmente assim. Tem bastante coisa. A gente pode mover aqui para fora. Então. Por exemplo. RecordClass. Se a gente utilizar da IDE. Para. Convert Record to Class. Refactor. Extract. Move inner class. To another class. Deixa eu ver. Então. Refactor. Extract. Move inner class. To another class.

**[11:42]** Deixa eu ver. É mais fácil fazer na Rafa aqui. Vamos criar o nosso. Então. Refactor. Extract. Move inner class. To another class. Deixa eu ver. Então. Refactor. Extract. Move inner class. To another class. Deixa eu ver. Então. Refactor. Extract. Move inner class. To another class. Deixa eu ver. Então. Refactor. Extract. Move inner class. Vamos criar o nosso RecordClass. E vamos colocar isso aqui. Em lugar. Boa. A gente já muda isso aí. A gente já adiciona os permitos na verdade. Insert. Incomplete.

**[12:31]** Trazer pra cá. Renew. Vai fazer a diferença. A gente vai sobrescrever. Trazer pra cá. E por fim. Esse. Trazer pra cá. Boa. E aí aqui a gente vai basicamente. Permits. Subscription. Concealed. Subscription. Created. Subscription. Renewed. Subscription. Incomplete. Aqui agora tá bom.

**[13:19]** Aqui tá bom. E aqui no teste talvez a gente tenha que importar todos os testes. Beleza. Então vou rodar todos os testes agora de novo. Faltou um aqui que eu não tinha visto. Ah tá, agora é na classe. Tem que mexer na classe. Beleza. Então vou rodar todos os testes agora. Agora sim.

**[14:04]** Então todos os eventos estão aqui. Tá bem mais legível né. Fica mais fácil quando tem uma edição etc. Quebra um pouco a complexidade. Então show de bola. Estamos aqui com todos os nossos eventos. Os testes. Ah. Vamos aproveitar pra fazer rapidamente os testes. De cada um deles né. Então. Create. Subscription. Concealed. Basicamente. Na verdade eu vou fazer de um primeiro. E aí depois vocês fazem o dos demais. É importante ter uma cobertura bacana em cima dele. E deixa eu só pegar os testes aqui de ValueObject. Que vai ser muito parecido com algumas coisas.

**[14:51]** Então ó. Given. Na verdade não vai ser muito difícil. Given. Subscription. Não. Vai ser isso sim. É. Eu vou testar direto o construtor. Então. Subscription. Concealed. Given. Deixa eu só ver o que o Concealed vai. Espera aí. Concealed. Beleza. Subscription. Id. AccountId. PlanId. DueDate. OcurredJump. Então. Given. Empty. Subscription. Id. When Instanced. ShouldReturn. Ever. Então aqui ó. Sub. Id. New.

**[15:38]** SubscriptionId. Quer dizer. Na verdade vai ser nulo né. Subscription. Id. Aí depois a gente vai ter o. Var. Expected. Account. Id. New. AccountId. Passando. ACC. PlanId. Ah não. Na verdade é String né. Na verdade é String. Aqui é. String. Plan. PlanId. É um Long. DueDate. É um LocalDate.

**[16:28]** OcurredJump. É tem que ser também. Expected. OccurredJump. E aí é um. InstancedUtils. Now. Expected. SubscriptionId. ShouldNotBe. Empty. Expected. CannotBe. Nulo. Ou Empty. Deixa eu ver como é que tá aqui. Esse é o Cancelled. Empty. Deixa eu ir de bora. Então é Empty. Tá certo. AssertThrows. New. SubscriptionCancelled. Expected. SubscriptionId. Expected. AccountId.

**[17:16]** Deixa eu quebrar aqui. Porque daí acho que. Fica melhor. PlanId. DueDate. OccurredJump. Beleza. Vou dar o teste. Given. Null. Boa. Então aqui. Given. Null. AccountId. Null. E agora esse aqui é o var. 123. AccountId.

**[18:04]** ShouldNotBe. Empty. Próximo. Given. Null. PlanId. Então. Long. Null. Var. Alguma coisa. PlanId. Agora o próximo. DueDate. LocalDate. Null. Var. 123. DueDate. Próximo.

**[18:50]** OccurredJump. Instant. Null. Var. Null. OccurredJump. Boa. Show de bola. Então. Opa. Occurred. ShouldNotBe. Null. Aí.

**[19:37]** Agora passou com sucesso. E claro. Não é só isso. E claro. A gente pode ter o... É. O teste feliz é redundante. Porque, né. Aqui em seta. É o próprio... É uma Record Class. Então não vai fazer muito sentido. Mas. É isso. E aí. Basicamente. Copiar e colar isso aqui. Para todos os outros. Exemplos. Ah. E é interessante também. Na verdade. Fazer. O. Subscription. Então. Subscription. WhenEssentiated. ShouldReturn. Event. Basicamente. Var. A gente vai ter o... O aí da Subscription aqui.

**[20:24]** É. Deixa eu ir lá no... Do status. E trazer um método. Uma Subscription. Só para facilitar. Aqui ó. A gente vai ter isso aqui ó. Esses dois aqui na verdade. Então ó. Var. ExpectedSubscription. Cancel. E a gente vai instanciar. Basicamente aqui ó. New. Cancel. Subscription. Concealed. Actual. Event. E aí a gente vai esperar. Que. Ah. Vamos fazer todas as verificações. Na verdade. Então ó. ActualEvent. SubscriptionId. É igual a. Expected.

**[21:09]** SubscriptionId. Opa. Deixa eu tirar isso aqui ó. Então. É. ActualSubscription. Id. .Value. Ah. ExpectedAccountId. É. AccountId. PlanId. Aí vai ser basicamente. DoIdate. E o. OccurredOn. Vai ser um NotNull. AssertNotNull.

**[21:59]** Show. De bola. Vou rodar esse teste. Então esse é um teste do construtor. Que recebe um event. Que está citando corretamente as propriedades aqui. Bacana. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes e implementação do comando cancel](../m05-agregado-subscription/f335-m05-a07-testes-e-implementacao-do-comando-cancel.md) · [Criando a entidade payment e seus value objects](../m06-agregado-payment/f335-m06-a01-criando-a-entidade-payment-e-seus-value-objects.md) →
