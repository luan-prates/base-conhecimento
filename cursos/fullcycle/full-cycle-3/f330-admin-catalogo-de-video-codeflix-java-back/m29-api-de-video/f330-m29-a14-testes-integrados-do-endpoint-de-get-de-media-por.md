---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 14
titulo: "Testes integrados do endpoint de get de media por tipo"
duracao: "08:38"
status: transcrita
conteudo_id: 10281
video_id: "2cbfef93-07c7-42c1-ba99-8d47f5a559bc"
temas: []
---

# Testes integrados do endpoint de get de media por tipo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Implementando o endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a13-implementando-o-endpoint-de-listagem-de-video.md) · [Implementando o endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a15-implementando-o-endpoint-de-get-de-media-por-tipo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai começar o TDD, os testes integrados, do método getMediaPorTipo, basicamente por tipo barra id, então bora lá. Public void given a valid video id and file when calls a file type, when calls getMediaById shouldReturnContent, ficou de bola, então, arroba testezinho aqui, padrão, given when calls getMediaById shouldReturnContent, final, var expected video fixture.videos.systemdesign, final, var expected resource.fixture.videos.resource, video media type, vamos passar aqui vídeo

**[01:44]** pra ele, como se a gente estivesse querendo baixar o vídeo da nossa entidade aqui, agora moquito when, pra completar o when a gente precisa trazer a dependência, então vamos trazer aqui a dependência, private getMediaUseCase, moquin, lá pra baixo, getMediaUseCase.execute um any, then return new media output, passando aqui o expected resource.content, expected resource.content type, expected resource.name, e aí só pra melhorar a legibilidade a gente vai extrair, seleciona até aqui, ctrl-alt-v e media output, na verdade é assim, final, var expected media, agora sim, ficou de bola, então tá mocado aqui, beleza, agora vamos partir pra montar a requisição, então get-videos-id-medias-type, aqui a gente vai fazer o seguinte, ctrl-alt-v

**[03:45]** e aí de novo, expected media type, final var, beleza, então primeiro de tudo a gente vai passar aqui, expected video, como a gente não vai precisar do vídeo inteiro, vamos já usar só o vídeo id aqui então, expected video id, ou pra manter o padrão dos outros, expected id.getValue, e aí expected media type.name, perfeito, então final var a request, e aí aqui embaixo, final var result="this.mvc.perform a request", e aí a gente precisa adicionar o throwable na assinatura do método, perfeito, agora no demo, result, ou melhor no new result, então, response, response, ponto, and expected status is OK, and expected reader.content, reader.string, http-readers do Spring Framework, ponto, content-type, vírgula, expected media.content-type,

**[05:42]** vou duplicar essa linha, content-length, aí agora é content.length, só que como ele compara string, a gente tem que usar string.valueof, e, perfeito, vamos comparar então aqui, content-disposition, como sendo, attachment, ponto, vírgula, filename, igual a %s, ponto, formated, expected, vamos fazer o seguinte, a gente vai precisar do nome do vídeo aqui, então, expectedvideo.fixture.videos.systemdesign, aqui a gente passa final var expectedid.getid, e aqui é expectedvideo.title, ah não, mentira, na verdade a gente não precisa do vídeo ali em cima, pode ser expectedid, aqui é o resource, o resource tem um name, agora sim, perfeito, e aí por último,

**[07:25]** expectedcontent.contentby, expectedmedia.content, inclusive a gente pode usar a mídia aqui também, não precisa usar o resource, agora sim, beleza, e a gente pode fazer o static import aqui, staticimport aqui, staticimport aqui, ctrl-alt-o, ctrl-alt-l, e perfeito, então o que a gente está comparando aqui, retorno, é ok, ele vai retornar o content-type igual, é o do vídeo, ele vai retornar o content-length do tamanho do vídeo, content-disposition, attachment filename com o nome do arquivo, isso significa que é para falar para o browser criar um arquivo com este nome na hora de fazer o download, e aqui content é basicamente comparar o binário, se está correto ou não, se foi o que a gente está esperando mesmo ou não, pro vídeo do teste é isso, é assim que a gente vai garantir que a gente está baixando o arquivo correto, na próxima aula a gente implementa, então vejo vocês na próxima aula.

---

← [Implementando o endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a13-implementando-o-endpoint-de-listagem-de-video.md) · [Implementando o endpoint de get de media por tipo](../m29-api-de-video/f330-m29-a15-implementando-o-endpoint-de-get-de-media-por-tipo.md) →
