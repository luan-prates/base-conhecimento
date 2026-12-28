---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 3
titulo: "Implementando o endpoint de criação de video full"
duracao: "17:55"
status: parcial
conteudo_id: 10215
video_id: "1c525be1-cd0e-45e0-ae3e-c807ad57e4d9"
temas: []
---

# Implementando o endpoint de criação de video full

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de criação de video full](../m29-api-de-video/f330-m29-a02-testes-integrados-do-endpoint-de-criacao-de-video.md) · [Testes integrados do endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a04-testes-integrados-do-endpoint-de-criacao-de-draft.md) →

## Transcrição

> A legenda da plataforma termina em 15:54 de 17:55. O restante está pendente.

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer a implementação do nosso vídeo, do nosso método de criar um vídeo full, com todos os parâmetros. Então, bora na interface, vamos declarar esse cara aqui então, responseEntity de qualquer coisa, createFull, que seria com todos os dados, opa, que isso, createFull, ele é um arroba postMapping, consumesMediaType.formData Value, e producesMediaType.application.jsonValue, então ele consome um multipart e ele devolve um jsonValue, arroba operation, vamos trazer do outro lado, do generaAPI, esses caras aqui, o create, dá pra agilizar, então, create a new video with all medias, 201, createSuccessful, 402, perfeito, perfeito, perfeito, agora a gente precisa aqui dos parâmetros, então lembra

**[01:40]** que a gente tá mandando como formData e .param, aqui a gente vai receber com requestParam, então name, title, requiredFalse, o requiredFalse, na verdade, é porque, na verdade não tem porque ser requiredFalse, então vamos, ele é obrigatório mesmo, então, name, title, quer dizer, na verdade, a gente pode deixar como requiredFalse, porque as validações a gente faz depois, dentro do nosso caso de uso, é, na verdade é por isso que é requiredFalse, title, deixa eu fazer vários aqui também novamente, description, hereLaunched, hereLaunchedDuration, hereLaunchedInteger, double, open it, boolean, open it, published, boolean, published, rating, rating, categories, id, aí aqui é um set

**[03:29]** de string, categories, castMembers, id, set de string, castMembers, genra, id, set de string, genras, videoFile, então aqui já começa o multipart, multipartFile, videoFile, vamos precisar de mais um desses, então é o vídeo, esse aqui é o trailer, trailer, esse aqui é o banner, banner, agora o thumb, thumb e o thumbRaw, thumbRaw, e aí acabou, apenas isso, apenas isso de parâmetros, legal, vamos agora lá no nosso controller, que é o cara que implementa essa quantidade de métodos, então final, vamos aqui, altJ,

**[05:15]** altJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJJ object.requiresNoneNull e agora a gente começa a brincadeira aqui então createVideocommand with e aqui vai inovar a command title a title a description a title a description and launch it at launch it at a duration was opened was opened and was published a breaking categories

**[15:52]** categoria

---

← [Testes integrados do endpoint de criação de video full](../m29-api-de-video/f330-m29-a02-testes-integrados-do-endpoint-de-criacao-de-video.md) · [Testes integrados do endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a04-testes-integrados-do-endpoint-de-criacao-de-draft.md) →
