---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 2
titulo: "Teste do Insert do GenreRepository"
duracao: "17:57"
status: transcrita
conteudo_id: 8386
video_id: "f4405517-0030-4f17-8a15-4893f96a3140"
temas: []
---

# Teste do Insert do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Introdução do capítulo](../m09-genres-infra-interface-adapters/f336-m09-a01-introducao-do-capitulo.md) · [Implementando o Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a03-implementando-o-insert-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai descartar a nossa parte prática desse capítulo, a criação do repositório de gêneros. E, bom, bora lá então. A gente vai seguir o TDD, então a gente vai começar pelos testes. E, dessa vez, é mais relevante para a gente os testes de integração. Então, bora fazer com o TDD, com os testes de integração. Ok? Então, primeiramente eu vou aqui nos meus testes de integração. Então, já vim aqui, já abri o repositório, eu já tenho a categoria de repositório. Eu vou criar um carinha novo que vai ser o meu gênero repositório. Vamos lá, criar. Gênero repositório. E aí a gente vai seguir a questão dos testes que a gente sempre segue. Vamos criar o nosso teste e a fixture do nosso teste. Então, ok, class.

**[00:46]** Essa class vai ser uma gênero repositório teste. Ok. Eu vou criar também um gênero repositório teste fixture. Gênero repositório teste fixture. Ok. Perfeito então, esse carinha aqui vai ser public. Esse carinha saindo daqui. Ok, meu gênero repositório teste fixture, minha fixture aí. Essa fixture, ela vai herdar da base fixture. Base fixture. Beleza. Aqui também, né, eu preciso da minha collection. Então vai ser public class gênero repositório teste fixture collection.

**[01:33]** Que vai implementar a nossa i collection fixture. Que vai receber pelo generic a nossa fixture. Ok. Vou só trazer o XUnit aqui. Eu sei, ok. Só avisar que é uma collection definition. Esse carinha. Name of. Ok. Nossa collection fixture. Perfeito. Deixa eu só ver aqui. Na verdade, eu falto. Eu coloquei esse cara aqui. Beleza, ok. Então, vamos lá. Bom, continuando, então a gente vai lá pro nosso teste. Aqui no nosso teste também tem algumas coisas a gente vai fazer. Esse carinha vai ser public. A gente pode tirar esse carinha daqui. Aqui a gente já pode avisar que esse cara.

**[02:18]** Ele vai pegar a collection. Que vai ser o name of da nossa fixture. Ok. E aqui eu já dou o XUnit. Já importei. E aqui eu já sei que eu vou ter um private. Red only. Só que vai ser na verdade a nossa fixture. Gênero repositório test fixture. E aqui vai ser fixture. Fixture. Então a gente vai criar o construtor aqui. Pra gente injetar esse cara. Ok. Criar aqui pro expression. Opa, no check não. Expression body. Ok. E esse cara aqui. Bom, perfeito então. A nossa base está criada. A nossa base da fixture e a nossa base do teste. Então agora bora startar aí o nosso teste.

**[03:04]** Beleza. E bom, a primeira coisa que a gente pode fazer então. É vir aqui no nosso categório repositório. E pegar uma base aqui. Vamos pegar o primeiro teste aqui de base. Que foi um insert. Ok. Um insert. E a gente vai começar a fazer o insert também. Pra já utilizar esse carinha aqui como base. Ok. Tem bastante coisa aqui pra gente importar. Mas vamos começar por aqui. Display. Vai ser insert mesmo. Integration. Infra. Data. Tudo ok até aqui. Esse carinha vai ser general. General repository. Perfeito. O insert aqui está ok. Só trazer o test aqui pra gente. Ok. Corre o fixdbcontext também. Isso vai importar. Fixture. Create dbcontext. Até aqui tudo certo. Example category. Vai ser na verdade general. Example general. Fixture.

**[03:49]** Get example category. Vai ser na verdade get example general. Ok. E vamos criar o nosso get example general então lá na fixture. Pra criar ele a gente pode ir lá no nosso init test ali que a gente fez. Na application. No último capítulo. E pegar uma base aqui. Beleza.

**[04:35]** Aqui está o nosso Fixed Repository. Eu vou criar esses dois carinhas. Esse GetRandom aqui não existe. Na verdade o GetRandom a gente criou lá no Base né. Deixa eu ir lá nele. Vira aqui. Só vou pegar ele. Esse GetRandom aqui. Vai lá para o nosso Repository também. Gera Repository. Fixture. E vamos colocar esse GetRandom aqui. Ok. Domain Entity aqui também existe. Pode dar o Using aqui. Using. Domain Entity. Igual a. FullCycle. Ok.

**[05:31]** Sistema está bom. Beleza. Agora eu já tenho aqui o GetExampleGeneral também. Se eu voltar aqui no meu teste. Meu GetExampleGeneral já vai estar ok. Aí ele criou um CategoryRepository. Aqui a gente colocou Repository. CategoryRepository. Mas na verdade vai ser um GeneralRepository. GeneralRepository. E aqui vai ser um GeneralRepository também. GeneralRepository. Esse repositório aqui é um Elias do Using. Que vai ser lá nos nossos repositórios. Vou criar aqui também. UseRepository. Igual a FullCycle.CodeFlix.Catalog.Infra.Data.RanchedFramework.Repositories.

