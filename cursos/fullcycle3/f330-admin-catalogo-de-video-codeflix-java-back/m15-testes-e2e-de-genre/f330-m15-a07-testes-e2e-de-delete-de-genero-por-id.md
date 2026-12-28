---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 7
titulo: "Testes e2e de delete de genero por id"
duracao: "05:29"
status: transcrita
conteudo_id: 8952
video_id: "7be6f4e3-cd3c-4a0c-8042-3100ea999360"
temas: []
---

# Testes e2e de delete de genero por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Testes e2e de atualização de genero por id](../m15-testes-e2e-de-genre/f330-m15-a06-testes-e2e-de-atualizacao-de-genero-por-id.md) · [Testes de regressão manual com postman](../m15-testes-e2e-de-genre/f330-m15-a08-testes-de-regressao-manual-com-postman.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer o último método que está faltando para garantir que a cobertura end-to-end está completa para o nosso API de Genera. Então, o último método que estamos falando é o delete. Então, bora lá. Assim como os outros, a gente vai trazer esse último delete aqui. Vamos trazer pra cá. Então, as a catalog admin, I should be able to delete a Genera by its identifier. Legal. Então, given a Genera, a ação is active. True Categories. Vamos criar uma categoria. Vamos criar uma categoria e garantir que ele está excluindo corretamente, mesmo que a gente tenha categoria associada.

**[00:57]** Então, obviamente não é exatamente esse lugar que a gente precisa fazer esse tipo de teste, e sim na câmara de infraestrutura, mas vamos deixar aqui também. Então, Genera exist by id vai retornar falso e esse cara aqui a gente também pode continuar acertando que está zero. Beleza. Além disso, faltou um teste aqui que é should be able to delete a category by its identifier. Essa é a catalog admin. Deixa eu ver como a gente colocou aqui em cima. Treated error by getting a not found Genera. As a category admin, I should be able, I should not see a error by deleting a not existent Genera. Então, é basicamente, se eu não tiver mock nenhum aqui, passar um um gênero id qualquer, genera id.qualquer, 1, 2, 3, aqui, eu deveria continuar vendo um non-content e nada deveria ser impactado.

**[02:20]** Então, vamos executar aqui o nosso teste. Legal, opa, um falhou e esse carinha falhou. Vamos ver o que aconteceu aqui. Expected false but was true. Aonde? Exists by id actual, ah tá, perfeito, é porque a gente passou a deletar a category e não a Genera. Então, vamos lá no nosso BDD e fazer esse método também.

**[03:30]** A gente não implementou, olha como é importante usar certos, os corretos. Então, list Genera, aqui, delete a Genera, bacana, agora ele vai funcionar. Vamos rodar nosso teste de novo e já vou aproveitar, inclusive, para fazer o seguinte, já vou copiar esse cara e vou passar para cá, porque aqui também é importante. I should not see an error, e não a error, depois eu mudo esse aqui. By delete a non-existent category. Então, category repository, category, delete category e passando category id, inexistente. Bacana, todos os nossos testes passaram, deixa eu copiar esse an error aqui. E para garantir que tá tudo passando, eu vou rodar todos os testes end-to-end aqui da nossa aplicação, já que a gente também adicionou um novo método aqui na parte de categoria. A gente roda todos os testes end-to-end e já finaliza praticamente o nosso módulo e garante que tá tudo testado de ponta a ponta, bonitinho. Bom, vamos lá. Beleza, então, show, de categoria 11 passaram, bacana, agora vamos começar a fazer os de gênero.

**[05:11]** Beleza, beleza, beleza, excelente, todos os testes end-to-end estão passando corretamente. Bom, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e2e de atualização de genero por id](../m15-testes-e2e-de-genre/f330-m15-a06-testes-e2e-de-atualizacao-de-genero-por-id.md) · [Testes de regressão manual com postman](../m15-testes-e2e-de-genre/f330-m15-a08-testes-de-regressao-manual-com-postman.md) →
