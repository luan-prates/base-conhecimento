---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 10
titulo: "Testes do caso de uso de delete de categoria"
duracao: "05:28"
status: transcrita
conteudo_id: 11005
video_id: "0510ebd5-ad76-4374-83af-7a396bb9f170"
temas: []
---

# Testes do caso de uso de delete de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Atualizando a classe pagination](../m04-agregado-de-categoria/f334-m04-a09-atualizando-a-classe-pagination.md) · [Criando o caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a11-criando-o-caso-de-uso-de-delete-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar os testes, o TDD, no caso de uso de deletar uma categoria. Então, bora lá. Alt-Insert, já estou aqui selecionando o application, Full Package, Category Delete, Alt-Insert, Java Class, Delete Category Use Case Test, Extend Use Case Test, que não tem mais nada aqui, né? Vamos lá, Private, Delete, Category Use Case, Use Case, esse nosso querido Use Case ainda não existe, Category Gateway, Gateway, beleza. Então vamos lá, a gente vai fazer dois testes aqui, tá? Primeiro, cenário infeliz, passando um valor, um valor sendo para frente, e depois um cenário, simulando um cenário infeliz, mas com uma, na verdade ele vai testar uma validação nossa, que a gente vai passar nulo, para garantir que não vai acontecer nenhum problema, nem vai retornar nulo, simplesmente não vai acontecer nada. Então, vamos lá, Given, ValidID, WhenPauseDelete, ShouldBeOK. Então, teste, Given, a gente

**[01:52]** vai precisar aqui de uma categoria, FinalVar, aulas, igual a fixture.categories.aulas, e se a gente pegar o aulas.id aqui, a gente vai ter o nosso FinalVarUnaid. Legal, que na verdade é ExpectedID, igual a gente sempre está usando, ExpectedID, beleza. Vamos usar o nosso moquito, do Nothing, When, diz.CategoryGateway, .DeleteByID, e aí vamos importar estaticamente aqui esse cara, import estático, organiza o autoimport, e aí eu uso o N aqui, NString aqui. Beleza. DeleteByID void? What? Temos um erro aqui, hein? String id, já corrigi um DeleteByID aqui então. Agora sim, então, When, vamos colocar até um assertzinho aqui, assertions.assertDoesNotThrowNothing, diz.useCase, .executeExpectedID, e aí então o nosso querido Then, que é um simples Verify, diz.CategoryGateway, times 1, DeleteByID, .executeExpectedID. Beleza?

**[03:50]** Então, mocamos para ele não fazer absolutamente nada, que ele já não vai fazer nada mesmo, porque ele é um arroba moque. Mas ok, depois a gente verificou que realmente ele chamou uma única vez esse cara e ele também, aqui, não vai lançar nenhuma exception. Agora, a gente vai fazer um segundo cenáriozinho, que é um cenáriozinho infeliz. InvalidId, should be ok. O que significa isso aqui? Significa que se a gente passar nulo, esse cara a gente não precisa mocar, a gente vai passar nulo aqui, a gente vai verificar que nada aconteceu e também nenhuma exception aconteceu. Sacou? Se eu não me engano, em vez de a gente soltar times 0, acho que a gente pode até usar um none aqui, moquito.never times 0. Ele encapsula o times 0, mas ele fica mais explícito, mais explicativo. Então, nunca, aqui e aqui, times 1.

**[05:05]** Se eu não me engano, acho que ele tem até 11, não tem? Será? 11, at least 11, at most 11. Não, acho que não tem. Ok. Beleza. Mas, no fim, é isso galera. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Atualizando a classe pagination](../m04-agregado-de-categoria/f334-m04-a09-atualizando-a-classe-pagination.md) · [Criando o caso de uso de delete de categoria](../m04-agregado-de-categoria/f334-m04-a11-criando-o-caso-de-uso-de-delete-de-categoria.md) →
