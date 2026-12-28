---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 6
titulo: "Testes integrados do endpoint de get de video por id"
duracao: "15:30"
status: transcrita
conteudo_id: 10248
video_id: "4ec5b94e-b0e2-47c8-9535-2e67ad21a52c"
temas: []
---

# Testes integrados do endpoint de get de video por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Implementando o endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a05-implementando-o-endpoint-de-criacao-de-draft-de.md) · [Implementando o endpoint de get de video por id](../m29-api-de-video/f330-m29-a07-implementando-o-endpoint-de-get-de-video-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, a gente vai começar o TDD, os testes do GetById, de um vídeo. E esse teste pode ser um pouquinho longo porque a gente não vai ter pressa em fazer os assertions. Vamos fazer todos os assertions corretamente. Combinado? Sem preguiça nessa hora. Então, bora lá. Vamos começar criando um testezinho novo aqui. Public void given a valid id when calls getById should return video. Show de bola. Annotation, né? Famosa, arroba teste. Beleza. Given when then. Beleza. Então, pro given, vamos, obviamente, precisar desses nossos queridos amigos. Então, vamos trazer pra cá, sem medo de ser feliz. Show de bola. Além disso, também vamos precisar do método zinho helper. Vamos ver se a gente já tem. Não temos aqui o métodozinho helper. Áudio e vídeo. Eles nos ajudam bastante. Ou tá dentro de vídeos aqui? Ah, temos sim. Esse

**[01:45]** dito cujo mesmo, que vai nos ajudar bastante. Então, vamos começar criando esse vídeo. Espera um enum. Vamos mandar vídeo. Final var expected video. Beleza. Vou duplicar esse cara porque a gente também vai enviar o banner. E aí agora aqui é banner. Agora eu vou duplicar ele, mas a gente vai mudar. Então, ele é o, opa, esse aqui de cima que é o trailer, na verdade. Trailer. E esse banner, ele é uma image. Ele não é um áudio e vídeo. Junto do banner tem a thumb, thumbnail e tem a thumb off. Thumbnail off. Beleza. Então, temos aqui todas as informações que a gente precisa para criar um vídeo. Perfeito? Então, new video aqui. Expected title, expected description, expected launch year, expected duration, opened, published. Olha como a ideia é maravilhosa, né?

**[03:06]** Olha como ela ajuda a gente de uma maneira espetacular. E aí, esses caras aqui, a gente está mapeando para string, só que não é string. Então, a gente vai usar o nosso querido amigo, CollectionUtils, que a gente já criou. MapTo. Então, expected categories e a gente vai aplicar o categoryId, 2 pontos, 2 pontos. Opa, 2 pontos, 2 pontos. Pronto. Importe estático. Vamos fazer a mesma coisa aqui. Vamos copiar. MapTo. Isso para generaId, 2 pontos, 2 pontos. Pronto. Esse aqui, a mesma coisa.

**[04:00]** CastMemberId, 2 pontos, 2 pontos. Pronto. Perfeito. Além disso, vamos precisar de mais coisas, que é set. Opa. Vídeo. UpdateVideoMedia. ExpectedVideo. UpdateTrailerMedia. UpdateBannerMedia. UpdateThumbMedia. E, por último, UpdateThumbNailRaw. ExpectedThumbRaw. Beleza. Com tudo isso aqui, a gente tem o nosso vídeo. Então, Ctrl-Alt-O, Organize as AutoImports, e Ctrl-Alt-L, UpdateIdent. Beleza.

**[05:02]** Já temos o nosso vídeo aqui. Então, video.getId.getValue. FinalVar. ExpectedId. Opa, a gente já tem ele aqui em cima. Esse cara a gente não vai usar mais. Beleza. Então, já temos o nosso ID aqui. Agora, vamos fazer o mock. Então, when getVideoByIdUseCase.mockbin. Agora. Então, when getVideoByIdUseCase.executeN.thenReturnVideoOutput.fromAVideo. Perfeito.

**[06:04]** Cadê? Faltou um. Perfeito. Então, já temos aqui o nosso mock. Agora, a gente pode partir por o when. FinalVar aRequest igual a mock.mvcRequestBuilders.get video.getId.getVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos.getId.executeVideos. É isso.

**[06:55]** Agora dis.mvc.performARequest. E aí a gente finalVarResponse. Vamos atrelar esse cara a resposta. E agora sim, sobre a resposta, a gente vai debruçar. Então, inexpect statusIsOK. Primeiro de tudo, a gente espera que vai retornar status 200. inexpect reader.stringContentType igual a mediaType.application.jsonValue.

