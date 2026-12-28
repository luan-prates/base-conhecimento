---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 7
titulo: "Testes unitários do caso de uso de get de vídeo por id"
duracao: "13:07"
status: transcrita
conteudo_id: 9470
video_id: "a93c6eae-dfc5-4825-8cfe-d3783be27e59"
temas: []
---

# Testes unitários do caso de uso de get de vídeo por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Implementando o caso de uso de delete de vídeo por id](../m23-use-cases-video/f330-m23-a06-implementando-o-caso-de-uso-de-delete-de-video.md) · [Implementando o caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a08-implementando-o-caso-de-uso-de-get-de-video-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E nesta aula a gente vai fazer, começar o teste unitário, os TDD, no nosso caso de uso de getVideoUseCase, getVideoByIdUseCase. Então, bora lá. Vamos abrir aqui a aba lateral, vamos colapsar o main para focar aqui no teste, dentro de Retrieve, aqui no get, a gente vai criar um novo cara, que é o getVideoByIdUseCaseTest. Beleza. Este cara, ele estende de UseCaseTest, ele precisa implementar aqui o getMox, a gente sabe que vai precisar do default, get, vamos trazer aqui o ByIdUseCase, e a gente só muda aqui o nome, a gente quer o getVideo, que ainda não existe. InjectMox, Private, VideoGateway, VideoGateway, e aí moque.

**[01:11]** Deu de bola. Bom, vamos lá. Então aqui a gente vai retornar list.offVideoGateway, e aí vamos começar aqui com um testezinho. public void given a valid id when calls getVideo should return it. Beleza. Bom, como este cara aqui, a gente vai precisar da instância do vídeo para poder retornar, vamos lá no create e vamos copiar o primeiro carinha aqui, olha que ele está bonitaço. Vamos copiar basicamente isto aqui primeiro. Deu de bola. Aí com isso a gente consegue instanciar o vídeo, que é basicamente, vamos selecionar tudo isso aqui, é isso aqui que a gente precisa, e por uma virgulinha lá no final. Beleza.

**[02:29]** finalvar a video. Beleza. Depois disso a gente precisa mocar o retorno dele, e também vamos precisar do id dele, então getid, finalvar an id, e aí é basicamente moquito.when VideoGateway.findById n, vamos fazer um porto estático aqui para que ele já sugira o n, then return optional of a video, mas vamos fazer uma cópia dele, perfeito. Beleza, simples assim.

**[03:23]** Agora a gente invoca disuseCase execute an id.getValue finalvar actualVideo, que a gente vai ter o vídeo. E aí é o seguinte, vamos usar isto aqui para trazer para cá, porque a gente vai precisar deles para fazer as comparações. Então vamos trazer isto aqui para cá, só que a gente vai fazer o seguinte, já ensinei para vocês selecionar vários aqui, vamos apagar isto aqui, vamos substituir isto aqui por assertions.assertEquals, beleza.

**[04:15]** E aqui é o title, deixa eu copiar isto para cá, agora eu vou copiar todos estes aqui com o meu commandG e substituir aqui, beleza. Então, comparando o title, vamos também o expectedId, anId, id aqui, anId.getValue no caso, expectedId, substituir aqui, beleza.

**[05:01]** Então, estamos comparando o ID, o title, description, description.launchedAt, duration, opened, published, rating, categories, genres, castmembers, vídeo, só que o vídeo é o seguinte, o vídeo na verdade ele vai ser uma string, string não né, na verdade ele vai ser o retorno. Um imageVideo, trailer, banner, thumbNailHalf, beleza.

**[06:01]** E este cara, o imageVideo, ele tem algumas propriedades que são, vamos dar uma olhadinha nele, imageMedia, checksum, name, location, beleza. Mas vamos só por hora, vamos ter que criar aqui, vamos lá no teste, vamos trazer estes resources para cá, trazer para cá, var, beleza.

**[06:48]** SetVideo, expectedVideo, só que na verdade a gente não quer o resource em si, a gente vai precisar de audio, vídeo, mídia. Vamos mocar este cara, vamos criar aqui, audio, vídeo, checksum, vamos colocar aqui o id.randomString.toString. A gente precisa do name, então vamos receber aqui, finalResource.type, a gente vai fazer basicamente o que fizemos no outro.

**[07:46]** Então vai ser o name.toLowerCase, aí vai ser o rawLocation.videos, barra, mais o checksum aqui, finalVar, mais checksum, vazio, media.type, png. Aí, show de bola. Vamos fazer a mesma coisa para a imagem, vamos criar o mock da imagem aqui, imageMedia, image, image, imageMedia, só que ela é mais fácil, a gente só precisa destes aqui. Images.

**[08:33]** Perfeito, agora vamos lá, então setVideo, aqui a gente vai usar resource.type.video, excelente. Agora aqui a gente vai substituir com a chamada para o audio e vídeo. Este aqui é o image, este aqui é o image, este aqui é o image. Beleza, setTrailer, expectedTrailer, .setBanner, expectedBanner, .setThumbnail, expectedThumb, .setThumbnailHalf, expectedThumbnailHalf, show de bola.

**[09:22]** Então, title, description, duration, open, publish, duration, categories, genres, castMember, o vídeo, expectedVideo, trailer, vamos fazer uma comparação completa aqui, expectedVideo, trailer, banner. Banner, ThumbnailHalf, show de bola. Beleza, então já estamos fazendo as comparações.

**[10:34]** Show de bola, estão comparando as datas também. Beleza, então é isso, vamos rodar aqui o nosso teste, ele obviamente vai quebrar porque a gente ainda não tem implementação. Ah, na verdade, faltou mais um testezinho que é o teste do cenário infeliz. Então, vamos fazer o teste do cenário infeliz. E o mock, então, vídeoGateway.findById, n, .thenReturn, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .find ById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .find

**[12:21]** .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById, .findById

---

← [Implementando o caso de uso de delete de vídeo por id](../m23-use-cases-video/f330-m23-a06-implementando-o-caso-de-uso-de-delete-de-video.md) · [Implementando o caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a08-implementando-o-caso-de-uso-de-get-de-video-por-id.md) →
