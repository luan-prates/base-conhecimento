---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 7
titulo: "Implementando o endpoint de get de video por id"
duracao: "15:31"
status: transcrita
conteudo_id: 10249
video_id: "8d653159-3977-4f23-acc1-59b90412f402"
temas: []
---

# Implementando o endpoint de get de video por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de get de video por id](../m29-api-de-video/f330-m29-a06-testes-integrados-do-endpoint-de-get-de-video-por.md) · [Testes integrados do endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a08-testes-integrados-do-endpoint-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do getById do vídeo. Então, bora lá. A gente vai começar, dessa vez, criando os models. Pra facilitar na hora que a gente vai criar o endpoint depois. Então, shift-insert, não, alt-insert, javaclass, record, video, response. Vou colapsar, pra gente focar no centro da tela, e vamos lá. jsonproperty, id, string, id.

**[00:47]** Deixa eu duplicar isso aqui várias vezes, só pra facilitar. title, description, id, title, description, year, launched, ele é um int, year, launched, é duration, é um double, open, é um boolean, published, também é um boolean, rating, ele é uma string, createdAt, que é um instant, createdAt, updatedAt, instant, updatedAt, agora vem os nossos queridinhos, né, então, banner, o banner, ele é uma imagem, então a gente tem o imageMedia aqui, só que a gente vai ter o imageMediaResponse, então, o banner. Vamos primeiro terminar de codificar aqui,

**[02:28]** depois a gente cria esse cara, então, além do banner, tem o thumbnail, thumbnail, e tem o thumbnailRaw, thumbnailRaw aqui, beleza, agora vem, vídeo, o vídeo, ele é um audio, vídeo, mídia, audio, vídeo, mídia, response, também vai ter, e a gente, por último, aqui tem o trailer, e aí depois vem os nossos queridos, nossos queridos vínculos, como por exemplo, categoriesId, que é um setStringCategoriesId, duplicar, duplicar, para a gente gerar os outros, então, vem aqui, genresId, e castMembersId, legal, vamos criar esses caras agora, então, vamos expandir aqui, outInsert, recordClass, imageMediaResponse, copiar aqui, outInsert, recordClass, audio, vídeo, mídia, response, vamos lá, arrobaJsonProperty, vamos criar o primeiro aqui, checksum, string, checksum, 1, 2, 3, 4, 5,

**[04:22]** name, location, encodedLocation, status, status aqui, e, por último, na verdade, faltou eu acho também lá, o id, então, o id também é importante, vamos copiar isso aqui, só para facilitar, vamos vir aqui para o imageMedia, o imageMedia acaba aqui, é basicamente isso que a gente tem, e aqui só location mesmo, vamos aqui no teste, vamos ajustar o teste aqui do imageName, então, também tem o id aqui antes para o vídeo, id, e aqui a mesma coisa, então, id, vamos também verificar os ids aqui, perfeito, então, agora, a gente já tem aqui o nosso vídeoResponse, a gente pode partir para criar o nosso querido, aqui o nosso querido, a nossa querida rota, então, vamos lá, response, nem precisamos do responseEmpty aqui, vamos retornar o vídeoResponse direto,

**[06:03]** na verdade, vamos retornar o vídeoResponse direto, getById, testVariable, stringId, getMappingValueId, e ele producesContentMediaTypeApplicationJsonValue, e aí, as respostas, vamos colocar aqui embaixo, então, é 200, vídeoRetrievedSuccessfully, 404, vídeoWasNotFound, 500, internalServerErrorWasThrown, beleza, vamos agora para o vídeoController, fazer a implementação da nossa rota, vamos basicamente, final aqui, é basicamente vídeoAPIPresenter, que a gente não tem, vamos criar,

**[07:54]** present, vamos injetar aqui o nosso querido get, então, private finalGetVideoByIdUseCase, Alt-Enter, AddConstructorParameter, final, vamos aproveitar e já quebrar uma linha aqui, aqui também, ObjectsRequiresNoneNull, e aí aqui é basicamente disso, .getVideo, .id aqui, .id, a gente vai passar para cá, o vídeoPresenter, que não temos ainda, a gente vai criar aqui agora, então, vamos lá, vamos aqui, igual fizemos para os outros, que é basicamente criar um presenters dentro do pacote principal da entidade, então, Alt-Insert, PackagePresenters, Alt-Insert de novo, JavaInterfaceVideoAPIPresenter, vamos focar aqui no centro da tela, então, static, videoResponse, present, e aí ele recebe um finalVideoOutput, Output, Return, NewVideoResponse, e agora vem aquela quantidade amiga de informações aqui, então,

**[09:45]** ID, Title, e aqui o ID, Description, Launched, Duration, Opened, Published, Rating.getName, CreatedAds, UpdatedAds, e agora vem as outras entidades, então, vamos criar aqui um PresentOutput.Banner, vamos criar um método de sobrecarga, createMétodoPresent, que recebe um Banner, e retorna um ImageMediaResponse, vamos fazer um IfGuard aqui, então, IfBanner == NULL, Return NULL, se não, Return NewImageResponse, que é basicamente, vou mudar até o nome aqui, não é NameBanner, Shift, Shift-F6, Image.ID, Image.Checksum, Image.Name, Image.Location, Image.Checksum, ID.Checksum.Name.Location, então, ID.Checksum.Name.Location,

**[11:37]** perfeito, e vamos fazer mais um, que é justamente o do AudioVideoMediaResponse, recebendo um AudioVideoMedia, e aqui, Media, então, ID.Checksum.Name.Location, opa, estou vendo o local errado, então, isso aqui é NewAudioVideoMediaResponse, ID.Checksum.Name.Location, encoded e status, ID.Checksum.Name.RawLocation, encoded e status, perfeito, então, aqui a gente tem o Banner, Thumbnail, Thumbnail.House, opa, Thumbnail, Thumbnail.House, aí vem aqui, Vídeo e Trailer, e aí, por último, Output.Categorias, Output.Generals, Output.CastMembers, e aqui a gente vai fazer o Import, e bonito e bem feito, temos o nosso GetById, vamos executar aqui o nosso teste, para ver se ele está passando conforme o esperado, e um testezinho falhou, vamos ver aqui o que ele está quebrando, 200, mas foi 500, aí sim, hein,

**[13:26]** Requested URI and ID, ah, tá, peraí, quando eu refatorei isso aqui, ele mudou lá em cima também, então, vamos alterar aqui esse cara, ID, não, peraí, Requested URI, ah, é na hora de enviar, então, URI Template Variable Formatting is not pressed, perfeito, entendi, ele está pegando, de fato, o nome da variável da implementação, então vamos colocar aqui, Name ID, ele simplesmente deu um Bypass, o Spring simplesmente deu um Bypass, para o parâmetro da interface, ele pegou o da implementação, por isso que ele está reclamando, porque lá na implementação chama, de fato, UnID, se a gente ver aqui, UnID, e vem de Aprendendo, beleza, 200, só, vídeo status, vamos ver o Presenter, provavelmente alguma cagadinha aqui, checksum, status, ponto, name, vamos ver, status, pending, ah, tá, aqui faltou a comparação, aqui está comparando o N1 e a gente está devolvendo ao Spring,

**[15:10]** perfeito, passou bonitamente, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de get de video por id](../m29-api-de-video/f330-m29-a06-testes-integrados-do-endpoint-de-get-de-video-por.md) · [Testes integrados do endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a08-testes-integrados-do-endpoint-de-atualizacao-de.md) →
