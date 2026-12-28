---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Subscription"
aula: 5
titulo: "Testes e implementação do comando incomplete"
duracao: "13:09"
status: transcrita
conteudo_id: 12888
video_id: "eaff703b-e5e9-4192-bfe4-9ee2033a8fd0"
temas: []
---

# Testes e implementação do comando incomplete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Subscription](f335-m05-agregado-subscription.md)

← [Testes de transição do subscriptionstatus](../m05-agregado-subscription/f335-m05-a04-testes-de-transicao-do-subscriptionstatus.md) · [Testes e implementação do comando renew](../m05-agregado-subscription/f335-m05-a06-testes-e-implementacao-do-comando-renew.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, fizemos já a nossa subscription, fizemos já o status dela, o comecinho também do conceito de commands. Agora chegou a hora da gente implementar outros comandos, não é mesmo? Tornar ela uma subscription mais complexa. E uma parada que eu gostaria de fazer uma mudança aqui, antes da gente de fato implementar os outros comandos, é o seguinte, esse changeStatus aqui, a gente poderia fazer, na verdade, ele receber uma string e em todos esses cenários onde a gente tem o changeStatus, aqui a gente passaria changeStatus para active, changeStatus para canceled, aqui canceled, active, aqui a mesma coisa, incomplete, aqui a gente muda para canceled, no canceled ele não muda para nada, e no trailing ele muda, ele muda aqui para incomplete, ele muda aqui para active, ele muda aqui para canceled, e aí lá na própria subscription, a gente na verdade aqui chamaria o subscriptionStatus.create passando disso.

**[01:49]** E assim, ele já passa a referência dele mesmo para o status que está criando, a gente encapsula a criação de status sempre aqui dentro da própria subscription, e fica mais fácil aqui para esses chamadores, para essas nossas classes filhas de substatus. Rodei todos os testes, todos passaram, bacana assim, me agrada um pouco mais, facilita aqui para eles e boa. Bom, agora vamos lá, o que a gente vai fazer? O foco da aula de hoje é a gente fazer o método incomplete, o comando de mudar uma subscription para o estado incomplete.

**[02:38]** Beleza? Então é diferente, o comando de mudar ela para incomplete é diferente de mudar o changeStatusIncomplete. O changeStatusIncomplete é uma pequena parte de comandos, ele só muda o status, mas a gente quer de fato aplicar um comando de tornar ela incomplete, tá bom? Tem essa diferença, então vamos lá, o que a gente vai fazer? Vamos abrir aqui o subscription, e vamos lá embaixo, eu vou até pegar o givenValidParams, vou pegar ela inteira, e vou colocar aqui, given activeSubs, ou então um cenário mais comum, então, givenTrialingSubscription, when calls when, executeComandIncompleteComand should transit to incomplete state, é o estado incompleto.

**[04:00]** Então, expectedId, version 0, plain trailing, beleza. Na verdade é o seguinte, ela vai estar nesse status trailing, a gente espera que ela esteja no status incomplete, então deixa eu passar aqui o status trailing, createdDate, updatedDate, dueDate, isso se não me engano a gente não precisa modificar, a gente vai incluir aqui o reason e o lastTransactionId, então esse transactionId aqui, na verdade, eu vou colocar como transactionId aqui vai ser nulo, renewDate, nulo, não vai ter, renewDate, a gente vai setar, e o dueDate a gente pode colocar como localDate.now, como se a gente tivesse vencido hoje, executou o job lá de renovar, e aí vai, justamente vai, na verdade assim, o dueDate não vai fazer diferença se a gente colocar o now aqui em cima, está tudo bem aqui ser now também, porque ele não deveria mudar o dueDate, já que ele não renovou com sucesso.

**[05:16]** O expected, o updatedDate e o nosso querido createdDate, a gente pode passar, o createdDate está ok? O updatedDate está ok também, porque a gente não vai servir de muita coisa. Beleza, é o que a gente vai fazer aqui, então isso aqui, na verdade, eu vou deixar aqui em cima, não é ela o ator principal, e sim o execute passando o new incompleteSubscription, e aí o incompleteSubscription recebe um reason e um lastTransactionId, então var reason, expectedReason, failToChargeCreditCard, por exemplo, então vai ter aqui, expectedReason, expectedLastTransactionId, e o lastRenewDate, ele não tem problema, não vai ser modificado também, podemos deixar aqui, beleza.

**[06:39]** Então vamos passar o comando de incompleteSubscription, e ele deve basicamente ter isso aqui, e ele vai ter um evento sim, então a size, a searchEquals, expectedEvents é igual àquilo ali, e o var expectedEvents é igual a 1, ou seja, ele vai publicar sim um evento, que ele ainda não existe, então ele vai quebrar o nosso teste por conta disso, então o nosso objetivo é deixar o teste quebrando só nessa linha aqui. Beleza, vamos então criar a implementação agora. Ah, tem um detalhe, é o seguinte, o lastTransactionId, expected aqui, vai ser o lastTransactionId, tá bom, e o expectedReason, ok, lastRenewDate, o lastRenewDate, deixa eu ver, ele não muda, então lastRenewDate, ele é nulo aqui também, lastRenewDate, aqui é nulo, e deve continuar nulo, expectedLastRenewDate, só esses dois caras que vão mudar, ou melhor, o status muda também, beleza.

**[08:05]** Então vamos lá, vamos fazer o comando então, executeSubscriptionCommand, a gente vai ter um novo comando aqui, que recebe stringAReason e stringLastTransactionID, vamos até lá o subscription, vamos ter aqui uma nova implementação, que é incompleteSubscription, vou até importar esse cara, e a gente vai ter um apply, só pra ele, que é basicamente incompleteSubscription aqui, e o incompleteSubscription é dis.status.incomplete, ou seja, chama o nosso status pra transitar pro estado incomplete, depois, dis.setLastTransactionID, e a gente vai registrar um novo evento aqui, só que como a gente ainda não tem evento, não vai fazer muita diferença agora, porque a gente ainda não tem, então, todoEmitSubscriptionIncompleteEvent, boa.

**[09:42]** Eu vou até deixar esse todo aqui no newSubscriptionCreatedEvent, porque a gente também vai emitir ali, e esse cara aqui, incompleteSubscriptionImplementSubscriptionCommand, e aqui, claro, a gente também vai adicionar várias ações, então, dis, vou falar que o comando stands, de assertionConcern, dis.assertNotEmpty, aTransactionID, e TransactionIDShouldNotBeEmpty, beleza.

**[10:38]** Fazer a mesma coisa aqui pro status, tá? O status também não deveria estar vazio, beleza. Show de bola, então, vamos ver aqui, vamos importar, importamos nosso comando, vamos rodar o nosso teste, e ele tem que falhar, mas ele tem que falhar por conta de que não tem um evento. Ah tá, o updatedAt, óbvio, então, actualUpdatedAt is after o updatedAt antigo, e a gente vai marcar como assertTrue, e lembrando que pode haver um tema aqui da data não mudar por conta da velocidade de ciclos de CPU, pode acontecer.

**[11:36]** E aí, se isso acontecer, lembra do ThreadLip1 aqui, que eu deixo novamente que eu não curto muito isso, mas é uma das maneiras da gente fazer isso, uma outra maneira também seria injetar um clock mocado dentro da data aqui de updatedAt, mas aí eu acho que já torna complexo demais. Beleza, então o nosso teste tá falhando aqui por conta do domainEvent, e o resto tá fluindo perfeitamente, né, tudo com o comportamento esperado, ele tá fluindo perfeitamente, quando tiver o nosso domainEvent aqui, a gente volta e corrige esse teste quebrando, inclusive já pode até deixar quebrando esse teste aqui também, deixar quebrando só por conta disso por enquanto, porque ainda também não tem isso aqui, ó, e vou deixar isso aqui embaixo também, só que vou deixar aqui, então, Subscription Incomplete, show de bola, então eu vou dar todos os testes aqui de Subscription, todos eles devem passar, quer dizer, todos eles devem quebrar por conta do motivo do evento aqui, que é justamente isso. Então, é isso, a gente vai fazer o teste de implementação de outros métodos de alteração de status de Subscription, e logo em seguida, para finalizar o módulo, a gente faz a implementação dos domainEvents, ok? Então, vejo vocês na próxima aula.

---

← [Testes de transição do subscriptionstatus](../m05-agregado-subscription/f335-m05-a04-testes-de-transicao-do-subscriptionstatus.md) · [Testes e implementação do comando renew](../m05-agregado-subscription/f335-m05-a06-testes-e-implementacao-do-comando-renew.md) →
