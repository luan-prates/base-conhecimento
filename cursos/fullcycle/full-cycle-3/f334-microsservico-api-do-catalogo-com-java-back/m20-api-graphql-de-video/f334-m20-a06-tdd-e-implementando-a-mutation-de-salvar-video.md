---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de video"
aula: 6
titulo: "TDD e implementando a mutation de salvar video"
duracao: "25:12"
status: transcrita
conteudo_id: 12670
video_id: "e974c64a-1748-4753-9b07-aed83e4c02ac"
temas: []
---

# TDD e implementando a mutation de salvar video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de video](f334-m20-api-graphql-de-video.md)

← [Trabalhando com presenters e models específicas para a camada graphql](../m20-api-graphql-de-video/f334-m20-a05-trabalhando-com-presenters-e-models-especificas.md) · [Testes de regressão manual via graphiql e alguns ajustes](../m20-api-graphql-de-video/f334-m20-a07-testes-de-regressao-manual-via-graphiql-e-alguns.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula e na aula de hoje a gente vai criar a mutation de salvar um novo vídeo. Então bora lá! Basicamente vamos dar uma olhada no nosso GraphQL Video a gente tem aqui o nosso vídeo input, vou até deixar ele aqui no canto, vamos lá então criar a nossa mutation e os testes para a nossa mutation, vamos começar com os testes. Infrastructure, eu vou até pegar o teste aqui do gênero, cadê?

**[00:46]** GraphQL, gênero que foi o último teste que a gente fez. Deixa eu reduzir esse mutation aqui. Beleza. Então, given, given custom arguments, beleza. Vamos aqui, copiar isso aqui. E vamos levar para o nosso de vídeo aqui embaixo boa given video input when calls save video mutation, should persist and return id, aqui a gente vai retornar o id no caso, então vamos lá expected id, expected name, deixa eu abrir as fixtures aqui, porque a gente pode se basear nela para ficar mais fácil até vou levar ela para cá. Beleza, então deixa eu só trazer pra cá pra também não ficar tão ruim de vocês enxergarem. Expected ID, Expected Title, na verdade isso aqui é Title. description expected description beleza expected year launched vou colocar um fixture aqui, expected duration fixture, expected rating expectedRatio picture yourLaunchedRatioDuration

**[02:57]** picture.videos.Ratio yourLaunchedRatioDuration aí beleza open expected open false expected published through ai são agora open, published, ah, video, video, ai tem o trailer, trailer, banner, thumbnail, thumbnail, thumb e a thumb off. Beleza. Aí depois a gente tem basicamente categorias.

**[04:08]** Então a gente vai ter aqui, expected. Categories. Set de C1. A gente vai ter cast members, CM1 e Gêneros. Gêneros. Então, G1. E aí o Expected Dates aqui, que a gente pode usar também. Beleza, então é isso que a gente precisa. Deixa... Bom, ID. Title. Description. Expected. title description expected title expected description year launched year launched vou Vou trazer tudo depois a gente ajusta. Rating, Duration, Opened, Published, Vídeo, Trailer, Banner, Thumb, Thumb Off, Cast Member, Categories, Gêneros, Created Edge e Updated Edge. Beleza.

**[05:39]** ID, Title, Des launched, o year launched deve estar como um inteiro, eu não lembro se dá pra, achopected Published, Expected Video, Expected Trailer, Expected Burner, Expected Turned, Expected Turned Off, Expected Cast Members, expectedTermBehold, expectedCastMembers, categories, gêneros, e aí o createdAt é basicamente isso aqui, updatedAt é isso aqui. em tese... tá beleza, a gente estourou a quantidade do mapa, então faz o seguinte new HashMap de string object e aí pra cada um desses aqui pra cada um desses aqui, para cada um desses aqui, a gente pode fazerando tudo. Então, save video, input, video input, save video, e a resposta é vídeo id. Save, esquecemos de

**[07:48]** trazer lá em cima, então vamos trazer aqui o private save video use case mock bin aqui é o save video use case Aqui é o saveVideoUseCase, saveVideoUseCase.output, expectedId, video.id, string, equals isso aqui. E aí, saveVideoUseCase, e a gente tem que fazer a verificação. Então, Actual Video, nós gente ajusta aqui.

**[08:47]** actualVideo. Espera aí, o save, a gente está recebendo o que no save? Input, ah tá claro, ma aqui, né? Na verdade. Save video use case input. Então, title, description, year launched, expected year launched. Seja igual ao launch adjet. Expected dates created adjet. seja igual a launch.adget expectedDate, created.adget beleza, então vou deixar para baixo essas datas aqui, expectedRating expectedRating, custa um pouco né, duration, fazer bons testes, mas é importante expectedOpened, parece ser muito repetitivo, mas o objetivo é esse mesmo tem que ser repetitivo, é melhor fazer isso do que criar atalhos que abrem brechas para testes mal feitos.

**[10:06]** Esse é o ponto. Expected Trailer. Expected Banner. Thumbnail. Thumbnail Hoth. Thumbnail Hoth. E e por fim cast members cast members categories categories e gêneros gêneros e depois as datas. Ficou de bola. Então, se a gente for rodar, esse teste não vai passar. Vamos rodar aqui. Então, ó.

**[10:53]** Beleza. Não passou justamente porque a gente não tem implementado. Então, vamos implementar ele rapidinho. Deixa eu até... Opa. Lugar errado. GraphQL. Trazer aqui, ó. Trazer pra cá. Aqui embaixo não tem problema. Então, save video output. Save. Vamos trazer aqui o nosso private final save videos e case. Colocar no construtor final objects.requires no mulo save video use case e aí a gente tem que gerar aqui então gql video input a gente ainda não tem esse cara, então vamos aqui no vídeo, model, record class, a gente pode se basear nesse input aqui, na verdade, então, trazer pra cá, edit at description, launched at, na verdade é Year Launched Duration, Rating, vamos abrir aqui ID, Title, Description, Year Launched Rating, Duration, então Rating, Duration E a gente falou que esses caras não são obrigatórios, double duration, rating duration, opened published, esse aqui também a gente falou que não é obrigatório, Aí vem... na verdade esses aqui estão lá pra baixo.

**[12:47]** Então aí vem, video trailer banner, cast members, id, aqui também, id também, e aqui id também, created at, updated at, beleza, agora sim. Então vamos trazer esse cara, e é basicamente id, title, description, year launch, year launched, rating, duration, é, rating duration é o que mesmo?

**[13:32]** Rating duration, open and published, open and, aqui tá o contrário Rating Duration Vamos fazer o seguinte Vou trazer aqui para cima e a gente vai quebrar aqui A cada 5 Rating duration Opened Published Beleza Aí está a sua description e aí tá a descrição, launch adj, your launch duration, thumbnail, thumbnail half, categories, cast members, gêneros, e a gente não tem no input createdJet e updatedJet.

**[14:48]** Bom, beleza, nesse caso o que a gente pode fazer é anotar ele aqui também. E aí consequentemente modificar aqui no nosso GraphQL para não receber eles. Esses caras aqui também não vai ter. E aí aqui também não vai ter. Então a gente não espera datas aqui. Actual video? Esses caras aqui aqui ah não, tem sim só que eles estão ali em cima então vou ter que voltar é, tem sim só que eles estão ali em cima depois do publish it então aqui ó created e updated é tá correto beleza então é isso tá finalizado vamos rodar nosso testezinho aqui executar pra garantir que tudo está passando e alguma coisa não deu match no vale de uma festa de cancha com a qual campo de fio de pepsi barra vídeo

**[16:34]** declarado no time para decorrer do rio da qual não no time com o que a gente colocou rating rating rating expec de rating e options rating da lei está no bairro no title description para a descrição de rating aqui aqui ó, variables, input, thumbnail, cast member, rating,, Published, View Genres ID, Your Categories ID, Updated Edge Ué, a gente tá passando todos os parâmetros corretamente, né?

**[17:38]** Title, Description, Rating... Opa, deram-me a truque. NoNodableField was noError. Ah, noNodableType is newVideo. Save... o non-nodal type is new video save retorna o new video new video id save ou seja, será que teve algum problema aqui?

**[18:27]** Vou dar de novo para ver. Save, Output... .id is equal to .mutation saveVideo .saveVideo, ah aqui ó .saveVideo, ele não estava fazendo o bind correto por isso ele não estava conseguindo bater e meio resolver estava voltando nenhuma resposta e ele estava dando aquele erro de resposta estava nulo beleza agora sim passou corretamente show de bola vamos fazer então, given video input vamos fazer só um testezinho com as default props.

**[19:27]** É GivenVideoInputWithOnlyRequiredProps. As propriedades requeridas é o ID, o Title e o Rating o resto a gente vai ver o que vai acontecer. Save use case. Title Rating. O resto a gente vai esperar que seja tudo nulo.

**[20:14]** Null. String. Launched. Null. string launched null integer rating, ele vai ser obrigatório, vou até colocar ele aqui pra cima duration ops duration null null, null null, null duration no no no no no no duration então double open edge, boolean, boolean, string, string esse str ta me tirando né set string string e um instant pro... não acho que era de string também né beleza então vamos rodar isso aqui pra ver o que acontece essa aqui vai quebrar.

**[21:50]** Esses caras aqui a gente vai tirar e vamos ver se quebrou algum outro canto. Double Valley, ó. Então já quebrou um aqui, ó. Duration. O duration lá, ele tá como um double, vamos fazer o seguinte, vamos mudar esse cara aqui. O duration tem que ser obrigatório, porque o duration a gente não pode inferir. Então aqui ó, duration double tem que ser obrigatório. Duration. Beleza. Então vamos passar a enviar o duration também agora. Expected Duration. 2.0 Aí o Opened e o Published.

**[22:48]** Aqui tá como que? Então temos que fazer aqui ó, opened, opened diferente de nulo, opened, dois pontos, false, Publisher A mesma coisa Diferente de Null Beleza, vamos rodar agora Pra ver o que mais que a gente tem que colocar como algum valor default ali Talvez Cast Members ou Categories. Ah, mutation expected. Has requested new value for no new value type float.

**[23:39]** Ué, mas a gente não passou certo. Ah, esquecemos de colocar aqui. Duration, expected duration. Ué, mas a gente não passou certinho. Ah, esquecemos de colocar aqui, ó. Duration. Expected duration. Aí, já vou aproveitar aqui pra addition, né, pra fazer esses caras aqui também, ó. Categories.is. Diferente de null. Categories.is. Três pontos. Em bit set, é, genres, e aqui, cast members, beleza, vamos rodar de novo os testes.

**[24:25]** Agora acho que a gente já protegeu tudo que tinha que ser protegido. Expected Null, atual, falso. Opened, vai ser falso. Published vai ser falso. Esse aqui set.off, set.off, set.off, agora vai, vamos. Aí, agora sim, então fizemos o teste super completo com todas as propriedades, fizemos um teste só com as propriedades required assumindo valores default que no nosso caso de uso demanda. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Trabalhando com presenters e models específicas para a camada graphql](../m20-api-graphql-de-video/f334-m20-a05-trabalhando-com-presenters-e-models-especificas.md) · [Testes de regressão manual via graphiql e alguns ajustes](../m20-api-graphql-de-video/f334-m20-a07-testes-de-regressao-manual-via-graphiql-e-alguns.md) →
