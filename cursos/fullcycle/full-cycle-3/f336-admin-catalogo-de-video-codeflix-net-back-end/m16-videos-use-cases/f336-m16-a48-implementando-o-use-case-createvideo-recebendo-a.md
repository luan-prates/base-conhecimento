---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 48
titulo: "Implementando o use case CreateVideo recebendo a media"
duracao: "05:40"
status: transcrita
conteudo_id: 10078
video_id: "24ddcde3-b4f6-4885-9135-343092fde57c"
temas: []
---

# Implementando o use case CreateVideo recebendo a media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a47-testando-o-use-case-createvideo-recebendo-a-media.md) · [Implementando o CreateVideo recebendo o trailer](../m16-videos-use-cases/f336-m16-a49-implementando-o-createvideo-recebendo-o-trailer.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, na última aula a gente fez o teste, né, já pensando aqui em passar o mídia pro nosso user case de CreateVideo e agora a gente vai, de fato, implementar esse cara. Primeiro, a gente vai lá no nosso input, né, no CreateVideoInput. Vou até tirar aqui do Upload. No CreateVideoInput, a gente vai passar, então, né, também a mídia. Então, aqui eu vou ter um FileInput novo, que vai ser o mídia. Mídia, ok? E, por depois, vai ser o Upload também. E aí, também terei lá no meu output, né, o meu output. A gente vai adicionar aqui a mídia também. Vamos ver aqui. Vai ser o...

**[00:49]** Vai ser uma String mesmo, uma String mídia. E aqui, no vídeo, a gente vai pegar o lado vídeo.mídia.path, file path. Perfeito. Ah, ok. Bom, acho que o nosso teste já não é pra quebrar. Vamos rolar aqui, CreateVideoWithMedia. Cadê? Ele é pra buildar, mas ele não vai passar, né? Só confirmar. Mas, pelo menos, ele não é pra dar problema de build. E isso, bom, deu erro, né, porque eu esperava que lá no final, né, o Storage, vamos ver, né, thisMockFilesVerificationDueToTheFollowing.

**[01:41]** Não chamou o Upload, né? Não chamou o Upload de maneira nenhuma. Então, vamos voltar lá no nosso UseCase. Agora, vou implementar, de fato, esse cara. A gente separou aqui, né, fez um Refactoring, ficou bem legal. A gente tem o ValidateAndAddRelations, né, e a gente tem o UploadImageMidias. A gente vai fazer um cara igual a esse aqui, porém vai ser o UploadVideoMidias. VideoMidias. É, na verdade, VideosMidia. VideosMidia ou VideoMidias, né? Acho que é o VideoMidias. VideoMidias e ImageMidias. Essas são as mídias, né, bem mais. ImageMidias, né?

**[02:27]** Ah, vai, ImageMidia e VideoMidia, né? Acho que vai ficar mais correto assim. Então, bora lá. UploadVideoMidia. Então, ok, criei esse cara aqui, né, UploadVideoMidia. É Private, igual o que a gente já tem. Vai ser um Racing também. E a gente tira esse cara daqui. E aí a gente pode pegar igual a gente fez aqui, né? Se o input trouxe um mídia... Ah, o input trouxe aqui o mídia, né? E ele não é nulo. Então, meu StorageService... Opa, na verdade é que eu peguei esse delete, né, do Clear. Vamos pegar, na verdade, o TopLoad aqui debaixo. Deixa eu só passar esse método pra junto. O TopLoad debaixo também. Tchã, tchã, tchã, tchã... Aqui. Beleza?

**[03:13]** E aí a gente vai fazer igual esse cara aqui. Deixa eu copiar pra ficar fácil. Tchã, tchã, tchã... Aqui. E, bom, vamos usar. Então, aqui, if inputBanner is not null, né? var bannerUrl, await na Storage. Mas aqui, na verdade, é if inputMidia, né? Midia is not null. Aí eu venho aqui. midia.ir, midia.url, await, né? StorageService.upload. E aqui a gente criou um cara, né? Se a gente for lá no nosso UploadMidias, a gente criou um carinha pra nos auxiliar nessa tarefa.

**[03:59]** Que é o... Ah, aqui pra baixo, né? O Upload... Isso, que é o StorageFileName. E a gente cria o FileName aqui. Vou pegar esse cara e levar lá. E a gente pode até aproveitar ele pros outros também. Mas vamos lá. Aqui, o nosso... FileName vai ser o StorageFileName.create, né? E aí eu vou passar o id do vídeo mesmo. Esse carinha é midia. E aqui eu coloco, né? midia.extension. E eu pego esse FileName. Ele que vai ser o carinha que eu vou passar aqui, na verdade. Em vez desse cara todo aqui. Ok, então vai o FileName, né? Peguei todos esses caras. E aqui no midia.va.re eu peguei, né?

**[04:47]** Eu executei o StorageUploadFile. Aí aqui o input. Midia, aí eu pego o FileStream. Passo o CancellationToken e ao final eu gravo, né? Com midia.url. UpdateMidia, na verdade. UpdateMidia. Midia.url. Bom, vamos rodar aqui e ver se agora esse carinha vai estar funcionando certinho. Run. Beleza, passou, né? Passou, significa que salvou. Belezinha. E bom, na próxima aula a gente vai fazer essa mesma dinâmica, porém para o trailer.

**[05:36]** Beleza? Bom, muito obrigado por estar comigo em mais uma aula e até a próxima. Até a próxima. Valeu.

---

← [Testando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a47-testando-o-use-case-createvideo-recebendo-a-media.md) · [Implementando o CreateVideo recebendo o trailer](../m16-videos-use-cases/f336-m16-a49-implementando-o-createvideo-recebendo-o-trailer.md) →
