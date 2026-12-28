---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API subscription"
aula: 3
titulo: "TDD e implementação do endpoint de cancelar subscription"
duracao: "12:38"
status: transcrita
conteudo_id: 13240
video_id: "af0a8d6e-773b-4f28-a5e5-1fde0c18fe51"
temas: []
---

# TDD e implementação do endpoint de cancelar subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API subscription](f335-m13-rest-api-subscription.md)

← [Resolvendo accountid com base no usuário logado](../m13-rest-api-subscription/f335-m13-a02-resolvendo-accountid-com-base-no-usuario-logado.md) · [TDD e implementação do endpoint de charge subscription](../m13-rest-api-subscription/f335-m13-a04-tdd-e-implementacao-do-endpoint-de-charge.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e bom, na aula de hoje a gente vai fazer o entry point, o controller, a REST API para o método de cancelar subscription. Então, bora lá! Vamos abrir aqui o nosso REST, subscription REST API, e a gente tem, deixa eu ver também, o cancelsubscription, não o comando, mas aqui, o default cancel subscription. Esse cara aqui que a gente espera como input? Account ID e a subscription ID. A gente espera esses dois caras como parâmetro, mas talvez, na verdade, seja interessante a gente só esperar o account ID aqui, porque a gente vai ter o usuário logado, a gente vai ter que descobrir o account ID do usuário logado, a subscription ID do usuário logado, e depois cancelar ela, na verdade.

**[01:14]** Então, vamos mudar esse cara aqui para não ter, para não, para não, como é que pode dizer, para não conhecer, para não precisar da subscription ID e ele buscar a subscription ID? É, acho que é o mais interessante mesmo. Então, aqui, por exemplo, subscription ID, subscription, subscription of account ID, ou então a latest subscription of account ID, passando o new account ID em ponto account ID aqui, então vamos buscar a latest, ou então subscription not found, e aí aqui a gente não vai ter, no caso, a gente não poderia usar essa mensagem aqui not found, né, a gente teria que ter uma customizada, então, deixa até eu pegar isso aqui, subscription of our account was not found, e aí a gente só precisa, na verdade, do em ponto account ID Beleza, então, a gente, a gente tá recebendo, a gente não recebe, né, o nosso querido, o nosso querido subscription ID, a gente descobre o subscription ID aqui e aí executa o comando de cancelar

**[03:13]** Então, na nossa REST API, a gente pode expor aqui, por exemplo, um put mapping, poderia ser um delete, até poderia ser um delete, mas não sei se, não sei se é semântico o suficiente, porque a gente não vai acabar deletando recursos, a gente só tá cancelando, né, talvez até o, não, acho que um put mapping, beleza, ele é mais semântico, então, value, cancel, subscript, então, subscript barra active barra cancel Beleza, e aí a gente vai chamar de cancel subscription, e a gente não recebe o payload nenhum, sim recebe o usuário logado, né, então, basicamente, a gente vai cancelar a subscription que está ativa, e aí a gente não tem essa subscription na mão, a gente tem que buscar qual é que está ativa Mas, a gente já sabe que é a ativa do usuário, então, beleza, let's cancel, vamos agora para o nosso método, que é basicamente REST API, vamos implementar o nosso, opa, o nosso métodozinho aqui Vamos trazer o cancel subscription, colocar aqui, deixa eu só testar por use case mesmo, beleza, está por use case, então, aqui, objects.requires non-null, e aí, responsient, ou melhor, responsient não, né, calma, vamos deixar nulo ainda

**[05:14]** A gente tem o nosso principal aqui, gis.cancelSubscription.execute, a gente não tem esse cara, vou até fazer da mesma forma que eu fiz ali, então, record.cancelSubscription.input string.accountid.implements.cancelSubscription.input new.cancelSubscription.input.principal.accountid, e aí, ele retorna, createSubscriptionResponse, não, vai retornar o cancelSubscriptionResponse E aí, eu vou até copiar e colar esse cara, né, cancelSubscriptionResponse, ele recebe o cancelSubscriptionOutput, que tem o status e o id da subscription, então, eu vou fazer o mesmo aqui, subscriptionId e o status Out.subscriptionStatus NotEmptySubscriptionStatus E aí, eu vou devolver aqui, então, o cancelSubscriptionResponse.new, e finalVarOut, igual a isso aqui, ou melhor, res, né, e aí, responseEntity.res

**[07:13]** E, o que ele está reclamando, cancelSubscriptionResponse, ah tá, tem que mexer lá em cima, ainda não importou aqui. Boa de bola, deixa eu ver se cabe tudo na mesma linha, cabe tudo na mesma linha. Então, temos o nosso cancelSubscription, aqui funcionando, 200, canceledSuccessfully E aí, vamos lá fazer o testezinho, então, né, subscriptionRespAppTest, a gente vai fazer, vou copiar esse cara, Trazer aqui para baixo, GivenValidAccountId, se bem que não vai fazer diferença o subscription, né, WhenCanceledSuccessfullyShouldReturnSubscriptionStatus, ou ShouldReturnNewSubscriptionStatus Então, a gente tem que mockar esse nosso cara, private cancelsubscription, mockbin, e inclusive também podemos ter um capture para validar, né Capture, cancelSubscription, cancelSubscriptionInputCapture, beleza, então, aqui vai ser o cancelSubscription,

**[09:09]** Nn, respondendo com o cancelSubscriptionOutput, cancelSubscriptionResponse, expected isso com o status, né, então, expected status igual a CanceledSubscriptionStatus.canceled, a gente vai devolver esse carinha aqui, e esse cara é o valid, peraí, apply, apply, não, peraí, coloquei o cara errado aqui, o apply aqui não é nem esse cara, o apply é esse cara cancelSubscription, cancelSubscriptionStringSubscriptionStatus, agora sim, é esse carinha aqui, beleza, vai enviar, não envia nada, não tem nada de payload de entrada, ele é um put subscriptions.active.cancel, esse active até poderia ser omitido, né, mas, ok, não tem location, vai retornar esse cara subscriptions.id, e vai ter também o subscriptions.status, que é igual ao expected status

**[10:51]** e aqui é cancelSubscription, cancelSubscriptionInputCapture, InputCapture, e a gente vai verificar que o account.id é exatamente aquele que a gente passou, então vamos rodar o nosso teste, e o nosso método está feito, mas na verdade eu vou até rodar todos os testes da aplicação porque, ah tá, não é created, é isOk, claro, porque a gente mexeu nessa alteração, a gente mexeu no caso de uso, pra tirar o subscription aí de lá, então possivelmente quebrou os testes daquele caso de uso, eu vou dar aqui uns testes, ele vai test, talvez não compilar quebrou esse teste aqui, porque a ccjonesubscriptionForAccountNotFound, a gente fazia esse mock aqui, mas a gente tem que mockar essa informação aqui tá, com esse carinha aqui né, deixa eu até colocar, ao invés de ser um em aqui, eu vou colocar um eq, como a gente não está verificando, eq, aqui, beleza, então vou rodar de novo todos os testes agora eu vou ver esse cara passar, beleza, era isso que a gente precisava mudar, e show de bola, então todos os testes passaram com sucesso, e a gente já tem o nosso cancel no ar funcionando, até breve

---

← [Resolvendo accountid com base no usuário logado](../m13-rest-api-subscription/f335-m13-a02-resolvendo-accountid-com-base-no-usuario-logado.md) · [TDD e implementação do endpoint de charge subscription](../m13-rest-api-subscription/f335-m13-a04-tdd-e-implementacao-do-endpoint-de-charge.md) →
