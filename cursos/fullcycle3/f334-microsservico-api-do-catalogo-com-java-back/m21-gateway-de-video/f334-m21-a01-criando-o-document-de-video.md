---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de video"
aula: 1
titulo: "Criando o document de video"
duracao: "09:55"
status: transcrita
conteudo_id: 12672
video_id: "4a1b4e95-4e74-4816-92c0-6ce4e2c32f3c"
temas: []
---

# Criando o document de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de video](f334-m21-gateway-de-video.md)

← [Testes de regressão manual via graphiql e alguns ajustes](../m20-api-graphql-de-video/f334-m20-a07-testes-de-regressao-manual-via-graphiql-e-alguns.md) · [Criando o elasticsearch repository de video](../m21-gateway-de-video/f334-m21-a02-criando-o-elasticsearch-repository-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula e bem-vindos a mais um módulo. Então, vamos começar neste módulo a camada de persistência do nosso agregado de vídeo. Então, até agora a gente usou a implementação em memória do nosso gateway, então agora a gente vai implementar de fato a persistência no Elasticsearch. Então agora a gente vai implementar de fato a persistência no Elasticsearch. Então, bora lá. Vamos começar nessa aula, na verdade, criando o VideoDocument. Então eu vou dar um Alt Insert aqui, vou criar um Package novo chamado Persistência. E aqui eu vou criar o vídeo document. O vídeo document vai ser um document cujo index name é igual a vídeos e aí a gente vai ter então private string id que é o identificador, A gente vai ter um private string title.

**[01:09]** E aí o título tem igual o nome das outras propriedades. Deixa eu até trazer aqui só para... Aqui, ó. Boa. Então a gente vai precisar disso aqui. Ele é um multifield, cujo campo principal é do tipo text e é title. E o campo secundário é keyword para a gente fazer ordenação, paginação, etc. Então, beleza. Temos o título aqui. Então, beleza, temos o título aqui, vamos trazer então aqui, string description, deixa eu até trazer aqui os outros, campos de data, identificador, booleano, a gente vai ter tudo isso aqui, né, pra trazer aqui. Então por exemplo, cadê, bom a gente não tem aqui mas eu vou pegar esse daqui então. A descrição é o campo texto, description, depois a gente vai ter um launched at, então deixa eu copiar aqui, que é do tipo integer, launchAt, a gente vai ter, ai aqui é assim, a gente tem que mudar é que ele é íntegro aqui é um

**[02:51]** do gol é que ele também é um do gol e aqui é do rei chan repetitivo né beleza do rei chan aí temos rating, deixa eu trazer esse aqui, colocar pra cá, só que o rating ele é uma keyword e vou deixar aqui como Published aí temos datas, não temos o deleted aí a gente tem os cadê a parte de vídeo então o pedido de ato de vídeo é vídeo trailer banner também também ralf então esse aqui é Trailer, esse aqui é Thumbnail, esse aqui é Thumbnail Hoth, esse aqui é Banner.

**[04:16]** Depois a gente vai ter categorias, Cast Members e gêneros. Então temos aqui já as categorias, cast members, e aqui vou colocar com underline, e aqui gêneros. bom é isso então vou alt insert getters e setters de tudo alt insert construtor com todas as propriedades vou até aproveitar pra quebrar a linha aqui, final, até fazer isso que alguma coisa deu errado aqui, na verdade esse cara é pra cá, esse cara é aqui e por fim final aqui beleza temos o nosso construtor ai a gente vai ter os nossos dois queridos que é o public static

**[05:59]** video document from final video video vídeo document from final vídeo e também o public vídeo do vídeo então aqui é basicamente com todos os parâmetros aqui em return new video document. Onde vai precisar? Video.id Video.title Video.description Video.launchedad .getvalue Video.duration Video.rating.name .launchedAt .getValue .duration .rating.name .opened .published .createdAt .throughString .updatedAt string vídeo.update.tg at ele tá, vídeo.castmembers, categories, gêneros. esse cara então aí eu ae o descrito chão não seja é de som o rei chin o pênis Published, Created At, Updated At, se é que, thumbnail of, categories, cast members e genres. A diferença é que o vídeo está esperando fazer diferente, a gente pode armazenar

**[09:14]** aqui ó, como toString, toString, aqui date, ele é do tipo date mas a gente já está passando o serializado e aqui string string string string string string e aqui a gente tira essa chamada redundante beleza então bom é isso. Vídeo documento criado. Agora é só fazer o resto.

---

← [Testes de regressão manual via graphiql e alguns ajustes](../m20-api-graphql-de-video/f334-m20-a07-testes-de-regressao-manual-via-graphiql-e-alguns.md) · [Criando o elasticsearch repository de video](../m21-gateway-de-video/f334-m21-a02-criando-o-elasticsearch-repository-de-video.md) →
