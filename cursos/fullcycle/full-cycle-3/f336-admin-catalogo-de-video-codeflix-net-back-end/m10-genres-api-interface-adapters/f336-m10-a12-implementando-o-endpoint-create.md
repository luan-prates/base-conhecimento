---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 12
titulo: "Implementando o endpoint create"
duracao: "06:16"
status: transcrita
conteudo_id: 8695
video_id: "b180c47a-41b5-4bc2-ba2c-e9f603eae573"
temas: []
---

# Implementando o endpoint create

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Teste do endpoint de create](../m10-genres-api-interface-adapters/f336-m10-a11-teste-do-endpoint-de-create.md) · [Teste do endpoint create com relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a13-teste-do-endpoint-create-com-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, nessa aula aqui a gente vai prosseguir, a gente criou aqui o teste do nosso endpoint de update. De forma que a gente vê aqui, o que aconteceu? Ele não criou, como é desesperado, a gente nem criou ele ainda. Deu um nó de forma de 404, ok? E a gente vai criar pelo endpoint barra general, né? Então agora vamos implementar esse endpoint aí. A gente vai ver aqui no service, na nossa API, Controllers, Generals, Controllers. E aqui a gente vai criar também um post na rota direto sem o ID, né? Mas até aqui, não, o update a gente ainda vai implementar, então ok. Vai ser um post, HTTP post. Post, não vai ter rota, vai ser apenas a rota do próprio Controller, que é Generals.

**[00:50]** Ok, status code, 204 no content. Não, quando criar, a gente espera que ele retorne um created, né? Então vai ser status 201 created. Essa é a expectativa, né? E quando der algum ruim, 404, também não, né? Por menos o erro mapeado aqui, a gente ainda não tem um erro mapeado, né? Quando não criar, por algum motivo, a gente vai fazer uns testes sobre erros daqui a pouco, aí nas próximas aulas. Mas por enquanto, né, veio aqui, é, o que ele pode retornar vai ser um 400 bad request, né? Quando a formatação do payload estiver com algum problema. Então vou colocar só aqui. Não vou passar o check, porque ele vai retornar uns 400, né? Porque é o próprio AspNet MVC que vai retornar, então não sei bem qual pode ser.

**[01:38]** Ah, ok, então. Na verdade vai ser um validation, né? Mas a gente não precisa colocar, não, porque não é algo nosso, é do próprio framework. Mas aqui a gente vai ter, então, um create, create general, ok? A gente não vai ter o fromRoute, a gente vai ter o fromBody, ok? Esse fromBody vai ser um createGeneralInput, a gente vai trazer ele lá na nossa câmara de application, ok? CreateGeneralInput, e aqui a gente pode chamar ele de input mesmo. No send, a gente vai mandar esse input diretamente. Ok, em tese, o endpoint não tem muito segredo. Ah, na verdade aqui a gente vai pegar o output desse cara.

**[02:25]** Então var output vai ser igual ao send aqui. O output vai ser um general model output. Então aqui o que a gente retorna, igual a gente fez ali no começo, vai ser um new API response. Então vamos lá, return. Vai ser um ok, na verdade vai ser um created. É um createdAt, na verdade, createdAt. É action, pode ser. A primeira parte aqui do createdAt que a gente vai retornar vai ser o actionName. Na verdade a gente vai usar esse cara aqui, isso. O actionName vai ser o nameOf, e aí a gente passa o nosso get, né? Que é esse cara, getByName.

**[03:18]** Bom, aqui, deixa eu ver se eu preciso passar o nameOf mesmo. Se eu posso passar direto o getByName. GetById, perdão, né? Segundo ponto aqui eu passo o id, que vai ser newId. Igual o id que ele criou ali, o output. Ponto. Id, ok. E o terceiro cara aqui vai ser o body de fato, né? Que aí eu ponho newAPIResponse. E esse API response vai ser o nosso API response mesmo, né? O API response com o output que veio ali. API response aí aqui dentro. Eu coloco, né, que o tipo que ele vai retornar vai ser o nosso tipo aqui, que é o generalModelOutput.

**[04:16]** E aqui eu passo o output. Aqui nesse aqui também, na verdade, eu tenho que falar o tipo aqui, né? TypeOf. E falo aqui o tipo que vai ser um generalModelOutput. Na verdade, um apirResponseGeneralModelOutput. apirResponseGeneralModelOutput. Ok, esse vai ser o tipo de retorno. Aqui o getById que ele está reclamando. Argumento cannot convert from method to group. Bom, acho que aqui vai ter que ser nameOf mesmo. nameOf. getById. Porque aí internamente ele já vai saber fazer ali que é o nosso... que ele foi criado e na url, perdão, no header mesmo ele já traz a rota para bater para ver detalhes desse cara.

**[05:04]** E aqui também já vai ter os detalhes. Vamos ver se aqui está certinho. Aqui em cima também a gente fez um... fez o get aqui, né, que é tornar o API response, generalModelOutput. É isso mesmo, então vamos rodar para ver se agora vai passar o nosso querido teste. Vamos ver. Tcham, tcham, tcham. Beleza, se passar aqui, aí na próxima aula a gente já parte para o create com relacionamentos. Opa, passou certinho, trouxe lá o que a gente esperava no teste, né, que era o output com todos os dados. A gente bateu no banco para verificar se ele salvou no banco também. Também está no banco, então está tudo certinho. O que a gente precisa aí na próxima aula é somente verificar, dar um create também com relacionamentos e ver se vai criar com os relacionamentos corretos.

**[05:56]** A gente faz o que a gente fez lá embaixo no banco, verificar os relacionamentos, ver o output dos relacionamentos também. Então na próxima aula a gente parte para isso aí, para partir para cadastrar com relacionamentos também. Beleza? Bom, muito obrigado por estar comigo mais uma aula. Muito bom. Eu curti bastante essa aula aí, espero que vocês tenham curtido também. Até a próxima, abração. Valeu!

---

← [Teste do endpoint de create](../m10-genres-api-interface-adapters/f336-m10-a11-teste-do-endpoint-de-create.md) · [Teste do endpoint create com relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a13-teste-do-endpoint-create-com-relacionamentos.md) →
