---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Subscription"
aula: 6
titulo: "Testes e implementação do comando renew"
duracao: "07:19"
status: transcrita
conteudo_id: 12889
video_id: "b4716c5a-924c-4d37-acd1-6d2c816a65bd"
temas: []
---

# Testes e implementação do comando renew

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Subscription](f335-m05-agregado-subscription.md)

← [Testes e implementação do comando incomplete](../m05-agregado-subscription/f335-m05-a05-testes-e-implementacao-do-comando-incomplete.md) · [Testes e implementação do comando cancel](../m05-agregado-subscription/f335-m05-a07-testes-e-implementacao-do-comando-cancel.md) →

## Transcrição

**[00:00]** Bom, fizemos a mudança de estado da subscription, o comando de incomplete subscription, agora a gente vai fazer o próximo que é o renew subscription, ou seja, o pagamento deu erro, foi pra incomplete, agora o pagamento deu bom, aí a gente vai executar o comando renew que vai converter a nossa subscription pra active, então, given trial and subscription when execute, renew command should transit to incomplete state, ou melhor, to active state.

**[00:45]** Beleza, então temos aqui a nossa transaction, temos expected version, account id, plan id, temos o status que vai ser active, created e updated, due date, o due date na verdade deveria ser now.plusmonths1, e o due date aqui embaixo que ela vai estar na subscription eu vou colocar esse now aqui mesmo, que é como se fosse agora, renovou hoje, então a próxima due date deve ser daqui a um mês. Last renew date, o last renew date a gente não vai conseguir fazer uma verificação dele, porque ele estava como nulo, já que não tinha nenhuma cobrança, agora ele tem que ser só not nulo, então, assert not nulo, last renew date, last transaction id, o reason, o reason não existe, e o event, a gente vai esperar um event. Last renew date, last transaction id, beleza. Então, subscription aqui, a gente vai passar o comando renew subscription, o renew subscription ele recebe um id de plano e uma transação, na verdade é um id de plano, recebe um plan e uma transação, então deixa eu trazer aqui, picture.plans.plus, expected plan, e aí o id na verdade é esse

**[02:26]** expected plan.id, e o plan id aqui, vamos fazer um teste, sendo qualquer um aqui, então plano id, 1,2,3, 1,2,3, beleza, por que? Porque o plano id até pode mudar na hora que a gente marcar como renew, vamos supor que o cara mudou, se bem que no renew não, na verdade estou equivocado, o renew ele não vai poder mudar, ele vai ser sempre o mesmo, renew subscription, expected plan, e expected last transaction id, beleza, então vamos criar esse cara, vou até fazer um copy paste aqui do incomplete, vou colocar renew, ele recebe um plan, ou então selected plan, e a transaction id, beleza, transaction id não deveria ser nulo e tampouco rst, então tampouco selected plan, assert not nulo, beleza, beleza, aqui já está, agora a gente tem que fazer a implementação dele, então vou duplicar o apply, e vou colocar aqui esse cara, com import, ele vai fazer a transição para active, a gente vai setar

**[04:12]** o last transaction id, a gente vai setar set doidate, então doidate diferente de nulo, doidate, ou melhor, local date, ponto now, dois pontos, doidate, e fazer isso aqui, ponto plus one month, por que? O que representa isso? Se for, na verdade eu confundi aqui, se for diferente de nulo, é doidate, se não é local date ponto now, mais um mês, por que o doidate, deixa eu só ver, o doidate nunca pode ser nulo, quando eu chamo new, a gente coloca o doidate, na verdade a gente não precisa dessa validação não, o doidate nunca pode ser nulo, então é doidate, ponto plus one month, beleza, dez ponto sete, last renew, instant utils, ponto now, dez ponto sete, last transaction, já está setando a transação id ali em cima, e registrar o evento, era basicamente isso que estava faltando, só que isso vai continuar faltando, então subscription renewed, e aqui a gente vai ter

**[05:55]** o novo cara que é renew subscription aqui, beleza, vamos mudar o nosso teste, novamente o objetivo dele é falhar, mas falhar por que não registrou um evento, e sucesso, ele falou que não falhou por que não registrou um evento, então só recapitulando aqui, então ela estava em trading, a gente vai executar o comando renew, e ele deveria ir para o status de active, então expected id da subscription, expected version, account plan, é esse cara, status, a gente vai esperar que vá para o active, e ele estava no trading, created at, updated at é uma data aqui, doidate, o doidate a gente está esperando que seja o now com o acréscimo de um mês, e o last transaction id a gente está esperando que seja esse, porque a gente estava passando aqui e aqui estava nulo, e o last transaction id também, é isso aí, beleza, então, show de bola, fizemos o teste desse comando, vamos partir para o próximo que é o cancel, e depois fazer a implementação dos events, e aqui a gente, claro né, aqui é outro, então comand renew events, bacana, até já.

---

← [Testes e implementação do comando incomplete](../m05-agregado-subscription/f335-m05-a05-testes-e-implementacao-do-comando-incomplete.md) · [Testes e implementação do comando cancel](../m05-agregado-subscription/f335-m05-a07-testes-e-implementacao-do-comando-cancel.md) →
