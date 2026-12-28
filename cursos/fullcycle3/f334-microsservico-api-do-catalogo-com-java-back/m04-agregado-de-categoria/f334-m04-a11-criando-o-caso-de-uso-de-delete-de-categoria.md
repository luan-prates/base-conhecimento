---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 11
titulo: "Criando o caso de uso de delete de categoria"
duracao: "02:06"
status: transcrita
conteudo_id: 11006
video_id: "c80dd021-272e-4c5a-9640-61b3cc16099d"
temas: []
---

# Criando o caso de uso de delete de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Testes do caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a10-testes-do-caso-de-uso-de-delete-de-categoria.md) · [Configurando os beans dos usecases de categoria](../m04-agregado-de-categoria/f334-m04-a12-configurando-os-beans-dos-usecases-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer a implementação do deleteCategoryUseCase, então, bora lá! Vou deixar aberto esse nosso caso de teste, mas a gente não vai usar ele agora, vamos pro categoryDeleteOutInsert, deleteCategoryUseCase, ela estende de unitUseCase e recebe um mais um string, ela aqui tem o private finalCategoryGateway, ok, object.requiresNoneNull, e é isso, aqui então, final.unid.categoryGateway.deleteById, mas, vamos verificar que se unid é igual a nulo, o que a gente faz?

**[01:05]** Return, isso aqui é um ifguard, a nomenclatura, para garantir que a gente vai, que se vier um valor inesperado, ou um valor inválido, a gente não vai continuar com a execução, ele já para logo no começo, então, vamos lá para a nossa classe de teste, vamos rodar aqui todos os testes, e todos os testes passaram corretamente, então, é isso, simples assim, tá? O validateIsAlwaysNull aqui, né, só que, o que ele fala para fazer? Ele fala para colocar nulo, né, mas, não gosto, eu prefiro declarar aqui explicitamente o expected que é igual a nulo e usar eles aqui, né, então, é mais explícito também, né, a gente deixa claro as coisas, então, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes do caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a10-testes-do-caso-de-uso-de-delete-de-categoria.md) · [Configurando os beans dos usecases de categoria](../m04-agregado-de-categoria/f334-m04-a12-configurando-os-beans-dos-usecases-de-categoria.md) →