**[06:18]** Opa, é na verdade ponto. Aqui tem o Category, mas a gente vai criar o GeneralRepository. Beleza. Até aqui. Porém aqui eu também preciso de algumas categorias de exemplo. Por quê? Porque eu vou ter um relacionamento. E como a gente já vai usar um banco de memória, mas já vai usar um banco de fato, uma persistência. Então já vai acontecer de ter aquelas questões das restrições. De poxa, para eu relacionar com a categoria, a categoria tem que existir. Então só para garantir, a gente vai criar aqui também já a listagem de categorias. E inserir essas categorias na base de dados. Então na hora que a gente for dar um insert através do repositório, de fato ele já tem as categorias ali para ele criar. Beleza. Então aqui a gente vai criar também um VarCategoriesListExample.

**[07:10]** Que vai ser igual a nossa fixture. fixture.getExampleCategoriesList. Vamos então ter que criar o getExampleCategoriesList. A gente já deve ter algo parecido aqui no nosso CategoryRepository. Vamos ver aqui na fixture o que a gente tem. getValidCategoryName. getValidCategoryDescription. getRandomBoolean. getExampleCategory. getExampleCategoryList. Exatamente o que a gente precisa. Então vamos pegar aqui. Ok. E vamos na nossa fixture. Ok, vamos adicionar ele aqui também. Essas carinhas aí.

**[07:56]** Perfeito. Então agora eu já tenho aqui o meu getValidCategoryName. getValidCategoryDescription. getRandomBoolean que a gente já tinha aqui. Então posso tirar. Esse carinha vai retornar uma categoria. GetExampleCategory. Então ok, vai retornar uma categoria. Beleza. Esse getRandomBoolean. Na verdade é um get. Então se for ok. E no meu árvore aqui eu posso também importar o link. Belezinha. Então agora o getExampleCategoryList. Ele vai gerar uma lista de acordo com a quantidade de itens que eu passei aqui. Vamos voltar lá no nosso teste. Ok. A gente já tem aqui o getExampleCategoryList. E aqui a gente consegue passar o número de itens que ele vai gerar.

**[08:41]** Eu vou passar 3 então. Vamos só confirmar. É isso mesmo. Beleza. Então ele vai gerar 3 categorias aí pra gente. 3 categorias de exemplo. O que eu farei vai ser. CategoryListExample.ForEach pra cada uma. Category. Vai ser Genre.AddCategory. Opa. ExempleGenre.AddCategory. E aqui vai ser o Category.ID. Ok. Vou quebrar aqui só pra ficar mais fácil. Então ok. Pra cada categoria que a gente criou ali no Genre a gente passou adicionando esse ID de categoria.

**[09:27]** E aí a gente criou um repositório e partiu. Vamos só inserir essas categorias aqui. Primeiro a gente criou as categorias. Vamos inserir elas também. Depois que a gente for dar um insert através do nosso repositório. Já tem as categorias lá. CbContent.Categories.AzureRangeAsync. E a gente manda a galera toda aqui. Então o nosso Category. CategoryListExample. Perfeito. E aqui eu dou um await pra aguardar esse carinha rodar. Beleza. Então aqui já vai adicionar o nosso repositório. Na verdade é a nossa persistência com as categorias. Ok. E aqui na verdade eu vou dar também um Save Changes né.

**[10:14]** Porque eu quis alterações ali. Save Changes aqui. Save Changes. Ok. CbContent.SaveChanges. Beleza. E ok. Adicionei as categorias né. Adicionei aqui o meu Genre. Mas o Genre a gente ainda não mexeu. As categorias eu inseri aí na nossa persistência de exemplo. E tudo certo até aqui então. Então agora realmente bora pra de fato a execução né. Só que aqui em vez de CategoryRepositor. Na verdade é o GenreRepositor. GenreRepositor. Insert. E aqui vai receber o meu exemplo Genre. E um Token né. Qualquer Token aqui. Porque o nosso repositório ele não comita né. As ações que ele fez né.

**[11:00]** A gente dá o Save Changes pra de fato comitar. Ok. Perfeito. E aqui no Assert. O que a gente faz? A gente cria um outro dbContext né. Pra não aproveitar Cache nem nada. Daquele dbContext que a gente já usou. E aí nesse outro dbContext a gente faz os Assert. Pra ver se realmente salvou lá na persistência né. Se eu não estou testando algo que está em memória. Eu só vou criar um carinha novo aqui. Que vai ser o nosso Assert. O nosso Assert. dbContext. Que vai ser igual a esse carinha aqui. Porque a gente vai precisar de ele. Usar ele mais de uma vez. Então. Vou colocar ele aqui. Ok. Aí ele dá um FindAsync aqui né. E exemploCategoryId. Que na verdade agora vai ser.

