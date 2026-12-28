---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 4
titulo: "Testes integrados do método save do gateway de categoria"
duracao: "04:14"
status: transcrita
conteudo_id: 11171
video_id: "9c48b540-0647-47d8-a206-558d1e5f088e"
temas: []
---

# Testes integrados do método save do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Criando a implementação do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a03-criando-a-implementacao-do-gateway-de-categoria.md) · [Implementando o método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a05-implementando-o-metodo-save-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula, e na aula de hoje a gente vai fazer o TDD, o testezinho do nosso método save. Aqui a gente já tem a nossa classe de teste criada, então agora a gente precisa injetar aqui o nosso Category Elasticsearch Gateway Autowided, e a gente vai testar esse cara, então Category Gateway, vamos também deixar aqui para garantir que ele está sendo injetado com sucesso, test, given, given, valid, category, when, calls, save, should, persisted, ok, então vamos lá, given, when, then, a gente vai colocar aqui fixture.categories.aulas, ctrl alt v, aulas, final var, na verdade é só isso que a gente precisa, é só o nosso fixture.category.gateway.save.aulas, e aí final var actual output, e depois os nossos

**[01:51]** queridos assertions, então a gente pode aqui, vamos verificar, como ele vai retornar o mesmo cara, a gente pode colocar aqui assert equals entre esses dois, e aí vem o restante que é category repository.findbyid, aulas id, .get, porque se não tiver nada que já retorne um erro de cara, final var, actual, category, beleza, e aqui então assertions, assert equals aulas, .id, não precisa né, porque é redundante, mas, quer dizer, ok, vamos verificar né, porque vai que por algum motivo volta sem setar o id né, name, vamos duplicar, na verdade vai fazer várias vezes isso aqui né, então name, description, active, created at, updated at, deleted at, vamos rodar o nosso teste, vou colocar um breakpoint ali, a gente, ó, já vi aqui que beleza, subiu, subiu bonito o nosso, tá subindo bonito né, o nosso container

**[03:36]** da Elasticsearch, por um breakpoint aqui também, é, na verdade, é o TDD né gente, então vai quebrar, tô ficando maluco, esqueci que já é o TDD, é, então obviamente né, ele ia quebrar, por dezenas de fatores, e aí na próxima aula a gente vai corrigir então esse nosso querido teste, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a implementação do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a03-criando-a-implementacao-do-gateway-de-categoria.md) · [Implementando o método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a05-implementando-o-metodo-save-do-gateway-de.md) →
