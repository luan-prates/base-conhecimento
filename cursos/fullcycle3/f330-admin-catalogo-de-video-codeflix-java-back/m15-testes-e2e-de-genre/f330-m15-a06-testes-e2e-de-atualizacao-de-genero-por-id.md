---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 6
titulo: "Testes e2e de atualização de genero por id"
duracao: "06:06"
status: transcrita
conteudo_id: 8951
video_id: "0702036e-87e7-4630-9aff-2f3b1315ac82"
temas: []
---

# Testes e2e de atualização de genero por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Testes e2e de get de gênero por id](../m15-testes-e2e-de-genre/f330-m15-a05-testes-e2e-de-get-de-genero-por-id.md) · [Testes e2e de delete de genero por id](../m15-testes-e2e-de-genre/f330-m15-a07-testes-e2e-de-delete-de-genero-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer agora o teste de atualizar um gênero por ID da maneira end-to-end. Então, vamos lá. Assim como fizemos para os outros, a gente vai dar uma olhadinha aqui nos testes da categoria e trazer também para cá os testes pertinentes. Então, esse cara aqui atualiza a categoria como um todo, esse outro inativa, esse outro ativa e aí depois vai para o delete. Então vamos trazer esses caras aqui. Vamos trazer esses três caras aqui. Beleza, então, as a category, inclusive a gente esqueceu de renomear esse cara aqui, not found genre. Vamos lá, então agora sim, para o update.

**[00:52]** As a category, I should be able to update a genre by its identifier. Genre repository, given a category. Beleza, então aqui a gente já começa o nosso querido mockup. Então vamos fazer diferente. Vamos fazer o seguinte, vamos copiar esse cara aqui para lá. Vamos substituir esses caras aqui. Vamos criar uma categoria para a gente já criar um gênero com uma categoria associada e fazer um teste de atualização, atualizar o nome já com categoria também para garantir que não vai ter nenhum problema.

**[01:40]** Então, filmes, ação e aqui a gente vai criar. Só que esse cara aqui, given a genre, vamos criar com o nome errado, vamos criar com o nome acão e aí a categoria e o is active vai se manter o mesmo. Então, update, genre, request, expected categories, a gente vai utilizar o map2 aqui, então getValue, vamos passar cada parâmetro para uma linha para ficar mais fácil de enxergar. Update a category, a gente vai ter que criar o nosso update a genre, então vamos lá fazê-lo também. Update a category, vamos trazer aqui para baixo.

**[02:30]** Update a genre, e aqui a gente vai passar genres e update genre request. Bacana, já temos o nosso então. Aqui é genre repository, actual genre e aqui a gente vai comparar as nossas categorias. Então, deixa eu trazer esse cara para cá. GetCategoriesIds, ExpectedCategories, GetCategoriesIds e GetCategoriesIds também. Só que ele já está retornando esse cara, então aqui a gente não precisa do map2, a gente pode comparar eles direto. Bacana, então já temos um update aqui. Legal, as a category admin, I should be able to inactivate a genre by its identifier, então genre repository.

**[03:24]** Vamos passar esse mesmo cara aqui, tudo isso aqui, vamos substituir tudo isso aqui. E inactivate, então ele vai criar como ativo true, deixa eu agora aqui, nem vou deixar o nome como o nome já correto mesmo. Ele está criando, ele espera que inactive, então o expected is active é igual a false, e esse cara eu vou colocar como true. Então ele vai inicializar como true, depois a gente vai passar um put para colocá-lo como false. As categorias não vão ser alteradas, actual genre, e aí a gente vai usar esse cara aqui, e vamos trazer esse assert para cá.

**[04:19]** Beleza, o próximo teste, eu vou trazer todos esses caras aqui também, que agora as a category admin, I should be able to activate a genre, então ele vai criar como inativo, e vamos colocá-lo como ativo. Então deixa eu substituir tudo isso aqui. Given a category films is active, aqui agora é true, e aqui agora é false. Então ele vai ser criado como inativo e a gente vai ativá-lo. Desse aqui vamos deixar sem categoria, a gente vai criar ele com categoria vazia, garantir que atualização de só, atualização de status também está funcionando mesmo se a gente tiver sem categoria. E aí aqui basicamente a gente vai, opa, arrenomear para o nome certo, e assert equals, como aqui é vazio, a gente pode passar direto esse cara com esse cara aqui.

**[05:15]** Esse cara está com categoria id, esse cara está com categoria id. Show de bola. Vamos rodar todos os nossos testes para garantir que todos esses updates estão funcionando corretamente. E estamos por final, agora vai faltar, vamos dar uma olhadinha aqui, vai faltar apenas o delete. Bacana. Então, rodando os nossos testes. Beleza, beleza, beleza. Dez testes passaram com sucesso.

**[06:01]** É isso, espero que vocês tenham gostado dessa aula, vejo vocês na próxima aula.

---

← [Testes e2e de get de gênero por id](../m15-testes-e2e-de-genre/f330-m15-a05-testes-e2e-de-get-de-genero-por-id.md) · [Testes e2e de delete de genero por id](../m15-testes-e2e-de-genre/f330-m15-a07-testes-e2e-de-delete-de-genero-por-id.md) →
