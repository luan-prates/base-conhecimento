---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 5
titulo: "Testes e2e de get de gênero por id"
duracao: "05:23"
status: transcrita
conteudo_id: 8950
video_id: "d9760854-2dff-4252-97ec-ec87cb6174b4"
temas: []
---

# Testes e2e de get de gênero por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Testes e2e da listagem de gênero](../m15-testes-e2e-de-genre/f330-m15-a04-testes-e2e-da-listagem-de-genero.md) · [Testes e2e de atualização de genero por id](../m15-testes-e2e-de-genre/f330-m15-a06-testes-e2e-de-atualizacao-de-genero-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer a parte do GET de gênero por ID. Então bora lá, vamos fazer, igual fizemos para a listagem, vamos copiar, surrupiar aqui da parte de categoria, então a gente tem esse primeiro GET e aí o GET NOT FOUND, depois vai para os updates. Então são dois métodos de GET por ID. Vamos trazê-los para cá, deixa eu colapsar para a gente focar aqui neles. Então, as a Catalog Admin, I should be able to get a Genre by its Identifier. Então Genre Repository vazio, vamos lá em cima e trazer, vamos trazer isso aqui, na verdade já vamos trazer com categoria, vamos trazer com a categoria ainda.

**[00:53]** Então vamos colocar aqui o nosso Mockup, esses aqui vão para vala, beleza. Então Given a Genre, já tenho aqui o ID, Retrieve a Genre, que ainda não existe, a gente vai precisar criar. Então bora lá criar, da mesma forma como tem aqui o Retrieve de categoria, a gente vai precisar criar um Retrieve para o Genre, então Retrieve a Genre, Genres e Genre Response. Legal. Então temos aqui agora o nosso cara e a gente vai focar aqui em fazer o nosso testezinho também acertando as categorias.

**[01:43]** Então assert true, expectedCategories.size == actualGenre.get.categories.size expectedCategories.size == actualGenre.get.categories.size Esse cara tá como String e esse cara aqui ele tá como categoria ID, então pra mexer aqui né, vamos convertê-lo também pra String, poderia converter o outro pra categoria ID, também poderia, mas converter aqui e fazer um downcast pra String também funciona.

**[02:43]** Beleza, então map to String e depois o ContainsAll, né, estamos pegando o valor e comparando lá. Beleza? Aqui de baixo, vamos lá, GenreRepository tá vazio, se eu buscar por Genres num ID que não existe, deveria retornar uma mensagem de GenreWithID123 was not found, bacana. Vamos rodar todos os nossos testezinhos em D2End pra garantir que todos estão funcionando como esperado. Foco subindo a infraestrutura, já já, opa, um quebrou, esse cara quebrou por quê?

**[03:32]** Vamos ver, tá, beleza, então problema com UTF-8, vamos ver como é que tá a implementação do Given mesmo, vamos colocar aqui UTF-8, só que na verdade é no Given ou é no Retrieve? Vamos dar uma olhadinha aqui, o problema. Aqui tá como ação, ó, tá vendo, então ele retornou correto o nosso, o querido MockMVC que não soube interpretar, então vamos mexer, então não é no Given, no Given aqui tá correto, é direto aqui no Retrieve, vamos ver como é que tá o Retrieve lá, Accept Application JSON UTF-8, Content-Type UTF-8 também.

**[04:22]** Esse cara, ele tá deprecado, mas ele fala do browser, né, and interpret correctly, without requiring, então ele tá falando que o browser já interpreta como UTF-8 e não precisaria mais falar o tipo, o problema é que o MockMVC ainda não tá interpretando como UTF-8 padrão, então a gente precisa deles, vamos executar todos os testes de novo e ver que esse teste foi corrigido ao adicionar UTF-8 aqui no Retrieve, vamos lá, executando nossos testes, testes demoradinhos, beleza, beleza, excelente, todos os testes passaram.

**[05:19]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e2e da listagem de gênero](../m15-testes-e2e-de-genre/f330-m15-a04-testes-e2e-da-listagem-de-genero.md) · [Testes e2e de atualização de genero por id](../m15-testes-e2e-de-genre/f330-m15-a06-testes-e2e-de-atualizacao-de-genero-por-id.md) →
