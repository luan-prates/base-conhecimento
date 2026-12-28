---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases video media"
aula: 1
titulo: "Testes unitários do caso de uso de get media by type"
duracao: "10:31"
status: transcrita
conteudo_id: 10039
video_id: "32dfc6be-3531-4856-bc67-a3d671fa1826"
temas: []
---

# Testes unitários do caso de uso de get media by type

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases video media](f330-m26-use-cases-video-media.md)

← [Testes integrados do media resource gateway 2](../m25-infrastructure-video-media-storage/f330-m25-a11-testes-integrados-do-media-resource-gateway-2.md) · [Implementando o caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a02-implementando-o-caso-de-uso-de-get-media-by-type.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer uns casos de uso especiais, que acabaram ficando de fora, mas que agora acho que possivelmente já está na hora da gente fazer, que são os casos de uso pertinente ao vídeo, mas pertinente ao mídia, as mídias que a gente tem armazenado, então são três casos de uso que a gente vai estar trabalhando, o primeiro deles é o do GetMediaByType, então a gente vai receber o ID de um vídeo, qual o tipo da mídia e a gente vai retornar a esse cara, por exemplo, eu quero fazer o download do banner desse cara, eu quero fazer o download do conteúdo desse cara, esse é um dos use cases, o segundo caso de uso é o do UpdateMediaUseCase que é, a gente vai receber um ID, vamos receber um resource e o tipo desse resource e fazer um update para atualizar apenas esse resource da base de dados, por exemplo, eu quero atualizar só o banner, que a gente subiu uma imagem errada, e o terceiro caso de uso que é a atualização do status de uma mídia, então lembra que todos os nossos áudios e vídeos são criados com status pendente, a ideia aqui é que a gente consiga atualizar esse cara para quando vier uma resposta do RabbitMQ, vier uma resposta do outro microserviço de encoding, que a gente consiga atualizar esse status aí pertinente, então por

**[01:42]** exemplo, agora está encodado e este é o caminho, e assim por diante. Bom, nessa primeira aula a gente vai começar com os testes unitários, a gente vai começar com o TDD do GetMediaUseCase, então bora lá, vamos abrir aqui a nossa água de Project, Application, Search, Test, a gente vai começar aqui em vídeo, a gente vai criar um novo pacote que vai se chamar Mídia, dentro de vídeo, e aí a gente vai criar aqui um novo pacote, estou ansioso para saber como é que é o Create aqui, será que é Alt C? Então, File, New, bom, acho que vamos ocupar aqui mesmo, depois a gente aprende.

**[02:37]** Então o segundo que é o Get, e aí sim a gente vai lá e criar uma nova Java Class chamada Default GetMediaUseCaseTest e aí Enter. Legal, então, esse cara, a gente já tem até uma receitinha de bolo aqui, que é ExtendedUseCaseTest, aí precisa implementar o método do GetMox, e aí a gente vai começar aqui então, quem que a gente vai injetar aqui, quem que a gente vai injetar aqui? Default GetMediaUseCase, que não existe ainda, UseCase, esse cara a gente ainda vai criar, mas a gente sabe que ele já recebe o InjectMox aqui, e o segundo cara é o MediaResourceGator, obviamente a gente vai precisar do nosso MediaResourceGator, ele vai receber um mock aqui, e é ele quem que a gente vai devolver aqui.

**[03:53]** Bom, pra esse cara a gente vai ter apenas um único teste, um testezinho, se não me engano, esse cara, GivenVideoIdAndType, when isValidCommand, shouldReturnResource, beleza. Como é que vai ser aqui então? Given, when, then, e aí a gente vai começar, FinalVarExpectedId, igual a VideoId, ponto UNIQUE, FinalVarExpectedType, igual a Fixture.Videos.MediaType, e por último, FinalVarExpectedResource, que é Fixture.Videos.Resource, o ExpectedType aqui pra nós.

**[05:13]** Deixa eu colapsar pra gente focar aqui no centro da tela, nós já temos aqui os três caras, e a gente vai precisar do nosso Mockito, ponto UN, MediaResourceGator, ponto GET, e faltou aqui o nosso querido GetResource, faltou o nosso querido GetResource aqui, hein. ExpectedId, ExpectedType, e aí a gente vai, vamos fazer o seguinte, vamos adicionar aqui na interface o nosso GetResource, ele vai retornar um resource, GetResource, e ele recebe um VideoId, um VideoId, e ele recebe um VideoMediaType, é um Type aqui, beleza, sem crise, adicionamos o método aqui, e aí quando chamar esse cara, a gente, vamos até fazer o import estático aqui, vem da linha, then return, a gente vai retornar o nosso querido ExpectedResource aqui, beleza, então agora a gente pode instanciar o nosso comando, GetMediaCommand, ponto with,

**[07:03]** ExpectedId, ponto GetValue, e ExpectedType, ponto, name aqui, FinalVarExponent, beleza, esse cara ainda não existe, né, então ele vai ficar quebrando aqui por enquanto, daí a gente vai submeter, diz, ponto, UseCase, ponto, Execute, aí Command, e aí FinalVarActualResult, e aí a gente vai verificar aqui, né, então Assertions, ponto, AssertEquals, ExpectedResource igual a ActualResult, simples assim, e aí deixa eu só verificar um negocinho, se esse cara, ah tá, beleza, então acho que só pra facilitar, a gente pode comparar cada propriedade isoladamente, bom, deixa, mesmo ele também vai funcionar, beleza, então esse é o nosso testezinho e na verdade o seguinte, né, esse cara, ele retorna um OptionalResource, né, porque justamente

**[08:45]** o nosso vídeo pode não existir, certo, o nosso vídeo pode não existir, e aí aqui nesse caso é um Optional.off, então nesse caso ele vai retornar sim, e aí aqui a gente tem que fazer a mesma coisa basicamente, é, não, na verdade o nosso caso de uso ele sempre, ele sempre retorna, do contrário no próprio caso de uso a gente vai retornar Exception, que é o nosso segundo teste aqui, e aí esse cara aqui vai retornar um Empty, comando esse cara aqui vai retornar Empty, Assertions, AssertedRows, NotFound, Exception, perfeito, e aí aqui a gente finaliza aqui o nosso método, belezinha, então quando retornar Empty ele vai retornar um NotFoundException, ok, e aqui ele vai retornar o Resource que a gente mockou, perfeito, então para o teste

**[10:26]** unitário, o TDD, é isso, vejo vocês na próxima aula.

---

← [Testes integrados do media resource gateway 2](../m25-infrastructure-video-media-storage/f330-m25-a11-testes-integrados-do-media-resource-gateway-2.md) · [Implementando o caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a02-implementando-o-caso-de-uso-de-get-media-by-type.md) →
