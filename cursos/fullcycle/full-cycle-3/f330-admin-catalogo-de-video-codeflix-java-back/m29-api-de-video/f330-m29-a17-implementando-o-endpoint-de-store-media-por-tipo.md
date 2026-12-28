---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 17
titulo: "Implementando o endpoint de store media por tipo"
duracao: "11:27"
status: parcial
conteudo_id: 10284
video_id: "1ded8387-9474-468f-b08e-5814d60a6d36"
temas: []
---

# Implementando o endpoint de store media por tipo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de store media por tipo](../m29-api-de-video/f330-m29-a16-testes-integrados-do-endpoint-de-store-media-por.md) · [Cobrindo os testes com cenários infelizes](../m29-api-de-video/f330-m29-a18-cobrindo-os-testes-com-cenarios-infelizes.md) →

## Transcrição

> A legenda da plataforma termina em 10:07 de 11:27. O restante está pendente.

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do upload de mídia por tipo. Então, bora lá. Shift, Shift, Vídeo, API. Vamos lá pra baixo. Vou até copiar isso aqui pra facilitar. Vamos colar aqui. O retorno responsive de Helena Braggers Brown Jason. O upload mídia by type. E aqui é basicamente um post mapping. Para de mídia, type. Então, upload a video by its type. Mídia created successfully. E 404, video was not found. 500, internal server error was thrown. A gente vai ter o ID, a gente vai ter o type, e além desses dois a gente vai ter o nosso querido request param, cujo nome é video mídia underline file.

**[01:19]** Vamos até mudar lá no nosso teste. Mídia underline file. Ele é um multipart file mídia. Perfeito. Vamos agora no nosso vídeo controller. Vamos lá em cima para incluir o novo caso de uso. Então, private final upload mídia use case. Vamos adicionar um parâmetro extra. Final. Object.requires non-null. E agora sim a gente adiciona um novo método lá embaixo.

**[02:07]** Então aqui temos ele. Final para o ID, final para o type e final para o nosso multimídia, multipart. Beleza. Agora, basicamente, upload mídia comand.with id e videoresourcewith, que é basicamente o video mídia type.valueOf type. E a gente deve fazer a verificação aqui ou seja, throwNotFound. Na verdade nem vou lançar um new, que liga o argumento exception.

**[03:08]** É o nome inteiro aqui. VideoMediaType for this.text. Melhor, nem vamos lançar isso, vamos colocar aqui. Invalid for VideoMediaType. Invertendo fica um pouquinho mais coeso de entender. E aí colocaremos a string. Final var a type aqui. Beleza. Então já temos o nosso type. E agora a gente precisa chamar o resourceOf passando o mídia aqui. E final var a command. Já temos o nosso comando aqui. Então beleza. Agora dis.uploadMidia.execute passando o comando. Final var output. E a gente pode devolver aqui então o responseInt.created vamos até colocar aqui para a linha de baixo.

**[04:27]** E aí por ultimo o body que é basicamente videoAPIPresenter.presentOutput. Esse output ainda não tem uma representação. Então uploadMediaOutput. Vamos criar lá nos nossos models. OutInsert. RecordUploadMediaResponse.

**[05:20]** E é basicamente o que a gente tem aqui no uploadMedia. VideoMediaType. Control F4. Aqui com os nossos queridos JSONProperties. VideoID e MediaType. Perfeito. E aí o presente é basicamente converter aquele nesse cara aqui. Então vamos criar esse método aqui. Ele retorna isso. Recebe isso. Então é basicamente new passando output.videoID e output.mediaType.

**[06:08]** Perfeito. Estão seguindo? Ou fui rápido demais? Criamos o nosso método estático aqui no presenter para converter o uploadMediaOutput para o uploadMediaResponse. No nosso controller a gente basicamente adicionou aqui o unwrap do videoMediaType com base no que veio de string. Adicionamos essa validação porque podem passar o campo errado. CMD. Então implementamos o comando aqui. Depois chamamos de fato o caso de uso e aí retornamos o created. Vamos aqui até o nosso teste. E vamos ver se está passando tudo corretamente. E se estiver passando a gente até pode fazer esse novo teste aí da validação inclusive. Lançando o ASAP. Vamos ver o que quebrou aqui.

**[07:06]** Ah tá. É porque ele está tentando comparar o resource com o resource e de fato são implementações diferentes. Então vamos comparar o seguinte. .content.name, .content.type, .content.type .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.

**[09:07]** type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .cont .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.type, .content.

---

← [Testes integrados do endpoint de store media por tipo](../m29-api-de-video/f330-m29-a16-testes-integrados-do-endpoint-de-store-media-por.md) · [Cobrindo os testes com cenários infelizes](../m29-api-de-video/f330-m29-a18-cobrindo-os-testes-com-cenarios-infelizes.md) →
