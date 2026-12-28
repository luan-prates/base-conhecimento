---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 3
titulo: "Criando o media resource gateway"
duracao: "16:08"
status: transcrita
conteudo_id: 9466
video_id: "90982a84-2c9b-4625-9503-8d0823745e2d"
temas: []
---

# Criando o media resource gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Implementando o caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a02-implementando-o-caso-de-uso-de-criacao-de-video.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai criar e trazer pra dentro do nosso caso de uso de criação de vídeo o Video Resource Gateway, que é basicamente, ele vai receber o conteúdo binário, vai armazenar em um storage e vai retornar um objeto de valor imageMedia ou audioVideoMedia. Então, bora lá! Vamos fechar isso aqui, vamos abrir esse cara e a gente vai precisar voltar lá pro domém, aqui no domínio de vídeo, e a gente vai criar um novo Gateway. Ele vai se chamar, então, Media Resource Gateway. E ele é uma interface.

**[00:51]** Os métodos que ele vai ter são, audio, vídeo, mídia, store, audio, vídeo, e aí ele vai receber o Video ID, an ID, e o recurso, a Resource, a gente vai ter um imageMedia, store, opa, store imageMedia, opa, store image, né, só abreviação, que vai receber a mesma coisa, então, um ID e um Resource, e por último a gente vai ter um Void Clear Resources, que vai receber apenas um identificador aqui. Show de bola!

**[01:55]** Bom, a nossa interface é isso, tá por hora, a gente só vai ter a interface e não a implementação. Vamos lá até o nosso caso de uso de novo, createVideoUseCase, e vamos trazer esse Gateway pra cá também, então, private final, Media Resource Gateway, add constructor parameter, final, e aí aqui, objects.requiresNoneNull, bacana, então, já trouxemos o nosso Gateway aqui, né, a gente vai utilizá-lo lá embaixo no create, tá, aqui a gente vai utilizá-lo pra armazenar os Resources e depois setar cada um dos Resources na nossa entidade de vídeo. Então, vamos lá! Primeiro, vamos pegar o ID do vídeo aqui, getID, que a gente vai utilizar bastante ele, né, então, anid. Beleza! Agora, a gente vai utilizar basicamente os Resources que estão aqui no nosso comando, né, então, vamos fazer o seguinte, como esse cara ele pode ser nulo, a gente tem que tomar esse cuidado, tá, então, basicamente, vamos utilizar, ó, pra facilitar aqui, vamos encapsular

**[03:37]** o getter desse cara dentro de um optional, optionalResourceGetVideo, return OptionalOfNullableVideo, e vamos fazer isso pros outros também. Esse aqui é o Trailer, vamos fazer pro Banner, vamos fazer para o Thumbnail, Thumbnail, e para o ThumbnailRaw, ThumbnailRaw, beleza!

**[04:31]** getVideoMapEach, né, então, se tiver um vídeo pra gente armazenar, a gente vai armazenar basicamente disso, .mediaResearch.StoreAudioVideo, o ID lá em cima que a gente colocou pra uma variável, e it, que é basicamente o recurso, or else, NULL, perfeito? FinalVar, aVideoMedia, simples assim, e a gente vai fazer isso pra todos os outros, então, basicamente, 1, 2, 3, 4, 5, né, o vídeo, o Trailer, getTrailer, o queridinho Banner, getBanner, o Thumbnail, getThumbnail, e o ThumbnailRaw, e vamos abreviar aqui o ThumbnailRaw, getThumbnailRaw, e aí, o Banner é uma imagem, esse é uma imagem, e esse é uma imagem também, e aqui, basicamente, ponto, vamos quebrar uma linha, ponto, setVideo e VideoMedia, ponto, setTrailer e TrailerMedia, ponto, setBanner e BannerMedia, ponto, setThumbnail e ThumbnailMedia, e ponto, setThumbnailRaw e ThumbnailRawMedia, show de bola, e aí é o seguinte,

**[06:21]** vamos fazer o seguinte, vamos encapsular tudo isso aqui dentro de um try, e catchThrowable, ou seja, vamos pegar qualquer tipo de erro que acontecer aqui nesse cara, e garantir que a gente está chamando o MediaGateway, ponto, clearResources, e aí depois um throwRuntimeException, newRuntimeException, beleza. Então, o que está acontecendo aqui? O que ia acontecer? Vamos supor, se a gente armazenou o vídeo, armazenou o trailer, armazenou o banner, armazenou a thumb, deu erro no thumbRaw, se der um erro, a gente vai chamar o clearResources, que é basicamente excluir os recursos anteriores que não foram feitos pelos pilotos com sucesso, e aí é meio que o rollback do storage, então a gente faz o rollback desse cara para não deixar nenhum armazenamento inútil lá no nosso storage.

