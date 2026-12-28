---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 12
titulo: "Configurando os beans dos usecases de categoria"
duracao: "03:54"
status: transcrita
conteudo_id: 11007
video_id: "5953c9b3-666f-4361-b706-52234f25c17b"
temas: []
---

# Configurando os beans dos usecases de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Criando o caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a11-criando-o-caso-de-uso-de-delete-de-categoria.md) · [Boas-vindas ao módulo de api graphql de categoria](../m05-api-graphql-de-categoria/f334-m05-a01-boas-vindas-ao-modulo-de-api-graphql-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, uma aula rápida. Agora que a gente terminou de criar as lógicas dos casos de uso, eles já estão prontos para serem utilizados no pacote de infrastructure. Mas, antes de usar, a gente precisa prepará-lo para ser usado. É o que a gente vai fazer hoje. A gente vai declarar os bins do Spring para os casos de uso. Então, vamos lá. infrastructure.search.main.java.configuration.out.insert.package.use.cases.out.insert.category.use.cases.config Ok, esse cara leva a anotação arroba configuration. Vamos injetar a nível da classe mesmo, category gateway.

**[01:04]** Porque ela vai ser usada para todos os casos de uso. Então, objects.requires non-null. E agora sim. Nem precisamos declarar como public, a gente pode declarar como package private mesmo. Então, deleteCategory.useCase, return new deleteCategory.useCase e category gateway. E esse cara recebe o arroba bin nele. Ah, uma outra coisa que a gente acabou nem falando, mas vocês viram que aqui ficou bem mais enxuto?

**[01:59]** Não estamos trabalhando com interfaces, a gente está usando direto, criando direto aqui a implementação do caso de uso, fazendo o bind deste, usando só essa abstração aqui. Como aqui não tem muito um domínio rico, ele é mais um query view, não tem porque a gente ficar declarando também essa outra interface. Dificilmente a gente vai ter dois casos de uso de persistir categorias de formas diferentes. Normalmente o que poderia mudar é o gateway. Então, por isso, aqui estamos indo direto ao ponto. Arroba bin. E por último, mais ou menos importante, vamos colocar aqui no meio, é o listCategory.useCase.

**[02:50]** Return new listCategory.useCase e category gateway. Show de bola. Então, todos os bins declarados. Vamos ver se a gente consegue subir a aplicaçãozinha aqui, sem erro. Um profile de development, nem sei o que a gente está de dependência aqui, mas... CategoriesUseCaseRequiredCategoryGateway. O category gateway não existe ainda, por isso que não subiu. Mas a gente até pode declarar um aqui, para fazer um teste. Ah, mas vem que tem um monte de coisa aqui, não vai valer a pena a gente fazer esse teste.

**[03:36]** Aperte, acalme o coração, que a gente já vai chegar lá. Então, por hora é isso. Nossos casos de uso já estão declarados aqui, prontos para serem usados após a implementação do nosso gateway. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando o caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a11-criando-o-caso-de-uso-de-delete-de-categoria.md) · [Boas-vindas ao módulo de api graphql de categoria](../m05-api-graphql-de-categoria/f334-m05-a01-boas-vindas-ao-modulo-de-api-graphql-de-categoria.md) →
