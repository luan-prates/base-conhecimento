---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway subscription"
aula: 2
titulo: "TDD e implementação do método subscriptionOfId"
duracao: "15:11"
status: transcrita
conteudo_id: 13255
video_id: "724d8329-a953-48b1-9d6f-13f9489f19cb"
temas: []
---

# TDD e implementação do método subscriptionOfId

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway subscription](f335-m16-gateway-subscription.md)

← [Criando o subscription repository](../m16-gateway-subscription/f335-m16-a01-criando-o-subscription-repository.md) · [TDD e implementação do método latestSubscriptionOfUser](../m16-gateway-subscription/f335-m16-a03-tdd-e-implementacao-do-metodo.md) →

## Transcrição

**[00:00]** Bom, com o setup inicial do JBC Repository pronto, a gente já pode começar a fazer o teste do primeiro método, que é a subscription of ID. Vamos buscar uma subscription por ID. Então bora lá, vamos aqui para o nosso JBC Repository Test. Eu vou até no account, vou copiar a estrutura inicial dele, que ele vai ser bastante útil pra gente. Então, temos aqui o account, não é account, é subscription do John Doe, pode ser.

**[00:48]** E aí vamos lá, no nosso resources, adicionar um novo diretório chamado subscription, e adicionar um novo arquivo chamado de subscription John Doe, e esse cara vai ser basicamente o que a gente tem lá na nossa subscription table. Então, se a gente abrir aqui pra ajudar, colocar split right, e a gente vai dar um insert aqui então, insert into subscriptions, vamos inserir ID, version, account ID, plan ID, status, created at, updated at, due date, last renew dt, and last transaction ID, beleza.

**[01:56]** Values, e a gente pode colocar, vamos lá no randômico de novo, random UID online generator pra gente copiar um ID randômico, e aí a gente sabe que a gente sempre tira esses comecinhos aqui, beleza, o version 1, o account ID, a gente pode fazer até um relacionamento com o John Doe, então, cadê o account John aqui, vou até copiar esse statement dele e vou colocar aqui, porque daí a gente vai ter esse usuário aqui de 1 pra gente utilizar, então se a gente precisar. Então o account ID é esse aqui, o plan ID, vamos lá no seed plan master também, vou trazer pra cá, seed plan, esse aqui a gente nem precisa mais, o plan ID aqui de 1, status, ela vai tá com, vamos deixar ela com status active, não vai fazer diferença aqui pra gente, created at, updated at, vou pegar essas duas datas aqui também, não vai fazer diferença, o due date, o due date ele é uma data simples, então é só essa partezinha aqui, eu vou colocar um mês na frente aqui, como se fosse acabado de renovar, last renew date, vou colocar

**[03:37]** aqui uma outra data de ontem, e o due date também, vou colocar uma data de ontem, e por fim o last transaction ID, a gente pode também usar um outro ID randômico aqui, e colocar aqui, bacana, e aí é isso aqui basicamente que a gente vai utilizar lá no nosso teste, então, vou colocar aqui pra gente pegar já já. Given persisted subscription, when query successful should return, então vou dar um count em subscription, deveria ter 1, e aí eu vou até abrir o subscription aqui de lado pra gente fazer as verificações, então, expected account ID, ele é na verdade esse ID aqui, expected account ID, o nosso ID mesmo é esse aqui, que é o ID da subscription ID, version 1, deixa eu ir tirando isso aqui, expected plan ID, plan ID 1, plan ID aqui 1, deixa eu até já tirar isso aqui que a gente não vai usar, então, expected active, não, active não, não é mentira, expected status igual a active subscription status

**[05:17]** ponto active, aí agora é a data que é last renewed date, não, pera aí, a gente colocou o created at, instant.parse z, e updated at, vou colocar aqui, z, instant.parse z, e updated at, agora o due date, expected due date, ele é um local date ponto off, que é year, month, então 2024, 5, 27, aí a gente tem agora o last renewed date, z, t, e por fim, mas não menos importante, o last transaction ID, show de bola, beleza, então agora a gente

**[07:05]** vai dar um actual subscription, subscription ID, subscription of ID, expected ID ponto get, então vamos verificar o ID, vamos verificar a versão, vamos verificar o account ID, o plan ID, o status, o created at, o updated at, o due date, o last aqui, e esse cara, então ID version, account ID, plan ID, status ponto valid, created at, updated at, due date, last renewed date, e last transaction ID, porra, bastante parâmetros, mas é isso, tá bom, vamos lá fazer a implementação do método agora, bom, final var, sql, select ID, version, account ID, plan ID, created at, updated at, due date, last renewed date, o last transaction ID, where ID igual a dois pontos, ID aqui, é isso, é isso, vamos chamar

**[09:05]** basicamente o return, dis.database.query1, sql, map.of, ID, subscriptionID.valid, subscription, mapper, e aí vamos criar esse nosso carinha aqui, que é rs, return, subscription.with, e aí as informações aqui, que são rs.getStringID, rs.getIntVersion, rs.getStringID, rs.getIntVersion, rs.getStringID, rs.getStringID, rs.getStringID, rs.getIntVersion, rs.getStringID, rs.getIntVersion, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.get

**[10:58]** StringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.get StringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, rs.getStringID, Falhou.

**[12:30]** Vamos lá ver o que falhou. Failed. Query. Query falhou. Id, AccountID, PlanoCreated e diante. WhereID. Ah não, peraí. Ele não encontrou. Subscriptions. SeedSubscriptionJoe. Statement3. Falhou no Statement3. 3. Value too long for LastTransactionID. Ah, Varying. O que é Varying? Acho que mapeei errado aqui. LastTransactionID. Ah, porque tá como 32, mas na verdade não é 32, é 36. Agora sim, que é um UID.

**[13:21]** Vamos ver. Tá, quase. Mudou o erro, pelo menos. Então, ColumnIDNotFound. SelectID, AccountID, WhereID, pá pá pá. ColumnIDNotFound. Essa me pegou, hein. SelectID, Version, AccountID, WhereID, pá pá pá. Ah, claro, pô. Eu comi aqui o fron, né. Pronto. Subscriptions.

**[14:09]** Buenísimo. Tamo quase, tamo quase. Bad as... Ah, não tá certo. Selection, pá pá pá. From Subscriptions, WhereID. O que que ele tá reclamando aqui agora? Bad security grammar. O que que ele tá falando? ColumnStatusNotFound. Como assim, StatusNotFound? Status. WhereID, Status. Ah, claro, a gente não colocou o status aqui, ó. Status. Beleza. Agora sim, agora sim.

**[14:56]** Então. Vou colocar esse nosso cara aqui pra baixo. E, agora sim, a gente já tem o subscription file de funcionando. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando o subscription repository](../m16-gateway-subscription/f335-m16-a01-criando-o-subscription-repository.md) · [TDD e implementação do método latestSubscriptionOfUser](../m16-gateway-subscription/f335-m16-a03-tdd-e-implementacao-do-metodo.md) →
