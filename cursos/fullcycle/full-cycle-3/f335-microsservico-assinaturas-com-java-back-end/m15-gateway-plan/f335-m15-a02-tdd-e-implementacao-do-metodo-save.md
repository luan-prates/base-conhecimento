---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway plan"
aula: 2
titulo: "TDD e implementação do método save"
duracao: "16:11"
status: transcrita
conteudo_id: 13251
video_id: "cab81693-162e-42be-b3ff-de8b03883277"
temas: []
---

# TDD e implementação do método save

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway plan](f335-m15-gateway-plan.md)

← [TDD e implementação do método planOfId](../m15-gateway-plan/f335-m15-a01-tdd-e-implementacao-do-metodo-planofid.md) · [TDD e implementação do método allPlans](../m15-gateway-plan/f335-m15-a03-tdd-e-implementacao-do-metodo-allplans.md) →

## Transcrição

**[00:00]** Bom, com o primeiro método feito, a gente já pode partir para o próximo, que é o save, né? Então, bora lá. O que a gente vai fazer aqui? Eu vou copiar esse cara, vou trazer ele aqui pra baixo, e aí a gente vai fazer o save aqui. Então, given empty table when insert is successful should be persisted. Então, aqui a gente vai estar zerado, a gente não tem sql, a gente espera isso, o id não tem como a gente esperar, porque o id vai ser aleatório, o que a gente vai chamar é o plan.new plan, passando o plan id como empty, e aí a gente espera basicamente o que mais?

**[01:06]** Name, description, price, a gente até pode, na verdade, fazer o seguinte, ao invés de chamar o new, a gente pode chamar o if. Então, plan.with expected id, expected version, só que eu vou passar o zero pra ele criar, expected name, expected description, expected action, expected price, created yet, updated yet, deleted yet. Então, var plan. Beleza, aí a gente vai chamar aqui o save plan, actual plan, nossa, aqui ficou como actual account, vamos até mudar, actual plan, a gente até pode utilizar aqui pra verificar que nada foi mudado, o expected version aqui é zero, mas o que a gente quer realmente verificar é o dis.plan repository.planofid, new plan id, ou melhor, expected id, .get, e var actual plan, e aqui a gente vai retornar o response plan.

**[02:48]** Vamos verificar aqui, beleza, e o actual plan deve ter todas as informações conforme o esperado ali, é o que foi inserido aqui. Beleza, então, vamos lá no nosso jdbc e vamos fazer a implementação aqui do nosso save, a gente vai fazer basicamente, return plan, a gente vai ter if plan.version == 0, create plan else update plan. E aí vamos criar aqui embaixo esses caras, então, private void create, recebendo um plan, e o update aqui, então, o update recebendo o plan também.

**[03:50]** O create, final var sql == insert into plans, basicamente o mesmo que a gente tem aqui, e aí a gente até pode fazer de múltipla linha, .values, .id, .version, .name, .description, .active, .currency, .amount, .created at, .updated at, .deleted at, execute update passando sql plan, vamos criar o método aqui, e retorna um int.

**[05:05]** E aí, esse aqui de update, a gente já sabe, database.update sql params, e o params é final var params igual new HashMap de string com object. E aí a gente simplesmente dá um return nesse cara, e o params.put a gente coloca aqui, então id, na verdade o id, a gente tem que verificar, if plan.id diferente de plan id.empty o plan id.empty, ele tá nulo, pá pá pá, a gente até pode fazer a verificação, é, na verdade vamos fazer com equals, se não for equals, a gente coloca o id aqui.

**[06:26]** plan id.value, podemos até deixar por último esse cara, não vai ter problema, params.put version igual a plan.version params.put name, description, active, currency, .amount, .created at, .updated at, .deleted at, então version, name, description, active, price.currency, .get value, .get, currency code, price.amount, .created at, .updated at, .deleted at, pá pá pá, beleza, update, show de bola, e aí a gente vai chamar basicamente o executeUpdate, e aí aqui a gente vai fazer o nosso update também diferente aqui, então ao invés de insert, é um update, plans, vamos, deixa eu, é bom, posso até usar esse cara aqui, set, vou selecionar, selecionar, quebrar linha,

