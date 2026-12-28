---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 18
titulo: "Implementando o caso de uso de get de categoria por id"
duracao: "05:31"
status: transcrita
conteudo_id: 8352
video_id: "682009b6-8e4a-462f-8489-769f4e94c11d"
temas: []
---

# Implementando o caso de uso de get de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Testes unitários do caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a17-testes-unitarios-do-caso-de-uso-de-get-de.md) · [Testes unitários do caso de uso de listagem de categorias](../m04-usecases-categoria/f330-m04-a19-testes-unitarios-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar de fato o nosso gateway de getCategoryById useCase. Então, bora lá! E antes de começar, eu percebi que o retrieve aqui, eu não movi ele pra pasta get, então crie uma pasta get aqui, se você já não tiver, move ele pra lá, ele vai ficar dentro desse get aqui. E aí a gente vai vir aqui no principal, criaram um package novo, que é o retrieve, igual fizemos lá no teste, e vamos criar um outro package que é o de get. Aqui a gente vai começar primeiro pelo output, pelo resultado final. Qual que é o resultado final? CategoryOutput. Então, esse cara, ele é o resultado de um get de categoria mesmo, ele é a categoria em si. Então, vamos criar aqui um record, e aí o que ele vai ter? StringName, o nome da categoria, o CategoryId, StringDescription, o boolean isActive, e aí as datas. Então, createdAt, instantUpdatedAt, e o instantDeletedAt.

**[01:27]** Então, aqui vai ter basicamente todas as propriedades da nossa categoria mesmo. Vamos já criar o factory method aqui, front, e claro, de uma categoria, aCategory, e a gente vai retornar o newCategoryOutput, passando cada uma das propriedades. Então, description, aCategoryIsActive, aCategory.getCreatedAt, aCategoryUpdatedAt, aCategoryDeletedAt. Então, beleza, já temos aqui. Agora sim, a gente vai criar, lembre-se, a nossa abstração, getCategoryById, useCase, a nossa abstração, ela vai estender de useCase, recebe uma string, que vai ser o id, e retorna o CategoryOutput, tem que ser abstrata, e agora sim, a gente vai criar o nosso default getCategory aqui, e recebendo os parâmetros corretos aqui. Então, beleza, já temos o básico, a gente sabe que a gente vai precisar do nosso Gateway, então vamos colocar aqui o nosso CategoryGateway, a gente sabe do construtor, a gente sabe também que ele não pode ser nulo, então vamos já validar ali, e beleza, o que a gente vai fazer aqui então? A gente basicamente

**[03:12]** vai chamar o thisCategoryGateway.findById, gerando um CategoryId aqui, desse id, a gente até pode colocar aqui numa variável, getCategoryId, e aí findById, beleza, e aí a gente tem que lidar com o or else trope, a gente tem que lidar com o not found. Então, a gente pode até usar o que a gente declarou aqui no update, acho que ficou bem interessante, então vamos criar aqui o nosso not found, e recebe um Category, e aí a gente precisa colocar o último cara, que é o map. Então, basicamente, o que a gente vai fazer aqui? A gente vai usar um método, um método voltado para o funcional, da interface do optional, então a gente vai usar um map, e esse cara, ele recebe o Category, que a gente recebeu no banco de dados, e a gente vai chamar o CategoryOutputFrom, e aí como ele é um método, a gente pode passar como um method reference, perfeito? Vou quebrar mais aqui para ficar um pouco mais claro, então é basicamente, ele vai até a camada de persistência do nosso gate e busca por id, se tiver um valor, se o optional for presente, ele cai no map, se não tiver nada, ele vai cair no not found, beleza? E vamos então dar uma olhada nos nossos testes,

**[04:56]** como é que eles estão, todos já passaram aqui, a gente não colocou o error message aqui, acabou passando, então Category 1, 2, 3 was not found, o resto ok, vamos rodar aqui os nossos testes, para ver, e excelente, todos eles passaram de prima, então agora a gente já tem o nosso método de getById, ok? Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a17-testes-unitarios-do-caso-de-uso-de-get-de.md) · [Testes unitários do caso de uso de listagem de categorias](../m04-usecases-categoria/f330-m04-a19-testes-unitarios-do-caso-de-uso-de-listagem-de.md) →
