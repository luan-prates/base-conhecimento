---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases video media"
aula: 4
titulo: "Testes unitários do caso de uso de upload media by type"
duracao: "15:01"
status: transcrita
conteudo_id: 10042
video_id: "13092308-9134-4b07-8c7e-6006a0ddbbb1"
temas: []
---

# Testes unitários do caso de uso de upload media by type

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases video media](f330-m26-use-cases-video-media.md)

← [Implementando o método get resource do mediaresourcegateway](../m26-use-cases-video-media/f330-m26-a03-implementando-o-metodo-get-resource-do.md) · [Implementando o caso de uso de upload media by type](../m26-use-cases-video-media/f330-m26-a05-implementando-o-caso-de-uso-de-upload-media-by.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai começar o TDD, teste unitário, do querido UploadMediaUseCase, então é um caso de uso que a gente vai fazer o upload individual da mídia sem que a gente tenha que mexer no vídeo como um todo, então bora lá! Vamos começar aqui no project, a gente já tem o nosso application lá em cima, a gente estava mexendo no infrastructure, agora a gente vai voltar a mexer no application, teste vídeo mídia e aqui a gente vai criar um novo pacotezinho, que está dentro de mídia então é o upload Beleza, esse cara a gente vai criar um novo java class chamado UploadMediaUseCaseTest, então receitinha de bolo que a gente já conhece ExtendsUseCaseTest, implementar os métodos padrões e a gente já vai trabalhar a injeção aqui que é o DefaultUploadMediaUseCase, que ainda não existe, esse cara vai ser um InjectMox e esse cara vai ter de mock injetado o MediaResourceGateway, então um mock, e também o

**[01:46]** querido VideoGateway, que também é um mock, e aí aqui a gente vai retornar então um ListOfMediaResourceGateway e o VideoGateway, perfeito! Vamos lá, então a gente vai fazer o primeiro teste aqui, os outros testes é quase que uma copia, um copy-paste, vocês vão entender, então o primeiro é um pouco mais complicado, mas os outros são mais de boa, vamos lá. Public void given command, então vamos abreviar, command to upload, when is valid, should update video, media, and persist hit, beleza!

**[02:48]** Então, arroba o teste do Jupyter, vamos lá, given, when, then, given, final var, a video igual a fixture.video.systemdesign, final var, expectedId igual a a video.getId, final var, expectedType igual a video, melhor, como a gente vai fazer um por um, então a gente vai nomear um por um, então expectedVideo aqui final var expectedResource igual a fixture.videos.resource com expectedType final var expectedVideoResource, que é basicamente a junção do expectedType com o expectedResource e por último, final var expectedMedia, que é o que a gente espera de retorno, então fixture.videos.audio.video.media com o expectedType aqui, beleza! Bom, agora vai entrar uma sequência de mocs, e eu vou explicar o racional por detrás de cada moc, então basicamente, o que a gente espera de um caso de uso que faz o upload de uma

**[04:39]** mídia, então pensando aqui em uma estrutura, a gente precisa ir no banco de dados, usar o VideoGator para encontrar aquele vídeo, então mocar esse cara, depois a gente precisa mocar o StoreAudioMedia, que é o caso do nosso MediaGator, que é o segundo cara, e depois mocar o Save do vídeo, que uma vez que a gente atualizou, a gente vai persistir essa informação, então é basicamente esses três mocs aí, então bora lá! Primeiro deles, VideoGator.findById, findById, e aqui como vai ser um testezinho mais grande, vamos fazer daquela forma de any, then return, optional, off, save video, e a gente vai fazer os verifies lá no final.

**[05:56]** expectedMedia, e por último, mais ou menos importante, VideoGator.update, any, then answer, returns first arg, e aí alt e enter aqui para importar. Então os três mocs estão aqui, agora a gente vai para o demo, que é basicamente useCase.execute, faltou criar o nosso querido comando, então finalvar a command, igual a uploadMediaCommand.if, passando o expectedId.getValue, e passando o expectedVideoResource, a gente vai passar o comando para cá, finalvar actualOutput, e aí nos demos da vida, a gente vai colocar os asserts aqui, então assert, equals expectedType, igual a actualOutput.type, melhor, MediaType, e expectedId.getValue, igual a actualOutput.media.id, ou videoId, beleza.

**[07:53]** E aí também vamos colocar os verifies da vida, então verifyVideoGateway, times one, findById, equals expectedVideoArchive, vamos copiar, verifyMediaResourceGateway, times one, storeAudio, e equals expectedVideoResource aqui. E por último, o update, a gente precisa verificar o update, então videoGateway, só que esse verify vai ser um verify reduzido.

**[08:45]** A gente vai usar o argdet, então actualVideo, e a gente vai retornar basicamente aqui, objects.equals expectedMedia, igual a actualVideo.getVideo.get, ou seja, o que isso significa? Então, como a gente passou a mídia vídeo aqui, a gente espera que este resource, ou melhor, que esta mídia que a gente gerou aqui e retornou aqui, esta mídia seja usada para ser setada dentro do vídeo, aqui do nosso querido agregado vídeo.

**[09:46]** Então, é basicamente isso que a gente está fazendo aqui, e a gente espera que actualOutput.get, actualVideo.getTailorIsEmpty, e todos os outros sejam empty, então getBanner, getThumbnail, getThumbnailRaw, ctrl-alt-o, ctrl-alt-l, e é isso, temos o primeiro teste aqui, vamos copiar, colar em baixo, given, e como a gente upload, when is valid for duple date, vamos colocar aqui, trailerMedia, então agora vamos mudar aqui para trailer, estes caras vão se manter a mesma coisa, estes caras vão se manter a mesma coisa, e a diferença aqui é que agora, o trailer, vamos ver, colocar o trailer aqui, a gente move aqui para baixo, e aí o == vai para lá, e aqui é getVideo, então a gente espera que quando a gente envia o MediaTypeTrailer, ele atualize apenas o trailer, vamos copiar e colar, agora este cara aqui, e o banner, aqui a gente vai enviar o banner, e aqui a gente espera que o banner, que o getTrailer seja empty,

**[11:44]** vamos copiar e colar, Thumbnail, então agora aqui, Thumbnail, Thumbnail, e aí a gente espera que o Thumbnail esteja presente, e o getBanner esteja empty, vamos copiar, e agora o último é o ThumbnailRaw, ThumbnailRaw, e aí aqui, basicamente ThumbnailRaw, ThumbnailRaw, getThumbnail, perfeito, galera, agora, o último teste, o último teste que a gente pode fazer, é o teste do Not Found, imagina que a gente for tentar atualizar uma mídia para um vídeo que não existe, então vamos criar aqui este teste, even command to upload when video is invalid should return not found, beleza, então aqui, when find by id then returns empty, vai retornar empty logo de cara, então isso aqui a gente não vai precisar, esses carinhas aqui a gente não vai precisar, logo de cara essa mídia morre,

**[13:28]** expected video, ok, actual output, agora na verdade é assertions, assert throws, not found exception.class, e para essa lambda aqui, actualException, expectedErrorMessage igual a actualException.getMessage, é isso aqui a gente apaga, e esse cara a gente gera aqui em cima, finalVar, expectedErrorMessage é igual a video with id %s was not found, e aí aqui a gente format expected video id.getValue, excelente, bom, vamos rodar aqui por praxe, que a gente sabe que vai falhar, problema de compilação, mas espero que vocês tenham gostado, e vejo vocês na próxima aula onde vamos implementar de fato o nosso caso de uso, até breve.

---

← [Implementando o método get resource do mediaresourcegateway](../m26-use-cases-video-media/f330-m26-a03-implementando-o-metodo-get-resource-do.md) · [Implementando o caso de uso de upload media by type](../m26-use-cases-video-media/f330-m26-a05-implementando-o-caso-de-uso-de-upload-media-by.md) →
