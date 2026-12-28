---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Unit of work"
aula: 3
titulo: "Dispatch de eventos no Unit of Work"
duracao: "06:09"
status: transcrita
conteudo_id: 17839
video_id: "9b6b4ea1-c5cc-4269-89ed-449bcfb3b1d6"
temas: []
---

# Dispatch de eventos no Unit of Work

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Unit of work](f420-m03-unit-of-work.md)

← [Implementação](../m03-unit-of-work/f420-m03-a02-implementacao.md) · [Introdução](../m04-lock-pessimista-e-otimista/f420-m04-a01-introducao.md) →

## Transcrição

**[00:00]** Além de nós comitarmos a transação aqui no nosso Unit of Work, nós podemos também aplicar uma lógica genérica a todos os agregados, a todas as entidades que participaram daquela transação. Um cenário bastante comum é nós, por exemplo, atualizarmos o campo de data de atualização de todos os agregados envolvidos ali naquela transação, para nós não fazermos isso no nosso código de forma explícita em todas as classes, então nós podemos fazer aqui mesmo dentro do Unit of Work. Ou então nós podemos, por exemplo, fazer o dispatch dos eventos. Se nós dermos uma olhada aqui em createReservation, nós veremos que nós criamos uma nova instância de reservation. Nós temos aqui o método create dentro da classe reservation. E aqui nós emitimos um evento. Então observe que nós chamamos o raiseEvent. E nós, quando executamos esse método, na verdade estamos adicionando no hashSet o evento que foi emitido.

**[00:53]** Porém nesse momento nós não fazemos nada. Nós não entregamos esse evento. para nenhum handler. Isso deve acontecer geralmente no final da nossa unidade de trabalho. Então, não é errado nós aqui no nosso use case, antes de executar o commit, nós fazermos aqui o dispatch dos eventos. Então, nós podemos fazer aqui dispatch dos eventos. Para isso, nós geralmente definimos uma interface que nós chamamos, por exemplo, de EventDispatcher. Aqui eu vou... Chamar de Dispatcher, por exemplo. Deixa eu só ajustar aqui. Dispatcher. Beleza. E nós, então, chamamos aqui o método Dispatch, tá? Onde nós fazemos o Dispatch dos eventos ou então nós passamos diretamente o próprio agregado, a própria raiz da agregação.

**[01:42]** E aqui dentro do Dispatch nós iteramos sobre os eventos. O problema é que nós podemos ter use cases que... que trabalham com muitos agregados, como é esse aqui o caso, onde nós temos várias instâncias de inventory e disponibilidade, apesar disso não ser muito comum, mas se nós temos aqui um caso como esse, nós teríamos que fazer o dispatch de reservation e também de todos os inventários. Aqui nós teríamos que ter um método, por exemplo, que aceitasse uma lista de agregados. Não é errado, como eu já disse, porém você precisa se lembrar. Sempre que tiver um use case que você trabalhar com domínio, que você alterar o estado do domínio, é preciso se lembrar de fazer esse dispatch. Agora, se nós conseguirmos colocar isso em um lugar centralizado, para que no momento em que nós executássemos o commit, ele já fizesse o dispatch automaticamente, seria muito mais interessante.

**[02:34]** E é isso que nós conseguimos fazer aqui com o Unit of Work, porque o Unit of Work pressupõe que você mantém uma... Uma lista, uma coleção de todos os agregados que participaram daquela transação. Novamente, trabalhando com um ORM, isso se torna ainda mais fácil, porque nós não precisamos gerenciar isso por nós mesmos. Nós temos aqui acesso ao Change Tracker do ORM. Então vamos lá, nós vamos fazer o dispatch agora desse evento. E é por isso, inclusive, que os nossos testes estão falhando. Para nós fazermos esse dispatch, primeiro nós acessamos aqui... as raízes de agregação, observe que o próprio Copilot já entendeu o que eu quero fazer aqui, então nós acessamos o Change Tracker, nós estamos acessando todas as entradas, todas as entidades aqui do Change Tracker, que são do tipo Aggregate Root, afinal de contas somente os Aggregate Roots, as raízes de agregação mantêm os eventos, nós...

**[03:27]** filtramos somente aquelas raízes que possuem pelo menos um evento e nós projetamos a própria entidade e depois só convertemos aqui numa lista, tá? Em seguida, nós precisamos iterar aqui sobre essas raízes de agregação. Antes, eu vou só colocar aqui no meu construtor um IPublisher, tá? Esse IPublisher aqui, ele é uma interface definida pelo Mediator, então existe um pacote aqui que nós estamos utilizando. É o Mediator, claro, ele implementa o padrão Mediator e nós conseguimos publicar todos os eventos a partir deste IPublisher. Automaticamente ele verifica qual é o tipo do evento e já entrega para os respectivos event handlers. Então nós temos, por exemplo, aqui no Create Reservation, vamos dar uma olhada aqui novamente, só para nós relembrarmos aqui. Nós emitimos um Reservation Created Event.

**[04:19]** E nós temos uma pasta de EventHandlers. Então, nós temos aqui o ReservationCreatedEventHandler, que ele implementa o INotificationHandler de ReservationCreatedEvent, que é justamente o nosso evento. Então, quando nós publicamos utilizando o Mediator, ele pega esse evento aqui, opa, ele sabe que é ReservationCreatedEvent. Então, ele sabe que esse EventHandler aqui, ele precisa ser chamado, que eu poderia ter vários outros EventHandlers, tá? Então, beleza. Nós acessamos aqui todas as raízes de agregação. Depois nós iteramos sobre todos os eventos, então nós iteramos aqui, beleza? E nós fazemos o publish, tá? Utilizamos aqui o publish, precisamos converter para dynamic para que a gente evite um probleminha aqui, mas isso não é o caso, tá? É um detalhe de implementação. E nós então removemos esse evento da nossa raiz de agregação.

**[05:07]** E é basicamente isso. Então observe aqui como trabalhar com o Unit of Work. é interessante para nós termos acesso a essas raízes de agregação. Bom, nós precisamos agora verificar se está de fato funcionando, né? Vamos executar aqui os nossos testes, rodar aqui os testes. Muitas vezes, esses event handlers aqui, o que eles vão fazer é, às vezes, publicar aqui essa mensagem em um sistema de mensageria, no RabbitMQ, no Kafka, para que outro balde de contexto, outra aplicação... capture este evento, mas às vezes você pode ter também um event header que executa uma lógica síncrona, apesar de que isso aqui não é muito encorajado, principalmente pelo bom Vernon, ele diz que nós não deveríamos alterar vários agregados em uma mesma transação, mas pode acontecer de você precisar desse cenário. E bom, todos os nossos testes agora foram executados com sucesso, o que significa que o nosso Unit of Work foi implementado corretamente.

---

← [Implementação](../m03-unit-of-work/f420-m03-a02-implementacao.md) · [Introdução](../m04-lock-pessimista-e-otimista/f420-m04-a01-introducao.md) →
