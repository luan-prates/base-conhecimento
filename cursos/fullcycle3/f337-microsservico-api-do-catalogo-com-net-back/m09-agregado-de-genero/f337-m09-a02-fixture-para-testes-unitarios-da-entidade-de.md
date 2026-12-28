---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Gênero"
aula: 2
titulo: "Fixture para testes unitários da entidade de Gênero"
duracao: "05:31"
status: transcrita
conteudo_id: 12007
video_id: "f133ed90-39c6-4164-a4c5-87d3c7626a59"
temas: []
---

# Fixture para testes unitários da entidade de Gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Gênero](f337-m09-agregado-de-genero.md)

← [Introdução](../m09-agregado-de-genero/f337-m09-a01-introducao.md) · [Testes unitários da entidade de Gênero](../m09-agregado-de-genero/f337-m09-a03-testes-unitarios-da-entidade-de-genero.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós começaremos a criar os nossos testes unitários. Para que a gente crie os testes unitários nós precisamos de uma fixture para nós gerarmos os dados de exemplo, tá? E é isso que nós faremos nessa aula, nós vamos começar criando essa fixture. Essa fixture ela vai retornar, ela vai ter na verdade o único método que retorna um gênero válido, que retorna uma instância válida. Para que a gente construa isso, primeiro nós precisamos relembrar quais são as propriedades de um gênero e elas são ID, nome, data de criação, uma flag indicando se esse gênero é válido ou não e ela tem um relacionamento com categorias, tá? Um gênero se relaciona com uma ou mais categorias. Lá no Admin do catálogo de vídeos nós tínhamos uma lista com os IDs das categorias na classe de gêneros. Aqui nós vamos ter uma lista de categorias, tá? Até porque o nosso repositório, ele vai nos retornar a cada gênero com todas as suas categorias. Nós vamos salvar os gêneros com as categorias em um único documento lá no Elasticsearch, tá? Então cada gênero terá um documento e nesse documento já terá o relacionamento com as categorias, incluindo o ID e o nome, beleza? Então vamos lá, vamos primeiro criar aqui o nosso Data Generator, tá? Nós faremos isso no nosso projeto de testes compartilhado. Então eu irei adicionar uma nova classe que será a classe JanuaryDataGenerator, tá? Beleza? E aqui dentro nós teremos primeiro o método para nos retornar um nome válido, um nome de exemplo para os nossos gêneros.

**[01:39]** Vamos lá, getValidName e nós vamos acessar o Faker, tá? Esse Faker, ele está disponível no nosso Data Generator Base. Então, Faker.commerce.categories, pode ser categoria mesmo, vamos gerar uma categoria e vamos pegar o primeiro elemento. Esse daqui pode ser o exemplo de nome para gênero, pode ser qualquer coisa. Aqui nesse exemplo eu estou usando commerce.categories. Em seguida nós teremos um método para nos retornar de fato um gênero. Então vamos declarar aqui gênero, essa classe não existe claro, mas nós iremos criar aí nas próximas aulas, getValidJanuary. Primeiro eu vou criar uma lista de categorias para que a gente associe com esse gênero. Eu consigo criar isso de uma forma muito fácil utilizando o CategoryDataGenerator, tá? Então vamos criar aqui uma propriedade privada read-only, CategoryDataGenerator, vamos chamar aqui de CategoryDataGenerator e já vamos instanciar esse cara. Beleza, vamos lá, Categories, nós teremos um array aqui com duas categorias, tá? Por enquanto eu vou deixar só duas categorias aqui, mas pode ser que depois a gente customize para esse método receber um número aqui de categorias que ele deseja ter como relacionamento desse gênero. Ótimo, já temos as categorias, agora basta nós criarmos a instância de gênero, NewGenerate. Primeiro argumento que nós teremos será o ID, opa, Guide, NewGuide, logo em seguida getValidName, que será o nome do gênero. Nós teremos agora um booleano

**[03:23]** que será a flag isActive, então getRandomBoolean. Em seguida teremos a data de criação, então DateTime, opa, DateTime, se eu conseguir digitar, né? DateTime.now. E por fim nós teremos as categorias relacionadas. Isso, e agora nós retornamos aqui, Genuine. E beleza, nós já temos agora o nosso método que retorna um gênero válido. Vamos fechar essa classe e agora nós podemos criar a nossa fixture aqui no projeto de testes unitários. Vamos criar um diretório abaixo da pasta Domain barra Entity chamado Genry. E aqui nós vamos adicionar a classe GenryTestFixture. Beleza, aqui nós vamos ter o nosso GenryDataGenerator, esse cara aqui pode ser ReadOnly, porque nós vamos instanciar ele uma única vez. Pode ser DataGenerator, vamos dar um new. Nós teremos um método aqui que vai retornar um gênero, tá? Porém, nós vamos precisar passar todo a namespace e o nome da classe aqui dentro, porque nós já temos uma namespace com o nome gênero que vai ser o nome da nossa entidade. Então, para não dar confusão, vamos utilizar todo o namespace da classe que nós vamos criar. CatalogueDomainEntityGenry, e aqui nós teremos o nome do método que é GetValidGenry. A única coisa que esse método faz é chamar o nosso DataGenerator e chamar o GetValidGenry. Ótimo, por enquanto esse é o único método que nós vamos expor na nossa

**[05:07]** fixture, que é o suficiente para nós testarmos a nossa entidade. Além disso, nós precisamos colocar aqui a nossa CollectionDefinition, tá? Então, nós teremos aqui a nossa CollectionDefinition para a gente garantir que nós não vamos esquecer e rodar os testes, e vermos os testes falhando, e precisarmos voltar aqui nessa feature. Por enquanto é isso, eu espero que você esteja gostando. Nós nos vemos na nossa próxima aula.

---

← [Introdução](../m09-agregado-de-genero/f337-m09-a01-introducao.md) · [Testes unitários da entidade de Gênero](../m09-agregado-de-genero/f337-m09-a03-testes-unitarios-da-entidade-de-genero.md) →
