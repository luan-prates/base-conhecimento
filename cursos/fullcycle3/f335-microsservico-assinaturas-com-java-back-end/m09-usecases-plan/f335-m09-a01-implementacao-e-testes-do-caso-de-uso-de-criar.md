---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Usecases plan"
aula: 1
titulo: "Implementação e testes do caso de uso de criar plan"
duracao: "10:03"
status: transcrita
conteudo_id: 13219
video_id: "233e55e5-ce1c-4907-aabe-7e037030efda"
temas: []
---

# Implementação e testes do caso de uso de criar plan

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Usecases plan](f335-m09-usecases-plan.md)

← [Implementação e testes do caso de uso de remover account do grupo de subscribers](../m08-usecases-account/f335-m08-a05-implementacao-e-testes-do-caso-de-uso-de-remover.md) · [Implementação e testes do caso de uso de modificar plan](../m09-usecases-plan/f335-m09-a02-implementacao-e-testes-do-caso-de-uso-de.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais um módulo e neste módulo a gente vai fazer os use cases de plan. São dois use cases bem simples e bem rapidinhos. Então bora lá, vamos começar com o primeiro que é vamos colapsar aqui o que a gente está fazendo de account, account já é passado agora a gente vai dar um new package chamado plan e vamos começar com o primeiro que é o create plan. Ele é uma classe abstrata que estende de use case igual a gente já estava fazendo, ele tem uma interface pública de entrada e de saída. De entrada a gente precisa de string name, string description, string double price, string currency e o boolean active. Output, plan id, show de bola, vamos criar um outro package chamado imple e vamos criar o default create plan. Ele estende de create plan, implementa os métodos e a gente tem aqui basicamente o plan gateway.

**[01:50]** Beleza, a gente já sabe que é final e que aqui é object.requiresNoneNude e opa, esqueci de especificar aqui, input do create plan e output do create plan. Aqui é input do create plan e aqui é create plan output. A gente tem um record ftd output que tem o plan id e implementa create plan.output. E aí beleza, então vamos lá, o que a gente vai fazer aqui?

**[02:44]** gis.plan.newPlan, gis.plan.nextId, in.name, in.description, in.active, newMoney, in.currency, in.price. E aí a gente pega tudo isso aqui e coloca no método newPlanWith. Belezinha, então final, aqui a gente vai dar um return, return de plan. E aqui a gente até pode quebrar a linha aqui pelo que for mais conveniente, vou quebrar em 3, tá ótimo.

**[03:34]** Final var, aPlan, gis.plan.save e return new stdoutput aPlan.id. Bastante fácil, hein? Vamos criar o teste, stands e unit test e a gente traz o plan gateway com o arroba mock e aqui a gente traz o default create plan, choiceTarget, injectMocks, public void givenValidInput when calls execute shouldCreatePlan. Beleza, nosso teste.

**[04:35]** Então, a gente tem given, when, then, padrãozinho, já sabemos bem. O que a gente espera de given? Deixa eu abrir o create plan aqui pra gente ver certinho. Que inclusive a gente pode aproveitar pra fazer aqui. E por fim o boolean active. Show de bola, a gente não precisa mais ver.

**[05:24]** Então, final var, ou só var, expectedName, name plus, description, plan, o melhor plano. var price igual a 20, var currency igual a USD e var active igual a true. expectedPrice, expectedCurrency, expectedActive. Bacana.

**[06:15]** Then, this.target.execute, new createPlan, expected, expected, expected, expected. E por fim, final var actualOutput. Beleza, e aí a gente vai ter aqui o nosso assertions, assertEquals, expectedPlanId igual a actualOutput.planId, var expectedPlanId igual a new plan, plan 1, 2, 3. Ah, ele é um long, então 9, 9, 9.

**[07:05]** Vamos lá, moquito.when planGateway.nextId.thenReturnExpectedPlanId. Então com isso a gente garante que o nosso assertion vai passar. Depois, when planGateway.save com N vai responder ReturnsFirstArg. E é só isso que a gente precisa. É só isso que a gente precisa. E a gente pode, claro, verify planGateway.view, na verdade, times 1, save.

**[07:59]** E podemos ter um captor aqui, então private argument captor de plan, captor, arroba captor, captor.captor.getValue, var actualPlan, e podemos fazer as verificações aqui, então assert, vamos lá, assertEquals, expectedPlanId, actualPlan.id, expectedName, actualPlan.name, expectedDescription, actualPlanDescription, expectedPrice, actualPlanPrice, só que o price na verdade é o newMoney, expectedPrice, expectedCurrency.

**[09:07]** E só isso né, newActiveAssertions, active, active, show de bola. Então vamos lá no nosso teste. E o nosso createPlan passou com sucesso. E novamente, essas assertions aqui, elas são úteis no fim das contas, né, tá garantindo que o que a gente passou aqui como input de fato foi passado pro plano. Mas, é, não, a consideração final é que sim, tem que ter, ela é bastante útil, garante que tá sendo criado com os parâmetros corretos que a gente tá passando, e que não tem nenhuma cagada aqui na hora de chamar, por exemplo, isso aqui, né, name, description, active, e só que tudo tá verificado.

**[09:58]** Show de bola. Vejo vocês na próxima aula.

---

← [Implementação e testes do caso de uso de remover account do grupo de subscribers](../m08-usecases-account/f335-m08-a05-implementacao-e-testes-do-caso-de-uso-de-remover.md) · [Implementação e testes do caso de uso de modificar plan](../m09-usecases-plan/f335-m09-a02-implementacao-e-testes-do-caso-de-uso-de.md) →
