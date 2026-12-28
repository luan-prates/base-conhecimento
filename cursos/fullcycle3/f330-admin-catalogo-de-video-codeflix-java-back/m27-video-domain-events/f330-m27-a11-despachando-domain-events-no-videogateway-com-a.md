---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 11
titulo: "Despachando domain events no videogateway com a facade eventservice"
duracao: "11:46"
status: transcrita
conteudo_id: 10203
video_id: "7e6a1851-c133-4daf-886c-338a47da9d38"
temas: []
---

# Despachando domain events no videogateway com a facade eventservice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Testes unitários de domain events no domínio de video](../m27-video-domain-events/f330-m27-a10-testes-unitarios-de-domain-events-no-dominio-de.md) · [Criando setup de testes de amqp](../m27-video-domain-events/f330-m27-a12-criando-setup-de-testes-de-amqp.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a parte da infrastructure para se conectar com os nossos Domain Events e o Rabbit, né? Então a gente vai criar agora mais ilustrações. Tenta que lá vem código. Então, bora lá. Vamos abrir aqui a parte de infrastructure, src, main, java. Aqui a gente tem a parte de services e a gente vai criar um servicinho novo. Um app, um serviço novo, alt, insert, event, service. Perfeito. Então, esse cara, ele é uma interface e a gente vai ter um único método chamado send que recebe um Domain Event e não faz absolutamente nada com ele. Esse cara, na verdade, por ser um cara genérico, a gente pode também mapeá-lo como object. Aqui não vai fazer muita diferença para a gente a assinatura do método, porque ele pode ser uma service genérica mesmo, que recebe um cara e passa para frente através do RabbitMQ, por exemplo. Então, bora lá. Vamos deixar ela como um object genérico aqui. Vamos para a implementação. Vamos criar uma implementaçãozinha. Então, alt, main, alt, insert e a gente vai chamar a implementação de RabbitEventService. ImplementEventService e aí vamos

**[01:55]** criar o métodozinho aqui. Esse cara, a gente não vai colocar annotation nele por hora, justamente por ele ser um service que não é genérico. Esse RabbitEventService é específico para publicar ou receber eventos específicos com binds de exchanges e route keys específicas. Então, bora lá. Vamos criar aqui dois caras, PrivateFinalStringExchange, PrivateFinalStringRoutingKey e PrivateFinalRabbitOperationsOps.

**[02:48]** Vamos precisar de um construtor e ir instanciando, recebendo como parâmetro todos eles. Beleza, e aí aqui a gente coloca os nossos queridinhos. Então, objects.requiresNoneNull, objects.requiresNoneNull, objects.requiresNoneNull. E aqui é simplesmente dis.ops.convertAndSend, e aí dis.exchange, dis.routingKey e json.writeValueAsString. Ops, opcional, event. Perfeito, então é simplesmente isso o nosso RabbitEventService. Agora sim, a gente vai fazer a configuração, ou melhor, a gente vai fazer o uso desse nosso EventService aqui na parte de infrastructure.

**[04:19]** Então, ele vai ser usado principalmente aqui em vídeo, DefaultVideoGateway, no save. Aqui ao invés de a gente dar um return direto, a gente vai chamar esse cara. Então, precisamos primeiro ter um PrivateFinalEventService aqui. Beleza, vamos colocar esse cara no construtor. Objects.requiresNoneNull, beleza. Vamos só ordenar aqui. Fechou, e agora lá embaixo a gente vai fazer isso. Então, finalVar result, return result, e aí aqui a gente vai e vídeo.publishDomainEvent, dis.eventService.send. Ou seja, passamos um MethodReference, a referência deste método, como se fosse a implementação do nosso DomainEventPublisher. E como o nosso cara recebe um object, ele simplesmente funciona muito bem. Ficou de bola. E agora, por último,

**[06:04]** falta a nossa querida configuração, porque o nosso RabbitEventService recebe um Exchange e uma RoutingKey. Então, agora a gente vai fazer essa configuração do Rabbit. Vamos lá em configuration, aqui a gente vai criar um novo cara, então routingSearchEventConfig, esse cara recebe o arroba configuration, e aí aqui a gente devolve o eventService, e aí a gente vai criar um novo eventService, que é o seguinte, é um serviço, este eventService específico, ele faz o binding para Exchange de ADM de vídeos com a RoutingKey de vídeo created. Então, por isso a gente vai colocar aqui, vídeo created eventService. Beleza.

**[07:18]** A gente vai dar um return, new RabbitEventService, a gente vai injetar aqui, então, QueueProperties, e vamos injetar também o RabbitOperationsOps, formatar, a gente vai passar o ops pra cá, e aí vamos passar props.getExchange e props.getRoutingKey. E aí, como a gente já sabe, esse cara aqui é o do vídeoCreatedQueue, e, opa, esse cara é do vídeoCreatedQueue, e esse aqui é um pin. E aí, perfeito, então a gente criou uma implementação do eventService que faz o bind para a Exchange do vídeoCreated através da implementação RabbitEventService, e aí a gente precisa desse cara aqui, lá no nosso defaultVideoGateway, aqui, pra falar que a gente quer, aqui não, na verdade, pra falar que a gente quer a implementação do vídeoCreatedQueue.

**[08:42]** Aí sim, perfeito. Então, vamos rodar os testes aqui da camada de infrastructure. Acho que os testes com o docker vão falhar, porque eu acho que meu docker não tá de pé, mas vamos ver se nenhuma outra coisa quebra, né, além disso. Ok, então, opa, deu algum probleminha de FailedLoadApplicationContext.

**[09:42]** ConstructorResolver, UnsatisfiedDepends, NoSearch. Vamos pegar algum outro teste aqui, pera aí. Aqui. Tá, será que é esse aqui? Vamos ver, eventService, vídeoCreatedQueue, vídeoCreatedQueue, vídeoCreated, ExchangingRouting, será que é esse aqui? Aqui, acho que talvez dê pra ver melhor esse aqui.

**[10:30]** Qualifying, ah, a gente não tem a configuração do Rabbit aqui ainda. Faltou a configuração do RabbitOperations, deixa eu ver se... Vamos ver se aqui tá, ah tá, aqui tá excluindo o Rabbit, aqui também tá excluindo o Rabbit, e é obviamente que ele não vai funcionar porque a gente não fez a configuração dos testes ainda que a gente vai fazer na próxima aula.

**[11:18]** Então, beleza, a gente não conseguiu rodar o teste ainda porque não existe a configuração do RabbitOperations ainda, e aí a gente vai configurar todo o setup de teste agora na próxima aula pra ver os nossos testes funcionando com o Rabbit integrado na nossa aplicação. Então é isso, não perca a próxima aula, super importante, vejo vocês na próxima aula.

---

← [Testes unitários de domain events no domínio de video](../m27-video-domain-events/f330-m27-a10-testes-unitarios-de-domain-events-no-dominio-de.md) · [Criando setup de testes de amqp](../m27-video-domain-events/f330-m27-a12-criando-setup-de-testes-de-amqp.md) →
