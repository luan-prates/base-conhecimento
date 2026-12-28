---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 67
titulo: "Testando os relacionamentos com categorias retornados no ListVideos Part II"
duracao: "06:12"
status: transcrita
conteudo_id: 10124
video_id: "7e9b7449-e13d-44d0-bc94-91490e0d1bad"
temas: []
---

# Testando os relacionamentos com categorias retornados no ListVideos Part II

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando os relacionamentos com categorias retornados no ListVideos Part I](../m16-videos-use-cases/f336-m16-a66-testando-os-relacionamentos-com-categorias.md) · [Implementando os nomes das categorias no resultado do ListVideos](../m16-videos-use-cases/f336-m16-a68-implementando-os-nomes-das-categorias-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vinda a mais uma aula. E bom, vamos dar pro segmento aqui, né, com o teste que a gente tava terminando. ListVideosWithRelations, ok. Aí a gente gerou tanto a lista de vídeos quanto a lista de categorias. Aí o UseCase que a gente já tinha, ok. E aqui a gente chama, né, ou chama o Randle aqui. Randle ali do nosso input, e belezinha. Só que agora a gente sabe que lá dentro do UseCase a gente vai precisar pegar as categorias, né. A gente vai precisar usar o repositório. Então a gente vai ter que criar um novo carinha aqui. A gente já tinha o vídeo do repositório em mock aqui, que acho que a gente criou ele aqui, né. E a gente vai acabar precisando também do CategoryRepositoryMock. Então vamos lá.

**[00:46]** Criar mais um. Vai ser o iCategoryCategoryRepositoryMock. Vou pegar esse cara e vou vir aqui, botar ele aqui. Opa, na verdade, só para ficar fácil aqui de nomear. CategoryRepository, beleza. Aqui a gente vai fazer a mesma coisa também. Underline CategoryRepository, vai ser igual a NewMockCategoryRepository, e CategoryRepository. Perfeito, ok. E aqui então eu vou criar passando também o nosso underline CategoryRepository. Óbvio, ok. Vou só quebrar aqui então, para ficar um pouco mais vertical.

**[01:34]** Só que, bom, agora está dando erro, né, porque por enquanto ele não recebe dois, mas a gente sabe que vai ter que receber. Então a gente já deixa assim. E vamos lá para o nosso próximo cara aqui, ajustar. Ok, agora ele está recebendo os dois. Então nessa parte aqui, eu também vou precisar fazer um setup. Aqui a gente fez o setup do Search, né. Eu vou precisar fazer um setup do nosso GetById, né, das nossas categorias ali, do método que vai receber uma lista de IDs e retornar as categorias daqueles IDs. Então eu consigo entrar aqui no Category, ponto. E aí eu posso dar um setup, será? E aqui a gente vai chamar aquele método que eu acho que a gente até tem, porque foi o que a gente usou aí.

**[02:23]** Aqui, GetListByIds. Então eu vou pegar ali pelos IDs, né. O primeiro parâmetro aqui é uma lista de gids, então posso dar um which is n. Aqui a gente pode dar um which is n, né, porque a gente sabe que o que vai chegar lá vai ser o que a gente vai estar passando aqui, de gids. Então vamos aqui. E aqui eu pego esse cara. Bom, até para ficar melhor, eu posso dar um which is sim, né. Eu vou dar um aqui com gids, which is in system, beleza. E aí eu vou verificar, na verdade, which is list of gids, né. List of gids.

**[03:13]** Ah, ok. Acho que está reclamando somente porque eu preciso do segundo aqui também. Então, which.isNCancellationToken. CancellationToken. E aqui a gente vai ter a lista dos IDs, list, né. E aí essa lista, a gente tem um equivalente aqui, equals, né. Equals, né. E aí eu quero que esse cara, né, ele bata aqui com a nossa lista de categorias. Então, porque todas as categorias estão no nosso input ali, então a gente vai acabar precisando, que é bem na hora que eu crio o input aqui.

**[04:08]** O nosso input, vou fazer ele aqui, né. ListVideosInput. Na verdade, é os que serão retornados aqui, né. Ele vai retornar aqui os vídeos, né. O ExampleVideosList, aqui que ele vai retornar aqueles caras. E depois que ele retornar, ele vai pegar os IDs baseados nesses caras. Ele sabe que vai pegar todos os IDs aqui da nossa ExampleVideos, na verdade, da nossa ExampleCategories. Então, eu vou precisar pegar aqui o ExampleCategories.select E aqui eu posso colocar, não. Vou pegar apenas o ID, X.ID. Opa, X já está aqui, acreditou, né. Então aqui a gente vai, vamos focar no Category mesmo.

**[04:53]** Category, e aqui Category.ID. .ID, beleza. Só ver aqui dentro do Equals. List Equals. Category.ID.toList. Esse carinha está fechando, esse carinha está fechando. Isso, beleza, perfeito. É isso mesmo que eu preciso. Então, bom, eu só vou verificar, né. Pegar, o que vem chegar para mim vai ser uma lista de IDs, com todos os IDs das categorias que eu tenho. Porque os IDs das categorias que eu tenho são os IDs que foram relacionados a esses vídeos específicos, né. Então, esse cara vai ser chamado com eles. Perfeito, e aí se vier, eu dou um Return Async.

**[05:41]** E aí eu retorno as nossas categorias. ExampleCategories. Return Async, ExampleCategories. E aí depois que eu retorno esse cara, o Use Case vai acabar fazendo a ligação e preenchendo os nomes, né, com esses caras em mãos. E aí aqui no final a gente verifica se realmente existam os nomes. Então, bom, por hora o teste é esse. A gente vai focar só na categoria. A gente vai fazer aqui, fazendo o Use Case, dando certo. A gente depois faz uma aula só passando por Gems e por Cached Memories, beleza? Muito obrigado por estar comigo mais uma hora e até a próxima. Abração, valeu!

---

← [Testando os relacionamentos com categorias retornados no ListVideos Part I](../m16-videos-use-cases/f336-m16-a66-testando-os-relacionamentos-com-categorias.md) · [Implementando os nomes das categorias no resultado do ListVideos](../m16-videos-use-cases/f336-m16-a68-implementando-os-nomes-das-categorias-no.md) →
