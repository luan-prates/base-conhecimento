---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de Categória"
aula: 6
titulo: "Testes integrados da query de categoria"
duracao: "09:56"
status: transcrita
conteudo_id: 11058
video_id: "8c5d74b0-bc6f-4c8f-8431-c276212b2006"
temas: []
---

# Testes integrados da query de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de Categória](f334-m05-api-graphql-de-categoria.md)

← [Configuração de testes integrados do graphql](../m05-api-graphql-de-categoria/f334-m05-a05-configuracao-de-testes-integrados-do-graphql.md) · [Implementando a query de categoria](../m05-api-graphql-de-categoria/f334-m05-a07-implementando-a-query-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e agora a gente vai finalmente fazer o TDD, fazer os nossos testezinhos para o resolver que a gente ainda nem criou, que a gente vai implementar. Mas vamos começar pelo TDD porque ele é importante. Então vamos lá. Out.insert package. A gente vai criar um package chamado GraphQL, igual lá no admin a gente criou um package chamado API, que hoje até acho ruim o API, poderia se chamar REST, porque o GraphQL também é uma API, não é só que é uma API GraphQL, ele é uma API REST. Aqui a gente vai chamar de GraphQL e a gente já vai insertar uma nova classe chamada CategoryGraphQLControllerTest.

**[00:50]** Esse cara leva a anotação GraphQLControllerTest e aí o que a gente vai fazer aqui, a gente vai mocar o nosso CategoryUseCase, porque a gente vai injetar lá no nosso resolver esse UseCase, afinal a gente vai ter uma listagem lá e eventualmente a gente também vai ter, por exemplo, o GetById, quer dizer, se bem que o GetById a gente nem vai usar, a gente vai sempre listar todas as categorias, dificilmente a gente vai precisar obter informação de múltipla categoria, então vamos por enquanto aqui só com a listagem do nosso querido listagem de categorias.

**[01:41]** O que mais que a gente precisa injetar aqui, a gente vai precisar injetar do WebApplicationContext pra que a gente possa construir o GraphQLTester, que é um client especial pra que a gente possa fazer chamadas GraphQL e ele entregue pra gente esse cara, então GraphQL, aí a gente vai configurar aqui um void setup, a gente vai precisar configurar um beforeEach, a gente vai precisar configurar esse cara, que é o nosso GraphQLTester, então o que que a gente vai fazer aqui, a gente vai usar o mockmvctestclient.bindtoWebApplicationContext.configureClient.baseurl .bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext.bindtoWebApplicationContext

**[06:00]** .listCategoryOutput.from .listCategoryOutput.from Perfeito, agora sim estamos... Está mocado. E só que na real, cadê? perPage sortAndDirect, vamos deixar aqui. Agora sim, when Ah, mentira, antes ainda a gente precisa montar a query que a gente vai passar, né? FinalVar Query Aí a gente vai usar a funcionalidade string de múltiplas linhas. E vamos passar aqui, vamos lá. Categories A gente não vai passar nenhum search Vamos...

**[06:52]** ID Name E o nome de retorno aqui pra mim. Agora sim, no when Dis.graph Que é o ponto Document Query .execute E esse cara tem um FinalVar de 1 ref Ele vai gerar um resultado E aí A gente vai então Pegar esse resultado E chamar .path Categories Que é o nome da minha query Do meu método EntityList Do tipo List CategoryOutput .class E Aí a gente pode Até usar aqui um resize Pra fazer já Umas verificações, mas na verdade A gente vai chamar o get aqui Pra FinalVar Actual Categories E aqui já está no then Vou passar isso aqui Aqui ainda, beleza E aí no then a gente vai chamar O assertions.assertTrue E aquele Cara que a gente já conhece Então, ActualScout.size Igual a Cadê?

**[08:22]** ExpectedCategories.size E ActualCategories.containsAllExpectedCategories E a gente vai rodar esse cara E obviamente ele não Vai passar, né Porque a gente não tem implementado O nosso resolver ainda Qualify Bin ApplicationContext Ah, entendi Como é essa Notation aqui, deixa eu ver Ele já configura Pra gente o GraphQLTester Na verdade, então a gente não precisa De Isso aqui, e a gente pode Insertar direto O GraphQLTester Aqui pra gente Vamos rodar com o debugger Só pra ver se o GraphQLTester foi injetado corretamente E Show de bola, ele foi injetado Transport Cadê?

**[09:32]** DataServices Schema Tem todo esquema, tem todo aqui, beleza Foi injetado corretamente Então, é isso né O nosso método passou, obviamente Ainda não tem nada Então, na próxima aula A gente vai implementar o nosso resolver Finalmente É isso, espero que vocês tenham gostado Vejo vocês na próxima aula

---

← [Configuração de testes integrados do graphql](../m05-api-graphql-de-categoria/f334-m05-a05-configuracao-de-testes-integrados-do-graphql.md) · [Implementando a query de categoria](../m05-api-graphql-de-categoria/f334-m05-a07-implementando-a-query-de-categoria.md) →
