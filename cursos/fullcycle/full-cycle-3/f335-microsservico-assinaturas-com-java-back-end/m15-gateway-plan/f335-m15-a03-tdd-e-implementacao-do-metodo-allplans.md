---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway plan"
aula: 3
titulo: "TDD e implementação do método allPlans"
duracao: "06:04"
status: transcrita
conteudo_id: 13252
video_id: "32f91123-68be-4f67-9fa1-b6e4c59914cb"
temas: []
---

# TDD e implementação do método allPlans

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway plan](f335-m15-gateway-plan.md)

← [TDD e implementação do método save](../m15-gateway-plan/f335-m15-a02-tdd-e-implementacao-do-metodo-save.md) · [TDD e implementação do método existsPlanOfId](../m15-gateway-plan/f335-m15-a04-tdd-e-implementacao-do-metodo-existsplanofid.md) →

## Transcrição

**[00:00]** Bom, com o account, o getByte e o save já pronto, agora a gente pode fazer o nosso querido findAll. E para o findAll a gente vai fazer uma nova SQL statement aqui, eu vou chamar de seedPlans e esse statement vai ser basicamente, vai ter dois planos aqui. Então o GID 1 e o GID 2, o GID 1 vai estar na versão 5, esse vai estar na versão 3, vai ter o free e esse aqui vai ser o plus, gratis para projetos pessoais, ele vai estar ativo true, vrl vai custar 0, essa data vai ser essa mesma, e vou inserir aqui como nulo.

**[01:11]** Depois o plano plus, o plano top, ele vai custar 20, vai estar ativo falso, a gente só vai ter o prêmio no momento. Beleza, então esses dois aqui já são suficientes para a gente, vamos lá no nosso repositório Plano de Autodbc, eu vou até copiar esse statement aqui, vou colocar aqui embaixo, even persisted plans, aqui é, se não me engano, seedPlans, when queries should return, então a gente vai esperar que tenha dois no banco de dados, eu não vou nem colocar um expect daqui, eu vou fazer os expects na mão mesmo, all plans, actual plans, e vamos verificar aqui que .get0 expectedid, deixa eu na verdade fazer um split write aqui, expectedid 1, expectedid, new plan id 1, expected version 5, expected name 3, é grátis,

**[02:54]** para isso ativo true, então vou mudar aqui para true direto, price, new money, brl, e 0, depois, instant.parse isso, assert new para o deleted edge, e instant.parse isso, e aí a gente sabe que aqui tem o T, T, Z, Z, então esse é o plan 0, na verdade até podemos colocar aqui, plan 3, e aí agora a gente vai fazer o assert no plan plus, então o id dele é 2, ele tá na versão 3, ele chama plus, ele chama o plano top, ele tá ativo falso, ele custa 20, e aí as datas aqui, acho que é a mesma data, a diferença é que agora

**[04:42]** ele tem o deleted edge, vou até duplicar aqui, ele tem o deleted edge, aqui, show de bola, então é isso, agora a gente tem que implementar o nosso plan, que é basicamente usar essa mesma SQL aqui, só que sem o identificador, e aí a gente vai buscar, então giz.database.query SQL planmapper, e aí vamos dar o nosso teste, e alguma coisa falhou, vamos ver, planvalue1, ah tá, claro, não mudei aqui, e esse aqui pode ser o getfirst, show de bola, então o nosso teste passou com sucesso, deixa eu ver se tem um getlast, tem um getlast, o getfirst e o getlast, como são dois, então o nosso teste passou com sucesso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [TDD e implementação do método save](../m15-gateway-plan/f335-m15-a02-tdd-e-implementacao-do-metodo-save.md) · [TDD e implementação do método existsPlanOfId](../m15-gateway-plan/f335-m15-a04-tdd-e-implementacao-do-metodo-existsplanofid.md) →
