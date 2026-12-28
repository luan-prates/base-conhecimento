---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 13
titulo: "Teste do endpoint create com relacionamentos"
duracao: "10:32"
status: transcrita
conteudo_id: 8696
video_id: "8a4536a8-f5ea-4c99-9b42-15fc145ff280"
temas: []
---

# Teste do endpoint create com relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Implementando o endpoint create](../m10-genres-api-interface-adapters/f336-m10-a12-implementando-o-endpoint-create.md) · [Teste da resposta de erro quando tentar relacionar com categoria inexistente](../m10-genres-api-interface-adapters/f336-m10-a14-teste-da-resposta-de-erro-quando-tentar.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula aqui, a gente vai partir para criar o nosso task do Create Genre com os relacionamentos. Ok? A gente fez o task do Create Genre, que inclusive é o que a gente testou na última aula, que está passando bonitinho. A gente vai duplicar esse cara para a gente criar com os relacionamentos. Ok? Vou criar um novo aqui. Belezinha. Create Genre with Relations. Então agora, agora eu vou ter mais um Arrange aqui, que vai ser criar uma lista de categorias. Então, eu vou colocar aqui Var, Exemple Categories. Esse Exemple Categories vai ser igual ao nosso Fixture.

**[00:56]** A gente vai pegar ele da Fixture.getExampleCategoriesList. E também, já vou inserir essas categorias. Vamos lá. Então, eu vou pegar uma lista com 10 categorias. E eu vou inserir essas categorias no banco de dados. Então, já vou chamar aqui a Fixture.CategoryPersistence.InsertList. Então, eu vou inserir esses caras. Pega esses caras e insira. E aqui, Var. Na verdade, perdão, não preciso. Só vou dar um Await para ele esperar. Ele vai inserir todas as carinhas que a gente precisa no banco de dados. Então, agora no banco eu já tenho uma lista de categorias.

**[01:42]** E aí, eu vou pegar 3 dessas carinhas, 3 dessas categorias, e vou pegar os IDs delas também. Como eu tenho 10, eu vou pegar ele da terceira até a sexta. Var.RelatedCategories vai ser igual ao nosso ExempleCategories. Eu vou usar um link aqui, eu vou dar um Skip. Vou pular 3 e vou pegar 3. Skip 3, Take 3, e vou dar um ToList.

**[02:27]** Na verdade, eu vou dar um Select. E desses caras, eu vou pegar somente o ID, x.id. E vou dar um ToList. Então, eu peguei somente o ID, eu pulei 3 e peguei as 3 próximas. Então, ali vai ser o Range do índice 3, o 4 e o 5. E aí, eu dou um ToList aqui. Então, aqui eu tenho uma lista de categorias, uma lista de Guides, onde eu tenho algumas categorias desse Range. O que eu farei? Eu vou pegar esses carinhas aqui, essas categorias que eu tenho, e colocar aqui, para ele inserir já com essas categorias relacionadas.

**[03:14]** Então, beleza. Ele vai dar um Push lá no nosso carinha, vai retornar. Então, o que eu preciso verificar no nosso OutputData aqui, é se ele trouxe essas categorias relacionadas conforme eu passei. Output.Data.Categories. E aqui, eu posso fazer igual a gente fez. Como nesse ponto aqui, eu quero somente usar IDs, eu ainda não quero os Names, porque os Names eu vou usar somente para a mensagem, eu vou fazer aqui. Output.Related.Category.IDs. Vai ser igual a OutputData.Categories.Select. E aqui, eu vou usar o X para ficar um pouco menor, eu vou pegar somente o ID também, X.ID.ToList.

**[04:06]** Beleza. Vou pegar aqui as listagens. Então, aqui eu tenho a listagem que vem no Output. Output.Related.Categories.IDs. E aí, eu posso dar um ShouldBeEquivalent.ShouldBeEquivalent. True. E aqui, eu passo exatamente o carinha que eu passei lá em cima. Related.Categories, porque também é uma lista de IDs, então, eu quero que eles sejam equivalentes. Ok. Beleza, então. Aqui no banco de dados também, eu peguei aqui o GenreFromDB, eu vou fazer aqui o Var.RelationsFromDB também, que vai ser o Out.Persistence.GetGenreCategories.Relations mais GenreID.