**[11:46]** GenreExample. Na verdade é exemploGenre. ExemploGenre.id. E aí pegando ele. A gente vai dar aqui o Should. Trazer o FindAssertions. Ok. Então ShouldNotBeNull. O Name tem que bater com o Name aqui do exemploGenre. Description. A gente não tem. Exactive. Tem que bater também com o nosso exemploGenre. Exactive. CreatedYes. Porém aqui eu não vou testar. Os IDs de categorias relacionadas. A gente tem 3. Mas aqui como eu puxei ele direto no dbContext. Ele não vai vir com esses 3. Essas 3 relações. Porque como eu falei.

**[12:32]** A gente vai fazer manualmente para ter total controle. Sobre esse relacionamento. Então quando eu faço assim direto no CategoryFindAsync. Eu não vou ter ali as relações. Com o nosso outro agregado. Isso a gente vai criar uma tabela. E vai criar a modelagem a parte. Vai realmente criar essa modelagem. Que a tabela pivou. Então a gente vai fazer agora. Essa verificação. Do relacionamento. Vai ser var. Genre. Genres. Categories. Na verdade eu posso deixar Genre. Genre, Categories, Relation. Vai ser igual. E aqui eu dou um 8. E vai ser o db. Nosso db. Assert.

**[13:18]** DbContext. Vou dar um ponto. E a gente vai ter aqui um Genres. Categories. Que esses Genres. Categories. Vai ter os nossos relacionamentos. Genres. Categories. UAR. E aqui eu vou colocar o. R de relacionamento. UAR R. R. Vai ser a nossa. Genre. ID. Bater para o nosso. Genre. ID. Genre. . ID. E aqui eu dou um toList. ToList. Belezinha. Esse carinha aqui vai retornar para a gente uma listagem.

**[14:04]** Dos meus Genres. Categories. Que vai ser um modelo. Que vai representar essa tabela pivou. Que vai representar essa relação dos dois. E eu preciso garantir que esse cara. Genres. Categories. . Should. Opa. . Should. . Have. Have counts. Should have counts. E aí ele tem que ter a contagem de quantos. Tem que ser o tanto de categorias que eu coloquei lá. Então esse. Categories. List. Example. . Counts. . Counts. Perfeito. Então ele tem que bater com esse mesmo tanto aqui. E também eu preciso verificar se todos esses itens aqui estão presentes. Aí no nosso. Estão presentes.

**[14:50]** Aí no nosso. Nos itens que veio. Na hora que eu dei aqui o. O Genre. Categories. Relations. Opa. Relations. Aqui. Eu preciso verificar se realmente está batendo com os três que eu preciso ter ali. Agora eu tenho que verificar se são aqueles itens de fato. Ok. Então o que eu vou fazer? Eu vou fazer para cada um desses caras que vier. For. Each. Para cada um. Para cada relação. Relation. O que eu vou fazer? Vou ver aqui. E vou procurar esse mesmo cara lá na minha listagem de categorias. Então. Var. Expected. Category.

**[15:36]** Igual. A nossa listagem aqui. Category. Exist. Example. Ponto. Então. Find também. Is. É. Eu posso dar aqui um. First. Or. Default. Na verdade. First. Or. Default. E aí eu passo. X. Opa. X. X. ID. Vou procurar na verdade. Na verdade. Relation. X. Vai ser a nossa categoria. O ID dela.

**[16:22]** Tem que bater com Relation. Ponto. Category. ID. Ok. Então. O que eu estou fazendo? Estou pegando as categorias que eu já tinha. Que é o Category. Exist. Example. Que eu já tinha antes. E estou verificando se eu tenho onde o ID bate com o ID que está na relação. E aí eu dou um asterisk que esse cara não deve ser nulo. Ponto. Should. Opa. Should. Not. Be. Null. Não deve ser nulo. E bom. Isso já é o suficiente. Porque eu verifiquei. Tem 3 de fato. Eu vou passar em cada uma. Verificando. Se o Category. Exist. Example.

**[17:08]** Tem aquele item também. Se eu tenho 3. Igual. Passei 3. Eu tenho 3. E todos os itens que eu tenho lá. Eu consegui achar aqui no meu Category. Exist. Example. Então quer dizer que está batendo certinho. Está tudo certinho. Beleza. E bom. Esse aqui é o nosso primeiro teste. A gente fez essa parte aqui do Generate Categories. Que é para a gente controlar o nosso relacionamento. A gente vai realmente criar essa modelagem. Porém a gente vai criar essa modelagem só aqui do lado de infra. O lado do domínio não precisa saber de nada disso. Então realmente a gente vai criar só aqui do lado de infra essa modelagem aí. Vai ser bem legal. Ok. Vai fazer um pouco mais de sentido na hora que a gente estiver implementando. Na hora que a gente terminar a implementação. Beleza. E bom. Nessa aula a gente vai ficar por aqui. Vai ficar no teste. E na próxima aula a gente parte para implementar esse carinha que vai ser bem legal. Beleza. Muito obrigado por estar comigo mais uma aula. E até a próxima. Abraçando.

**[17:56]** Valeu.

---

← [Introdução do capítulo](../m09-genres-infra-interface-adapters/f336-m09-a01-introducao-do-capitulo.md) · [Implementando o Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a03-implementando-o-insert-do-genrerepository.md) →
