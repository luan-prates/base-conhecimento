---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 11
titulo: "Testes unitários do caso de uso de get de genre por id"
duracao: "09:01"
status: transcrita
conteudo_id: 8710
video_id: "0f80f47f-5874-4fcb-a552-4723bde52dab"
temas: []
---

# Testes unitários do caso de uso de get de genre por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Implementando o caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a10-implementando-o-caso-de-uso-de-delete-de-genre.md) · [Implementando o caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a12-implementando-o-caso-de-uso-de-get-de-genre-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula, e na aula de hoje a gente vai implementar o teste unitário do nosso use case de getgenra.id Então vamos lá nos nossos testezinhos, a gente tem aqui já o create, delete, update, vamos criar uma nova pasta chamada retrieve e aqui a gente vai criar uma pasta chamada get, opa, digitei errado, get Dentro de get vamos criar o nosso getgenraByIdUseCaseTest, bacana Como a gente já sabe ele estende de use case test e ele agora tem o nosso método abstrato que é getmox Então vamos lá, a gente vai precisar injetar o default getgenraByIdUseCase, esse cara vai ter até o injectmox e a gente vai ter o genraGateway aqui que a gente vai precisar mocar Esse cara vai ser retornado aqui no nosso getmox e agora sim a gente pode começar a preparar os nossos cenários de teste Então vamos lá, public void e, vou roubar o teste aqui, vamos só criar o corpuzinho e a gente vai começar aqui Given a valid id, when calls getgenra should return genra

**[01:43]** Então esse é o cenário mais feliz que tem, vamos lá, final var expectedName, vamos fazer o nosso given when then Legal, expectedName, ação, expectedIsActive igual a true e expectedCategories igual a lista de categoria id Legal, vamos quebrar uma linha aqui, vamos colocar mais uma categoria, 4, 5, 6, show de bola Agora o que a gente vai fazer, a gente vai gerar um novo genra, então new genra passando expectedName, expectedIsActive Final var a genra igual a esses caras e o addCategories aqui passando expectedCategories Então a gente já vai inicializar o nosso gênero com uma lista de categorias, beleza, show de bola Agora vamos passar pelo moq, então moq.when, deixa eu corrigir esse type aqui, genra, genraGateway.findById, n, import estático, n

**[03:31]** Then return, vai ter o retorno do nosso querido gênero aqui, legal, e dentro de um optional, porque esse cara retorna um optional, show de bola Agora vem o nosso when, então useCase.execute recebendo o agenra, deixa eu até colocar aqui, final var expectedId igual a agenra.getId E final, só que ele recebe o value, então final var actualGenra igual a isso aqui, bacana Agora aqui no dem vem as verificações, então assertEquals expectedId.getValue igual a actualGenra.id Legal, expectedName igual a actualGenra.name, legal, expectedIsActive igual a actualGenra.active Legal, expectedCategories igual a actualGenra.categories, só que esse cara comparado a string, então asString que é o que a gente vai retornar aqui

**[05:14]** Então private, list de string, asString, list de categoryId, finalIds, então returnIds.mapGetValue.toList Show de bola, opa, coloquei asString no lugar errado, neste primeiro cara aqui, legal, agora vamos para os próximos Então agenra.getCreatedAt, actualGenra.createdAt, getUpdatedAt, updatedAt, e por ultimo o assertEquals, então getDeletedAt, deletedAt Legal, e agora a gente só faz o moquito.verify, genra.gatedTimes1, findById, expectedId Então, show de bola, esse é o nosso cenário feliz, ele vai quebrar porque a gente ainda não implementou, mas como foi uma implementação bem rápida, a gente até pode implementar o cenário triste, o cenário infeliz Qual cenário é esse? Given a valid id, when calls getGenra and does not exist, it will return not found. Então é um cenário onde o gênero não vai existir

**[07:15]** Então o que a gente vai mocar aqui de informação? Vamos até tirar este monte de coisa aqui, isso aqui também não vai ter, vai ter só um assertEqual, vamos lá ExpectedErrorMessage, genra.withId123, was not found. Legal, expectedGenraId.from123, vamos colocar isso aqui como uma variável, então anId, finalVar Beleza, esse id é o cara que a gente vai usar, né, então, expectedId, na verdade, beleza, esse cara ele vai retornar um opcional de empty, aqui a gente até pode colocar já um EQ direto, quando vier isso aqui ele vai retornar um opcional de empty Vamos colocar aqui então dentro de um assert, vamos usar assertTruth, not foundException, e aí quebrando uma linha aqui, actualException, actualException.getMessage vai ser igual ao expectedErrorMessage Ou de bola, então ele também vai quebrar porque a gente ainda não tem a implementação, e na próxima aula a gente vai de fato então fazer a implementação

**[08:56]** Espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Implementando o caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a10-implementando-o-caso-de-uso-de-delete-de-genre.md) · [Implementando o caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a12-implementando-o-caso-de-uso-de-get-de-genre-por-id.md) →
