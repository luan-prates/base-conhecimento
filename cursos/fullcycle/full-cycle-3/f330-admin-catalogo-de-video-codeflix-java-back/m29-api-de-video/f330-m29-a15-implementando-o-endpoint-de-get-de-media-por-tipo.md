---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 15
titulo: "Implementando o endpoint de get de media por tipo"
duracao: "05:46"
status: transcrita
conteudo_id: 10282
video_id: "f437f26f-bf5b-47e6-94fc-33e65a5630c4"
temas: []
---

# Implementando o endpoint de get de media por tipo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a14-testes-integrados-do-endpoint-de-get-de-media-por.md) · [Testes integrados do endpoint de store media por tipo](../m29-api-de-video/f330-m29-a16-testes-integrados-do-endpoint-de-store-media-por.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer a implementação do método de GetMedia por tipo e VideoID, né, então, bora lá, vamos abrir aqui a VideoAPI, a gente vai trazer aqui um ResponseEntity de, na verdade ele não é nem genérico, né, vamos colocar aqui o ByteArray, que é o que a gente vai retornar mesmo, o nome vai ser GetMediaByType, e esse cara, ele tem dois Path Variables, então o primeiro deles é o ID, e o segundo deles é o Type, show de bola, vamos copiar esse aqui de cima, vamos trazer aqui para baixo, vamos mudar para GetMapping, então é, barra, vídeos, barra, id, barra, medias, barra, type, .status a gente tira fora, operation get a video media by its type, 200, ok, video, melhor, media retrieved successfully, 404, video was not found, e 500, internal server error, adeus, show de bola, agora, a gente

**[01:45]** pode, pode vir para o controller, vamos adicionar, né, o nosso UseCase aqui, então GetMediaUseCase, Alt-Enter para adicionar o parâmetro aqui para a gente, então usando o IntelliJ, né, a IDE, a ferramenta, ao nosso favor, e agora aqui novamente, Alt-Enter, ImplementMethods, e show de bola, final, final, e aí agora é basicamente, diz, .getmedia, .execute, GetMediaWithID, .type, e aqui em cima, finalvar, .aemedia, Ctrl-Alt-O, Ctrl-Alt-L, vou quebrar uma linha aqui, e aqui a gente vai trazer o responsiente .ok, .body, .aemedia, .content, só isso aqui a gente já retornava bonitinho o conteúdo, além disso a gente pode, ContentType, setar o ContentType corretamente, e aí aqui a gente tem uma string, então a gente precisa conversar para MediaType.valueOf, ContentLength, a gente tem aqui o Content.length, e a gente também pode setar um header, na verdade, HTTP headers, ContentDisposition, que é para dizer para o browser, attachment, filename, dizer para o browser que isso aqui é um arquivo

**[03:25]** que ele está baixando, e que ele pode interpretar como um arquivo sendo feito download, e esse é o nome do arquivo aqui, perfeito, é isso que a gente precisa, vamos aqui então, vamos executar o nosso teste, executando o nosso teste, vou fechar e abrir o IntelliJ, possivelmente ele vai recompilar tudo, mas até que foi rapidinho, até que foi bem rápido na verdade, o nosso teste passou bonitamente, ah, está faltando aqui um Verify, está faltando verificar que passou corretamente, então vamos adicionar, capture igual argument capture.forclass, getmedia, comand.class, aqui, verify this.getmedia.execute, capture.capture, aqui vocês já devem saber que é um código de core, né, aqui embaixo capture.getvalue, ctrl alt v, actual cmd, então de actual command, final var, e aqui embaixo os assertions, assert equals, expected media type, id.getvalue, actual command.id, vou duplicar, expected media type.name, igual o media type aqui, e vamos executar o nosso teste de novo, mas sabemos que ele vai passar,

**[05:11]** não é mesmo? Então, perfeito, passou bonitamente. É isso, implementamos o get através do tipo e do id de um vídeo, né, é bastante útil já que a gente tem um único tipo, um único vídeo por tipo, né, claro, conforme a regra de negócio for crescendo, for tendo outras necessidades, você normalmente vai fazer um get por id, e vai ter uma listagem de mídias por vídeo, né, mas aqui para o nosso caso de uso, isso já basta. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a14-testes-integrados-do-endpoint-de-get-de-media-por.md) · [Testes integrados do endpoint de store media por tipo](../m29-api-de-video/f330-m29-a16-testes-integrados-do-endpoint-de-store-media-por.md) →
