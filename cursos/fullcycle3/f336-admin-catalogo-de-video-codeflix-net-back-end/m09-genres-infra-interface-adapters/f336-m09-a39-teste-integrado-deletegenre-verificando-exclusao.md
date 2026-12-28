---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 39
titulo: "Teste integrado DeleteGenre verificando exclusão das relações"
duracao: "06:36"
status: transcrita
conteudo_id: 8612
video_id: "c0bcffef-e4c7-40c2-8661-575815c2cc46"
temas: []
---

# Teste integrado DeleteGenre verificando exclusão das relações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste Integrado DeleteGenre quando não existe o gênero](../m09-genres-infra-interface-adapters/f336-m09-a38-teste-integrado-deletegenre-quando-nao-existe-o.md) · [Teste integrado ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a40-teste-integrado-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula a gente vai dar para o segmento, o nosso teste do Delete Genre. E a gente vai fazer o teste do Delete Genre, se ele realmente está deletando as relações, os relacionamentos que o nosso Genre em questão vai ter com as categorias, ok? Então aqui, Delete Genre, Build, Release. E aí ele tem que deletar tanto o Genre quanto as relações, ok? Vamos só ver se aqui embaixo a gente colocou certinho, beleza? Ok, então, Delete Genre, Relation, aqui a gente já tem o que a gente fez ali no começo, que já verifica se ele deletou o Genre. E a gente vai fazer aqui então os relacionamentos também, o nosso Target Genre aqui, a gente vai criar algumas categorias, var categories, exemplo categories, na verdade, exemplo categories, vai ser igual a nossa fixture, fixture.get, exemplo categories list.

**[00:56]** E aqui a gente põe 5, tá bom, 5, ok? E aí o nosso Target Genre, a gente vai acabar criando o relacionamento dele com essas 5 categorias. Mas primeiro a gente tem que cadastrar essas 5 categorias. Então aqui no nosso DB Arrange, vamos lá, DB Arrange, Outreach, DB Arrange Context, ponto. Aí a gente vai ter o nosso Genres, perdão, Categories, Categories, ponto, Add Range Async, e aqui eu passo essa lista de categorias que a gente acabou de criar, exemplo categories, beleza.

**[01:44]** Ok, então. Então aqui eu vou cadastrar elas e aí eu crio aqui os relacionamentos também. Então eu vou dar um Outreach, nosso DB Arrange Context, ponto. Genres Categories, que é a nossa tabela pivô do relacionamento, dessas carinhas, e a gente coloca um Add Range Async também. Perdão, Add Range Async. Aí também, beleza. E nesse carinha aqui, o que a gente vai fazer? A gente vai pegar essas categorias que a gente criou, exemplo categories, exemplo categories aqui, vai colocar um ponto, vou dar um Select, esse carinha é formado por Categories, então Categories, e eu vou pegar o Add dessa categoria. Categories, na verdade deixa eu trazer o link.

**[02:31]** Ok, aí vai ser dessas categorias aqui, o exemplo Categories é uma lista de categorias, e aí aqui eu vou criar um novo Genres Categories. Então aqui, New Genres Categories. Esse carinha aqui já está lá, vamos importar. E aí de um lado, a esquerda vai ser meu Category ID, a direita é meu Genre ID. Meu Category ID é o quê? É o Category desse cara, Category.ID. E o meu Genre ID vai ser o meu Target, Target Genre.ID também. Então bom, é isso aqui. Vamos só fazer assim, belezinha. Ok, então eu vou cadastrar uma nova Categories aqui, um novo relacionamento. Vou até fazer assim, na verdade.

**[03:18]** Aí fica mais bonitinho. Beleza, um novo Genres Categories, ok. Vou pegar a minha Category, e para cada Category eu crio um novo Genres Category. E aí eu dou um Add Range Async aqui no meu Genres Category. Beleza, então ele vai cadastrar já esses caras, os relacionamentos da Category ID com o meu Genre ID, ou seja, ele vai ter relacionamentos, mas na hora que eu der o Delete é para ele apagar os relacionamentos também. Então aqui embaixo eu vou fazer a mesma coisa que eu fiz aqui em cima, na verdade eu vou fazer um pouco diferente. Vou fazer aqui var, e vai ser um Relations, var Relations, que vai ser igual ao nosso Asterisk, que é o Context.GenresCategories.AsyncTracking, AsyncTracking, ok.

**[04:17]** Vamos lá, AsyncTracking, .where, e aonde o meu Relation. Vou pegar os Relations que tem o mesmo Genre ID que eu estou procurando. Relation.GenreID, tem que bater com o meu TargetGenre.ID. Beleza, e aí eu dou um ToList nesse cara. ToList, ToListAsync, beleza. Aqui eu dou um Await, ok, GenresAsyncTracking, dou um Where, aí faço a busca e dou um ToListAsync, e ponto e vírgula. Então o meu Relations, ele tem que não ter nada a mais, porque lá em cima o cara sei, mas eu executei aqui o Handle do UseCase, porque o UseCase é o DeleteGenres, então é para deletar o relacionamento também.

**[05:12]** Então o meu Relations, na verdade, Relations.Choose, Choose.Account, e ele tem que ter zero, né. Tem que ter excluído tudo também. Beleza, vamos ver aqui se esse teste vai rodar. Vai rodar. Tá lá, rodando, belezinha. Os três passaram, ok. Então, bom, o nosso DeleteGenre, nosso DeleteGenre.Choose.WhenNotFound, nosso DeleteGenre.Relations, todos funcionaram, né. Deletou alguns relacionamentos, deletou ali quando eu tinha somente o Genre, deletou também, perdão, na verdade, deu exception, né, quando eu passei um Genre que não existia.

**[06:05]** Então é isso aí que o nosso UseCase DeleteGenre precisava ser testado mesmo. Tá tudo certo aí no nosso teste de integração também do DeleteGenre. Na próxima aula a gente estarta o DeleteGenres, que vai ser o nosso último UseCase que vai ser testado. Ele é o que mais tem alguns casos de uso ali, da listagem, das questões de paginação, das questões ali também de busca, né, busca pessoal e etc. Vai ser bem legal de fazer ele. E, bom, é isso aí então. Na próxima aula a gente parte para ele. Muito obrigado por estar comigo mais uma aula e até a próxima, hein. Valeu, abração.

---

← [Teste Integrado DeleteGenre quando não existe o gênero](../m09-genres-infra-interface-adapters/f336-m09-a38-teste-integrado-deletegenre-quando-nao-existe-o.md) · [Teste integrado ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a40-teste-integrado-listgenres.md) →
