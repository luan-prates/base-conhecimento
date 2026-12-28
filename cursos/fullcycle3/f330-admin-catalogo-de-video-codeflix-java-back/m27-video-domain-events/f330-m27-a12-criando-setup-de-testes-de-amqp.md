---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 12
titulo: "Criando setup de testes de amqp"
duracao: "08:34"
status: transcrita
conteudo_id: 10204
video_id: "178f069a-6009-4e41-8858-e4e6f37d5f6a"
temas: []
---

# Criando setup de testes de amqp

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Despachando domain events no videogateway com a facade eventservice](../m27-video-domain-events/f330-m27-a11-despachando-domain-events-no-videogateway-com-a.md) · [Testes integrados para o rabbiteventservice](../m27-video-domain-events/f330-m27-a13-testes-integrados-para-o-rabbiteventservice.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai ter uma continuação da aula passada, que é basicamente fazer a configuração dos testes para que os testes voltem a funcionar depois da inclusão do Rabbit Operations como dependência de outras classes, do contexto. Então bora lá, prestem bastante atenção que a gente vai fazer uma coisinha bem bacana aqui agora. Vamos abrir aqui a parte Teste de Infrastructure, e a gente vai criar aqui uma nova classe, Alt-Insert Java Class, ela vai se chamar AMQPTestConfiguration.

**[00:45]** Essa classe, toda vez que o contexto Spring subir no teste, ela vai ser escaneada para configurar a parte de AMQP dos nossos testes. Então a gente precisa basicamente de um configuration nela, e a gente precisa de um RabbitListenerTest com SpyFalse e CaptureTrue. Eu vou colar aqui um testinho bem interessante de explicação. Então essa nossa classe, com essa interface, com essa notation, faz com que seja feito um proxy em volta de todas as classes anotadas com o RabbitListener, para a gente poder fazer um Verify, para a gente poder verificar as mensagens sendo consumidas através do RabbitListenerTestHardness.

**[01:40]** Então é um facilitador para testes integrados de AMQP, de Rabbit, aqui no nosso projeto. Além disso, a gente vai fazer outras configurações, então o TestRabbitTemplate, lembra aquele RabbitOperations que a gente não conseguiu rodar os testes porque não tinha configurado? Agora a gente vai configurar. Esse cara ele estende o RabbitTemplate, que implementa o RabbitOperations aqui. Então bora lá, RabbitTemplate, ele basicamente retorna um NewTestRabbitTemplate, fazendo menção a um método que a gente vai criar, chamado ConnectionFactory. Esse método que a gente vai criar, ele devolve um ConnectionFactory do Rabbit, que ele chama aqui, e aí basicamente a gente vai retornar, deixa eu ver qual, acho que eu peguei o ConnectionFactory errado, é o ConnectionFactory do Spring Framework, que é a AMQP RabbitConnection, perfeito.

**[02:51]** Aí esse cara a gente vai usar de Moquito, basicamente para fingir que a gente criou uma conexão no ambiente de teste e que devolveu com sucesso. Então, FinalVarFactory é igual a Moquito.moq, opa, .moq, ConnectionFactory.class. Depois, FinalVarConnection é igual a Moq, Moquito.moq, Connection.class, e FinalVar, o último, prometo, Channel é igual a Moquito.moq, Channel, Channel, Channel, Channel, Channel, esse aqui, Client, esse aqui, perfeito, .class.

**[03:58]** Agora sim, a gente vai, então, PDD Moquito, willReturn, Connection, .givenFactory, .createConnection, beleza, depois, então, willReturn, Channel, .givenConnection, .createChannel, .moq.nBoolean, e aí, por último, PDD Moquito, .givenChannel, isOpen, then, willReturn, true, e aí a gente retorna a nossa Factory aqui.

**[05:07]** Então, basicamente a gente mocou as principais classes e mocamos as chamadas de método que a gente, no Spring, basicamente chama pra instanciar uma nova conexão e abrir um canal de comunicação com o Rabbit. Esse cara também é um bem do Spring, então basicamente a gente pode simplesmente, ao invés de chamar o método mesmo, a gente pode injetar aqui, né, então, ConnectionFactory. E por último, simpleRabbitListenerConnectionFactory, RabbitListenerConnectionFactory, arroba, bin, que é basicamente, finalVarFactory igual a new simpleRabbitListenerContainerFactory, Factory.setConnectionFactory, que é basicamente o mesmo carinha aqui, ConnectionFactory, returnFactory aqui.

**[06:23]** Perfeito, então com isso, com isso, os nossos testes agora devem voltar a funcionar, porque agora sim, a gente tá mocando o RabbitTemplate e toda a questão do Rabbit na execução dos nossos testes integrados. Vamos rodar aqui eles então, e aí aquela mensagem, ó, já até passou um monte, tá vendo, tudo aquilo que tava quebrando, o teste que tava quebrando por falta de, que não conseguia subir o contexto do Spring por falta de achar a dependência do RabbitOperations, agora tá funcionando, é, automaticamente, por conta do Configuration aqui, que fala que é pro Spring instanciar essa classe pra gente ler aqui os métodos dela de configuração de bins.

**[07:08]** Bacanudo? Ainda não parou por aqui, né, então vou deixar rodando ali em background. Falta agora a gente também criar um cara aqui, ó, é basicamente um muito, é basicamente um integration test, mas com uma outra semântica, então vou colar aqui, ó, e a gente vai mudar o nome dele para amqptest. O nosso amqptest, ele tem o RetentionType, RetentionRuntime, TargetType, Inherited, ActiveProfiles, TestIntegration, SpringBootTestWebService, e aí o ExtendMySQLCleanExtensions, esse cara não precisa que a gente, em tese, não tenha mais SQL aqui, então são testes que rodam mais rápido por não ter mais SQL aqui e ter que ficar simulando um delete depois de cada classe.

**[08:03]** Bacana! Bom, ó, todos os nossos testes passaram, lindo, lindo, lindo, né, todos os nossos testes passaram, então é isso, espero que vocês tenham gostado, na próxima aula a gente já vai começar a fazer os testes integrados do nosso RabbitEventService, né, que a gente criou, então é isso, né, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Despachando domain events no videogateway com a facade eventservice](../m27-video-domain-events/f330-m27-a11-despachando-domain-events-no-videogateway-com-a.md) · [Testes integrados para o rabbiteventservice](../m27-video-domain-events/f330-m27-a13-testes-integrados-para-o-rabbiteventservice.md) →
