---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 6
titulo: "Criando o caso de uso de persistência categoria"
duracao: "06:17"
status: transcrita
conteudo_id: 10893
video_id: "21f3c01a-df78-487d-a5c1-aa2c76a3e956"
temas: []
---

# Criando o caso de uso de persistência categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Testes do caso de uso de persistência categoria](../m04-agregado-de-categoria/f334-m04-a05-testes-do-caso-de-uso-de-persistencia-categoria.md) · [Testes do caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a07-testes-do-caso-de-uso-de-listagem-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do nosso caso de uso de salvar uma categoria. Então bora aqui ó, no application, altinsert, package, category, a gente vai fazer o mesmo esquema aqui ó, de dummy class, e eu já vou inserir os três pacotinhos aqui que a gente vai usar. Aqui é o save, altinsert do pacote list, altinsert do pacote delete, perfeito. Aqui no save, altinsert, save, category, use case, extends, unity, use case, pode ser um unity, mas vamos extend use case mesmo, ele recebe categoria e retorna uma categoria.

**[01:08]** Beleza, private final category gate, sem segredo, altenter aqui, adicionar um construtor, a ideia vai ajudar a gente. Esse aqui é receitinha de bola né, a gente já tá lidado, requires no null, beleza, final e a category. E reparem que pra esse caso de uso aqui, a gente já tá recebendo uma categoria como parâmetro, porque é a categoria que veio do admin, a gente não vai criar uma categoria. Então o que a gente vai fazer aqui, o file das ações, e categoria igual a null, return, não, throw, new, notification exception, .witherrors, new error, e a gente vai trazer aqui, invalid, null, melhor, a category cannot be null.

**[02:42]** Ah tá, é porque eu coloquei o new na frente, beleza. Depois disso, vamos pro bem bom, notification.create, final var notification, a category.validate, passando a notification, if notification.hasError Mesma coisa aqui, throw, notification mais com, é uma mensagem se não me engano, e o notification é isso mesmo, deixa eu ver aqui.

**[03:36]** Notification, mensagem, notification, public e a notificação, tá bom. Então é, new notification, bom vamos correr isso aqui já, a gente tá mantendo o padrão aqui, vai ser zoado se a gente não fizer aqui também. Notification, ele retorna a notification, recebe o notification, e notification, e string message, recebe a mensagem, e a notification, perfeito.

**[04:28]** Atualizar os imports, agora passou, então, category, invalid, category, e os erros que ele recebeu, do contrário, diz .category, .save, e category, perfeito. Vamos lá nos nossos testes, vamos rodar todos os testes, e todos os testes passaram com sucesso. Só um detalhe, vamos aproveitar e adicionar um testezinho aqui, testezinho extra, da validação extra que a gente acabou colocando ali, a given, no category, .save should return error, ou seja, se a gente passar new aqui, onde deveria ser categoria, ele dê um notification exception com esta mensagem aqui.

**[05:30]** Notification exception com esta mensagem, beleza, vamos executar este testezinho aqui. Opa, domain expected, tá, é por conta deste construtor aqui, ele retorna um domain exception, justamente o construtor está dentro de um domain exception, ok. Bom, vamos lá rodar o teste de novo, beleza, agora sim todos estão passando com sucesso, temos a nossa primeira implementação de caso de uso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes do caso de uso de persistência categoria](../m04-agregado-de-categoria/f334-m04-a05-testes-do-caso-de-uso-de-persistencia-categoria.md) · [Testes do caso de uso de listagem de categoria](../m04-agregado-de-categoria/f334-m04-a07-testes-do-caso-de-uso-de-listagem-de-categoria.md) →
