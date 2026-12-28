---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de categoria"
aula: 5
titulo: "Testes e2e de get de categoria por id"
duracao: "04:27"
status: transcrita
conteudo_id: 8593
video_id: "48ebbd6e-4d7e-484d-8bff-22f36d066895"
temas: []
---

# Testes e2e de get de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de categoria](f330-m09-testes-e2e-de-categoria.md)

← [Testes e2e da listagem de categoria](../m09-testes-e2e-de-categoria/f330-m09-a04-testes-e2e-da-listagem-de-categoria.md) · [Testes e2e de atualização de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a06-testes-e2e-de-atualizacao-de-categoria-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste de GET por ID, que ele acaba sendo um teste um pouco redundante, porque a gente já fez aqui no do CREATE o RETRIEVE também, então ele já recupera por ID. Mas a gente vai fazer esse cara redundante mesmo, e depois a gente vai fazer a parte de um GET com o NOT FOUND, pegando um ID que foi excluído, por exemplo. Então vamos lá, vou copiar esse testezinho aqui, porque ele vai ser muito parecido. Vamos lá para baixo. Eu vou colar aqui, então, as a cataloga de mim, I should be able to get retrieve. Vamos colocar GET a category by its identifier.

**[00:49]** Ok, que é basicamente esse mesmo teste, então a gente vai deixar ele aqui. E aí a gente vai fazer o seguinte, eu vou copiar e colar, criar um novo teste que é As a cataloga de mim, I should be able to get a category. I should be able to see a treated error by getting a NOT FOUND category.

**[01:37]** Beleza, então agora a gente não vai criar, a gente vai passar um ID qualquer. A diferença é o seguinte, aqui a gente vai precisar passar agora o status, é, não vai nem dar pra usar esse cara aqui, a gente vai ter que criar um cara novo, porque ele vai ser diferente. Então, eu vou usar aqui, 1, 2, 3. Aqui a gente vai simplesmente AND IS NOT FOUND. E aí usar os outros aspectos aqui, AND EXPECTED JSON PATH.MESSAGE EQUAL TO.

**[02:22]** E aí vamos procurar aqui no GET CATEGORY BY ID, CATEGORY API TEST NOT FOUND. Vamos usar esse cara aqui. CATEGORY FED 1, 2, 3 WAS NOT FOUND. Ok, então vamos executar esse teste. A gente já também executa, não, vamos executar tudo de uma vez né, acho que vai ser um pouco mais fácil. Vamos executar a classe inteira. Em cima. Executa essa e a outra que a gente usou. Pra ficar um pouco diferente, os dois testes não ficarem exatamente a mesma coisa, vamos fazer o seguinte, vamos mudar esse aqui.

**[03:14]** Pra invés de chamar o retrieve, a gente vai usar o CATEGORY REPOSITORY.FIND BY ID, ACTUAL ID.GET VALUE.GET. E aí GET NAME, GET DESCRIPTION, EXECUTIVE, GET CREATED GET, GET UPDATED GET, GET DELETED GET. Pra não ficar, pra não falar que é a mesma coisa né, então beleza, todos os testes passaram aqui, vou executar até de novo né, porque a gente mudou. Mas pra não ficar a mesma coisa que o teste que a gente copiou e colou aqui do GET POR ID né, então, que é este aqui. Pra não ficar a mesma coisa a gente vai mudar e lá a gente vai fazer os asserts direto com base no que retornou do CATEGORY REPOSITORY e aqui a gente vai fazer o retrieve de fato, que é o cara mais importante né, o cara que a gente está testando de fato aí.

**[04:21]** Beleza, todos os testes passaram, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e2e da listagem de categoria](../m09-testes-e2e-de-categoria/f330-m09-a04-testes-e2e-da-listagem-de-categoria.md) · [Testes e2e de atualização de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a06-testes-e2e-de-atualizacao-de-categoria-por-id.md) →
