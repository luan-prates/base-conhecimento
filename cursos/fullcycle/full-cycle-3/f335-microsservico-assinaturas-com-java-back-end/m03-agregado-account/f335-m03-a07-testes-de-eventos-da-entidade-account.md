---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Account"
aula: 7
titulo: "Testes de eventos da entidade account"
duracao: "12:56"
status: transcrita
conteudo_id: 12838
video_id: "e3a25dee-ca16-4c8e-b09e-ce6b4b9cd0fc"
temas: []
---

# Testes de eventos da entidade account

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Account](f335-m03-agregado-account.md)

← [Criando eventos de domínio](../m03-agregado-account/f335-m03-a06-criando-eventos-de-dominio.md) · [Considerações finais e testes dos comandos](../m03-agregado-account/f335-m03-a08-consideracoes-finais-e-testes-dos-comandos.md) →

## Transcrição

**[00:00]** Bom, então, retomando aqui, criamos os nossos eventos de domínio, criamos a mutação da nossa entidade através de comandos, agora tá na hora da gente testar esses dois caras. Então vamos lá, vamos ajustar os testes da nossa account. Primeiro de tudo, aqui dentro de account, eu vou inserir um testezinho, que é account createdTests, e ele vai justamente testar a criação do nosso evento, então, GivenValidPatterns when instant8Event should return it.

**[01:01]** Então, basicamente, a gente precisa de todos os parâmetros de uma account, então eu vou até lá no account, e vou copiar esse carinha aqui, Given, trazer pra cá, var, accountID, e vou até trazer isso aqui também, facilitar aqui, when, then. Então, Given, new account, accountID, quando a gente passa, na verdade, esse aqui vai pra cima, e esse cara a gente não precisa.

**[01:58]** Quando a gente instanciar o new accountEvent, var actualEvent, e aí passando o account, a gente vai ter esses caras aqui, então, expectedAccountID.value, actualEvent.accountID, expectedAccountEmail.value é igual a email, expectedName, fullName é igual aqui a fullName, e por fim, o occurredOn, assertNotNull, actualEvent, occurredOn, e aqui a gente não precisa desse cara, e basicamente é isso, accountID should not be empty, show de bola.

**[03:33]** Eu vou até pegar um cenário de falha aqui, já pra copiar, facilitar, mas aí é basicamente, invalidID, when calls, when instantiates, shouldReturnError, então deixa eu trazer isso aqui, pra cá, e aí o id vai ser nulo, accountID, esse caso a gente não vai conseguir testar, porque a gente valida aqui, então a gente não vai usar esse cara aqui pra testar, a gente vai utilizar o new accountEvent direto, passando as propriedades, new accountEvent passando expected, é uma string né, expectedAccountID, vai passar expectedEmail, como sendo também a string, accountID, email, expectedName, então vai ser, colocar só isso aqui mesmo, não vai fazer diferença, e o expectedOccurredOnInstantiate.null,

**[05:15]** beleza, esse cara não precisa, e aqui a gente vai passar esse cara, e a gente vai receber aqui o accountID, shouldNotBeEmpty, beleza, então validando o id, agora vamos validar os outros né, então são 4 parâmetros, givenInvalidEmail, expectVarAccountID 1, 2, 3, expectedEmail, vou colocar aqui ó, vazio, e aí emailShouldNotBeEmpty, esse aqui é o name, nameShouldNotBeEmpty, name, e por fim, occurredOn, opa só esqueci de popular esses caras né, então aqui, só 1, 2, 3, aqui só 1, 2, 3, e aqui popular com nulo, beleza, vou dar todos os testes, e, opa, occurredOn, e, ah tá, o name, occurredOnShouldNotBeNull, show de bola, então todos os testes aqui do nosso evento passaram,

**[07:02]** agora a gente precisa voltar aqui para o account test e modificar algumas coisas, então por exemplo, given valid parâmetros when calls new account should distanciate and create and dispatch event, então, basicamente, assert, assertEquals, opa, peraí que o Intelij deu uma bugada aqui, então assertEquals, account.domain, event.size, na verdade a gente nem precisa do .size, a gente pode colocar aqui ó, expectedEvents, direto, e a gente tá esperando, basicamente, uma lista de new account created, com os parâmetros, basicamente, ah, mas como tem data, como tem data vai ficar difícil, então na verdade a gente vai fazer o seguinte, a gente vai ter que pegar aqui, vamos colocar aqui que a gente tá esperando um evento, .size, e a gente vai validar cada um desses casos, então getFirst, finalVar, actualEvent,

**[08:54]** deixa eu só ver se não tem aqui, tem aqui no assertEquals, não temos, beleza, então actualEvent, deixa eu trazer aqui para baixo, actualEvent, ponto, podemos validar esses casos também, agregateId, não faz mal, agregateType, deixa eu até modificar isso aqui, porque na verdade isso aqui já não vai fazer muito sentido, a gente até pode colocar aqui ó, expectedEvents, igual a 1, e expectedAggregateType, igual a account, então expectedAggregateType, beleza, agora a gente vai verificar os atributos mesmo, então actualEvent, óbvio né, a gente ainda não sabe qual é o tipo da instância, então actualEvent, vamos fazer o casting direto aqui, accountCreated, beleza, agora sim, accountId, igual a id.value, expectedEmail, expectedName, fullName, igual a fullName, e por fim, assertNotNull, ocurredOn,

**[10:44]** e show de bola, então agora a gente passou a cobrir que ao instanciar uma new account, a gente está criando um novo domenio event, e que esse domenio event é do tipo accountCreated, e a gente está verificando todas as propriedades aqui também, essa verificação de propriedades aqui, ela é até um pouco redundante, se a gente tivesse só a validação de que a gente só instanciou um evento, e esse evento de fato, ele é o accountCreated, né, tipo, se eu pegasse esse cara aqui, assertInstanceOf, accountCreated.class, esse cara, já seria suficiente, porque dentro dos testes do accountCreated a gente está justamente fazendo essa verificação aqui, inclusive isso aqui não está verificando lá, a gente vai até passar pra lá, cadê o accountCreated?

**[11:48]** aqui, até passar pra cá, é, accountId.value, e o type, importante isso aqui também, account, show de bola, na verdade eu vou fazer o seguinte, eu vou até remover daqui, confiar diretamente nos testes mais focais, né, os testes mais narrow, né, mais esculpado do accountCreated, que ele está sendo instanciado corretamente, e não vou fazer essa reverificação aqui, é que eu só verifico que de fato, um único evento foi registrado, e que esse evento é do tipo accountCreated, show de bola, então eu vou mudar todos os testes aqui da aplicação, e, é isso, né, todos os testes aqui do domain já passou, até já.

---

← [Criando eventos de domínio](../m03-agregado-account/f335-m03-a06-criando-eventos-de-dominio.md) · [Considerações finais e testes dos comandos](../m03-agregado-account/f335-m03-a08-consideracoes-finais-e-testes-dos-comandos.md) →
