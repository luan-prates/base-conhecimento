---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 1
titulo: "Testes e2e da criação de gênero"
duracao: "08:55"
status: transcrita
conteudo_id: 8946
video_id: "35a2d2a1-a20e-44ba-88b1-f9525002a0f5"
temas: []
---

# Testes e2e da criação de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Testes de desserialização da classe creategenrerequest](../m14-api-de-genre/f330-m14-a15-testes-de-desserializacao-da-classe.md) · [Criando dsl para os mocks e2e](../m15-testes-e2e-de-genre/f330-m15-a02-criando-dsl-para-os-mocks-e2e.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula aqui do nosso curso de microserviço administrador de cartálogo em Java. Então, na aula de hoje a gente vai continuar da onde a gente parou e a gente vai iniciar o módulo de teste end-to-end para finalizar o nosso querido gênero. Então, bora lá. Já estou aqui no código, a gente já tem uma pastinha de end-to-end, então eu vou criar uma outra pastinha dentro de end-to-end, nome de categoria, chamada Genra. Beleza. Então, aqui a gente vai criar, seguindo o mesmo padrão do de categoria, a gente vai criar Genra end-to-end test. Beleza. Bom, aqui mantendo tudo, vai ser tudo igual, mesma receitinha de bolo, então a gente vai colocar end-to-end test e test containers. Legal. Vamos ver só o que mais que tem aqui. Então, a gente vai precisar disso, vamos precisar estartar o container do MySQL e vamos precisar setar qual é a porta que ele está rodando. Então, eu vou copiar e colar aqui para facilitar. A gente vai precisar do Genra repository também. Beleza. Então, já temos aqui o básico para começar a executar os nossos testes end-to-end para o gênero. Então, vamos começar a colocar o primeiro método aqui. Vamos começar, assim como de categoria, a gente começou por criar, pela criação. Então, vamos lá.

**[01:35]** public void asacatalogadmin I should be able to create a new Genra with valid values. Ok. Então, vamos anotar com o arroba test. Beleza. Então, vamos lá. Receitinha de bolo aqui não tem segredo. A gente vai fazer para todos os testes igual fizemos ali para o de categoria. Então, eu vou copiar esses caras aqui. Vou trazer para cá. Esse cara é o Genra repository. Given, a gente vai meio que precisar criar aqui, porque não tem.

**[02:23]** Então, vamos lá. Vamos trazer aqui para cá. Vamos renomear para Given a Genra. Retorna Genra ID. Nome, descrição, não tem mais descrição. Então, vamos tirar o description. IsActive e ele recebe também uma lista. Deixa eu colapsar isso aqui para a gente enxergar melhor. Uma lista de categoria ID, que são as categorias que a gente pode referenciar dentro do nosso querido gênero. Então, create GenraRequest. Ele recebe categories, active e name. Então, aqui seria categorias. Como a gente está trabalhando com categoria ID e ele recebe uma string, a gente precisa criar um métodozinho útil. E a gente já pode criar um métodozinho útil que seja genérico para a gente usar nos outros lugares, porque esse métodozinho útil aqui a gente já está criando em várias classes. Então, de repente é interessante a gente unificar e utilizar como um útil aí. Então, eu vou mostrar para vocês como criar esse métodozinho útil de maneira genérica. É basicamente um shortcut para o map. Então, vamos lá. A gente precisa de dois tipos genéricos, R e o T, que é o tipo atual. Então, eu vou colocar o nome de A. Então, o tipo atual e o tipo de destino. Então, a gente tem o resultado.

