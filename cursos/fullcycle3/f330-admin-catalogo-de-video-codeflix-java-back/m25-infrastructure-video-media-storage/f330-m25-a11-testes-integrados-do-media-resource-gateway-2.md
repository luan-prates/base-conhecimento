---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure video media storage"
aula: 11
titulo: "Testes integrados do media resource gateway 2"
duracao: "18:47"
status: transcrita
conteudo_id: 10038
video_id: "b9d8d0bf-3ede-4bd2-ae88-117c11471862"
temas: []
---

# Testes integrados do media resource gateway 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure video media storage](f330-m25-infrastructure-video-media-storage.md)

← [Implementando o media resource gateway](../m25-infrastructure-video-media-storage/f330-m25-a10-implementando-o-media-resource-gateway.md) · [Testes unitários do caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a01-testes-unitarios-do-caso-de-uso-de-get-media-by.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer os testes integrados do nosso Video Media Research Gateway, né. Então, bora lá. Vamos fazer o seguinte, a gente vai abrir o nosso querido Gateway. Sempre erro o nome, é Default Media Research Gateway, não tem vídeo na frente. A gente vai ver aqui em cima, Option Enter Creation Test. Legal, então ele vai criar lá embaixo pra gente, né, o nosso testezinho. E esse cara a gente vai usar o Integration Test mesmo, né, a gente vai fazer um teste integrado dele. E aí vamos injetar então o Storage Service e vamos injetar também o nosso Media Research Gateway, né, que é o que a gente vai testar aqui. Auto Wired, Auto Wired também. E aí vamos fazer o primeiro testezinho, aquele que vocês já conhecem, teste Injection, opa, é o teste do Jupiter. E aí Assertions, Assert Not Null, Media Research Gateway, inclusive a gente até pode emendar um, opa, não dá pra emendar não. Vamos duplicar a linha aqui, ó. Assert Instance Off, e aí Default Media Research Gateway, e aí a gente também pode utilizar um Assert Not Null

**[01:47]** aqui do Storage Service. E a mesma coisa que a gente fez aqui em cima, a gente pode fazer pra cá também, que é In Memory Storage Service. Legal, vamos executar esse testezinho aqui pra ver se ele tá passando bonitão. Enquanto ele está compilando, a gente vai aproveitar e já vamos codificar aqui o nosso querido Before, que no caso é conhecido também como Setup. Então, Public Void Setup, aí aqui a gente, bom, nosso teste passou. Before Each, e o que a gente vai fazer aqui é basicamente StorageService.Clear, e aí esse Storage Service a gente vai criar um métodozinho aqui pra ele, ó, pra ver se a gente consegue. Por alguma razão não deixa, mas agora deixou.

**[02:52]** Então a gente vai retornar um Cast pro nosso Storage Service, e eu vou colocar ele lá embaixo, porque ele não tem tanta importância. Perfeito. Bom, vamos lá, deixa eu colapsar aqui pra gente focar no centro da tela. A gente já tem a estrutura base aqui, vou deixar aqui pra vocês verem. Injeção, Setup, garantindo aqui que são os caras que a gente espera, e um métodozinho helper aqui. Legal, vamos fazer então aqui o nosso primeiro teste. Vamos lá. Public Void Given, SideResource, when calls StorageImage, shouldStorage, e ele é um testezinho aqui do Jupyter.

**[03:44]** Beleza, vamos lá. Given, when, then. Given, finalVarExpectedVideoID, VideoID.unique, vamos gerar um novo vídeo aqui. FinalVarExpectedType, e aí vamos dar um typezinho aqui, VideoMediaType, vamos usar aqui por exemplo o vídeo mesmo. FinalVarExpectedResource, esse cara a gente usa o fixture, então fixture vida, resource, passando o nosso querido type.

**[04:42]** E aí, FinalVarExpectedLocation, que é basicamente o location que a gente está montando lá no nosso método, que deveria voltar VideoID, traço, %s, barra, type, traço, %s, e aí vamos usar o formato para passar. Expected, VideoID.getValue, e ExpectedType.name, perfeito. Agora, this.MediaResearchGate.storeAudioVideo, ExpectedID, ExpectedResource, que na verdade o resource é VideoResource.withExpectedType, e este cara.

**[05:46]** Este cara vai retornar para a gente um ActualMedia, igual, em cima, e quebra uma linha, e aí agora a gente vai fazer os asserts com base nesse cara aqui. Então, asserts, assertNull, ActualMedia.identificador, asserts.assertEquals, ExpectedLocation, ActualMedia.rawLocation. Asserts.equals, ExpectedResource.name, igual, ActualMedia.name. Asserts.equals, ExpectedResource.checkSum, ActualMedia.checkSum.

**[06:39]** E aí, por último, a gente tem que verificar aqui, ExpectedStatus, na verdade aqui a gente colocou StorageImage, mas vamos colocar StorageAudioVideo. Então, ExpectedStatus, igual a MediaStatus.pending, status. E, por último, o ExpectedEncodedLocation, que é, na verdade, uma String vazia, mas não deixa de ser um valor.

**[07:34]** E, além disso, a gente pode adicionar mais um assert, que é o seguinte, StorageService.get, e aí o nosso StorageService está persistindo com base no ExpectedLocation. Então, esse cara, FinalVar, ActualPersistedStorage, e aí a gente pode verificar aqui esse cara, Asserts.assertEquals, ExpectedResource.

**[08:22]** Olha lá, que maneiro. Aí a gente verifica tudo, a gente verifica o retorno do método e verifica o SideEffect do método, que é que ele, de fato, persistiu no nosso StorageFakeMemory, esse cara que a gente passou para esse determinado lugar aqui, e o teste passou. Foi de bola. Agora a gente vai copiar e colar esse método. Vamos copiar e colar esse método e mudar para a imagem. Image aqui. Aqui é StoreImage. Aqui, agora, vamos colocar aqui um banner. Resource do tipo banner, ok. Esse cara a gente não precisa.

**[09:13]** Apaga. Esse cara também a gente pode apagar. A gente está retornando um ActualMedia. Aqui é Location, Status, e esses dois caras aqui não temos. Perfeito. É só isso e já está correto. Beleza. Agora, um próximo teste é o teste do DeleteAll. A gente tem que garantir também que o nosso StorageService vai estar populado e a gente vai remover todas as informações dele com base no DeleteAll. Então, bora lá. Vamos criar um testezinho aqui novo. Public void GivenStrategyVideoID when calls ClearResources should delete all.

**[10:17]** Legal. Então, Given, vamos criar aqui os nossos mockups e aí depois a gente manda a direção neles. Então, vamos lá. ExpectedVideo, ExpectedBanner, ok. A gente precisa armazenar com base em um Location e com base em um Resource. Então, vamos armazenar aqui.

**[11:05]** Na verdade, a gente vai fazer o seguinte. A gente vai criar aqui dois caras. Então, vamos criar o FinalVar. VideoOne igual a NewArrayList. E aí, VideoOne, a gente vai adicionar. Ele é uma ArrayList, no caso, de String. VideoOne, a gente vai adicionar esse cara aqui, que é pertinente a este ID. E aí, o tipo dele, na verdade, será VideoMediaType.Video.Name.

**[12:00]** Beleza, esse aqui é o cara 1 e a gente vai criar 2 e 3. Então, ele vai ter o Trailer e ele vai ter também o Banner. Legal. Esses caras aqui tudo vão. E agora a gente vai criar o 2. VideoOne, VideoTwo. O VideoOne. Se não me engano é Alt J. Alt J seleciona tudo, galera. VideoOne é esse cara.

**[12:45]** Esse cara aqui é ToBeDeleted. Beleza, agora a gente vai criar uma nova lista com os Expected. ExpectedFellas. E a gente vai usar o 2 aqui. Vamos criar só 2 pra ele. E aí, a gente vai armazenar cada um desses caras no nosso Storage.

**[13:31]** Então, bora lá. ToBeDeleted.ForEach.ID.StorageService.Storage. Na verdade, a gente tem tudo Storage. A gente pode chamar direto StorageService.Store aqui. Que é ID.Fixture.Videos.ResourceMediaType.Video. Aqui vai ser indiferente. Na verdade, a gente tem um cara aqui. Deixa eu dar uma olhadinha se a gente tem. Rating.Resources.

**[14:18]** A gente não tem um MediaType aqui? Não temos. Então, pode ser a oportunidade de a gente criar. Vamos criar aqui. VideoMediaType. MediaType. Opa, será que a gente já tem aqui? Eu tô moscando? Não, não temos. E aí, Faker.Options.VideoMediaType.Values. Perfeito. E aqui a gente só MediaType. Ah, gente. É a Resource aqui que é MediaType. Fixture.Videos.MediaType. Legal.

**[15:03]** Aqui a gente até pode fazer o import estático. Deixa eu ver como é que faz o import estático aqui. OutEntry.ImportStatic. Ctrl-Alt-O. Ele organiza os auto-imports. Então, é bom a gente sempre organizar. Beleza. Então, aqui a gente também pode fazer esse Replace aqui para simplificar. Agora a gente vai fazer a mesma coisa para esses caras. E estamos ok. Aí a gente pode só... Assertions.AssertEquals. 5 é igual a StorageService.Store.Size. Então, a gente garante que existem 5 registros no nosso banco.

**[15:48]** Daí a gente vai chamar o ThisStorageService.Delete. Melhor. ThisMediaResourceGateway.ClearResources. Passando o Video1. Passando o Video1, que é o cara que está no ToBeDeleted aqui. E logo em seguida a gente pode verificar. A gente pode fazer a mesma verificação. Que tem apenas 2 agora. E que... A gente pode usar um AssertEquals. Na verdade é um AssertTrue. AssertTrue. Que o nosso querido StorageService.

**[16:36]** Vamos pegar aqui. .keyset. FinalVarKeys. ActualKeys. Que o nosso keyset é a mesma coisa que o nosso querido ExpectedValues. Então, ExpectedValues.size == .size. ee. Cadê o meu ee aqui? ee. ActualKey.ContainsAll. ExpectedValues. ee. CommandOptionO. ee. ControlAltO.

**[17:21]** ee. ControlAltL. Pra identar as linhas. E esse ee aqui inclusive ele até pode ficar aqui em baixo. Perfeito. Vamos rodar aqui todos os testes. Executando todos os testes. Opa! Esse aqui falhou. Vamos ver o que ele falhou. ExpectedValues.size == 5.0.4.

---

← [Implementando o media resource gateway](../m25-infrastructure-video-media-storage/f330-m25-a10-implementando-o-media-resource-gateway.md) · [Testes unitários do caso de uso de get media by type](../m26-use-cases-video-media/f330-m26-a01-testes-unitarios-do-caso-de-uso-de-get-media-by.md) →
