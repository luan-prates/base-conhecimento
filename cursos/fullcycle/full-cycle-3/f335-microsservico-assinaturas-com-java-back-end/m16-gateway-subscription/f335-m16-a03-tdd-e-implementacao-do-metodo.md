---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway subscription"
aula: 3
titulo: "TDD e implementação do método latestSubscriptionOfUser"
duracao: "01:42"
status: transcrita
conteudo_id: 13256
video_id: "c5a71fe5-3f73-496e-840a-8d2897b6da98"
temas: []
---

# TDD e implementação do método latestSubscriptionOfUser

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway subscription](f335-m16-gateway-subscription.md)

← [TDD e implementação do método subscriptionOfId](../m16-gateway-subscription/f335-m16-a02-tdd-e-implementacao-do-metodo-subscriptionofid.md) · [TDD e implementação do método save](../m16-gateway-subscription/f335-m16-a04-tdd-e-implementacao-do-metodo-save.md) →

## Transcrição

**[00:00]** Bom, já na pegada de query, vamos fazer o latest subscription of account id. E também podemos fazer já o new subscription id chamando o idutils.unique aqui. Então, esse aqui eu até vou passar lá pra cima. E agora a gente vai fazer o latest subscription by id. Então, aqui vai funcionar do mesmo jeito. Na verdade, vou colocar aqui, given persisted subscription when queries with account id, when queries latest subscription of account id successfully should return it. Então, a diferença é que agora a gente vai usar esse carinha aqui, que é latest subscription desse cara.get. E deveria funcionar do mesmo jeito. E aqui a query vai ser a mesma coisa. Vou até colocar aqui. A diferença é que a gente tem agora o account id aqui. E a gente vai buscar por account id igual ao account id da consulta.

**[01:19]** Vou até colocar um finalzinho aqui. Finalzinho aqui. Deixa o finalzinho aqui. Largo o finalzinho aí também. E aí vamos rodar os nossos testes aqui. Já rodo os dois juntos. E esse é bastante simples na verdade. Então, tudo passou corretamente o nosso get latest funcionando. Até a próxima.

---

← [TDD e implementação do método subscriptionOfId](../m16-gateway-subscription/f335-m16-a02-tdd-e-implementacao-do-metodo-subscriptionofid.md) · [TDD e implementação do método save](../m16-gateway-subscription/f335-m16-a04-tdd-e-implementacao-do-metodo-save.md) →
