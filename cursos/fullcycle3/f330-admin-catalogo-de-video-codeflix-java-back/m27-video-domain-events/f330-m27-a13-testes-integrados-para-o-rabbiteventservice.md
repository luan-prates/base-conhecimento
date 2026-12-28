---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 13
titulo: "Testes integrados para o rabbiteventservice"
duracao: "10:57"
status: transcrita
conteudo_id: 10205
video_id: "2e7859b5-c7e2-4fd5-81e2-33af812ecf10"
temas: []
---

# Testes integrados para o rabbiteventservice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Criando setup de testes de amqp](../m27-video-domain-events/f330-m27-a12-criando-setup-de-testes-de-amqp.md) · [Despachando events ao atualizar as midias do video](../m27-video-domain-events/f330-m27-a14-despachando-events-ao-atualizar-as-midias-do-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer os testes integrados do Revit Event Service, mais específico da implementação do Revit Event Service, que é do Video Created. Então, bora lá. Vamos abrir aqui a parte de Infrastructure, a gente vai criar aqui um OutInsert, um Package chamado Services Implementation e a gente vai OutInsert aqui, Revit Event Service Test. Perfeito. Esse cara a gente vai anotá-lo com arroba a mqptest. A gente vai, agora aqui, precisar de Private Event Service. Vamos injetar esse cara. E a gente vai injetar a implementação Video Created.

**[01:19]** Então, é essa que a gente vai testar aqui. Depois a gente vai injetar também a Private Revit Listener Test Harness. Lembra que eu falei pra vocês esse cara? Então, Harness, AutoHired. Beleza. Esse cara, pra que ele serve? Ele serve pra gente poder fazer um Verify, como se fosse um Wrapper do Moquito, pra todos os Listeners de Revit que a gente tem na nossa aplicação. Então, ele é um facilitador dos testes. Beleza, então, vamos lá. Para fazer funcionar, lembra na aula passada que eu comentei? Vamos até lá, mqptest configuration. Lembra que eu falei isso aqui? Que ele cria um proxy em volta de todos os Revit Listeners pra usar junto com o Harness. Então, para que a gente possa testar da forma como a gente gostaria mesmo, a gente precisa criar um Listenerzinho dummy, para que ele seja envolvido no Harness e a gente use como expected no nosso teste. Então, vamos criar aqui um VideoNewsListener, bem dummy mesmo, porque é VideoCreatedNewsListener. Ele vai ter o RevitListener aqui, id igual, vamos criar uma simples constante aqui, PrivateStaticFinalString,

**[03:10]** e a gente coloca qualquer coisa aqui, então, Video.Created. E aí aqui a gente também vai colocar, esse é o mais importante, que é a parte das Queues, e a gente vai passar o caminho da nossa Queue. Então, a mqp. Vamos até lá dar uma olhadinha como tá as configurações. mqp.Queues.VideoCreated.Queues.VideoCreated.RoutingKey. A gente tem que sempre fazer aqui o bind para a RoutingKey. E aí, para pegar de lá, é basicamente assim. Perfeito. O que acontece?

**[04:10]** No RevitListenerTestHarness, ele faz uma gambiarra, que ele faz o bind da RoutingKey que a gente está passando da mensagem, na hora de produzir a mensagem, lembra que o EventService passa aqui a RoutingKey como parâmetro? Através dessa RoutingKey, ele pega ela e usa ela como um parâmetro para enviar para um Listener que tem o mesmo valor. Então, ele usa a RoutingKey como um valor de PatternMatching de Listener para o cara que está enviando. Bacana? Beleza. Ah, na verdade eu estou comendo bola aqui, porque a gente precisa declarar esse cara como Component e esse cara dentro de um método. Só esqueci desse detalhe. Então, vamos criar aqui um VideoCreated, e aí esse cara recebe esse cara e a gente pode falar que a gente recebe uma Stringona mesmo, porque ele não vai fazer diferença. Então, Message. Beleza.

**[05:18]** Agora sim, a gente pode criar o nosso teste. Então, public void shouldSendMessage, teste aqui. Então, given, a gente já conhece bem, finalVarNotification igual a new VideoMediaCreated, vamos passar aqui um Resource qualquer e um FilePath qualquer. Aí depois, finalVarExpectedMessage igual a json.writeValueAsString do Notification. Beleza. Então, agora sim, when this.eventService.

**[06:17]** Então, vamos colocar aqui o Publisher, vamos dar o nome desse cara de EventService para Publisher, .sendNotification. Agora sim, then, vamos verificar que foi enviado corretamente. Então, a gente vai basicamente precisar do harness.getNextInvocationDataForIdListener, que é o que a gente colocou lá em cima, e aí 10 seconds. Então, basicamente a gente vai falar para ele esperar, finalVarInvocationData. Então, a gente vai falar para o harness esperar por 10 segundos, que é até muito na verdade.

**[07:10]** Vamos colocar aqui um segundinho para ver se veio alguma mensagem ou não. Beleza. InvocationData, agora a gente tem que pegar esse cara. Então, assertions.getArgumentsNotNull. Beleza. Agora sim, .getArguments, a gente vai fazer um cast para string do primeiro argumento enviado. FinalVarMessage. Ou seja, o InvocationData é uma lista de todos os valores passados para o listener.

**[08:17]** Então, por isso que o nome é argument, porque aqui é o primeiro argumento. E a gente vai pegar o primeiro cara. O array só vai ter um cara, porque a gente só está fazendo publish uma única vez. Então, a gente vai pegar esse único cara e a gente vai comparar que agora ele deveria ser igual, equals expectedMessage com actualMessage. Esse cara passado via string deveria ser exatamente igual ao valor do nosso videoMediaCreated para string. Então, vamos colocar aqui um breakpoint. E a gente vê funcionando aqui na prática. Vamos executar com o modo debug. Perfeito. Então, está aqui tudo bonitinho. Vamos continuar aqui.

**[09:18]** Caiu aqui no publisher. F9. Então, caiu aqui no nosso eventService. Ele vai converter para string e vai enviar. Caiu aqui. InvocationData. Vamos ver o que tem aqui o InvocationData. Invocation. Interceptors. Vamos ver aqui. ActualMessage é a mensagem em string como a gente estava esperando ali. Só a título de curiosidade, a gente pode colocar aqui um fout da message. Só para vocês verem que ele vai cair aqui. Só que não importa isso aqui, porque ele é apenas um dummy class para o teste Harners aqui fazer um spy nele, fazer um proxy em volta dele e pegar todas as vezes que ele for invocado.

**[10:15]** Mas vamos colocar aqui. Está vendo? Caiu aqui com essa mensagenzinha. Bonito, bem feito. E a gente tem agora o nosso teste integrado com o ecossistema do Rabbit aqui no Spring. Legal? Bom, é isso. Espero que vocês tenham gostado dessa novidade integrando com o Rabbit através do Spring. Claro, sempre existem várias formas de fazer. Essa é uma forma que eu acho muito boa, muito útil, principalmente a longo prazo. Funciona bem aqui. Espero que vocês tenham gostado. Então, vejo vocês na próxima aula.

---

← [Criando setup de testes de amqp](../m27-video-domain-events/f330-m27-a12-criando-setup-de-testes-de-amqp.md) · [Despachando events ao atualizar as midias do video](../m27-video-domain-events/f330-m27-a14-despachando-events-ao-atualizar-as-midias-do-video.md) →
