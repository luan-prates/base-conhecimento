---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 19
titulo: "Implementando erros de validação no update"
duracao: "10:48"
status: transcrita
conteudo_id: 8083
video_id: "3667253d-59af-4ea8-a845-5332778016b8"
temas: []
---

# Implementando erros de validação no update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Implementando endpoint update category](../m06-api-interface-adapters/f336-m06-a18-implementando-endpoint-update-category.md) · [Primeiro teste do endpoint de listagem de categorias](../m06-api-interface-adapters/f336-m06-a20-primeiro-teste-do-endpoint-de-listagem-de.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E, bom, na última aula a gente fez ali a questão do update, né? A gente fez bastante, bastante teste aqui do update. O teste com apenas algumas partes, o teste também com o not found, né? E a gente já implementou esses carinhas. E nessa aula aqui a gente vai implementar aquela questão das restrições, né? Aquela questão lá da... Ah, o mínimo de caracteres, o máximo de caracteres, essas restrições aí. E a gente até já fez, eu até estava olhando aqui, no Create Category a gente criou, né? Create Category API Test Data Generator. E nesse carinha a gente havia criado já um gerador, né? Com os itens ali de... os itens que não estão respeitando as invarianças, né?

**[00:48]** E restrições da nossa agregação de categoria, né? Um nome muito curto, um nome muito comprido, uma descrição muito comprida. E a gente vai seguir bem semelhante com esse carinha aqui que a gente fez, né? Eu vou até copiar esse cara aqui. E a gente vai seguir bem semelhante aí. Então vamos lá. Aqui no nosso Update Category, a gente vai ter o Update Category API Data Generator também. Vamos lá, Add, Class, tá. Bom, vai ser o nosso Update Category, opa, Update Category Data, opa, na verdade Update Category API Test Data Generator. Ok? O nome ficou um pouquinho grande, mas não tem importância, né? O carinha vai ser public, public, esses carinhas aqui. E, ok, a gente vai ter um carinha aqui que vai ser esse cara. Vai retornar um invariable, usar no collection, New Create, aqui vai ser na verdade Update, Update Category API Test Fixture, belezinha.

**[01:58]** Fixture, Get Example Input, a gente até tem um Get Example Input, né? Só que é maiúsculo. Acho que lá acabou ficando maiúsculo. Mas beleza, eu peguei o Get Example Input e aí eu troquei o ID ali, coloquei um ID que não seja válido, que é a mesma coisa. ID não, perdão, né? Coloquei um name que não seja válido, coloquei um name aqui que seria muito grande, aqui eu coloquei um Description que seria muito grande. Enfim, fiz aqui os nossos itens aí que vão retornar ali. Então, são um, dois, três, três carinhas aí pra a gente, três cenários aí que vão retornar ali. Beleza, já tenho aqui o meu Data Generator, fazendo aí, gerando esses carinhas com problemas. Vou copiar aqui o nome dele, né? E lá no nosso teste, o que a gente vai fazer?

**[02:45]** Vamos ter um novo teste aqui, que vai ser, tirar esses espaços aqui entre os testes, se tá tudo certinho, tá tudo certinho. Beleza, esse carinha novo que a gente vai ter, vai ser esse cara, deixa eu quebrar esse espaço a mais aqui, deixa eu quebrar ele a mais, né? Display Name, Error When Not Found. Então, Error When Can't Instantiate Aggregate. Bom, quando não puder instanciar o agregado, joga, retorna um erro com seus detalhes aí pra gente.

**[03:31]** E é isso que vai acontecer, vai retornar um erro quando não conseguir instanciar os agregados ali, ok? Esse carinha, bom, vou até diminuir aqui, esse carinha agora, ele não vai ser mais um Fact, né? Vai ser um Theory. Theory, beleza, Display Name, tal, tal, tal, e agora ele tá falando aqui que ele precisa passar, e como é um Theory, eu preciso passar o que eu espero aqui, na verdade, preciso passar os inputs aqui pra ele testar. Então, o primeiro input vai ser um Update Category Input, mesmo, vou chamar ele de Input, belezinha. O segundo carinha aí vai ser uma String, Expected Message, exato, Expected Message, Expected Details, vai, fica melhor, né?

**[04:16]** Expected Details, opa, certeza não, né? Details, ok? Bom, esse carinha aqui ele tá dando erro porque Theory Method Must Have Attached Data. É, claro, né? A gente precisa passar aqui também o nosso Data, vai ser um MemberData, MemberData, beleza. Aí o MemberData, o primeiro carinha que ele recebe é qual que é o nome do método, né? Então, vai ser NameOf, nossa classe, ponto, o nosso método. Vamos esperar, cadê o nosso método, vamos só trazer aqui. Bom, o Controle Espaço não tá trazendo, Controle Ponto, na verdade, ah, na verdade, ele preencheu com o nome do meu carinha, né?