**[03:52]** Vai ser a lista do tipo destino. Vamos chamar de MapTo. E aí, o primeiro parâmetro vai ser a lista do tipo atual. Então, actual. E a gente vai ter uma função mapper, que a gente vai chamar de mapper, que vai mapear o objeto do tipo atual para o tipo de destino. E aí, normalmente a gente chama isso de mapper. E é basicamente retornar. Então, actual.string.map e passa o mapper to list. Beleza. Então, é assim que a gente cria uma funçãozinha para fazer um shortcut. E a gente pode usar como? A gente pode usar assim, mapTo, passa a categoria e aí passa qual é a função mapper, que é a função getValue, que vai mapear de categoria de para string. Beleza. Aqui a gente vai mudar para gêneros. Aqui genres. E beleza, temos o nosso given a genre. Então, aqui a gente vai usar esse cara.

**[05:00]** ExpectedName, vamos colocar ação, description, não tem, e finalVar, expectedCategories, igual a list, off. Vamos colocar uma lista vazia, depois a gente inicializa esse cara. Depois a gente faz um outro teste, já inicializando com categorias preenchidas. Então, beleza. GenreRepository, given a genre. ExpectedName is active in categories. O que ele está reclamando aqui? Deixa eu ver. Ah tá, faltou o throwsException. Beleza. Esse cara não tem, a gente vai ter aquele nosso querido assertTrue. Lembram deles? Então, assertTrue, basicamente, expectedCategories.size == actual, vamos renomear esse cara aqui, actualGenre, actualGenre.getCategoriesIds.size E aí, depois disso, ee, expectedCategoriesContainsAllCategoriesIds. Ok, show de bola.

**[06:20]** Então, esse é o nosso assertTrue aqui. Ele está ressaltando aqui porque é sempre zero, mas não tem problema. Assim, mantém o padrão para o próximo teste, que a gente vai precisar do mesmo assert aqui. Beleza, então, temos aqui o nosso cara. Vamos ver se ele vai passar bonitinho. E enquanto ele está executando aqui embaixo, vamos criar o próximo teste, que é criar com categoria. Então, a gente criou sem, agora a gente precisaria criar um com categoria, para garantir que está tudo certo. Então, as a category got the mean, I should be able to create a new genre with categories. Legal, então, para criar um gênero com categoria, a gente precisa, previamente, criar a categoria para fazer o relacionamento.

**[07:09]** Como fazer isso? A gente vai injetar um CategoryGated, por exemplo. Então, o nosso testezinho passou, beleza. Não, não vamos fazer, a gente está fazendo um teste end-to-end, então precisaria também criar o categoria da maneira end-to-end. Então, a gente precisa trazer esse GivenCategory aqui. Está vendo? A gente vai colocá-lo aqui para que a gente possa usar nesse nosso segundo teste aqui. Então, aqui a gente vai chamar GivenCategory, então Filmes, sem descrição e ativo True, Final, Var, Filmes. E aí a gente vai passar o ID aqui, Filmes. Opa, tem um typo. Filmes.

**[07:55]** Bacana. Então, agora sim tem um ID aqui. E aí a gente até pode executar o nosso teste para garantir que ele também está passando. Se saltou uma pulga atrás da sua orelha, tipo, pô Swag, mas aí eu vou ter que ficar copiando e colando todos os métodos da categoria, vou ter que ficar copiando todos os métodos dentro de algum outro relacionamento, se eu tiver. E a resposta é não. Na próxima aula a gente vai fazer uma DSL, entre aspas, para extrair todos esses métodos helpers para criação de mocks para um cara específico, para a gente só reutilizar eles em todas as nossas classes End-to-End. Então, o nosso segundo teste para criar um gênero com categorias já associadas logo na criação também passou.

**[08:41]** Essa é a nossa aula de hoje, o teste End-to-End para criação de gênero. E fique atento porque na próxima aula vai ser muito legal, a gente vai criar uma DSL. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes de desserialização da classe creategenrerequest](../m14-api-de-genre/f330-m14-a15-testes-de-desserializacao-da-classe.md) · [Criando dsl para os mocks e2e](../m15-testes-e2e-de-genre/f330-m15-a02-criando-dsl-para-os-mocks-e2e.md) →
