---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway subscription"
aula: 1
titulo: "Criando o subscription repository"
duracao: "07:55"
status: transcrita
conteudo_id: 13254
video_id: "9ef8b9df-ce51-4521-9bef-cd0dc1a0a806"
temas: []
---

# Criando o subscription repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway subscription](f335-m16-gateway-subscription.md)

← [TDD e implementação do método existsPlanOfId](../m15-gateway-plan/f335-m15-a04-tdd-e-implementacao-do-metodo-existsplanofid.md) · [TDD e implementação do método subscriptionOfId](../m16-gateway-subscription/f335-m16-a02-tdd-e-implementacao-do-metodo-subscriptionofid.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e, bom, bem-vindos a mais um módulo também. Nesse módulo a gente vai fazer a persistência de subscription, o nosso último gator do ponto de vista de repository que está faltando. Então, sem mais delongas, bora lá. Eu vou abrir aqui, vamos começar primeiro, na verdade, pela nossa tabela. Então, a gente tem aqui a tabela de accounts, events, plans, e agora a gente vai ter a de subscriptions. Vou até copiar do plan aqui pra facilitar. Melhor, do plan não, vou copiar do account pra facilitar. A gente tem aqui então o subscriptions, ID char 32 not null primary key, beleza. Version small int default 0 not null, beleza. Aí aqui a gente tem o account ID, a gente tem um relacionamentinho aqui que é do tipo char 32 not null. Não vou deixar nem unique, né, porque o cara pode ter mais de uma subscription. Aí a gente vai ter plan ID, vou até duplicar o account, vou só mudar pra plan ID. Ah, na verdade o plan ID é um int not null, que é o ID do plano. Depois a gente tem status, então status varchar 255 not null. Temos agora as datas, deixa eu até copiar aqui, tem o created

**[01:51]** updated ad, depois a gente tem o dui date, que a gente pode deixar como date apenas, not null. Last renew date, que é um timestamp, o last renew date ele pode ser nulo sim, tá? E o dui date, em tese não pode ser nulo, sempre tem que ter um dui date. E por fim, o last transaction ID, que eu vou copiar esse cara aqui, e vou colocar aqui, então last transaction ID, vou deixar ele como varchar 32, e nullable também, pode ser que não tenha o ID de transação ainda. Então, temos aqui a nossa tabela, ID, version, account ID, plan ID, status, created ad, updated ad, dui date, last renew date, last transaction ID, show de bola. E aí pra essa tabela de subscription a gente também vai precisar de alguns indexes aqui, que a gente pode buscar de maneiras diferentes. E pro, deixa eu ver, pro do plan não precisamos, pro do account, pro do account a gente também acaba precisando, porque a gente pode buscar por idp user, então eu vou até colocar aqui, acho que faltou,

**[03:36]** index accounts user id, idp user id, então quando a gente quiser buscar por idp user id, a gente vai conseguir buscar, show de bola, e acho que também faz sentido buscar por email, a gente não tem, é bom, como a gente não tem não vou nem fazer, não vou nem fazer pra não pesar. E aqui subscriptions, a gente vai ter para o account id, com certeza, opa acho que ali faltou, aqui ó, faltou mudar isso aqui ó, accounts, e aqui é subscriptions, a gente vai ter pra account id, e a gente vai ter pra due date também né, caso a gente queira executar algum job pra buscar todas as subscriptions que estão para vencer, então a gente busca por due date acima ou igual a tal, então é importante ter esse due date também.

**[04:44]** E é isso, beleza, temos a nossa tabela aqui, então agora vamos pro próximo passo que é preparar, criar o gateway na verdade, então vou dar aqui, subscription jdbc repository implement, subscription gateway, e aí ele recebe o arroba repository, e ele tem aqui como dependência um private final database client, database, e private final event jdbc repository show de bola, então aqui é objects.requiresNoneNull, database client, objects.requiresNoneNull, então beleza, isso aqui é o básico, agora lá no in-memory eu vou tirar o arroba component, e beleza, agora vamos lá preparar o teste, vou mandar criar o teste a partir daqui, gateway repository jdbc, vou mandar criar um teste, create test, extends abstract repository test, e aí aqui, deixa eu até ir lá pra lá, pra copiar a estrutura inicial aqui do plank, na verdade é isso aqui,

**[06:24]** pá, e aí aqui a gente espera que tenha o subscription repository, e aqui a gente vai ter a mesma coisa aqui, subscription table, apontando para subscriptions, vamos ter o nosso novo repositório aqui né, e eu vou tirar só o jdbc, subscription repository, subscription jdbc repository, passando também o event repository aqui, vamos ter o count subscriptions, que utiliza o subscription table, e por fim aqui também o nosso getter do subscription, e show de bola hein, vou rodar o nosso primeiro teste aqui, fizemos o nosso migration, fizemos o gateway, fizemos o teste, já está passando, acho que na verdade falta só isso aqui, que a gente esqueceu de colocar nas outras aulas, então subscriptions e plans, show de bola, acho que já estamos prontos para começar a fazer os métodos de teste, até a próxima aula.

---

← [TDD e implementação do método existsPlanOfId](../m15-gateway-plan/f335-m15-a04-tdd-e-implementacao-do-metodo-existsplanofid.md) · [TDD e implementação do método subscriptionOfId](../m16-gateway-subscription/f335-m16-a02-tdd-e-implementacao-do-metodo-subscriptionofid.md) →
