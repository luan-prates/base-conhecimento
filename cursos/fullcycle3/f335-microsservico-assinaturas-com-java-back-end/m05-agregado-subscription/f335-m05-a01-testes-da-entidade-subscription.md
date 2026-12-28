---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Subscription"
aula: 1
titulo: "Testes da entidade subscription"
duracao: "15:50"
status: transcrita
conteudo_id: 12884
video_id: "ca86a89a-5e3a-421c-93ef-982c5a4b0dd3"
temas: []
---

# Testes da entidade subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Subscription](f335-m05-agregado-subscription.md)

← [Criando os gateways de account e plan](../m04-agregado-plan/f335-m04-a05-criando-os-gateways-de-account-e-plan.md) · [Criando a entidade subscription e seus value objects](../m05-agregado-subscription/f335-m05-a02-criando-a-entidade-subscription-e-seus-value.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e bom, fizemos o plan, fizemos o account, agora tá na hora da gente fazer o nosso terceiro agregado e o maior deles, e o último também, que é o de subscription, que é justamente o core do nosso serviço aqui, a assinatura do usuário. Então, bora lá, vamos começar, obviamente, pelos testes, né, então vou colocar aqui a subscription e vou criar um subscription test, boa, e aí eu vou pegar o mesmo descritivo ali do plan, por exemplo, aqui ó, caminho feliz de novo agregado, caminho feliz da restauração de um agregado e caminho de validação, e aí vou até pegar aqui já o primeiro teste, caminho feliz, e vou colocar aqui, boa, então vamos lá, o que que a gente vai ter pro subscription? A gente vai ter um subscription id, que ele vai receber uma string, a gente vai ter o version, a gente vai ter o account id, então vou até trazer aqui pra baixo, expected account id, a gente vai ter o plan id, que

**[01:58]** é um long, no caso, e o plano, na verdade, a gente passa o plano inteiro, então a gente vai precisar, na verdade, de um plano todo, então vamos utilizar aqui um fixture pra isso, a gente vai criar um plano plus pra gente usar em vários lugares aqui, então vamos lá, dentro do fixture, public static final class plans, e aí public static plan return plan.newPlan, e a gente vai passar um newPlan id, que é um long, então vou passar aqui, é um long, isso é um long, beleza, daí vem o nome do plano, então plus, aí vem a descrição, citativo e money, descrição, descrição a gente até pode usar o nosso faker ali, e utilizar um text, ponto, minLength, minLength não vai ser 100, até 1000 vai, depois a gente tem o money, active, true, e o money, newMoney, brl, vamos colocar aqui

**[03:48]** 20 reais, beleza, então temos o nosso plano aqui, vou até quebrar, só pra ter uma legibilidade melhor, beleza, temos o nosso plano plus, expected plan, name, na verdade a gente não tem name, depois do plano a gente tem datas, created at, na verdade o created at como é new a gente não vai ter, então vai ser not new, não vamos ter esse cara agora, nem o updated at, a gente vai ter o status, o status a gente vai ter então var expected status e quando é um novo status a gente espera que ele seja subscription status.trailing, beleza, aí a gente vai ter doidate, lastrenewedate e lasttransactionid, então var expected doidate que é o prazo de vencimento dessa subscription pra fazer uma nova cobrança que vai ser localdate .now.plusdayset, que é basicamente a quantidade de dias que a gente dá como se fosse o trading,

**[05:32]** o teste, teste grátis, poderia ser um mês, enfim, poderia ser qualquer coisa, eu acho que está de trial month, então vamos colocar aqui, plus month, um mês de teste, um mês grátis, expected lastrenewedate, que vai estar nulo na verdade, instant lastrenewedate igual a nulo, e string lasttransactionid igual a nulo também, beleza, expected subscription, subscription.new subscription, e aí a gente vai passar todos esses carinhas, na verdade a gente vai passar só 3, que é o expected subscriptionid, expected id, a gente vai passar o accountid e o plan, expected plan, e aí vai ser a subscription, e aí vamos fazer os nossos assertinhos, então isso aqui não pode ser nulo, id, id, version, version, expected accountid, accountid, expected assert, ah tá, o assert not nulo já tem aqui embaixo,

**[07:18]** deixa eu substituir esses caras, beleza, expected plan id, expected plan.id, plan id, daí a gente tem doidate, expected doidate, doidate, temos também status, então expected status igual a status, só tem um detalhe que é .value, expected price na verdade é o expected lastrenewedate, lastrenewedate, e lasttransactionid, bom, por enquanto, na verdade, esse é o caminho feliz, vamos fazer aqui o caminho preenchendo completamente esse cara, depois a gente faz as validações iniciais,

**[08:58]** que na verdade também é meio besta, mas se não vai ficar muito comprido o vídeo, então vamos fazer agora isso aqui, given valid params when calls with should instantiate, e aqui é new subscription, beleza, então with expected id, expected version, expected accountid, expected plan id, na verdade aqui a gente não precisa mais do plano inteiro, no plan id, 1, 2, 3, aí vem o created edge, então agora sim a gente vai precisar, var expected created edge igual a instantiated.now, updated edge, instantiated.now, updated edge, doidate, status, expected doidate, expected lastrenewedate, expected lasttransactionid, e aí eu vou quebrar aqui, só pra gente conseguir melhorar a legibilidade,

**[10:45]** porque é muita coisa, boa, e esse aqui eu vou colocar uma data também, na verdade, crono unit, crono, vamos ver se trago, deixa eu pegar aqui, crono unit, esse cara, ué, não tem mais o crono unit, crono, crono unit, ponto, sumiu o crono unit, crono unit, que que tá acontecendo,

**[12:29]** ah, claro, eu tô viajando, tô manipulando o instant útil, estava olhando com a cara de local date, por isso que não estava achando os caras, é, por algum motivo, tá com algum problema, a minha versão aqui, crono unit, é, o crono unit não compilou, realmente, algum problema aqui com o meu build, mas já já eu vejo isso, não tem problema, é crono unit 10, e aqui por fim, deixa eu colocar, vou pegar o próprio UID, randomString, boa, e aí vamos fazer as verificações então, assertEquals, para, converter esses dois para assertEquals, expectedCreatedJet, expectedUpdatedJet, expectedPlanID, e acho que é isso aí, ah, é só um detalhe né, então, beleza, vamos só aqui em cima, aqui a gente tem também um, a gente tem também um evento registrado de SubscriptionCreated, né, então,

**[14:19]** deixa eu só pegar exatamente como a gente fez aqui com o do account, que ficou bem bacana, aqui, e a gente vai colocar aqui também, então, expectedEvents, vou colocar aqui, expectedEvents, actualSubscriptionDomainEvents, e accountEvents, na verdade é SubscriptionEvent, SubscriptionCreated, eu vou deixar esses dois comentados, na verdade, só pra gente fazer incremental, então, a gente primeiro faz a classe rodar, compila a classe, garante esses dois métodos, depois a gente adiciona a parte de eventos, e aí coloca os testes do evento aqui também, só pra não ficar muito pesado nas aulas aqui, mas, a gente vai ver isso aqui e vai lembrar a gente de comentar, e a mesma coisa aqui embaixo né, então, no if, a gente vai ter, actualSubscription, expectedDomainEvents, assertTrue, vamos deixar o assertTrue aqui, porque aqui tem problema, então, isEmpty, show de bola.

---

← [Criando os gateways de account e plan](../m04-agregado-plan/f335-m04-a05-criando-os-gateways-de-account-e-plan.md) · [Criando a entidade subscription e seus value objects](../m05-agregado-subscription/f335-m05-a02-criando-a-entidade-subscription-e-seus-value.md) →
