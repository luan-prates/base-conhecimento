---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway plan"
aula: 4
titulo: "TDD e implementação do método existsPlanOfId"
duracao: "03:13"
status: transcrita
conteudo_id: 13253
video_id: "179ab452-f4b9-46ab-8a2b-2d4b280088c6"
temas: []
---

# TDD e implementação do método existsPlanOfId

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway plan](f335-m15-gateway-plan.md)

← [TDD e implementação do método allPlans](../m15-gateway-plan/f335-m15-a03-tdd-e-implementacao-do-metodo-allplans.md) · [Criando o subscription repository](../m16-gateway-subscription/f335-m16-a01-criando-o-subscription-repository.md) →

## Transcrição

**[00:00]** Bom, agora, por último, falta o EXISTS BY IG, né, então, bora lá, vou copiar aqui também, vou colocar aqui, GIVEN PERSISTED PLANS WHEN QUERIES SUCCESSFULLY SHOULD RETURN THAT EXISTS. Então, Seed Plan Master, tem um cara lá no banco, EXPECTED, EXISTS, igual a TRUE, vou até apagar isso aqui que não vai fazer diferença pra gente, ah, na verdade a gente precisa do IG, EXISTS BY IG, NEW PLAN IG, um L, e aí, ACTUAL ASSERT EQUALS EXISTS pra isso aqui. E aí o nosso EXISTS, é basicamente isso aqui, EXISTS BY IG, SELECT IG, não precisa nem buscar mais nada, FROM PLANS WHERE IG É IGUAL A IG, e, na verdade, a gente até pode fazer um query diferente aqui, que é, RS, basicamente, a gente pode retornar RS.GET

**[01:40]** STRING IG IS PRESENT. E aqui a gente não precisa ver esse cara, a gente tem o RS aqui, retornando só uma string, não precisa nem ser uma estrutura complexa, porque no fim disso aqui a gente não volta pra nada, né, na verdade. E IS PRESENT aqui, então, beleza, colocar o FINALZINHO aqui, vamos rodar o nosso teste, deixa eu só ver o CID PLAN MASTER qual é o ID dele, ah, é o ID 1 mesmo, então ó, vai colocar aqui ó, ACTOR ID, VAR, e aí eu vou, na verdade eu vou até fazer dois, ó, não vou nem testar esse, GIVEN EMPTY TABLE WHEN QUERY SUCCESSFULLY SHOULD RETURN THAT AUTO EXISTS, então, FALSE COM IG, QUAL CARRIER DEVE TER ZERO AQUI, e aí vai verificar que é FALSE, beleza, então vou rodar todos os testes, vamos ver, e show de bola, então todos os nossos testes passaram, e com isso a gente conclui o PLAN JBC REPOSITORY. Até já!

---

← [TDD e implementação do método allPlans](../m15-gateway-plan/f335-m15-a03-tdd-e-implementacao-do-metodo-allplans.md) · [Criando o subscription repository](../m16-gateway-subscription/f335-m16-a01-criando-o-subscription-repository.md) →
