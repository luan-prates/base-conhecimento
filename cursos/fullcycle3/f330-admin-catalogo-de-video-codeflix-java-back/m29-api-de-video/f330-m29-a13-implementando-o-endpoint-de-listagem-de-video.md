---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 13
titulo: "Implementando o endpoint de listagem de vídeo"
duracao: "11:20"
status: transcrita
conteudo_id: 10280
video_id: "0be35898-97ff-4b9d-bd08-160991b314d3"
temas: []
---

# Implementando o endpoint de listagem de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a12-testes-integrados-do-endpoint-de-listagem-de-video.md) · [Testes integrados do endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a14-testes-integrados-do-endpoint-de-get-de-media-por.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer a implementação do método de listar vídeo, da listagem simples que é a listagem ProdMem mesmo, como se fosse a listagem de um CRUD, que talvez você já esteja habituado. Então, fizemos os dois testes aqui, um teste com os parâmetros default, ou seja, não passando nenhum query params, e um teste passando todos os query params pra gente certificar se está fazendo o bind corretamente. Então vamos lá, vamos começar aqui na Video API, vamos lá em cima, normalmente eu uso listar pra ficar aqui em cima, então vamos trazer pra cá, a gente vai retornar um pagination de videoListResponse, que a gente vai chamar de list, esse cara ainda não existe, a gente vai incluí-lo, vamos criar.

**[00:56]** Então ele aqui é getMapping, sem nada, operation, melhor, producesMediaType.ApplicationJsonValley, OperationSummary, listAllPaginated, e aí as respostas é 200 ou 500, então listed, ou 500, porque deu algum erro genérico, a gente até pode trazer o 422, de repente, e queryparamsquasinvalid.

**[01:55]** Vamos lá, então, RequestParam, NameSearch, RequiredFalse, DefaultValue vazio, e ele é uma StringSearch, vamos duplicar isso aqui porque a gente vai usar bastante, então, próximo, Page, e o Page, na verdade, é um Int, e o valor default dele é 0, PerPage, PerPage, Int, e o valor dele, por padrão, quanto é que a gente colocou, vamos dar uma olhada lá, 25, beleza, próximo, Part, ele é uma String, e a gente colocou que o padrão é Title, Dear, o padrão é Ask, ele também é String, aí vem CastMembersId, por padrão é uma String vazia, e ele é um Set de String, CastMembers, GenerousId, mesma coisa, então ele é um Set de String, Generous, e aí vamos duplicar isso aqui de cima e vamos trazer aqui o Categories, Ids, Categories, beleza, agora vamos criar este canal, então vamos

**[03:38]** abrir aqui, Models, OutInsert, JavaRecord, VideoListResponse, que ele é basicamente o VideoListOutput, com as annotations do nosso querido JSONProperty, ID, Title, Description, CreatedAt, Title, Description, CreatedAt, UpdatedAt, CreatedAt, UpdatedAt, perfeito, vamos lá no nosso Controller, vamos trazer a dependência aqui, PrivateFinalListViewUseCase, beleza, Final, Objects.RequiresNonNull, vamos implementar o método aqui, beleza, vamos quebrar a linha, Final, outra linha, Final, outra linha, Final, Final, Final, Final, Final,

**[05:22]** estou de bola, agora, NewVideoSearchQuery, então, Page, PerPage, Search, Search, Dit, Direction, Direction, Direction, e aqui é, vamos ver, CastMembers, Categories e Genres, ok, então vamos lá, Collection, Útils, MapTo, CastMembers, CastMemberId.from, só pra facilitar, então, CastMember, CategoryGenre, vamos até fazer o seguinte, vamos quebrar uma linha aqui, só pra não ficar muito longo, ou, a gente pode colocar isso aqui, então, CastMembersId, finalvar, comandd, comandd, então, CategoriesId, CategoriesId, passa aqui, e por último, GenresId,

**[07:14]** Genres, GenresId, perfeito, finalvar, e query, agora a gente passa pra lá, então, .listVideoUserCase, .executeAQuery, e, VideoSearchQuery, beleza, a resposta é VideoListResponse, só que ele não é, então, a gente precisa passar pelo vídeo, API, Presenter, Present, isso aqui, então, vamos converter ele para, o que a gente espera, que é basicamente, então aqui, page, final, que é basicamente fazer um page.map, e aí, a gente tem um consultor aqui, não temos, então, a gente pode criar aqui, um outro cara, que é, Aesthetic, VideoPresent, VideoListOutput, e aí, passar aqui o presente dentro dele, e aqui, meu list, passando, Output.id, Output.title, Output.description,

**[08:54]** Output.createdAt, e Output.updatedAt, perfeito, depois, me contem também, lá no Whatsapp, ou aqui no Support, o que vocês estão achando deste modo aqui, do Presenter, fazendo o mapeamento, nos outros domains, a gente colocou, basicamente, dentro de cada uma das entidades, eu, praticamente, gosto de colocar dentro aqui, cada uma das entidades, e fica mais fácil, basta você entrar nela, para saber, com base em quais outras entidades ela consegue se construir, mas aqui também, uma outra abordagem interessante, então, voltamos para cá, tudo certo, voltamos para cá, vamos executar aqui, todos os testes, o Video API Test, para ver se tudo está passando corretamente, beleza, só um que não, que é o BlankParents, CategoryExpected, mas o atual foi vazio, vamos ver, aonde está, ok, tá, claro, que na verdade, é o seguinte, essa comparação está errada, vamos colocar aqui a gente, AssertTrue, vamos tirar isso aqui, e Exempt, é, na verdade, só vamos ver um negócio, porque a gente está

**[10:36]** usando MapTool aqui, se a lista vier nula, tá, mas eu acho que Spring deve converter para um set vazio, ao invés de nulo, vamos apostar nisso, vamos ver, o teste está aqui para isso, Exempt, Exempt, vou dar esse teste, e der no pointer, aqui, a gente sabe que o Spring não colocou um set vazio, e sim um nulo, aí a gente verifica com AssertNull, aqui, bom, passou, então é porque o Spring colocou um set vazio mesmo, como eu imaginava, então é isso, todos os nossos testes passaram, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a12-testes-integrados-do-endpoint-de-listagem-de-video.md) · [Testes integrados do endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a14-testes-integrados-do-endpoint-de-get-de-media-por.md) →
