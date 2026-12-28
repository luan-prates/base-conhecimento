---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure video media storage"
aula: 6
titulo: "Refatorando a classe de resource"
duracao: "20:31"
status: transcrita
conteudo_id: 10000
video_id: "7f33d81e-12db-40ef-98b2-7c6ca46db943"
temas: []
---

# Refatorando a classe de resource

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure video media storage](f330-m25-infrastructure-video-media-storage.md)

← [Criando a facade storage service](../m25-infrastructure-video-media-storage/f330-m25-a05-criando-a-facade-storage-service.md) · [Configurando beans do storageservice](../m25-infrastructure-video-media-storage/f330-m25-a07-configurando-beans-do-storageservice.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai trabalhar na refaturação, no rework, no retrabalho da classe Resource, que foi criada há um tempinho atrás e hoje a gente entende que ela já não está tão coesa assim porque ela está atrelando duas coisas distintas numa mesma classe gerando um acoplamento desnecessário, que é a representação de um conteúdo, de um arquivo em memória, um resource, e misturando com um enum que é a tipificação do qual tipo de resource é para o domém de vídeo. Essa junção não está coesa, não está fazendo sentido e é isso que a gente vai trabalhar nele. Então vamos abrir aqui a bia de project, vamos abrir o projeto, infrastructure, na verdade ela está em um domém, então vamos abrir o domém, src, mem, java, e aqui dentro de vídeo ela está aqui. Ela tem um type aqui inclusive que é um enum dentro dela. Esse cara a gente vai refatorar.

**[01:11]** Então o resource em si, ele não faz muito sentido ficar em vídeo, vamos mover ele para um pacote de resource aqui, que no caso já tinha criado, mas cria um pacote novo chamado resource, e ele vai ficar aqui dentro. Este resource, ele não vai ter mais um tipo dentro dele. Ele não vai ter mais esse tipo aqui. Vamos deletar este tipo aqui e esse cara, ele também não vai ficar mais aqui dentro. Então, dentro do pacote de vídeo vamos criar dois caras diferentes. O vídeo resource, que extends de value object, e também vamos criar aqui dentro o media type, o vídeo media type, que é o enum que vai representar estes carinhas aqui. E aí vamos colocar aqui dentro mesmo. Estes carinhas aqui morrem. Vídeo media type, beleza. E aí o vídeo resource, ele vai ser basicamente, ele vai ter private final video media type, e vai ter também private final resource, resource aqui. Então resource vem antes de vídeo.

**[02:55]** Dessa forma, o vídeo resource, ele é o cara acoplado que faz o vínculo entre um tipo, daquele recurso, e o vínculo entre o resource em si. Vamos criar aqui o nosso construtor com os dois parâmetros, parâmeters. Legal, né. Estes caras aqui, objects.requiresNoneNull, objects.requiresNoneNull, e o value object aqui, o value object não tem nada. Então, beleza. E aí agora a gente vai precisar aqui basicamente dos getters, então vamos colocar aqui resource, e vamos colocar aqui type. E a gente pode, podemos gerar também aqui, equals e o hashCode, só que vamos usar apenas o vídeo media type.

**[03:56]** Beleza, ele só vai comparar o type. Ok. Bom, temos aqui o nosso vídeo resource, temos aqui o nosso vídeo media, o resource agora a gente vai trabalhar nele. O resource vai ter o conteúdo, o content type, e aí ele vai ter o checksum, que inclusive no alfabeto vem antes ali. Então vamos colocar esse carinha, the type, vamos tirar então o type daqui. E aí lá no comecinho a gente vai incluir o final string checksum. E aí a gente vai passar o checksum aqui de começo e tirar o type do construtor, e aqui vamos setar o checksum.

**[04:52]** E é isso, e aqui também a gente vai precisar do getter para o checksum. Beleza. Então já temos aqui o nosso checksum, content type e name. Ok. Agora a gente precisa ver, vamos fazer o seguinte, vamos rodar os testes aqui pra ver o que que quebrou de compilação, que com certeza deve ter quebrado algumas classes aí. Dentre elas, por exemplo, exatamente aqui a parte de fixture. Ok. Então aqui não é mais type direto, é vídeo media type. E aqui também, aqui é vídeo media type.

**[05:41]** Aqui ele agora espera um checksum, checksum. E aí aqui é checksum, por ora vamos usar um idutils.uuid E ele é uma string. Perfeito. E aqui também a mesma coisa, então aqui é vídeo media type. Beleza. Ele não trabalha ali com checksum, aqui vídeo media type. Perfeito. Então aqui já alteramos. Vamos executar de novo os testes pra ver onde mais quebrou. Ok. Então getVideoById useCase.

**[06:32]** Bom, esses caras a gente já tem no fixture, a gente não precisa mais deles. Então vamos substituí-los aqui. fixture.videos.audiovideo. E aí aqui esses caras a gente vai mudar para vídeo media type. E aqui também a gente pode importar o fixture.videos.imageMedia e trazer o import estático aqui. Beleza. Vou dar o teste de novo, pegar o próximo programa de compilação, que se não me engano é no caso de uso de criar, exatamente. Tá. createTeste. Então vamos lá. o resourceType ele morre. Aonde a gente está trabalhando aqui.

**[07:25]** Todos esses lugares que tiver type e ponta a gente vai selecionar e substituir para o vídeo media type. Beleza. E aí já vamos aproveitar e ir até o nosso caso de uso que ele também está quebrado. Possivelmente... Tá, não. Ele ainda não está quebrado. O MediaResourceGateway que precisa alterar. Ele vai recebendo um resource direto, mas o MediaResourceGateway ele não vai trabalhar com o resource direto. Ele vai trabalhar com o VideoResource. Então é isso aí que a gente vai alterar. Então esse cara ele sim trabalha com o VideoResource e esse aqui também.

**[08:21]** E eles não trabalham mais diretamente com o... Ah tá, ele ainda não tem uma implementação. Mas aqui vai ter que ser alterado. Então, vamos ver aqui. StoreAudioVideo. Esse cara recebe o VideoResource que vai ser o VideoResource. Eu não criei nada? Vamos criar aqui então um FactoryMethod. PublicAestheticVideoResourceWithFinalVideoMediaType aType. Então aqui é aResource e aqui é aType.

**[09:16]** Return new VideoResource aResource aType. Beleza, então aqui a gente vai usar o if, que será it e o MediaType video. VideoMediaType.video. Deixa eu fazer um importo estático nesse cara aqui. Beleza, vamos copiar isso aqui, trazer aqui pra baixo e esse aqui vai ser trailer. Excelente, agora vamos fazer esse aqui. Esse aqui é banner, agora esse aqui thumbnail e agora esse aqui que é o thumbnail off.

**[10:11]** Perfeito, então basicamente o nosso comando já cria um resource por variável e isso já diz o que esse resource faz o bind. Então esse cara é o vídeo, então não precisa ter dentro do resource falando qual é o tipo dele. Eu já sei aqui fora que ele é o vídeo. E aí a gente só vai passar pra MediaResourceGate e qual é o tipo, que daí aqui a gente sabe qual que é. Então esse aqui é o vídeo e eu vou passar como vídeo. E assim a gente desvincula totalmente uma coisa da outra, tornando algo muito mais coeso. Vamos continuar com os testes aqui pra ver o que mais quebrou e a parte do update também. Então vamos colar aqui o vídeo, vamos colar aqui o trailer, vamos colar aqui o banner, vamos colar aqui o thumbnail e vamos colar aqui o thumbnail off.

**[11:21]** Vamos rolar os testes de novo. Update vídeo, beleza. Então o update vídeo não recebe mais isso aqui, vamos selecionar tudo e vamos passar o vídeo media type. Beleza. Falando um pouquinho agora off topic, saindo um pouco aqui do IntelliJ, o Eclipse, e eu gostava muito do Eclipse porque ele mostrava todos os problemas de uma única vez. Aqui a gente precisa ficar fazendo assim, vai, manda de novo rodar, volta, vai, manda rodar, volta, o que é um saquinho. Bom, ele deu problema aqui no nosso teste, muito provavelmente é isso aqui, mock image e mock audio.

**[12:14]** Esse cara, ele recebe agora o vídeo resource, então a gente vai passar aqui fixture.videos.image passando resource.type e a mesma coisa aqui pra baixo, só que aqui embaixo a gente vai passar audio.video.resource.type. Vou copiar esse cara porque lá no update também tem algo muito parecido, então vamos trazer pra cá também. Legal, vamos rodar todos os testes de novo. Opa, create, papapá, however there was one interaction, wanted but not invoked.

**[13:14]** Ok, então vamos ver aqui o que pode estar falhando de... será que é esse cara que pode estar... Bom, vamos rodar um por um pra entender o que está dando de diferença aqui, vamos lá. Ok, então muito provavelmente não devem ser esses primeiros caras, eles vão dar tudo true, vamos dar uma olhada aqui nesses daqui. Tá, esse aqui deu false. Por que? expectedvideo.name é vídeo e o actualvideo.name é uma outra coisa totalmente nada a ver.

**[14:06]** Tá, beleza, então vamos ver como é que está sendo instanciado aqui. Resource.name.name.toLowerCase.concatenando.checkSum.content.type.name. Ok, esse resource tá certo. Acho que eu já sei, na verdade é o seguinte, vamos entrar no useCase. Aqui na parte do create, tá bom, beleza, na verdade é lá embaixo mesmo, na hora de mocar.

**[14:53]** Esse cara, ele tá gerando um novo cara pra gente, o que não é interessante, porque ele não deve gerar um novo cara, ele deve aproveitar os valores antigos. Então a gente não vai conseguir fazer dessa forma, a gente vai precisar fazer dessa maneira aqui mesmo. E por isso, a gente vai ter que passar a resource.type.

**[15:44]** A gente vai usar esse cara, porque esse carinha aqui vai ser basicamente o nome dele. Na verdade esse aqui é o resource.name.location. Então, resource.name. E o id, o id vai ser idutils.uuid. Esse cara a gente tem um construtor extra, ah não, ele não recebe id, ele recebe o checksum mesmo, então é resource.checksum.

**[16:31]** Vamos colocar isso aqui pra uma variável, esse aqui é videoResource, esse cara aqui é o finalVarResource. Beleza, então o primeiro cara é o checksum, o segundo é o name, o segundo é o location, o qual ele supostamente seria armazenado. Ok, vamos copiar esse cara, fazer a mesma coisa aqui, só que aqui a gente vai instanciar o audioVideoMedia. E aqui não é id, é resource.checksum, se não me engano.

**[17:20]** Então é checksum.name.rawLocation. Ok, vamos copiar esse cara, vamos trazer aqui pro update. E aí vamos executar de novo o testezinho aqui, em tese agora deve bater, aí excelente. Então vamos rolar todos os testes da aplicação aqui pra ver se nenhum outro lugar tá quebrando. Excelente, então todos os testes de domain e use cases já passaram. Perfeito, agora chegamos nesse cara que é onde a gente precisa mudar. O resource mudou, o resource agora é checksum.content.type.name, então o primeiro cara aqui é blob.getcrc36fromString.

**[18:08]** Esse cara é o nosso querido checksum. E a mesma coisa aqui em cima né, cadê o checksum? Aqui ó, resource.checksum, crc36checksum, esse aqui é o algoritmo. Legal, vamos rodar todos os testes de novo. Opa, aqui quebrou né, então aqui vamos selecionar todos esses caras. A gente vai precisar passar o novo enum, videoMediaType.

**[18:58]** Opa, tá duplicado né, então videoMediaType, beleza. Rodando todos os testes de novo. Bom, se tá lento assim é porque já não teve problema de compilação. Então o nosso refactor já foi com sucesso, perfeito, já começou a passar os testes. Então já não terá problema porque a gente já tá na camada de estrutura e a gente focou principalmente em mexer na parte de use case, que é onde mais tinha referências aos resources.

**[19:51]** Bom, é isso, espero que vocês tenham gostado, eu sei que esses refactors às vezes são um pouco complicados de fazer, mas assim, é fundamental que nós como desenvolvedores dominemos a arte de fazer um refactor. E reparem como eu confio tanto nos testes que a gente andou criando, que eu nem me preocupo mais em revisitar pra ver se os testes estão cobrindo tudo, pra depois refatorar, que normalmente é o correto. Num projeto novo, por exemplo, você precisa garantir que os testes estão funcionando corretamente. Aqui como a gente fez junto, como tem uma cobertura absurda, a gente sabe que tá funcionando, então a gente pode ir sem medo. Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a facade storage service](../m25-infrastructure-video-media-storage/f330-m25-a05-criando-a-facade-storage-service.md) · [Configurando beans do storageservice](../m25-infrastructure-video-media-storage/f330-m25-a07-configurando-beans-do-storageservice.md) →
