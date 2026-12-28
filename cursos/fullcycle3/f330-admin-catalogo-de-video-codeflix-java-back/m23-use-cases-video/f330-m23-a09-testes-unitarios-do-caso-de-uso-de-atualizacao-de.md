---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 9
titulo: "Testes unitários do caso de uso de atualização de vídeo"
duracao: "08:21"
status: transcrita
conteudo_id: 9472
video_id: "d429b6c2-a06b-4a83-88d0-27ffe7c3447b"
temas: []
---

# Testes unitários do caso de uso de atualização de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Implementando o caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a08-implementando-o-caso-de-uso-de-get-de-video-por-id.md) · [Implementando o caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a10-implementando-o-caso-de-uso-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer o teste unitário, o TDD do UpdateVideoUseCase, então apertem os cintos e bora lá! Vou criar aqui no nosso teste, o nosso queridinho UpdateVideoUseCaseTest, ele estende de UseCaseTest, e como todo UseCaseTest, ele precisa aqui do querido, deixa eu salvar o negócio, beleza, então ele precisa aqui do GetInbox para ser limpo, Private, Default, UpdateVideoUseCase, esse é o nosso UseCase, a gente vai precisar do Video Gateway, a gente já sabe disso, e na verdade a gente vai precisar de bastante coisa, então vamos fazer o seguinte, vamos vir aqui no primeiro testezinho feliz do CreateVideoUseCaseTest, e vamos copiá-lo, porque ele vai ser muito perto do que a gente precisa fazer aqui, então vamos apenas ajustar as coisas aqui, então vamos ver as dependências, Category Gateway, Cast Member Gateway, General Gateway, e o Media Resource Gateway, então vamos trazer eles, Private Category Gateway, Private General Gateway, Private Cast Member Gateway, além disso, Private Media Resource Gateway, beleza,

**[01:51]** Moc, Moc, Moc, Moc, e isso aqui é InjectMocs, vamos retornar aqui a lista com todos os Mocs, então, Category Gateway, General Gateway, Cast Member Gateway, Media Resource Gateway, beleza, bom, aqui a gente já tem todos os Fixtures, já temos todos os valores, aqui a gente vai simplesmente substituir por UpdateVideoCommand, que ainda não existe, vamos trazer esse MocVideo e MocAudio também, lá do Create, vai ser igualzinho, então vamos trazer esses dois caras aqui, colocar lá embaixo, beleza, agora é o seguinte, além disso aqui tudo, a gente também precisa ter uma instância do nosso vídeo, vídeo.newVideo aqui, que vai ser justamente o vídeo que a gente vai usar pra editar, editar esses valores, atualizar os valores no caso, então vamos fazer o seguinte, vamos lá no Fixture e vamos colocar um vídeo lá, vamos instanciar aqui um vídeo, vamos colocar aqui embaixo de tudo, ou até aqui em cima também, tanto faz, Public Static Video, vamos colocar aqui System Design e Return New Video, a gente vai precisar

**[03:48]** aqui de um, vamos usar aqui, fixture.title, fixture.video.description, esse cara até a gente pode usar aqui só description mesmo, Launch Year, Duration, Open, então year.off, fixture.year, fixture.duration, fixture.boot, boolean e boolean, o que mais que a gente precisa aqui, Launch Year, Duration, Open, Publisher, Rating, então o Rating é aqui mesmo, e por último, tá, por último os relacionamentos, então set, esse set tá vindo da onde? Não, não é esse set que a gente quer, set.off, categories.aulas.getid, genres.tech.getid e por último o, cadê, castmembers.wesley.getid e vamos trazer o Gabriel também, perfeito, então já temos um vídeo de System Design aqui que a gente vai usar como um mock, então aqui ó, fixture.videos.systemdesign, finalvar e vídeo, estou de bolas, esse cara a gente vai utilizar para editar os valores, então

**[05:49]** o primeiro de todos do update é fazer o findbyid, né, vamos ver se a gente encontra esse vídeo ou não, porque se a gente nem encontrar nem vale a pena validar a categoria, ou validar castmember, ou validar qualquer outra coisa, então o primeiro deles é o findbyid, when videogatory.findbyid, com N, then return optionalof video.with, então uma cópia defensiva do nosso vídeo aqui, beleza, use case execute e aí depois vai ter as verificações aqui, ok, além dessas verificações a gente precisa adicionar uma importante, né, então vamos colocar aqui abaixo, ee, actualvideo.createdat, vamos colocar aqui ó, objects.equalsavideo.getcreatedat do actualvideo e a gente vai precisar do actualvideo.getcreatedat.isbeforeactualvideo, né, então o valor atual do updatedat, tem que ser, o valor atual desse cara tem que ser depois do que a gente criou, né, afinal a gente alterou a entidade, então, beleza, é, bom, vamos rodar esse nosso teste, ele com certeza não vai passar, e é o seguinte, na verdade aqui a gente tem que mudar pra update,

**[07:42]** afinal é o update que a gente tá chamando, beleza, aqui é o update também, encontrou, validou, ok, fez o mocks chamando mídia, update, e aí retornou o resultado e verificou que as propriedades foram alteradas com sucesso, show de bola, então, obviamente ele quebrou porque a gente não tem, na próxima aula vamos implementar o nosso update video use case, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a08-implementando-o-caso-de-uso-de-get-de-video-por-id.md) · [Implementando o caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a10-implementando-o-caso-de-uso-de-atualizacao-de.md) →