**[07:25]** Beleza? Perfeito. E esse cara aqui, a gente vai simplesmente lançar uma exception genérica que vai retornar o internal server error. O interessante é a gente tratar, lá no que a gente tem de domainException, a gente poderia ter um internalErrorException, que é basicamente um erro genérico apenas com uma mensagem e com um cause, que seria o troubleT, que seria a causa que originou esse cara, e aí o if troubleT finalStringMessage, deixa eu colapsar para vocês enxergarem melhor, então a gente vai passar a mensagem e o trouble de referência aqui, isso aqui a gente apaga. E é aqui basicamente internalErrorException, e é o if.

**[08:53]** Unexpected error, melhor, an error on create video was observed. Observed video id %s, e aqui a gente usa o formatted, unid.getValue, quer dizer, nem precisa desse cara, faz diferença, é interessante para troubleshooting. E a gente só quebra aqui uma linha, perfeito. Bom, bacana, agora a gente já trabalhou aqui com o nosso gator e já armazenamos os nossos resources, agora basicamente a gente tem que voltar lá no nosso createVideoUseCaseTest e descomentar isso aqui.

**[09:53]** Agora a gente espera que tenha esses caras dentro da nossa entidade, mas a gente também precisa mockar esses caras, então vamos criar aqui o mockImageMedia e mockAudioVideoMedia. Vamos trazer o nosso gator aqui, private MediaResourceGator, MediaResourceGator, mock, vamos aproveitar agora que a gente completou todos os gators, vamos trazer aqui então o VideoGator, CategoryGator, GeneralGator, CastMemberGator e MediaResourceGator, todos os que precisam de limpeza. Esses dois caras vamos criar aqui embaixo nessas funções.

**[10:49]** Então, private, void, mock, image e mock, private, void, mock, audio, video, media. Nesses mocks, é basicamente, when MediaResourceGator.storeImage, any, any, .thenAnswer, finalVarResource="t", .getArgument0, que é do tipo resource.class, opa, 0 não, é 1, porque o primeiro é o id, return new ImageMedia.withChecksum, vamos colocar um random, o nome, r.name, resource.name, e o location, vai ser um location genérico mesmo, aqui em diferente image.

**[12:05]** A mesma coisa a gente vai fazer para o audio video, só que é storeAudioVideo aqui, e ele vai retornar um AudioVideoMedia aqui. E o AudioVideoMedia ele tem o checksum, name, raw, encoded e o mediaStatus, então o encoded vai estar nu e o mediaStatus changing. Deixa eu quebrar a linha para vocês enxergarem melhor aqui, porque tem muito parâmetro. Perfeito. Vamos rodar aqui o nosso teste, vamos rodar o nosso teste em modo debug para a gente ver bonitinho tudo acontecendo, que a gente já fez todos os mocks, já fizemos tudo, então vamos rodar aqui em modo debug.

**[12:56]** Deixa eu diminuir esse cara aqui, porque ele não vai fazer muita diferença para a gente. Então vamos lá. Beleza, beleza, beleza, beleza, beleza, então a gente tem o nosso rating, age10, launch year 2028, categories, genres e members com dois caras. Vamos pôr um breakpoint aqui para vocês verem a validação acontecendo, e aí depois a gente põe um breakpoint aqui também. Validação, vamos primeiro validar o primeiro. O aggregateCategories, ids, temos um, e temos uma função aqui que é a função do defaultCreateVideoUseCase, uma lambda, que é basicamente o category gate.

**[13:45]** Vamos lá, vamos avançar, vamos avançar, ele vai chamar o retrieve, então vai chamar a função do mock e ele vai retornar aqui, que ele conseguiu encontrar um id aqui. Bacana, então ele não vai dar diferença, ele vai avançar, show de bola. Avançando aqui então, ele já instanciou o nosso vídeo, já tem todos os valores aqui com esses caras em nulo, porque a gente ainda não setou. Passou pelo validation, vamos ver o notification aqui se tem algum valor, nenhum erro, show de bola. Chegou no create, e comand, o comand tem todos os valores aqui com os respectivos resources, então se a gente avançar aqui, opa, null pointer exception, vamos ver aqui.

**[14:31]** Encoded location, ah tá, porque a gente colocou aqui nulo lá no nosso mock, eles colocaram uma string vazia, vamos de novo. Agora sim, retornou, um audio, vídeo, mídia aqui, pendente, show de bola, ele vai fazer isso para todos, então aqui, se vocês olharem aqui embaixo, aqui, é mídia, é trailer, é banner, todos os respectivos valores, tá vendo, bacana, ele vai setar, então vamos dar um resume, vai cair aqui, actual result id, e aí depois ele vai cair aqui no nosso querido critério, e vai comparar, e perfeito, show de bola.

**[15:33]** Então, incluímos aqui o nosso media resource gating, passamos a chamar o gating para armazenar os conteúdos binários dos nossos arquivos, ele devolve um áudio mídia, ou uma imagem mídia, e a gente continua com os testes passando. Espero que vocês tenham gostado, vejo vocês na próxima aula, onde vamos fazer o restante dos nossos testes. Então, todos os outros cenários. É isso, até a próxima aula.

---

← [Implementando o caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a02-implementando-o-caso-de-uso-de-criacao-de-video.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →
