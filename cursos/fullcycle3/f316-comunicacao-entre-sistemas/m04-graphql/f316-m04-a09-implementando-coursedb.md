---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 9
titulo: "Implementando CourseDB"
duracao: "04:32"
status: transcrita
conteudo_id: 9889
video_id: "8f4a8856-90a8-46d1-9122-81bd0ca219ba"
temas: []
---

# Implementando CourseDB

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Fazendo queries de Category](../m04-graphql/f316-m04-a08-fazendo-queries-de-category.md) · [Criando resolver de CreateCourse](../m04-graphql/f316-m04-a10-criando-resolver-de-createcourse.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai fazer tudo que a gente fez igualzinho, mas a gente vai fazer para curso. E a gente vai aqui no nosso internal database e eu vou criar aqui a parte de course.go aqui. Vou dar um package database, type course aqui para a gente, onde eu vou ter o id do nosso querido curso tá? nós vamos ter o que mais que nós vamos ter pro nosso curso nós vamos ter o name do nosso curso nós vamos ter a description do nosso curso e a gente vai ter que ter a category category id legal? porque todo curso tem que ter uma categoria, legal legal agora que nós temos isso eu vou criar o nosso construtor zinho aqui né funk new course legal a eu estava esquecendo db né sql opa sql ponto db a gente. E o nosso new course, eu injeto o meu banco de dados aqui.

**[01:11]** Agora que nós temos isso aqui, o que eu vou fazer? Eu vou fazer a minha criação do meu curso, que é praticamente a mesma coisa que a gente fez da categoria aqui para a gente. Então vamos lá, eu vou chegar aqui, vamos ver se o meu querido amigo Copilot vai nos ajudar, acredito que sim. Tá? Então, vamos lá. Vamos ver como é que ele ficou, ó. Então, o create, onde eu passo o name, a description, a category e o curso aqui pra gente. Eu preciso passar o id também, que ele não colocou, né? Então, eu vou colocar id dois pontos igual e o uid ponto new ponto string e aqui eu vou passar id e aqui eu vou passar o nosso id também legal basicamente é isso que a gente está precisando fazer a return id eu não preciso nem retornar o id né vou colocar o seguinte eu vou tirar esse return id e aqui eu vou dar um exec direito tá direto eu acho que vai ficar melhor quer ver ó deixa eu colocar aqui de novo para ver se ele me ajuda aí assim eu acho que vai ficar melhor vamos ver e the name description category aqui para gente sendo que esse id que ele vai trazer aqui é um e de que é uma string legal então vamos colocar aqui galera tá

**[02:51]** idêntico ao anterior tá então a gente dá um exeq em certinho cortes onde de e nem descrito categ 2, 3, 4, que são esses dados que a gente passa aqui, mais o ID. Caso dê o erro, ele retorna o erro, tá? Com o curso em branco, vazio. Caso contrário, ele vai retornar o curso completinho, bonitinho aqui pra gente, tá? Com o erro em branco. Então é isso aqui que a gente precisa para fazer o nosso curso. Outra coisa que eu já vou aproveitar para fazer aqui é o nosso Find All. Então, o nosso Find All aqui, ele é meio que grande, né? É o mesmo esquema que a gente tem do Category, né?

**[03:39]** Então, olha só o que eu vou fazer. Vamos lá. Find All. Aqui para a gente. Então, olha só o que eu vou fazer. Vamos lá. Find all. Aqui para a gente. Então, vamos lá. Select the name description category for courses. E daí, ele vai ter os nossos cursos que ele vai fazer o append toda hora aqui como a gente fez. Idêntico, galera. É absolutamente idêntico como a gente fez da outra vez, mas agora é com a categoria. Cada vez que ele vai iterar, ele vai preenchendo essas variáveis que a gente colocou e essas variáveis geram um novo curso aqui embaixo. Legal? E vai adicionando esse registro. Agora que nós temos esse nosso Corsi de b no próximo vídeo a gente vai começar a fazer as implementações dos resolves legal um grande abraço até o nosso próximo vídeo

---

← [Fazendo queries de Category](../m04-graphql/f316-m04-a08-fazendo-queries-de-category.md) · [Criando resolver de CreateCourse](../m04-graphql/f316-m04-a10-criando-resolver-de-createcourse.md) →
