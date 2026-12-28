---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de Categória"
aula: 9
titulo: "Implementando a mutation de salvar categoria"
duracao: "10:35"
status: transcrita
conteudo_id: 11061
video_id: "cebf1a06-cc30-4a08-a288-aac4123c101f"
temas: []
---

# Implementando a mutation de salvar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de Categória](f334-m05-api-graphql-de-categoria.md)

← [Polimento dos testes e das configurações](../m05-api-graphql-de-categoria/f334-m05-a08-polimento-dos-testes-e-das-configuracoes.md) · [Testes integrados da mutation de salvar categoria](../m05-api-graphql-de-categoria/f334-m05-a10-testes-integrados-da-mutation-de-salvar-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a Mutation, uma Mutation que na verdade acho que nem vai ser usada porque é uma Mutation manual e a gente vai fazer uma integração via Casca, mas de qualquer forma a gente vai fazer essa Mutation aqui agora. Primeiro pra vocês aprenderem e segundo pra gente poder ver persistência e listagem via testes regressivos manuais lá na tela do GraphQL. Acho que vai ser bem legal para o aprendizado e vai ser bem legal pra gente já ir testando manualmente partes do software. E assim, no fim das contas esses tipos de Endpoints, esses tipos de Mutation, elas sempre também são muito válidas, principalmente pra você fazer o gerenciamento, a administração de um cara que às vezes replicou de forma errada.

**[00:56]** Na vida real, em produção, sempre acontece. Esses Endpoints úteis assim são sempre bons. Mas, chega de papo, vamos fazer aqui. Dessa vez a gente não vai começar fazendo os testes, porque eu quero criar com vocês a infraestrutura primeiro, pra vocês aprenderem e conseguirem visualizar melhor o que a gente está criando e depois como a gente vai cobrir esses caras com testes. Então, vamos lá. O que a gente vai fazer? Primeiro de tudo a gente vai criar a Mutation. Então tá vendo aqui que a gente definiu TypeQuery e definimos TypeMutation. Agora a gente vai então estender a Mutation lá dentro de categoria. Lembra que a gente estendeu TypeQuery? Agora a gente vai estender também ExtendTypeMutation.

**[01:52]** Por que? Porque aqui dentro dessa Mutation a gente vai definir quais são os métodos que a gente quer expor pra mutar categorias. E a gente vai expor o método SaveCategory. Esse SaveCategory retorna um Category com exclamação, porque ele sempre vai retornar uma categoria. E ele recebe um Input que é CategoryInput e esse Input é sempre presente. É importante destacar isso. E agora a gente vai definir um tipo, não é um Type, é um Input.

**[02:41]** CategoryInput aqui pra gente. E a gente até pode colocar comentários. Aqui a gente põe comentários com três aspas duplas. Esse cara aqui, por exemplo, ele é a InputToPersist a Category. E a gente até pode colocar comentário aqui também. E a gente vai definir aqui dentro do nosso Input. A gente vai definir basicamente tudo.

**[03:28]** Então a gente vai definir um id. A gente vai definir name como StringRequired com exclamação. A gente vai definir description como String sem ser obrigatório. A gente vai definir o createdAt como String. A gente vai definir o updatedAt como String. E a gente vai definir o deletedAt como String. O createdAt e o updatedAt ele é obrigatório. E a gente vai definir também o active que ele é um boolean. E ele é obrigatório também.

**[04:13]** Só o deletedAt que não é obrigatório e nem o description que também não são obrigatórios. E reparem aqui uma coisa muito importante que eu não estou usando underline aqui. Não estou usando o padrão snake, que é meu case. Snake case, perdão. A gente está usando camel case mesmo, que é minúscula seguido de maiúscula. Porque isso aqui, esse cara precisa dar match. Precisa ser igual ao atributo da classe, a propriedade da classe que a gente vai usar pra desserializar depois. Vou mostrar pra vocês aqui agora. Então o que a gente vai fazer? A gente vai vir aqui dentro de Infrastructure, Category. E por enquanto a gente tem um gateway em memória.

**[04:58]** Então o que eu vou fazer aqui é dar um Alt Insert, Package e Models. E a gente vai insertar aqui um CategoryDTO. A gente vai usar esse conceito DTO mesmo pra depois a gente reaproveitar essa classe em outras ocasiões que mais pra frente vocês vão ver. Então vamos lá. JSON Proper ID, String ID. Deixa eu duplicar isso aqui que a gente vai usar. Name, String Name. Description, String Description.

**[05:45]** IsActive, Boolean, Active. E reparem que pra declarar aqui o JSON Property, eu estou usando com Snake Case sim. Aqui bem underline. Porque quando eu for utilizar essa DTO como desserialização de JSON de uma API REST, ele vai ser Snake Case. Para cá, pro GraphQL, ele não é. CreatedAt, aí aqui a gente vai receber como Instant, CreatedAt, UpdatedAt, Instant, UpdatedAt.

**[06:35]** E por último o DeletedAt, que também é um Instant, que ele é o DeletedAt. E aí aqui a gente vai até construir uns métodos helpers. Category, ToCategory, Return a New Category. E a gente vai passar aqui, ID, Name, Description, Active, CreatedAt, UpdatedAt, e o DeletedAt.

**[07:21]** O que ele está reclamando aqui? Ah tá, aqui ele tem o querido FactoryMethod. .with, que foi de bola. E a gente vai sobrescrever também o Active aqui. Porque Active, diferente de Nulo, aí devolve o Active. De dois pontos devolve True por padrão. Beleza, já estamos aqui utilizando o Category. Ok, então o que a gente vai fazer? Agora a gente vai definir a nossa entrada. Lá no, a nossa Mutation, aqui no Controller. Aqui da última vez a gente declarou o QueryMapping, agora a gente vai declarar um MutationMapping.

**[08:14]** Que devolve um Category, SaveCategory. Lembrando que o nome do método precisa dar Match com o nome da Mutation. Então, SaveCategory. Se a gente for lá no esquema, ele estará como SaveCategory. Aqui a gente vai receber um argument de FinalCategoryDTOInput. Não tem problema, o nome seria diferente. Aqui é CategoryDTO, aqui a gente declarou como CategoryInput. Não tem problema. E o que a gente vai fazer? A gente vai precisar aqui do PrivateFinalSaveCategoryUseCase.

**[09:02]** Vamos utilizar aqui o EdgeConstructorParameter. A gente vai quebrar uma linha aqui, adicionar o Final. E aqui embaixo, Objects.RequiresNoneNull. E aqui basicamente é Input.ToCategory. Home.FinalVar.Category. Igual a esse cara. A gente vai chamar de SaveUseCaseExecuteACategory. E a gente vai retornar a nossa categoria. Simples assim. Fez sentido? Simples assim.

**[09:52]** Então é isso. Vamos aqui revisar. Declaramos o nosso ExtendedType. E vamos fazer um teste. A gente não vai construir o teste nessa aula, vamos construir na próxima. Mas vamos só ver se a gente não quebrou nada. Quer dizer, a gente quebrou porque agora tem uma dependência a mais que a gente precisa declarar aqui. MockBean. Mas vamos ver se essa classe continua executando. Se a gente não esqueceu de nada aqui na declaração. E não, declaramos tudo corretamente. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Polimento dos testes e das configurações](../m05-api-graphql-de-categoria/f334-m05-a08-polimento-dos-testes-e-das-configuracoes.md) · [Testes integrados da mutation de salvar categoria](../m05-api-graphql-de-categoria/f334-m05-a10-testes-integrados-da-mutation-de-salvar-categoria.md) →
