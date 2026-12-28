---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 8
titulo: "Implementando o caso de uso de get de vídeo por id"
duracao: "10:34"
status: transcrita
conteudo_id: 9471
video_id: "c35fe545-2db1-4cde-ac2f-39c295a0cd10"
temas: []
---

# Implementando o caso de uso de get de vídeo por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Testes unitários do caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a07-testes-unitarios-do-caso-de-uso-de-get-de-video.md) · [Testes unitários do caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a09-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá! Sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar de fato o getById do nosso caso de uso do agregado de vídeo. Então, bora lá! Vamos deixar o teste um pouquinho de lado agora. Vamos subir aqui em cima, vídeo, retrieve, get. Vamos começar criando um vídeo output, um record class, que vai representar o output do nosso comando e ele é bem grande. Então, vamos lá! Vamos no nosso vídeo, ou melhor, vamos no nosso vídeo, creative video command, vamos copiar esses caras aqui, vai ter um identificador aqui também.

**[00:55]** E aqui embaixo a gente vai ter o imageMedia, que é o banner, thumbnail, thumbnailRaw, teremos também o audio, vídeo, media, que é o próprio vídeo, e o trailer. Excelente! Então, é bastante coisa, mas deu certo. A gente vai ter um factory method, então, videoOutput.from, finalVideo e vídeo, return newVideoOutput.

**[01:42]** Então, vamos lá, um por vez, title, description, video.get, opa, faltou o id, getId.value, launchedEdge.getValue, esse cara aqui, a gente sabe que ele é um int, a gente sabe que ele é um double, a gente sabe que ele é um boolean, vamos pôr os primitivos, porque a gente sabe que eles não são nulos a partir deste momento. Na entrada a gente mapeou como a classe, porque poderia estar nulo, a gente fez o tratamento dentro do caso de uso, e aqui a gente sabe que esses caras não vão estar nulos, então a gente vai, por isso a gente vai trabalhar com os primitivos aqui.

**[02:41]** A video.duration, a video.opened, a video.published, a video.rating, a video.categories, a video.stream, a video.map, a video.getValue, a video.chooseSet. Beleza, vamos fazer o seguinte, esse cara aqui, a gente, por acaso, tem alguma classe útils aqui? A gente não tem nenhuma classe útils aqui, né?

**[03:27]** Bom, a gente pode colocar lá no nosso domenio, o que a gente tem de útils aqui no nosso domenio? Vamos criar um útils aqui, vai em collection, útils, que vai ser bastante útil no fim das contas, né? A gente está usando em vários lugares isso, toda hora a gente está repetindo, então vamos criar aqui esse cara. Beleza, public static, a gente vai retornar um set de T, e a gente vai, vamos fazer basicamente o asString que a gente sempre faz, né? Ele vai receber um set de qualquer coisa que estendesIdentifier aí diz aqui, ou, sei lá, ele vai receber qualquer coisa, e ele vai receber um function que vai mapear de qualquer coisa para T.

**[04:34]** Assim fica um pouco mais genérico. E aí é basicamente o return, aí diz, .map, mapper, toSet, list, list. .mapper, vamos fazer aqui, valor, resultado, valor, melhor, out e in, in fica mais fácil, principalmente para quem está aprendendo agora sobre generics.

**[05:23]** Então a gente vai dar dois tipos genéricos, o tipo in e o tipo de entrada e de saída, então out e in. Beleza. Tivemos dois tipos genéricos, tipo de entrada e tipo de saída. O set vai ser do tipo saída, asString, na verdade asString mapTo, vamos mapear, vamos colocar um nome mais simples, mapTo. Vai receber um set de entrada e vai ter um outro método que vai receber uma entrada e retornar uma saída, que a gente chama de mapper, e aí depois a gente vai chamar o set. Então basicamente é o que a gente vai fazer aqui, collections, útils, .mapTo. Categories e a gente vai passar identifier.getValue, simples assim.

**[06:19]** E a mesma coisa para os outros, getCastMembers, getGenerals, é essa a ordem, castMembers, general, está invertido. Beleza. E aí banner, thumb, e vídeo.banner, .orelse, nulo, os outros aqui. Então getThumb, getThumbHalf, getVideo, getTrailer. Aí, perfeito, e aí fecha tudo aqui.

**[07:05]** Beleza, então temos o nosso output. O imageMedia e o audioVideoMedia, a gente está retornando o objeto de valor aqui, mas a gente poderia retornar qualquer outra entidade. Mas como é um objeto de valor e ele já é imutável, então não tem problema a gente retornar ele aqui. Perfeito, vamos botar lá. Vamos agora criar o nosso caso de uso. Então, getVideoByIdUseCase, ele é extends de useCase, que recebe uma string e retorna um vídeo output. Ele é uma classe abstrata. Ok. Beleza, então vamos criar a implementação, default, getVideo, extends desse cara, vamos colocar aqui os métodos, identar.

**[08:01]** Vamos já trazer o nosso vídeo gateway, que a gente sabe que a gente vai precisar. Final. Object.requiresNoneNull. E aqui é basicamente dis.videoGateway.findById.video.fromId.mapVideoOutput.from. Or else throw NotFoundException.withClassIdentifier. Ou seja, vídeo e a videoId, que é basicamente isso aqui.

**[08:56]** HeyVideoId. Final. Ficou de bola. Agora vamos voltar lá para o nosso teste, importar as classes necessárias e ver se está passando tudo bonitinho. CastMembers, acho que está como... CastMembers, né. Beleza. Ah, e faltou o createdJet e o updatedJet. Então, vamos por aqui embaixo, logo depois do id mesmo. Instant.createdJet.updatedJet. HeyVideo.getCreatedJet. HeyVideo.getUpdatedJet.

**[09:45]** Ae, bacana. Ah tá, aqui a gente precisa chamar o asString. asString. E o launchedJet é um integer e aqui a gente precisa do getValue. Perfeito. Vamos rodar aqui o nosso teste. E o do invalid falhou. WasNotFound. Um typo ali. Excelente galera. Todos os testes passaram corretamente. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a07-testes-unitarios-do-caso-de-uso-de-get-de-video.md) · [Testes unitários do caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a09-testes-unitarios-do-caso-de-uso-de-atualizacao-de.md) →
