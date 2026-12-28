---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 81
titulo: "Testando o UpdateVideo recebendo relacionamentos com categorias"
duracao: "05:40"
status: transcrita
conteudo_id: 10152
video_id: "4de00334-7f07-41c6-ae58-95b5f699568c"
temas: []
---

# Testando o UpdateVideo recebendo relacionamentos com categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o caso de id de gênero inválido](../m16-videos-use-cases/f336-m16-a80-testando-o-caso-de-id-de-genero-invalido.md) · [Implementando o relacionamento com categorias no UpdateVideo](../m16-videos-use-cases/f336-m16-a82-implementando-o-relacionamento-com-categorias-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nesta aula, então, a gente vai partir para fazer o mesmo teste, né, do update ali com o relacionamento, porém agora vai ser com categorias. Então, eu venho aqui, updateVideosThrow... Não, não é esse, né? Deixa eu só tirar esses passinhos de lembrança aqui. É esse aqui, updateVideosWithGeneralIDs. Então, eu vou duplicar esse cara. E aí, a gente vai fazer o updateVideosWithCategoryIDs, ok? Então, eu venho aqui. Opa! CategoryIDs. E aqui também, mesma coisa, CategoryIDs. E show! ExampleVideoFixedWhenIGetValidVideo, ok? Aqui a gente vai chamar de ExampleIDs, porque nem sempre...

**[00:56]** É, nem sempre, né? Enfim, não vai ser só gênero, né? E a gente vai reaproveitar esse método, né? Então, para ficar fácil, ExampleIDs, aí a gente gera ali 5 IDs, e no input a gente passa eles. Porém, aqui, esse pasta eles aqui, a gente vai precisar nomear esse cara agora. Porque o que a gente estava passando, acho que era o gênero, né? Gêneros, opa! Era sim, gêneros, aí dois pontos e a gente colocava. Mas, agora, a gente vai acabar precisando nomear, né? Então, vai ser Category, deixa eu só ver como tá lá o nome do parâmetro. GêneroIDs vai ser CategoryIDs. CategoryIDs, dois pontos, e aí vai ser o nosso ExampleIDs, ok?

**[01:44]** E vamos criar esse parâmetro lá. Mesma coisa do de cima. Vai ser uma lista de gêneros, Nullable, e a gente bota aqui. Ok. Voltando aqui, CategoryIDs, então, já é o que a gente está passando. Belezinha. Aí faço o setup. Só que agora vai ser o setup aqui, vai ser do CategoryRepository. CategoryRepositorySetup. Bom, fiz o setup. Vamos retorná-los aí no ExampleIDs. Ok. Vou precisar do CategoryRepository aqui, né? Demais, cima de novo.

**[02:30]** Vou vir aqui. Criar um mock, né? Pra esse cara. Vai ser um PriorityRegionOnly. Mock do P, CategoryRepository. Show! Então aqui a gente já vai criar um novo cara desses. CategoryRepository igual a NewMock. Ok. E aqui a gente vai também receber CategoryRepository.object. Voltando lá para o nosso método, é o UpdateWithCategoryIDs.

**[03:23]** Vou atualizar aqui. Ok. CategoryVideo, ExampleIDs. Ok. Select. Beleza. Aí chamou o outro CategoryRepository, fez o setup, fez ele retornar o exemplo. Aqui no Category, na verdade, também, né? A gente tem que passar pra frente esse cara. Então, vamos vir aqui. Passar pra frente esse cara. Ok. Beleza. Vou pegar o exemploIDs.

**[04:11]** Ok. CategoryRepositorySetup. Ok também. É o nosso CategoryRepository. E ok, então. UseHandle. Ok. Aqui, na verdade, a gente pode botar Category. Categories. E aqui também. Bom, até que é isso.

**[05:09]** Se a gente tentar rodar aqui, ele provavelmente não vai rodar. É, é por causa daqueles probleminhas que a gente tem que resolver na próxima aula e que a gente vai partir para implementar de fato. Mas é isso. Update Videos e Categories em tese vai ser igual de um gênero. Só que aí eu vou verificar se ele vai retornar certinho o Categories aqui, se ele vai chamar o nosso update do repositório passando os Categories certinhos. E é o que a gente vai implementar na próxima aula. Nessa aula a gente só fez o teste, beleza? Muito obrigado por estar comigo e até a próxima aula. Valeu!

---

← [Testando o caso de id de gênero inválido](../m16-videos-use-cases/f336-m16-a80-testando-o-caso-de-id-de-genero-invalido.md) · [Implementando o relacionamento com categorias no UpdateVideo](../m16-videos-use-cases/f336-m16-a82-implementando-o-relacionamento-com-categorias-no.md) →
