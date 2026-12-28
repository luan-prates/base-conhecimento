---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de Categória"
aula: 10
titulo: "Testes integrados da mutation de salvar categoria"
duracao: "13:31"
status: transcrita
conteudo_id: 11062
video_id: "084673ad-1401-4359-96da-66ec8c6bd469"
temas: []
---

# Testes integrados da mutation de salvar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de Categória](f334-m05-api-graphql-de-categoria.md)

← [Implementando a mutation de salvar categoria](../m05-api-graphql-de-categoria/f334-m05-a09-implementando-a-mutation-de-salvar-categoria.md) · [Testes de regressão manual via graphiql](../m05-api-graphql-de-categoria/f334-m05-a11-testes-de-regressao-manual-via-graphiql.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste, o teste integradinho, do método que a gente acabou de expor, da mutation que a gente acabou de expor via GraphQL. Então, bora lá. O que a gente vai fazer aqui? Aqui a gente tem os testezinhos de query. When calls list categories should return. Ok. Agora a gente vai... vou copiar essa estrutura aqui só pra facilitar, mas na verdade a gente vai alterar, a gente vai salvar. Então, given category input when calls save category mutation should persist and return. Ok.

**[01:01]** O que a gente vai fazer aqui? A gente não vai precisar desses caras, page per page, também não vamos precisar de nada disso. Deixa eu remover daqui. O que a gente vai precisar? Vamos lá. A gente vai declarar bastante coisa, porque é aquele padrão. Então, expected id, a gente precisa passar o id na request. Vamos aqui, o id.randomid.toString.replace, tudo que é traço para... opa, string vazia e toLowerCase. Show de bola.

**[01:46]** Isso aqui até poderia virar um id-utils, que a gente não tem mais, mas vamos fazer isso, vamos passar por id-utils aqui. Vamos criar aqui, dentro do infrastructure mesmo, o package utils. E a gente alt-inserte id-utils. Lembra como que a gente faz uma classe aqui, utils, né? Coloca ela como final ou abstract, pra não ser instanciável, e reforça colocando o construtor privado. E a gente vai declarar string id, e a gente vai retornar esse cara aqui, em vez de ser id, né? UniqueId. Legal. E a gente vai usar ele agora aqui, ponto UniqueId. Show de bola.

**[02:48]** Agora, final var, expectedName, vamos lá, aulas, expectedDescription, a melhor categoria, expectedCreatedAt, instance utils, ponto Now. Se bem que, pera aí, vamos ver, a gente já tem o utils lá no domain, né? Então vamos fazer o seguinte, vamos mover esse cara lá pro pacote utils do domain mesmo. Refactor, porque daí eu não preciso criar um package novo aqui, né?

**[03:33]** Tínhamos esquecido que a gente já tinha um package de utils. Show de bola. CreatedAt, UpdatedAt, e a gente também vai usar o DeletedAt aqui, só pra garantir que tá fazendo parse, serialização e desterilização corretamente de todos os atributos. ExpectedActive a gente vai deixar false. Legal, show de bola. Agora o que a gente vai fazer? Já temos os parâmetros aqui, os parâmetros base de comparação. Agora a gente vai definir a nossa query, tá? Então deixa eu apagar isso aqui. O que a gente vai definir aqui? Mutation, saveCategory, que recebe um $input do tipo saveCategoryInputs!

**[04:37]** E aí a gente abre e fecha. As chaves, os colchetes. A gente abre e fecha os colchetes. Beleza. É colchete mesmo? Agora vocês vão pegar, hein? Deixa eu... colchetes, caraca. Não, é chaves, pô. Chaves. Programação. Chaves, é chaves mesmo. Não sei porque eu tava... não sei porque eu vou fundo, né? Enfim, abrimos e fechamos as chaves. Show de bola. Agora, o que a gente vai fazer? A gente vai basicamente declarar aqui o método que a gente vai chamar, que é saveCategory. E o saveCategory recebe quem?

**[05:38]** Input, que é a variável input. O argumento input. Certo? E aqui também a gente pode fazer uma parada extra, que é já definir um alias. Ou melhor, vamos definir um alias já já, quando eu mostrar para vocês o valor do alias. Vamos só recapitular aqui. Então, isso aqui precisa dar match. Deixa eu mostrar para vocês. Deixa eu deixar aberto aqui já, que a gente vai ficar usando isso aqui constantemente. Então, esse método aqui tem que dar match com esse aqui. Isso aqui é só uma label, não precisa fazer match com nada. Isso aqui tem que dar match com esse nome aqui. Show de bola. Então, executamos aqui o saveCategory e a gente pode passar também, com chaves, o que a gente quer retornar dessa categoria.

**[06:34]** Então, por exemplo, esse saveCategory retorna um category. E dessa category a gente pode falar que campos a gente quer, porque por padrão ela retornaria a entidade inteira. Só que a gente não quer, a gente quer apenas o id, o name, sei lá, o description. Ok. Então, é isso que a gente precisa. A gente pode declarar esses caras aqui. Beleza, vamos dar continuidade. O que a gente tem que fazer agora? Na forma como a gente estava fazendo antes, a gente estava usando dessa forma. A gente dava execute, pegava o retorno do retorno, a gente convertia o resultado, pegava esse cara e comparava. Dessa vez eu vou mostrar uma coisa diferente pra vocês. A gente não vai ter retorno, a gente vai usar sim as variables, só que a gente vai passar a variable input.

**[07:34]** E quem que precisa ser o input? O input precisa ser um mapa chave-valor das propriedades. Então, vamos definir aqui em cima. FinalVar input igual a map.off. E pessoal, é obrigatório ser map. Precisa ser map. Se você tentar passar classe, categoria, não vai funcionar. Então, a gente precisa fazer um a um aqui. E por fim, o deletedAt. E lembrando, precisa ser chemoCase e precisa dar match com a DTO, com o atributo da DTO. Isso aqui, tá vendo? Precisa dar match. Beleza, então passamos aqui as variáveis.

**[08:55]** E agora o que a gente vai fazer? Bom, lembra que a gente tá pedindo um retorno aqui? Essa forma que a gente fez, a gente fez a comparação manual, mas a gente pode usar aqui o próprio GraphQL Tester para fazer a configuração. Então, como que a gente vai fazer? Embaixo do execute, a gente vai usar o path. E a gente vai falar que o path, ele é, lembra como que é o path? O path ele é o nome da query que você está executando, pontos, atributos. Então, precisaria ser saveCategory.id. E aí, a gente fala que a entidade, o tipo dessa entidade aqui é do tipo string.class e que ele matches, ou melhor, aqui, isEqualToExpectedId, que é o que a gente passou. E aí, a gente deve fazer isso para todos os outros. Então, name e o description, expectedName, expectedDescription.

**[10:20]** Bacana? Agora, por que eu tinha comentado o lance do alias? Então, tá vendo que aqui tá saveCategory? É ruim, né? Vamos colocar um aliazinho aqui, que a gente aprende uma coisa nova. Category, dois pontos, e aí, a execução. Então, agora a gente consegue usar aqui, Category, como if alias. Legal. Agora, para finalizar, a gente vai usar o nosso argumentMatcher para ter certeza do que o nosso controller está recebendo e está passando para a frente. Então, vamos colocar aqui em cima, aqui embaixo, na verdade, um doNothing when saveCategory executes any. E aí, aqui embaixo, a gente vai dar verify, diz que saveCategory executes captureCapture, actualCategory, e agora, aquilo que a gente já conhece.

**[11:25]** Então, vamos lá. ActualCategory.id igual a expectedId, name, description, vamos primeiro fazer aqui e depois a gente muda o resto. ActiveCreatedAt, UpdatedAt, e DeletedAt. Name, Description, ActiveCreatedAt, Updated, Deleted. Legal. Agora, vamos executar o nosso método, o nosso teste, e ver se ele está passando corretamente.

**[12:17]** Only void methods can do nothing. Opa, pera aí, o nosso save não é void? Ah, o nosso save recebe a categoria e devolve a categoria, perdão. Confundi, achei que ele era void. Então, o que a gente vai fazer? DoAnswerReturnsFirstArg. Ou seja, ele vai simplesmente retornar o que ele recebeu. E aí, vamos voltar lá no nosso GraphQLController, a gente nem precisa fazer essa maracutaria toda, a gente pode já direto dar um return desse cara. Eu achei que ele era void. Agora sim, vamos executar o nosso teste, a gente até pode pôr um breakpointzinho aqui pra ver bonitinho os valores do nosso DTO.

**[13:13]** Input, todos os valores aqui bonitinho. F9, e o nosso teste passou corretamente. Show de bola. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando a mutation de salvar categoria](../m05-api-graphql-de-categoria/f334-m05-a09-implementando-a-mutation-de-salvar-categoria.md) · [Testes de regressão manual via graphiql](../m05-api-graphql-de-categoria/f334-m05-a11-testes-de-regressao-manual-via-graphiql.md) →