**[07:44]** Beleza. Esse cara aqui é meio redundante, né? Porque a gente já está falando que a gente aceita apenas JSON. Então, não precisava, mas ok. Agora sim, JSON pass. E agora começa a nossa jornada. Então, JSON pass. Matchers do hamcrest.equalTo. E aí expectedId. Vou até quebrar uma linha do nosso querido ponto vírgula. Porque vai vir bastante. Então, vamos lá. Para cada atributo, a gente vai fazer um assertion. Então, vamos lá. id.title.description.year.launched.duration.opened.published.duration.createdAt.updatedAt.

**[08:35]** Aí vem bannerName, bannerLocation, bannerCheckSum. ThumbnailName, thumbnailLocation, thumbnailCheckSum. ThumbnailHouseName, thumbnailHouseLocation, thumbnailHouseCheckSum. VideoName, videoCheckSum, videoLocation, videoContentLocation, videoStatus. TrailerName, trailerCheckSum, trailerLocation, trailerEncodedLocation, trailerStatus. Categorid, generid, castMemberId. Beleza. É tudo isso que a gente vai fazer o assertion. Vamos lá. Então, title. ExpectedTitle. Description.

**[09:24]** ExpectedDescription. YearLaunched. ExpectedYearLaunched.getValue. Duration. ExpectedDuration. Opened. ExpectedOpened. Published. ExpectedPublished. Nessas horas, a gente tem que ter muita paciência e fazer certinho todos os assertions sem pressa. Porque é importante.

**[10:10]** É importante porque vira e mercha acontece alguma mudança de contrato sem que a pessoa saiba, ele tira um campo. Isso pode, de fato, quebrar um outro microserviço que chama o nosso. Então, é sempre bom ter os assertions bem detalhados, minuciosos, cobrindo tudo mesmo. Vamos lá. Rating. ExpectedRating.getName. CreatedAt. ExpectedAVideo.getCreatedAt.toString. UpdatedAt. AVideo.getUpdatedAt.toString.

**[10:58]** Banner.name. ExpectedBanner.name. Banner.location. ExpectedBanner.location. Banner.checksum. ExpectedBanner.checksum. Inclusive, tem aqui Banner.id. Faltou. ExpectedBanner.id. Beleza. Vamos fazer o seguinte para facilitar aqui. Eu vou duplicar esses carinhas aqui.

**[11:50]** E aí eu vou só renomear isso aqui de Banner para Thumbnail. E aqui... Ctrl-I? Não. Ctrl-T? Também não. Ctrl-J? Não. A, L... Opa! Tô fazendo umas loucuras aqui. Loucuras. Vamos narrar assim então. Alt... Aí. Expected Thumbnail. Vamos duplicar isso aqui de novo. Vamos selecionar todos esses aqui, porque eles agora serão o ThumbHall.

**[12:40]** E aqui... ThumbHall. Beleza. Então tá indo mais rápido do que a gente imaginava. Então agora, vídeo.name. Vídeo.checksum. Vídeo.location. Vídeo.encodedLocation. E vídeo.status. Aqui. Expected vídeo.name. Expected vídeo.checksum. Expected vídeo.location.

**[13:29]** Expected vídeo.encodedLocation. Expected vídeo.status. Beleza. Vamos duplicar isso aqui. Selecionar tudo que é vídeo aqui. Opa! Selecionar tudo que é vídeo aqui e mudar para trailer. A mesma coisa... Cadê? Aqui. Vamos selecionar isso aqui. Um cara ficou ali quebrado, mas a gente já arruma ele. ExpectedTrailer.name. Perfeito. Agora falta só a categoria. Gênero.

**[14:16]** Categories. ID. GenerasID. CastMembersID. ExpectedCategories. Só que aqui é um... Vamos colocar New ArrayList. Vamos fazer a mesma coisa aqui. E aqui. Só que isso aqui é ExpectedGenerous. ExpectedCastMembers.

**[15:07]** E aí o resto é Valid. Perfeito. Então agora sim temos tudo bonitinho com todos os Assets do que a gente espera que retorne. Para que na próxima aula a gente implemente o método e aí veja retornando bonitinho. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a05-implementando-o-endpoint-de-criacao-de-draft-de.md) · [Implementando o endpoint de get de video por id](../m29-api-de-video/f330-m29-a07-implementando-o-endpoint-de-get-de-video-por-id.md) →
