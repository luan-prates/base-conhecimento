---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API plan"
aula: 2
titulo: "TDD e implementação do endpoint de modificar plan"
duracao: "08:12"
status: transcrita
conteudo_id: 13232
video_id: "ef4a303e-9206-47ad-8bf3-5f5ab27ccaea"
temas: []
---

# TDD e implementação do endpoint de modificar plan

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API plan](f335-m12-rest-api-plan.md)

← [TDD e implementação do endpoint de criar plan](../m12-rest-api-plan/f335-m12-a01-tdd-e-implementacao-do-endpoint-de-criar-plan.md) · [TDD e implementação do endpoint de criar subscription](../m13-rest-api-subscription/f335-m13-a01-tdd-e-implementacao-do-endpoint-de-criar.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e bom, fizemos o nosso create plan na aula passada, agora a gente vai fazer o nosso change plan rapidinho. Então, bora lá. A gente tem aqui, vamos começar com o nosso testezinho aqui. Vou copiar o cenário feliz aqui. Então, given valid input when change successfully should return plan id. E aí, deixa eu ver o change plan aqui.inputs, só pra lembrar o que ele tem. Então, deixa eu splitar pro lado. Então, ele vai ter o name, description, currency, price, tem tudo que a gente tem aqui. A única diferença mesmo é o id, que é novo. Então, vou colocar aqui, 1, 2, 3, L. Beleza. Então, aqui ó, change plan. A mesma coisa, change plan output, e aí vai ser aqui a diferença, que é o change plan response. Aqui, ele é um outro cara, então, change plan, change plan. Aqui, para o nosso teste, na verdade, pode ser a mesma coisa, não precisa mudar. Aqui vai ser a mesma coisa. Então, plan test output, vamos chamar assim, simplificado. E aqui vai ser o change plan response. Beleza. Então,

**[01:55]** a gente vai ter tudo isso aqui, mais o id. Então, expected id aqui, e a diferença é que o id vai ficar como um número. Beleza. Então, vai ser plans id, então, expected id, e vai ser um put. Beleza. A gente vai esperar que o location, o location não vai ter location, ele é is ok, e o plan id vai voltar ao identificador. E aí, a gente vai fazer um capture para o change input. Change plan input, change plan input. A gente chamou que é o change plan. Change plan, capture, beleza. E aí, expected id, vai ser o plan id aqui. Ficou de bola. Ah, é plan id, então, esse cara, acho que é melhor a gente modificar para isso, plan id. Beleza, beleza, beleza. Então, agora a gente pode ir lá na nossa REST app, vou copiar isso aqui, vou colocar aqui embaixo. Então, ele é um put mapping com o value id aqui. A gente até pode chamar de plan id, não que a gente vá usar ele,

**[03:36]** quer dizer, é importante a gente verificar que é o mesmo id que está vindo do bot, então, change a plan information. A gente vai chamar ele de change plan, ele vai ter o change plan response e o change plan request. Ele retorna ok. Changed successfully. Então, vamos lá no modo, eu vou copiar o create, só que eu vou colocar aqui, change, e vou adicionar aqui o id, junto da notation, arroba note nulo. E aí, vou modificar esse cara aqui para change plan input. Alguma coisa diferente? O que precisa aqui? Ah, é plan id, beleza. Vou pegar esse cara aqui, vou só chamar de change plan response, vai ser a mesma coisa, a diferença é que ele recebe um change plan output. Beleza. Ficou de bola, então aqui a gente pode importar esses caras já, import, import ali também. E lá na nossa API, no nosso controller, quer dizer, a gente pode implementar esse novo método aqui, e para isso a gente precisa trazer o change plan e incluir no nosso construtor.

**[05:19]** Então, vou colocar aqui, final, e aí vou copiar isso aqui, e vou colocar aqui, a diferença é que aqui é o change plan, a gente vai retornar o change plan response, e aqui, final é o change plan, e aí a gente pode até colocar uma avaliação aqui, red.planid, diferente de planid, que é na verdade, até esqueci de colocar aqui, então o change plan ele tem isso, mas ele também tem o path variable, é long planid. Deixa eu levar esse cara pra lá. Então, final, planid, diferente, throw, new. Aí, na verdade, a gente precisa, seria mais interessante se a gente criasse uma exceção específica pra isso, ah, se bem que a gente não retornar a exceção nenhuma, a gente pode retornar aqui, return aResponsient.forbidden, no fim, pode ser uma domain exception, então, if planid, planidentifier, doesn't, doesn't

**[07:19]** match, throw. Show de bola. E aí, senão ele vai retornar aqui um ok, e sem isso aqui ele já vai retornar ok do body direto, inclusive, a gente nem precisa disso. Pronto, ó, não fica enxuto. Muito bom, é o que ele tá falando pra gente comparar com o equals, beleza. Então, lá no nosso, aqui no nosso cara a gente pode trazer esse cara, e aí a gente já pode executar o nosso teste e ver o nosso change plan em ação. Então, ó, o nosso change plan já está em ação. É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [TDD e implementação do endpoint de criar plan](../m12-rest-api-plan/f335-m12-a01-tdd-e-implementacao-do-endpoint-de-criar-plan.md) · [TDD e implementação do endpoint de criar subscription](../m13-rest-api-subscription/f335-m13-a01-tdd-e-implementacao-do-endpoint-de-criar.md) →