**[05:09]** E aqui, eu passo o meu GenreID, que vai ser o nosso OutputData.ID. Ok. Então, eu vou fazer isso aqui. Ok. Então, agora aqui, eu tenho os relacionamentos também. Então, o que eu preciso fazer com esses relacionamentos? Vou fazer exatamente o que eu fiz ali em cima. Eu vou pegar, primeiramente, esse cara não pode ser NULL. Esse cara aqui também tem que ter a contagem igual. Relation.Should.AddCounts. Igual o meu carinha aqui de cima, que eu peguei. Cadê esse carinha aqui? Related.Categories. Tem que ter a contagem igual. Então, esse cara.Counts. Ok. Aqui também é um teste legal que eu deveria ter feito.

**[05:55]** Aqui nesse cara, OutputRelatedCategories.ID. Na verdade, tem Inverted. Aqui eu posso deixar assim. Aqui, antes de fazer isso, eu poderia ter feito, para verificar se o número já bate, que aí já é um indício legal. .Categories.Should.B. Na verdade, Should.AddCounts. Tem que bater. Então, Should.AddCounts. O nosso carinha lá de cima, que é o Related.Categories. .Counts também. Ok. Então, até aqui. Data.Categories.Should.AddCounts. Opa, esse AddCounts é zero aqui. Já cai por terra.

**[06:40]** Beleza. Relations.From.DB. Tem que bater. E aqui, mesma coisa. Eu vou fazer um Var. Related.Categories.IDs.From.DB. Vai ser igual. Eu vou pegar esses Relations que eu tenho aqui. Vou dar um ponto. Select. Aqui eu vou passar o X mesmo, só para ficar mais fácil. Vou pegar somente o ID. Na verdade, o Gen.ID. Perdão, na verdade, o Category.ID que eu vou pegar. E vou dar um ToList nesse cara. ToList. Vou só quebrar aqui. Vamos ver se eu deu um ToList. Eu sei que esse cara tem que ser equivalente ao carinha que a gente inseriu lá em cima.

**[07:27]** Então, ponto. Should.BeEquivalent. Should.BeEquivalent.True. E aqui a gente passa o nosso Related.Categories. Related.Categories. Bom, ok. Então, o que mudou do que a gente tinha feito? Eu passei Categorias Relacionadas. E aqui no Output eu verifico se o número de Categorias Relacionadas do Output está batendo. Eu pego elas, gero uma rede com os IDs e verifico se está equivalente ao que eu passei. Novamente para o Banco de Dados eu faço a mesma coisa. Eu busco os relacionamentos lá no nosso Banco de Dados. Verifico que o relacionamento não pode ser NULL. O relacionamento tem que ter um Total igual ao Total que eu coloquei ali em cima. E eu verifico se também vai vir o Array do Banco equivalente ao Array que eu passei lá em cima.

**[08:13]** Se eu extraio somente os IDs ali, por um Select. Vamos ver se vai dar certinho isso. Opa, vamos só corrigir aqui. O que o nome é agora? I'll Create With Relations. Ok. Vamos rodar esse teste aqui para ver se vai bater. Vamos rodar os dois. Opa, na verdade eu acabei debugando. Mas vamos deixar rodar. Vamos lá. Rodando. Será que foi já?

**[09:11]** Opa, passou já. Estava desesperando que ele desse algum sinal no Debug. Mas já passou, ambos já passaram. Vamos rodar de novo aqui sem ter Debug. Só para verificar. Mas bom, já vimos que todos os testes que a gente fez com o relacionamento deu certo. Eu vou colocar um Breakpoint só para a gente ver realmente ali que ele vai passar. E vai ter três itens relacionados. E vão bater certinho. Só para a gente ver também se está tudo relacionado certinho até aqui. Vamos lá. Ok, chegou. Aqui é para ter três. Vamos ver. Ok, três itens aqui. E aqui é para ter três também. A gente vê aqui. Final D3C, final 735, final 462.

**[09:58]** Vamos ver aqui também. Final D3C, final 735, final 462. Batendo aí, belezinha. Ok. Então, ok. O nosso teste referente a criar com relacionamento também está 100%. Na próxima aula a gente faz um teste diferente. E se eu passar um ID de categoria? Se eu tentar criar com relacionamento, mas passar um ID de categoria que não existe? É para eu pegar um erro aqui. Um erro de 422. Unprocessable Entity. E vamos ver se isso realmente está acontecendo. Beleza? Bom, muito obrigado por estar comigo em mais uma aula. E até a próxima. Abração. Valeu.

---

← [Implementando o endpoint create](../m10-genres-api-interface-adapters/f336-m10-a12-implementando-o-endpoint-create.md) · [Teste da resposta de erro quando tentar relacionar com categoria inexistente](../m10-genres-api-interface-adapters/f336-m10-a14-teste-da-resposta-de-erro-quando-tentar.md) →
