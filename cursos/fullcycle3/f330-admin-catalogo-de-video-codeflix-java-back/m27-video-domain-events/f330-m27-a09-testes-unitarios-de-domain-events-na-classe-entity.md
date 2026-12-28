---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 9
titulo: "Testes unitários de domain events na classe entity"
duracao: "18:01"
status: transcrita
conteudo_id: 10201
video_id: "c1f19805-64bf-417b-92ec-a7a7602ae57f"
temas: []
---

# Testes unitários de domain events na classe entity

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Adicionando domain events no domínio de video](../m27-video-domain-events/f330-m27-a08-adicionando-domain-events-no-dominio-de-video.md) · [Testes unitários de domain events no domínio de video](../m27-video-domain-events/f330-m27-a10-testes-unitarios-de-domain-events-no-dominio-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na hora de hoje a gente vai cobrir o nosso Domain Event que a gente acabou de inserir no nosso Entity de testes, vamos cobrir de testes unitários. Então, bora lá. Vamos abrir aqui a parte de teste, aqui a gente vai usar o comandinho Alt-Insert para adicionar uma nova classe. Então, a gente vai criar o EntityTest. Aqui a gente vai ter um testezinho, VoidTest, vamos fazer um testezinho dele mesmo, só para a gente testar.

**[00:50]** E a nossa entidade Entity, ela é abstrata, então a gente não consegue instanciar ela diretamente. Para isso, a gente vai usar uma pequena classezinha dummy mesmo, que é justamente para a gente testar a nossa entidade. Então, bora lá. Extends Entity, e a gente precisa passar um identifier, então qualquer coisa que extende um identifier. Vamos criar um identifier dummy também. Dummy, id, extends, identifier, implement methods, e aí a gente vai public.

**[01:48]** Vamos criar um construtor, que toda vez que for instanciado, ele vai ter um valor novo aqui. .dis.id é igual a uuid.randomValue. Melhor, a gente já tem o nosso id-utils, então id-utils.uuid, e a gente retorna aqui simplesmente dis.id. A gente vai usar esse dummy aqui como o identificador. Beleza, e aí agora a gente vai implementar os métodos e os construtores faltantes.

**[02:36]** Então vamos criar um construtor aqui com dois, public, e vamos criar um construtorzinho aqui, só para nos ajudar, que vai ser vazio. E aí ele chama dis.newDummy, e nulo. Beleza. Então já temos aqui o nosso dummy. Vamos lá. Então o primeiro teste é, vamos verificar se passar um valor nulo aqui para a lista está tudo bem. Depois a gente testa passar uma lista de domain event e receber de volta para ver se a gente vai ter algum resultado.

**[03:29]** Depois a gente vai testar se a gente consegue pegar esses domain events e manipular a lista de domain events, porque a gente não deveria poder manipular. Então bora lá. O primeiro deles é given nulo as events when and state should be OK. newDummyEntity. E na verdade a gente pode usar esse construtor vazio, mas vamos fazer o seguinte, vamos fazer na raça mesmo.

**[04:14]** newDummyEntity e nulo, para deixar explícito aqui. newDummyEntity. E aí os nossos famosos given, when e state. Então esse aqui é basicamente o nosso when, quando a gente termina. Beleza. FinalListDomainEvent. Event igual a nulo. Esse event a gente vai passar para cá.

**[05:02]** E aí assertions.assertNotNull. AssertTrueDomainEvent.isEmpty. Então esse é o nosso primeiro teste. Garantir que se a gente passar nulo aqui, ele não vai quebrar. Ele vai instanciar como um novo cara e vai instanciar como uma lista vazia e vai retornar para a gente. Beleza. Agora vamos fazer o seguinte.

**[05:48]** GivenDomainEvent, when constructor shouldClone. Beleza. Então agora a gente vai passar uma lista para o nosso querido construtor.

**[06:33]** E a gente vai verificar que ao instanciar, ou melhor, ao tentar obter o getDomainEvent e manipular ele, a gente não vai conseguir. Então, bora lá. Vamos aqui adicionar um cara. Add new. A gente precisaria... A gente pode criar um dummyDomainEvent aqui, ou até a gente pode usar, se não me engano... Deixa eu ver se a gente consegue usar o do vídeo. Vídeo... Não, acho que não. Vamos ver onde que está. Ah, a gente ainda não criou o DomainEvent.

**[07:20]** Ou melhor, acho que criamos, né? Bom, já já a gente vê isso. Porque eu acho que a gente criou, mas nessa minha branch eu acho que não passou. Então, temos um DomainEvent aqui, a gente vai passar para cá, e aí ao receber aqui Aqui no get a gente vai... com certeza vai ser não nulo. Aqui, assertEquals.get.size E a gente vai verificar que tem um cara. E aí... Assert...

**[08:07]** Rules... Vamos colocar aqui uma RuntimeException. Ao tentar manipular o nosso querido DomainEvent. Então vamos fazer o seguinte, vamos atrelar esse cara para uma local variable. Então, actualEvents. finalVar E aí agora a gente vai tentar actualEvents.addNewDomainEvent aqui. E aí ao tentar adicionar um DomainEvent, ele vai lançar uma Reception. Vamos até converter para lambdas aqui.

**[08:54]** Então vamos executar esse cara também. Perfeito. Então ele lançou a Reception, então a gente garante que ele é imutável. Agora, por fim, vamos fazer um teste no querido... No nosso queridinho aqui. Cadê? Entidade. No nosso querido RegisterEvent. E no PublishDomainEvent. Então, bora lá. Vamos copiar esse carinha aqui. EvenDomainEvent, when calls RegisterEvent, should add event to list.

**[09:55]** Então vamos passar uma lista vazia. Vamos passar uma lista vazia, perfeito. Cadê? Aqui, instanciar. Tá, vamos passar isso aqui. Isso aqui pra gente não fazer diferença agora. Então a gente instancia passando a lista vazia direto. Aí aqui que é o segredo, então RegisterEvent. Vamos passar aqui. A gente até pode devolver um instanceUtils.now E fazer o cast aqui para o DomainEvent. Ele tá falando pra gente fazer como uma lambida, mas vamos deixar assim mesmo.

**[10:44]** Então vamos registrar um evento. Aqui, assertNotNull, getDomainEvent. Assert equals 1, beleza. Então vamos colocar aqui, FinalBarExpectedEvent igual a 1. E aí a gente passa aqui. Perfeito. Agora a gente tá testando o registro de um novo evento. Só pra não ficar estranho, vamos criar um evento aqui de teste também. public static class e o padrão dummyEvent extends DomainEvent.

**[11:30]** Na verdade é implements DomainEvent. E aqui, instanceUtils.now. Nunca é correto a gente retornar um instanceUtils.now e sim instanciar aqui, mas isso não vai fazer diferença. Então a gente agora vai sempre passar esse cara aqui. Só pra não ficar essa lambida feia e confundir alguns de vocês. Beleza, a gente usa esse dummyEvent. Agora, por fim, o último teste que é o do nosso querido publishEvent. Então, deixe-me mudar o nome desse aqui.

**[12:16]** Given empty domain events when call register, given a few domain events when call publishEvents, should call publisher and clear the list. Deixa eu concentrar aqui na tela pra não atrapalhar vocês. Assim fica mais fácil de vocês enxergarem. Tem que sempre lembrar disso. Então é o seguinte, aqui a gente tem expected events, como a gente vai chamar o publishEvents, a gente vai esperar que ele seja zero.

**[13:01]** Vamos passar esse registerEvents pra cima. Aqui a gente pode até já fazer um acertezinho. Então a gente espera que existam dois eventos neste momento. Aqui a gente vai chamar a net.publishEvents e aí vamos passar um simples callback aqui, que é não fazer absolutamente nada. Então ele recebe os events. Deixa eu ver. Recebe o event como parâmetro e não faz nada. Beleza. Ele tá reclamando aqui. TargetMath is generic. DomainEvent. New publishDomainEvent.

**[13:52]** Ele não é uma interface? É, ele é uma interface. Será que é por conta dele? Ah, tá. Não, é porque é genérico. E esse cara aqui, ele justamente entende. Bom, beleza. O nosso carinha aqui, ele não vai fazer absolutamente nada. Então... Nós vamos... Esse cara aqui, a gente até poderia mudar. Pode mudar pra cá. Vamos passar pra cá e aí não precisa declarar aqui. Tem que ficar mais fácil. Então aí, simplesmente marque aqui.

**[14:42]** Implemento um novo método aqui, que daí ele passa a permitir lambdas. Perfeito. Tava com um probleminha ali de implementação. Já corrigimos. Ele não vai fazer nada aqui. A gente vai deixar simplesmente vazio, porque não é o nosso objetivo fazer alguma coisa. O que ele tá falando aqui? Ah. É justamente... Só por conta disso. Incompatible type. Beleza. Então... Vamos... Cadê? Agora aqui sim. Então, depois que chamar o publishDomainEvent, ele vai limpar pra gente a fila.

**[15:31]** Então, a assertNotNull não deveria retornar nulo, de fato. E a assertEqualsExpectedEvent igual a zero, porque daí de fato ele deveria limpar a fila. Limpar a lista, depois de publicar os eventos. Na verdade, a gente pode fazer... Vou ensinar pra vocês um segredinho, que é o seguinte. A gente pode fazer um truque maroto aqui pra garantir que foi publicado de fato os eventos. Como que a gente pode fazer isso? A gente pode usar a estratégia do... Counter. Pode contar com o newAtomicInteger. Ele inicia com zero no construtor, mas vamos colocar aqui... Zero mesmo. E aí aqui, na verdade, a gente vai quebrar uma linha, pronto. Increment em get.

**[16:17]** E aí aqui a gente vai... Duplicar essa linha. E vamos colocar aqui, ó. SentEvent. Dois. Então, sentEvent igual a... Counter.get. Dessa forma, a gente garante que tá sendo enviado dois eventos mesmo, que é a quantidade de eventos que tinha aqui. Perfeito. Então, todos os nossos... Vamos tirar o import aqui. Organizar o import. Ctrl-Alt-O. Sempre Ctrl-Alt-O. Pra organizar os nossos imports e também vamos...

**[17:05]** Identar, né. Então... Opa. Acho que foi... Alt-Shift, vamos ver. Agora eu esqueci o que eu coloquei dentro. Depois eu lembro. Então é isso. Todos os nossos testes passaram. Testamos a nova inclusão do... Do nosso querido... DomainEvent. E a gente também pode rodar, inclusive, todos os testes aqui, ó. Do Domain, pra garantir que nenhum teste lá da entidade de vídeo tá quebrando. E a gente, no próximo vídeo, vamos... Incluir mais testes lá no nosso querido Domain de vídeo, né.

**[17:52]** Então, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Adicionando domain events no domínio de video](../m27-video-domain-events/f330-m27-a08-adicionando-domain-events-no-dominio-de-video.md) · [Testes unitários de domain events no domínio de video](../m27-video-domain-events/f330-m27-a10-testes-unitarios-de-domain-events-no-dominio-de.md) →