**[08:25]** então, dois pontos aqui, dois pontos id, id não, porque o id a gente não edita, aqui quebra linha, o version, ele é esse cara aqui, name, muda só esses, .created, .updated, .deleted, e por fim, where id é igual a dois pontos id, and version é igual a dois pontos version, e aí a gente tem que verificar aqui, if, igual a zero, throw new illegal argument, zero rules affected, na verdade, o que a gente colocou no outro, deixa eu ver, no account repository, a gente lançou um illegal argument, beleza, tenho dúvidas quanto ao illegal argument aqui, mas beleza, plan with id and version was not found, plan.id.value, plan.version, e show de bola, temos o nosso create e o nosso update aqui implementado, vamos lá para o nosso testezinho, então, empty table, deveria insertar a informação, vamos ver o que deu aqui, no value supply created, no value registered for key, created at, dentro aqui do nosso,

**[10:21]** aqui, aqui, aqui, deixa eu ver como é que tá lá em cima, tá tudo sim, beleza, vamos lá, agora vai, show de bola, então o nosso create funcionou, já armazenou e já fizemos a verificação, agora vamos fazer o mesmo para o update, a gente já verifica também o update, given persisted plan when update successfully should be persisted também, enfim, a gente vai esperar que tenha 1, a gente vai esperar que seja esse carinha, vou usar o mesmo, se equal aqui, beleza, então vai ter 1, eu acho que é a mesma informação, deixa eu trazer aqui, mesma informação, só que a gente vai mexer, então a gente vai esperar que o version seja 2, vou esperar que seja plus, o plano plus, eu vou deixar como active true, eu vou deixar como money, vou mudar também, USD, e vai ser 5, eu vou mudar a data para dia, sei lá, 27, passado mesmo, não tem problema, 27, vou deixar ele ter dead mesmo que fique inconsistente aqui,

**[12:11]** mas para garantir que ele está atualizando corretamente a informação, esse plano, deixa eu pensar, é save expected version, na verdade é 1, que é o que está lá no banco, a gente vai obter a informação, beleza, atualizar, expected version 1, expected version aqui, show de bola, então vamos rodar o nosso teste, e aí ele caiu aqui no update, no metodo update, ele ficou aqui, e opa, alguma coisa não mudou, então bad sql grammar, vamos ver o que eu fiz de cagadinho aqui, que eu não reparei, update plans, set version, where id and version, version mais um, name, description, act, está faltando as vírgulas, vírgula, vírgula, vírgula, vírgula, vírgula, vírgula, vírgula, vamos ver de novo, agora sim, show de bola, muito bom, e só para ter aqui a certeza, a gente pode fazer o seguinte, vou copiar isso aqui,

**[14:06]** e vou, ao invés de ter essa verificação aqui, a gente pode até ter ela também né, mas a gente pode fazer o seguinte, vamos verificar aqui, dis.plan repository, plan of id, vou utilizar esse cara, expected id.get, var persisted plan, e aí a gente pode colocar todos os assertions aqui, só para ter certeza de que a gente está de fato alterando as informações, expected name, expected description, expected active, expected price, expected age, expected, expected, e aí a gente usa esses carinhas aqui, então, active, esse cara pode ser assert false, show de bola.

**[15:49]** Então, o que é isso, a gente está verificando que a informação do banco é de fato a que a gente imagina, e depois a gente está passando os novos valores, e verificando que os novos valores estão de fato persistindo, então isso aqui é um teste bem completo, a gente sabe que qualquer mudança agora vai estar coberto. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [TDD e implementação do método planOfId](../m15-gateway-plan/f335-m15-a01-tdd-e-implementacao-do-metodo-planofid.md) · [TDD e implementação do método allPlans](../m15-gateway-plan/f335-m15-a03-tdd-e-implementacao-do-metodo-allplans.md) →