**[05:09]** Desculpa até, acho que eu dei o Controle C ali nele e ficou, né? É o UpdateCategoryDataGenerator, agora sim, perdão. Bom, aqui a gente tem o nosso GetInvalidInputs, vai ser esse cara, né? Que a gente vai estar trabalhando aí, vai ser esse o método, e aí a gente tem o MemberType, né? Qual que é o tipo, então? MemberType, vai ser TypeOf, o nosso carinha aqui de cima, né? O MemberType vai ser um UpdateCategoryApiTestDataGenerator. Não ficou cumprido aí, mas é pra ser bem expressivo e específico pra esse cara. Perfeito, então ele vai gerar aí vários inputs aí com erro, a gente vai receber esses inputs aqui.

**[05:55]** Ele tá verdinho aqui por quê? Remove, é, não usei ainda, né? Mas então aqui, eu já sei que o input vai vir daqui, será que eu preciso desse input? Não preciso mais. Aqui, ok, aqui eu vou, vou até ter uma categoria, né? E vou, vou pegar uma categoria aqui, vamos pegar aqui uma, é, fazer igual a gente fez aqui. Vou pegar a ExempleCategory, né? Vou pegar a categoria ali, o índice 10, só pra ter uma categoria aí válida. E aí o meu input, input.id, vai ser igual a ExempleCategory.id, só pra eu ter uma categoria válida e um payload válido, pra ele ir até a parte onde ele, até a parte onde ele seta realmente na categoria, né? Aqueles dados, ok?

**[06:45]** Então em vez desse carinha agora eu tenho ExempleCategory.id, ExempleCategory.id, beleza? Agora vai retornar esse carinha daqui, belezinha? O que eu espero, né? Eu espero que o response não seja nulo, com certeza. StatusCode, eu espero agora, receber um 422, né? Que é o próximo ente, beleza? Eu espero realmente que o output não seja nulo também. E já esse cara aqui, eu espero que ele me fale, na verdade eu nem lembro bem o que ele ia me retornar de giro, né? Deixa eu voltar lá no meu, no meu cadastrar, pra ver o que que eu havia colocado de mensagem no create aqui, teste. E a mensagem que esse carinha retorna é one or more validation errors occurred, né? Um ou mais erros de validação ocorreram, ok?

**[07:31]** Na verdade aqui, esses carinhas aqui serão exatamente iguais. Vamos lá, aqui, create category não, aqui, beleza. Esses carinhas aqui, são esses, vamos só confirmar aqui, né? O title vai ser isso, type isso, status isso. Title, type, status. E o detail? O detail vai ser, na verdade, o que veio ali de expected message, né? Então vamos lá. O detail vai ser, na verdade, a expected detail, né? Eu coloquei expected detail no singular porque não são vários. Ok, então já estamos dando, então é isso, né?

**[08:17]** Eu espero que, ao tentar atualizar, ele me retorneu, que veio ali no nosso data generator, e vamos ver aí se tá tudo certinho, se vai rolar. Ok, teste data aqui. Cadê o nosso end-to-end aqui no update? E é esse cara aqui, vamos tentar rodar somente ele, perdão? User. Vai rodar. Vamos lá. Bom, beleza, passou, ou seja, ele realmente deu os erros que eu esperava que tivesse, porque aqui no meu data generator, né?

**[09:09]** Esse input tem que dar o name, should be at least, tal, tal, tal. Esse input, name, should be at least, tal, tal, tal. Input 3, description, né? Should be less, tal, tal, tal. Na verdade aqui, should be less também, né? Então, foi realmente o que ele trouxe ali. Aqui, a gente fechou o update, né? A gente fechou o update quando não encontra categoria, o update quando passa dados que não consegue instanciar uma categoria válida, também o nosso update aí, quando a gente passa tudo válido e ele realmente atualiza ali. Enfim, a gente testou aí, né? Praticamente todos os casos aí do nosso update, eu acredito até que todos os casos aí do nosso update. Então tá belezinha, vamos só lá no controller, porque aqui nesse caso a gente acabou de fazer ele retornar, né? Um 422 é um Process Evoluente.

**[09:54]** Então vamos só avisar aqui, né? Que ele pode retornar um 422 no Process Evoluente também. Vamos aqui, documentação, 422 é um Process Evoluente. Perfeito. E é isso aí, então. Agora tá certinho, né? Tudo aqui retornando bonitinho. Na verdade, eu viajei aqui, eu pus no get, né? Vamos atualizar aqui. Vamos, na verdade, lá no update. Esse cara aqui que é um Process Evoluente. Já ia colocando o lugar errado, já documentando erradas coisas. Mas agora sim, agora tá certinho. Beleza. Então, bom, fizemos aí, fechamos o update. Tá belezinha. E agora na próxima aula a gente parte para o último endpoint, né? Que é o nosso endpoint de listagem ali. Também tem bastante filtro, tem bastante coisa legal pra gente fazer nele.

**[10:39]** Beleza? Bom, espero que você tenha gostado. Muito obrigado mais uma vez por estar comigo aqui mais nessa aula. E estamos juntos aí, hein? Obrigadão, até a próxima aula. Abraço.

---

← [Implementando endpoint update category](../m06-api-interface-adapters/f336-m06-a18-implementando-endpoint-update-category.md) · [Primeiro teste do endpoint de listagem de categorias](../m06-api-interface-adapters/f336-m06-a20-primeiro-teste-do-endpoint-de-listagem-de.md) →
