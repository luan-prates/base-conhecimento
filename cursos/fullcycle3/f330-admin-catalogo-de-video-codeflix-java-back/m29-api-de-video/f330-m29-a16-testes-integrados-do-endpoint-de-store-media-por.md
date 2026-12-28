---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 16
titulo: "Testes integrados do endpoint de store media por tipo"
duracao: "07:51"
status: transcrita
conteudo_id: 10283
video_id: "bcf76e57-2881-47f5-8076-26e4649a30e2"
temas: []
---

# Testes integrados do endpoint de store media por tipo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Implementando o endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a15-implementando-o-endpoint-de-get-de-media-por-tipo.md) · [Implementando o endpoint de store media por tipo](../m29-api-de-video/f330-m29-a17-implementando-o-endpoint-de-store-media-por-tipo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste, o teste integrado, o TDD, do upload de mídia individual. Exatamente, lembra que a gente fez os casos de uso pra ele? Então agora a gente vai fazer a entrada, a API pra fazer o upload de uma única mídia. Não quero fazer o upload apenas do vídeo, apenas do banner. Então, bora lá. Vamos, como é o teste, shift, shift, vídeo API test. Então, vamos começar aqui embaixo, criando um novo teste, public void, given a padded video ID and file, when calls uploadMidia, should store it.

**[00:58]** Teste, given when then, isso aqui a gente já sabe de core, saltado, beleza. Então, o que a gente vai precisar aqui? Final var expected type. Então, qual que é o tipo que a gente vai fazer o upload. Então, vamos usar aqui, vídeoMediaType.video. Show de bola. Agora, o resource, final var expectedResource. Então, vamos aqui, fixture.videos.resource. Show de bola.

**[01:51]** Agora, final var, a gente pode instanciar um mock, igual a gente fez aqui em cima. Então, vamos lá em cima, multipart. Então, vídeo, vamos lá pra baixo agora. Pode fazer isso, só que a gente deve mudar, né. Então, name é o parâmetro, vídeo é o file, mas vai ser diferente. Mas, de qualquer forma, vamos deixar esse cara aí. ExpectedResource.name, expectedResource.contentType, expectedResource.content. Beleza, já temos aqui o nosso vídeo.

**[02:38]** Agora, a gente tem que ir lá em cima de novo. Vamos trazer o novo caso de uso. UploadMediaUseCase. Mockbin aqui. Vamos aqui, mockar esse cara. Então, when uploadMediaUseCase.execute com N. A gente vai, then, return new uploadMediaOutput. Expected, a gente ainda não tem, né. Então, vamos criar aqui em cima, final var, expectedId igual vídeo.unique. Então, expectedId.value e o tipo, expectedType. Perfeito.

**[03:38]** Beleza, vamos agora partir para a request. Então, a gente vai fazer multi-part, igual a gente já aprendeu. Vai ser para var vídeos, id, medias, e aqui o type. Então, expectedVideo.getValue, expectedType.name. Vai ser um multi-part para esta URL com o file expectedVideo. Bastante simples. Accept. MediaType.application.json. ContentType.mediaType.formData.

**[04:25]** Estou de bola. FinalVarRequest. Aqui embaixo, vocês já sabem, finalVarResponse.mvc.performARequest. Vamos adicionar o throwsException ali. E aqui embaixo, a gente começa a incluir as verificações. Então, unexpectedStatus.isCreated, unexpectedReader.string. Vamos usar o HTTP Readers ao invés de fazer na mão. Então, location, basicamente, barra vídeos, barra %s, barra medias, barra %s, e a gente formata aqui para expectedId.value, virgula expectedType.name.

**[05:34]** Ou seja, ele vai devolver o location desse cara, que é basicamente vídeos, medias, que é basicamente o endpoint que a gente fez na aula anterior. Então, expectedReader.string.contentType igual a mediaType.application.json. Estou de bola. E aí, por último, jsonPath. A gente espera que ele retorne, por exemplo, vídeoId. E quoteTo expectedId.value. E aí, vamos duplicar essa linha e a gente espera que ele retorne também o mediaType.

**[06:31]** expectedType.name. Estou de bola. Por último, mas não menos importante, vamos trazer aqui de cima o captor. Vamos colocar aqui para baixo. E aí, a gente só vai mudar o seguinte. Agora é uploadCmd, uploadMedia, e aqui expectedType.name é igual ao vídeoResource, que a gente deve comparar. Aqui o vídeoResource, ele tem o resource, que deveria ser basicamente igual ao nosso resource aqui.

**[07:21]** E o, qual que é o outro parâmetro, que é basicamente o type, que aí sim é igual ao nosso type aqui. Vamos ver o que a gente tem de resource. Beleza, é isso mesmo. Perfeito. Então, para esse teste é isso. Vamos fazer a implementação na próxima aula e aí voltar aqui para executar e ver se está tudo conforme o esperado. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a15-implementando-o-endpoint-de-get-de-media-por-tipo.md) · [Implementando o endpoint de store media por tipo](../m29-api-de-video/f330-m29-a17-implementando-o-endpoint-de-store-media-por-tipo.md) →
