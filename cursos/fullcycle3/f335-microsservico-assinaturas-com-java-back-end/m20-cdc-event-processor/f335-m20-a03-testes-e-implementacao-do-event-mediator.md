---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "CDC event processor"
aula: 3
titulo: "Testes e implementação do event mediator"
duracao: "15:04"
status: transcrita
conteudo_id: 13448
video_id: "d203549d-b177-41f6-bef6-f44247597fdf"
temas: []
---

# Testes e implementação do event mediator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [CDC event processor](f335-m20-cdc-event-processor.md)

← [Implementando kafka listener](../m20-cdc-event-processor/f335-m20-a02-implementando-kafka-listener.md) · [Testes e implementação do observer de domainevents](../m20-cdc-event-processor/f335-m20-a04-testes-e-implementacao-do-observer-de-domainevents.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai implementar o handler dos eventos que chegam do Kafka. Esses eventos a gente vai fazer um pouco uma junção de padrões por assim dizer, então a gente vai ter o handler e vamos implementar um esquema de observer, tá bom? Então vamos lá, o que a gente vai fazer? Aqui a gente já tem um signup mediator que é um mediator que faz a mediação entre alguns casos de uso e um gateway.

**[00:52]** A gente vai fazer um esquema parecido só para facilitar a nossa lógica. Então, a gente vai ter aqui um domain. Na verdade, vamos ter um event mediator, que vai ser o manager, o gestor desses eventos que estão chegando. Então, ele vai receber basicamente um public, ele não tem retorno, ele é void, ele que vai saber como tratar as coisas, e ele recebe, vamos 20 meses ele vai precisar do paris final event que event repository porque a gente vai precisar gestionar esse cara e ele vai injetar também um outro cara que a gente vai criar já já.

**[01:55]** Então, basicamente o que ele faz? Então ele recebe esse cara, ele busca event repository ponto all events of aggregate ele busca event repository. allEventsOfAggregate a gente nem tem esse cara né, event of id, então message.eventId eu preciso criar esse cara create method e também vamos precisar né, porque esse cara vai devolver um final var event o que ele ta retomando?

**[02:42]** ah ta, ele retorna um event e deixa eu ver se a gente tem public, tem o save, tem o all, a gente não tem realmente esse cara né, então na verdade talvez, vamos trazer para cá. Event of ID é Domain Event e ele é um Option. Então, Event of ID, Final Event ID. Vamos copiar essa query que vai nos ajudar. Então, Select Event Processed Aggregate ID, Aggregate Type, Aggregate Type, Aggregate Date, Aggregate Data. vai nos ajudar então select event processed aggregate id aggregate type event type event date event data aqui. Event ID, event ID, beleza, queryString, query1, rowMapper, e aí ele já deve... opa, a gente precisa do map ainda, né?

**[04:08]** Ele retorna um outro? Ah, só não tem o string. Beleza, então a gente tá pegando esse evento. E tem um outro método que a gente vai precisar, que é o markAsProcessed. Então, public void mark as processed e novamente vamos ter esse event id aqui também então a diferença é que vai ser um update então update event set processed values update events set processed values na verdade valores não né, igual a true where event id igual a dois pontos id aqui. E aí basicamente if database update igual a zero event-id deixa só eu ver o que a gente estava lançando de exception nos outros casos update-illegal EventWithId Was not found

**[05:48]** EventWithId Beleza, então Esses dois métodos a gente não tinha Mas Vai ser necessário, tá bom A gente vai precisar deles justamente Pra Pra isso que A gente está fazendo aqui agora, que é conseguir processar esse evento e obter esse evento por identificador. Porque o CDC vai ativar um update, ou melhor, o insert na tabela de eventos, vai trigar o CDC, essec vai cair no nosso listener e aí a gente vai precisar basicamente processar esse cara e depois marcar como updated e é o que o mediator vai fazer então aqui a gente tem a gente tem esse cara então if present event event ponto então, if present event.this.eventRepository.markAsProcessed e aí a gente vai botar isso aqui, ó.

**[07:01]** FinalVar event id. E aí a gente vai basicamente processar tudo. Então a gente vai processar esse cara aqui agora. Beleza. Esse cara aqui a gente não precisa. A gente pode receber já o event id direto, na verdade. O mediator não precisa conhecer da mensagem que vem do Kafka. Então, lá no Kafka, agora a gente insere esse cara. Então, lá no nosso Kafka event cvc listener, agora a gente tem que mocar, a gente vai precisar do nosso event mediator aqui beleza, final, objects.requiresNoNull mediate passando o nosso message payload .after.eventid e esse cara aqui a gente até pode colocar finalvar, porque eu acho que a gente usa aqui processing event finalvar, que eu acho que a gente usa aqui, processing events, e colocando ele aqui.

**[08:33]** Beleza, então quando receber uma nova mensagem, a gente vai já chamar esse mediate direto, mediate vai buscar ele no repositório, se for presente, ele vai... aqui tem até um where else, a gente pode até utilizar o where else para adicionar algum log, por exemplo. A gente pode colocar aqui, privacy static final logger, opa, logger, log igual a logger factory ponto get event mediator e a gente log aqui ó, log ponto warn event with id event not found event id E aí a gente vai processar aqui, né? Beleza, e aqui a gente já importou, então lá no nosso Kafka É event, como é que chama?

**[10:15]** É event cdc listener test, agora a gente vai basicamente do nothing when event mediator.mediate actual event.event.id então beleza, isso aqui eu já até posso rodar o teste para garantir que ele vai continuar funcionando e aqui e agora a gente já tem o nosso mediator então o básico a gente já tem a nossa estrutura tá bom então vamos fazer um vamos fazer um teste para o nosso Event Mediator.

**[11:07]** Vamos colocar aqui ele. Deixa eu ver. Na verdade nem precisa ser, event mediator e o event autodbc repository, ele vai ser o mock, vamos fazer um teste unitário mesmo, injectMocks, só para garantir que ele está funcionando, que é mais do que a gente precisa. Overspond.requiresOnly e aí beleza então expected event id igual a 123l when then mediate expected event id ele é void, né?

**[12:41]** E aí aqui a gente também precisa moquito. when event repository. event of id then return optional new create account account created que recebe um Account, então Fixture. . Accounts.john Show de bola E aí then Também vamos precisar do When Mark as processes Ah, tá. Também vamos precisar do when markAsProcessed Na verdade a gente precisa fazer diferente porque do nothing when eventRepository.mark eventRepository.markAsProcessed repository ponto mark as processed beleza e aí then a gente só vai na verdade verify event repository times 1 mark as processes então vamos dar o nosso testezinho e o nosso mediator já está testado também retorno aqui

**[14:22]** ah claro retornou aqui, ó. Ah, claro. Extends Unity Test. Ele já configura o Moquito. Show de bola. Então, o nosso Event Mediator já está testado. Já implementamos ele, já corrigimos o nosso Kafka. Agora, a gente vai fazer, dentro do Mediator, na verdade, o padrão Observer. Por quê? Porque a gente nosso Kafka agora a gente vai fazer dentro do mediator, na verdade o padrão observer porque a gente vai ter a gente vai tratar um domain a gente vai tratar um domain event e a gente pode ter múltiplos handles para aqueles domain events então por isso que a gente vai implementar os observers, o padrão observer na próxima aula

---

← [Implementando kafka listener](../m20-cdc-event-processor/f335-m20-a02-implementando-kafka-listener.md) · [Testes e implementação do observer de domainevents](../m20-cdc-event-processor/f335-m20-a04-testes-e-implementacao-do-observer-de-domainevents.md) →
