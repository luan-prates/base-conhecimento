---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Identity provider gateway"
aula: 5
titulo: "Testes e implementação do removeuserfromgroup"
duracao: "03:30"
status: transcrita
conteudo_id: 13444
video_id: "b8071146-f6b2-4633-8659-4dc6b49c199b"
temas: []
---

# Testes e implementação do removeuserfromgroup

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Identity provider gateway](f335-m18-identity-provider-gateway.md)

← [Testes e implementação do addusertogroup](../m18-identity-provider-gateway/f335-m18-a04-testes-e-implementacao-do-addusertogroup.md) · [Job de refresh client authentication](../m19-client-authentication-job/f335-m19-a01-job-de-refresh-client-authentication.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, a gente fez já o add, fizemos o createUser e agora a gente vai fazer o remove. Então, o remove é basicamente copiar o do add e colocar aqui. E aí onde tiver esse adding, na verdade a gente vai colocar removing. Por que? Porque a diferença é só o método aqui, o delete, o resto é a mesma coisa. RemoveUserErrorResponsaObserverWhenTryingToRemoveUserFromGroup Então, essa é a diferença aqui na verdade.

**[00:48]** E aí é o teste, a gente vai fazer a mesma coisa. Então, copiar esse cara. Ah, inclusive, na verdade, vou fazer o seguinte. Aqui em cima, erroResponseObservedWhenTryingToCreateUser A gente deixa mais genérico aqui pra não ter aquele detalhe. Então, beleza. Aqui, vamos copiar. Vou colocar aqui embaixo. Given valid params, when call removeUserFromGroup should be ok. A gente vai esperar aqui, na verdade é um delete. E aqui é um deleteRequested.

**[01:37]** E aí aqui, when calls removeUserFromGroup Delete, deletedRequested. Vamos lá, todos os testes. Talvez algum quebre, não sei se a gente fez um teste. Acho que não fiz um teste pra aquele último cenário lá do createUser. Mas tá tudo bem. Então, opa. Vamos ver, vamos ver. Ah, claro, faltou chamar o método correto. Aqui é o remove. E aqui em cima também. Então, bora lá. Quase.

**[02:30]** Esse aqui. Ah, claro, mensagem de erro. When trying to remove user from group. Agora vai, hein. E aí, eu lembrei que a gente não testou esse método integrado, né. A gente testou ele só mocado. Só os testes unitários aqui, os testes integrados, né. Estamos confiando nos testes integrados. E vai ser meio ruim de fazer um teste simulado. Eu precisaria criar um controller pra chamar esse cara. Pode ser interessante ter um controller internal pra facilitar esse tipo de teste.

**[03:18]** Mas se for necessário, depois a gente faz isso. Combinado? Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes e implementação do addusertogroup](../m18-identity-provider-gateway/f335-m18-a04-testes-e-implementacao-do-addusertogroup.md) · [Job de refresh client authentication](../m19-client-authentication-job/f335-m19-a01-job-de-refresh-client-authentication.md) →
