---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases video media"
aula: 2
titulo: "Implementando o caso de uso de get media by type"
duracao: "13:21"
status: transcrita
conteudo_id: 10040
video_id: "269626db-19ab-4434-88ec-f2e9ecfd62ad"
temas: []
---

# Implementando o caso de uso de get media by type

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases video media](f330-m26-use-cases-video-media.md)

← [Testes unitários do caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a01-testes-unitarios-do-caso-de-uso-de-get-media-by.md) · [Implementando o método get resource do mediaresourcegateway](../m26-use-cases-video-media/f330-m26-a03-implementando-o-metodo-get-resource-do.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e dando continuidade aqui ao nosso GetMediaUseCaseTest, a gente vai agora fazer a implementação dele, e depois fazer este teste passar. Então, bora lá, vamos abrir aqui a nossa linha de project, vamos lá em cima agora, vídeo, e a gente vai criar aqui um novo package, que é o media, e a gente pode já criar mais um, que é o get, a gente vai criar já os dois. Aqui, a gente vai criar então um javaclass chamado GetMediaCommons, na verdade ele é um record, e aí ele recebe um string VideoID, e recebe uma string MediaType, e aí ele tem aqui, deixa eu ver se a gente usou, usamos aqui então um FactoryMethod, public static get VideoCommand, final string VideoID, and id, and final string MediaType, e aí a gente quebra aqui, retorna new GetCommand.andid, MediaType, e aí pompa e virgula no final, legal.

**[01:32]** Agora, a gente vai criar aqui um cara novo, que é o media, GetMediaUseCase, esse cara, ele é uma classe abstrata, lembre-se então, sempre programe para uma interface, e não para uma implementação, e este cara, ele é basicamente um ExtendedUseCase, que recebe aí o GetMediaCommand, vou quebrar uma linha aqui, e retorna um MediaOutput, e a gente vai criar aqui uma nova class, MediaOutput, que é um record class, que basicamente tem StringName, StringCheckSum, e ByteArrayContent, perfeito. Agora, vamos para a nossa implementação, ah, e faltou um cara aqui, na verdade, nem o CheckSum é importante, mas sim o ContentType, esse cara é bem importante,

**[03:13]** vamos organizar aqui, beleza, Content, ContentType, e Name, ok também, e agora a gente vai criar a nossa implementação de fato, que é a default GetMediaUseCase, que é o ExtendedGetMediaUseCase, então, Alt-Enter, ImplementMethods, a gente vai implementar o nosso queridinho aqui, Final, Get, ACommand, quem que a gente vai precisar aqui? Obviamente vamos precisar do MediaResourceGate, que justamente foi o cara que a gente mocou, vamos voltar lá para o nosso querido, Final, aqui a gente vai usar o Objects.RequiresNoNull, e é isso, agora sim a gente pode começar a implementação, então vamos lá, ACommand.MediaType, e a gente vai gerar um VideoMediaType.ValueOf, FinalVar, AType, e aí VideoID.From, ACommand.VideoID, FinalVar, FinalVar, AResource igual a Dis.MediaType.GetResource, passando a ID, e passando AType, que no caso é um Optional,

**[05:05]** e aí .OrElseProNotFound, passando o ID e passando o AType, e aí esse cara, a gente vai criar um metodozinho, que retorna um NotFoundException, e esse cara por ser um Supplier, a gente pode encapsular ele aqui na Lambda, beleza, e a gente vai retornar simplesmente um NewNotFoundException, na verdade é NotFoundExceptionWith, e a gente vai passar um erro customizado aqui, que é NewErrorMessage, então vamos lá, vamos passar um erro customizado aqui, NewErrorMessage.ResourceNotFoundForVideo%s, FormattedAType.Name, and ID.Value, e na real, como a gente já tem esses caras em string, a gente pode simplesmente utilizar esses caras, aí comand.VideoId, e comand.MediaType, aí fica até mais fácil aqui, jogo de bola.

**[06:45]** DomainException, ah tá, é porque o nosso método if tá retornando um DomainException, é isso? NotFoundException, ah tá, ele tá estendendo o StaticMethod desse carinha aqui que recebe o nosso erro. O nosso NotFoundException, ele só tem um construtor para isso aqui, então vamos fazer o seguinte, NotFoundException, recebendo o erro, e aí a gente vai aqui, a gente vai colocar erro.message, e aqui list.off, erro, perfeito.

**[07:48]** A gente veio pra cá, beleza. Então agora sim a gente pode, opa, pode dizer que esse cara retorna um DomainException, ctrl-alt-o, ctrl-alt-l, pra indentar e para otimizar os imports, então a gente agora já tem esse cara, a gente vai retornar um MediaOutput.with, e passando o resource, esse cara a gente vai criar aqui no nosso MediaOutput. Então, return new MediaOutput, a resource.content, a resource.content type, a resource.name, show de bola. Ok, então é isso, esse MediaType aqui a gente também pode criar um pra ele, que na verdade é o mais recomendado, vamos public static-optional, videoMediaType, off, finalString, value, e aí return, arrays.string, aí a gente vai passar aqui os values.filterEach, it.name.equals, ignore case, value, findFirst. Então basicamente a gente vai criar um método estático aqui que converte uma String para um MediaType.

**[09:35]** E aí a gente vai também orar o ctrl aqui, notFound, type notFound, e aí a command.mediaType. E aí vamos basicamente duplicar esse método aqui. E aí é esse nome, ele só recebe uma única String que é o type, e aí vai ser notFound é mediaType doesn't exist.

**[10:30]** E aí só com o type aqui. Excelente guys, agora aqui obviamente a gente vai ter que corrigir, porque ele tem três propriedades que a gente vai ter que comparar individualmente, já que a classe é diferente. Então, content.contentType e .contentType. Além disso, a gente também vai precisar fazer um teste para o nosso recém type notFound. So, mediaType doesn't exist should return notFound.

**[11:29]** Então é basicamente isso aqui, a gente não precisa o type, a gente vai passar uma String qualquer, ou melhor, isso aqui ele nem vai precisar desse mock, porque ele nem vai bater lá. Expecteded.get qualquer, isso aqui também é indiferente, e aí a gente vai ter aqui um finalVarActualReception. E aí a gente pode criar agora um thenAssertions.assertEqualsExpectedErrorMessage.getMessage mesmo.

**[12:27]** FinalVarExpectedMessage é igual, e aí a gente vai copiar aqui o que a gente escreveu, basicamente. MediaType doesn't exist, e aí colocar o qualquer aqui. Vamos rodar todos os testes, para ver se todos estão passando, esse cara aqui a gente não está usando, então nem precisa. E excelente, todos os nossos testes passaram, e aí já temos um caso de uso que recupera a mídia com base no seu tipo, e aí na próxima aula a gente vai implementar esse método aqui, que até então não existe.

**[13:14]** É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a01-testes-unitarios-do-caso-de-uso-de-get-media-by.md) · [Implementando o método get resource do mediaresourcegateway](../m26-use-cases-video-media/f330-m26-a03-implementando-o-metodo-get-resource-do.md) →
