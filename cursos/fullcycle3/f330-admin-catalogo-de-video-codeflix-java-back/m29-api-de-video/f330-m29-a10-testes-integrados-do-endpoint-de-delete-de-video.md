---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 10
titulo: "Testes integrados do endpoint de delete de vídeo por id"
duracao: "02:59"
status: transcrita
conteudo_id: 10277
video_id: "d940b3cf-4a1f-4298-8e61-ac644d2c70b9"
temas: []
---

# Testes integrados do endpoint de delete de vídeo por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Implementando o endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a09-implementando-o-endpoint-de-atualizacao-de-video.md) · [Implementando o endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a11-implementando-o-endpoint-de-delete-de-video-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer o método deleteById, na verdade não a implementação, mas sim o TDD. Então bora lá, vamos criar um novo teste aqui, public void givenAidFedId, when calls deleteById shouldDeleted, beleza, vamos colocar aqui então o teste, aqueles nossos amigos que a gente já conhece bem, given, when, then, beleza, agora vamos começar a implementação, então final var expectedId, vamos cadastrar um qualquer, então videoid.unique, um novo id randômico, precisamos injetar o nosso querido, private deleteVideoUseCase, agora sim a gente pode mocar esse cara, então do nothing.whenDeleteVideoUseCase.execute com qualquer parâmetro, request, então vamos emitir um delete para barra videos barra id,

**[01:49]** então vamos adicionar aqui o parâmetro, o troughException, beleza, final var response, agora aqui embaixo, response.unexpected, status.nocontent, e basicamente isso, e a gente pode agora verificar deleteById, execute, e que expectedId.getFairly, perfeitamente, bom, esse teste vai falhar porque ainda não existe, então não vou nem me dar o trabalho aqui de executar ele, pra essa aula é isso, vejo vocês na próxima aula implementando o deleteById, até lá.

---

← [Implementando o endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a09-implementando-o-endpoint-de-atualizacao-de-video.md) · [Implementando o endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a11-implementando-o-endpoint-de-delete-de-video-por-id.md) →
