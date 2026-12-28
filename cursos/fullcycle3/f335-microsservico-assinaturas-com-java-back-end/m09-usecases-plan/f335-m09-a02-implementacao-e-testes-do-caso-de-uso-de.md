---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases plan"
aula: 2
titulo: "Implementação e testes do caso de uso de modificar plan"
duracao: "09:13"
status: transcrita
conteudo_id: 13220
video_id: "c9a9a0c6-b125-4e52-9981-7470a1d0f19a"
temas: []
---

# Implementação e testes do caso de uso de modificar plan

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases plan](f335-m09-usecases-plan.md)

← [Implementação e testes do caso de uso de criar plan](../m09-usecases-plan/f335-m09-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) · [Implementação e testes do caso de uso de criar subscription](../m10-usecases-subscription/f335-m10-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Bom, na última aula a gente fez o caso de uso de criar o plano. Agora a gente vai fazer um caso de uso de modificar o plano, mas modificar ainda de maneira genérica. Poderia ter vários casos de uso, cada um aplicando um comando, mas como o plano ainda é um crude, vamos criar um de maneira mais genérica mesmo. Então, vou pegar o createPlano aqui, vou copiar e vou colar, e vou chamar de updatePlano. Ou, ao invés de ser só um updatePlan, vamos colocar changePlan. A gente pode mudar o nome e a descrição, não vamos mudar o nome, vamos poder mudar a descrição.

**[00:49]** Pensando no cenário, a gente pode colocar uma descrição mais interessante, teste A-B por exemplo. Vamos poder mudar o preço também, claro, e vamos poder inativar ou ativar conforme a gente deseja. Inclusive, deixa eu ver... A gente nem tem aqui alteração de preço, a gente nem fez esse comando. Aqui, a gente está passando aqui, então vamos fazer o seguinte, vamos voltar, vamos poder editar o name. Name, description active, então name, description active, e vai ter o preço aqui.

**[01:35]** A gente pode, por exemplo, adicionar aqui o preço, não tem problema, a gente faz isso. Vamos lá, agora, default createPlan, vou criar um outro chamado default changePlan. Ou melhor, no changePlan, vamos tirar essa parte do preço aqui, vai. Então já tem que voltar, mudar um monte de coisa, tem que mexer nos testes, mas fique à vontade para fazer isso, é um bom exercício inclusive. Então, vamos colocar só o que a gente pôs lá, que é o name, description e o active. Default changePlan, vamos mudar aqui para changePlan. NewPlanWith não vai ter isso, a gente não vai ter esse cara, é basicamente input.

**[02:21]** Ah, e o input, claro, vai ter que ter o planId, planId aqui, changePlan, changePlanInput, changePlanOutput. Aqui é changePlan e changePlan, beleza. Então a gente vai chamar basicamente o planOfId, input.newPlanId. Ah tá, ele é long, havia me esquecido. Beleza. Se não, or else throw domainException.planWithId% could not be found.

**[03:15]** Formatted in .planId. Beleza, então final var a plan. Pegamos o nosso plano aqui, agora a gente vai aplicar comandos a ele. Então new changePlan, passando in.name, in.description, in.active. Deixa eu ver se o changePlan tem algum tipo de validação, não tem validação. Então se a gente for ao execute, ele aplica o changePlan, basicamente nome que ele vai validar lá. Tá bom, ok. Beleza.

**[04:02]** Então aplicamos o change, agora a gente vai dis.planGated.save e vamos retornar o id. Simples assim, mudamos a, e com isso a gente mudou, a gente pode mudar o name, a description e o preço. A gente não muda e faz o toggle de citatura ou falsa. Mas como a gente já tem aqui o, como a gente já está trabalhando com esses caras, vamos fazer aqui vai. Não vejo problema, então vamos colocar aqui o changePlan. Ele vai receber, na verdade, ele vai receber um, cadê, como é que chama? Money, na verdade chama price.

**[04:50]** Aqui a gente vai colocar new money, e aqui dentro do input vai ter então agora o currency e o double price. E aqui vai ter o in.currency e in.price. Não era assim? String tá, então primeiro é o currency. Beleza. E aí lá no plan, changePlan, opa, lá no plan, changePlan, dis.setPrice, cmd.price, beleza.

**[05:40]** E aí com isso a gente já tem o nosso changePlan aqui. Eu vou, vamos fazer o teste, né, vamos fazer o teste. Inclusive, talvez, copiar esse cara aqui, default changePlanTest. Então, given valid input, when called execute, should changePlan. A gente pode trabalhar com o fixture.plans.plus, como se fosse o var, o plan atual. E a gente vai mudar o nome dele pra planMaster, masterPlan.

**[06:31]** Coloca aqui pra, sei lá, um valor bem caro, ativo true. E o expectedPlanId, consequentemente, é o plan.id. Não vamos ter esse cara. O save vamos ter, vamos ter o plan.of.id retornando, optional.of.plan, then return, opa, then return. createPlan, na verdade, a gente tem que mudar isso aqui pra default changePlan. Esse aqui é changePlan, e temos o plan.id aqui, que é long.

**[07:23]** changePlan, changePlan, expectedPlanId.value, assertEquals, beleza. Verify, save, passando os parâmetros novos. Show de bola. Então, vamos executar o nosso teste. Opa, changingPlan, claro, tá faltando o currency, o money que a gente adicionou. Então, vamos lá, já quebramos um teste aqui. Vamos colocar aqui, expectedPrice, e aí aqui, a gente vai colocar outro price, USD2.

**[08:16]** Show de bola. Então, como a gente quebrou outros testes, vamos rodar todos os testes. Vou dar até um click aqui. VerifyTest. Vamos executar todos os testes da aplicação. Opa, tem um teste quebrado, que eu até tinha visto esse teste quebrado na pipeline. Então, tenho certeza que é por conta da data. Thread.sleep1. Beleza. Show de bola. Até aqui eu falo pra vocês, acho que esse teste tinha um grande potencial de falha, principalmente por conta dessas verificações de datas que a gente faz.

**[09:08]** Então, show de bola. Todos os testes passaram, fizemos o nosso changePlan. Até a próxima.

---

← [Implementação e testes do caso de uso de criar plan](../m09-usecases-plan/f335-m09-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) · [Implementação e testes do caso de uso de criar subscription](../m10-usecases-subscription/f335-m10-a01-implementacao-e-testes-do-caso-de-uso-de-criar.md) →
