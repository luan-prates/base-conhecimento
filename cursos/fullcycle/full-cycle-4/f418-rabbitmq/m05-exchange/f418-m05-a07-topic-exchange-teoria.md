---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 7
titulo: "Topic Exchange - Teoria"
duracao: "15:43"
status: transcrita
conteudo_id: 15916
video_id: "6f66fd15-6ebf-46be-a739-a8751bb470b9"
temas: []
---

# Topic Exchange - Teoria

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Fanout exchange](../m05-exchange/f418-m05-a06-fanout-exchange.md) · [Topic Exchange - Prática](../m05-exchange/f418-m05-a08-topic-exchange-pratica.md) →

## Transcrição

**[00:00]** Será que daria para poder trabalhar com um fanout aqui? Vamos pensar. Aqui eu tenho três aplicações produtoras, isso é muito comum. Eu vou ter várias aplicações que vão produzindo as mensagens, os eventos, que vão sendo armazenados nas filas e as aplicações vão consumindo. Então, eu tenho o produtor de order, que é a ordem atualizada, a order pedido criado ou atualizado, ele publica na exchange, obviamente a gente aprendeu isso. Quando acontece um pagamento daquele pedido, também tem uma publicação para que outros interessados consigam pegar essa informação. E quando o pedido é enviado, essa informação também é publicada.

**[00:47]** Com a Exchange Fanout, se eu tiver essa Exchange aqui em todo esse contexto, e a ligação com as filas, o que vai acontecer? Todo mundo vai receber tudo, porque ela faz o que a gente chama de broadcasting, ela espalha todas as mensagens para todas as filas envolvidas. Daria para poder trabalhar dessa forma? Uma vez que eu tenho o JSON dizendo ali, essa mensagem aqui é o pedido criado ou não, o pedido pago, enfim, Essa mensagem aqui é o pedido criado ou não, o pedido pago, enfim. Cada uma dessas filas iria receber aquela mensagem ali e os consumidores iriam descartar as mensagens que não têm o interesse.

**[01:39]** Isso pode acontecer, na verdade, existem muitas empresas que trabalham dessa forma, acontecer, na verdade, existem muitas empresas que trabalham dessa forma exatamente porque não estão sabendo usar os tipos das exchanges de forma correta, eu já vi muita empresa dessa forma inclusive dúvidas tipo, eu estou recebendo muitas mensagens, ReptMQ que está demorando para processar o que eu faço? É quando você vai entender justamente a arquitetura disso está errada. Então, isso é muito importante. Então, o fanout daria, a gente pode descartar mensagens, mas você está desperdiçando o processamento. Porque você está pegando aqui mensagem na NFE, por exemplo, de order criada, você não está interessado nisso. Aí você vai ter que consumir essa mensagem, dar lá o egg para o RabbitMQ removê-la para chegar outras.

**[02:31]** Então, você está diminuindo o throughput das mensagens, o tanto de mensagens que você está processando, as mensagens que você precisa. Então, dá, dá, não tem nada de errado, mas você está desperdiçando recursos. Daria para a gente poder fazer com a Exchange Direct? Sim, também é possível. Vamos pensar. Na hora que eu for publicar aqui um order created, desde que é feito o bind dessa fila com a Directly com a OrderCreated. Então, vamos pensar assim, eu terei OrderCreated, Order, pode ter Updated também, mas eu vou concentrar somente no que a gente precisa, OrderPaid e OrderTiped.

**[03:23]** São esses três aqui. Se eu fizer o bind com as filas corretas, eu consigo por exemplo, aqui eu estou publicando com o order paid, aí essa fila aqui vai ter a routing key order paid com a exchange direct, é a mesma coisa aqui. Mas vamos pensar que na fila, por exemplo, de logs, you catch all, vai fazer com que a gente tenha que criar uma série de binds. Não há limites, não tem problema você ter uma fila com muitos binds.

**[04:10]** Mas a questão é que se surgirem novos eventos, aí você tem que ficar indo nas filas fazendo esses binds. E obviamente isso pode ser um trabalho manual que faz você não receber aquela mensagem interessada naquela fila vai também que a gente queira às vezes, sei lá se eu quero receber aqui na minha fila um order chipped um order, chiped, que poderia ser um econômico, um express, ou a mesma coisa, econômico.

**[05:01]** Se eu tivesse agora o interesse de receber apenas essas duas, vamos pensar que quem está publicando aqui, ele vai ter que fazer duas publicações, e não tem problema, mas ele vai ter que fazer a publicação numa routing key order in chipet para as filas continuarem a receber, e agora estou criando uma nova routing key. Então, isso vai ficando complexo de gerenciar, vai aumentando o número de routing keys, o número de bindings, e vai se tornando difícil fazer esse roteamento. Então a direct, ela suportaria melhor que a fanout, porque a fanout seria um desperdício de recursos, mas vai se tornando quando você tem esse ambiente complexo. Aí que vai entrar justamente a exchange do tópico ou topic.

**[05:53]** Pense no tópico como algo de um fórum. A gente está criando um tópico de RaptMQ, então eu quero ver ali tudo o que está relacionado com aquele tópico do ReptMQ, quero ver as filas, as exchanges, comunicação assíncrona, os padrões e tudo mais. Essa exchange ela é poderosa porque ela é flexível, ela permite que as routing keys sejam programadas com expressão regular, então se você organizar muito bem as suas routing keys, você consegue fazer um roteamento dinâmico, como se você estivesse criando, acho que isso aqui vai ficar muito claro, você não cria a sua rota do seu framework lá com, sei lá, barra, orders, id, aqui você não tem um parâmetro dinâmico, pode ser passado qualquer coisa, com esse exchange nós podemos criar esse tipo de coisa.

**[06:54]** Nós vamos entender como funciona isso na prática, mas primeiro eu quero que você entenda isso na teoria. Vamos puxar um pouquinho mais pra cá essas filas aqui, pra que a gente coloque a nossa exchange, a MQ topic também que existe por padrão lá no RabbitMQ. Então nós vamos fazer a ligação aqui do consumidor com cada uma das filas. E agora a ligação com as filas e as exchanges.

**[07:40]** E aqui vem a ligação do producer com a exchange vai ficar um pouco bagunçado exatamente porque a interface também não ajuda muito mas vamos pegar aqui o primeiro caso eu quero publicar aqui uma ordem criada e eu quero que ela venha aqui para logs.orders.query. Então, qual que vai ser o bind que eu posso passar aqui? Nós vamos criar um bind como se fosse um tipo de roteamento. Quando eu estou trabalhando com uma URL, normalmente a gente não usa o ponto ali para poder segmentar o nosso endereço, a não ser que a gente tenha um subdomínio.

**[08:35]** Mas a gente pode usar a mesma ideia desse subdomínio com a routing key. Então, aqui eu quero colocar orders.hashtag. Então, ficou ali, um pouquinho atrás aqui da linha, mas vamos lá. Aqui eu vou publicar, então, o meu evento de criação da ordem. Tem um id1, customer id, etc, etc, etc, etc. Então vai ser order.created, como se a gente estivesse criando um domínio. Eu vou publicar de um em um segundo.

**[09:22]** Eu cometi dois erros que eu tenho que corrigir aqui. Vamos passar tudo para o plural primeiro. Então aqui vai ser order created. Ainda não vai funcionar, porque aqui também tem que ser no singular. Tinha colocado o plural em um e o singular no outro. E o tipo da minha exchange está errado. Ela tem que ser do tipo topic. Então vamos editar aqui. Pronto. Então eu tenho aqui o meu tipo e aqui orders ainda. Vou publicar de um segundo. Vamos ver o que vai acontecer. Então essa fila já consegue pegar order created. O que significa esse order.hashtag?

**[10:10]** A gente está lidando com o conceito de expressão regular. Então, significa que qualquer coisa que começa com order. Ele vai pegar. Então, nós estamos criando algo como order.created, order.updated, order.cancelled, order.qualquer coisa, como se fosse uma rota. É uma rota que a gente está criando aqui. E ajuda a organizar todo esse fluxo, deixa muito claro o que está acontecendo. muito claro o que está acontecendo. Então ela só vai para essa fila. Então, ela só vai por essa fila. Agora, se eu chegar aqui na fila de NFE, aqui eu quero pegar order.paid. Apenas, né?

**[10:56]** Então, agora eu vou publicar aqui o meu evento lá de... Ah, tem a order1 com cliente de dev status pago. Então aqui será order.paid. Então a gente pode ver que o comportamento da topic incorpora o conceito da direct estendendo-o. Então vamos colocar aqui agora de um em 1 segundo e fazer o envio. Você está vendo que a fila de log ao orders agora está recebendo duas mensagens e o consumidor na verdade não está dando conta, né? Porque eu estou publicando de 1 em 1 segundo, não tem problema, ele vai consumir tudo aqui, mas a tendência é ter mais mensagens do que o consumidor, obviamente criando mais instâncias, ele ia resolver.

**[11:49]** Agora, aqui eu vou publicar a mesma coisa, id igual a 1, client id igual a 1, e o status é enviado. Então aqui será order.tiped. E aí vou começar a enviar. Então aqui para essa fila de e-mail Kiwi, eu quero pegar, posso colocar, o Kiwi, eu quero pegar posso colocar ou o que eu já vi de order.hashtag ou eu posso usar também o order.asterisco agora a gente vai ver que o e-mail vai começar a receber dos 3 aqui também em cima ela já está recebendo de 3, ela está chegando ali 85, qual a diferença do asterisco para o hashtag Aqui também em cima ela já está recebendo de 3, ela está chegando ali em 85.

**[12:49]** Qual a diferença do asterisco para o hashtag? É que com hashtag eu tenho que começar qualquer coisa que começa com ponto order. Já no asterisco eu tenho que ter obrigatoriamente qualquer coisa aqui depois. Mas isso não seria a mesma coisa? Vamos pensar que, na verdade, a gente não emite aqui um order tipped. Eu emito um order express aqui, ou econômico. Aí, agora, eu vou passar a enviar essa mensagem aqui com o bind que eu coloquei. Ele não vai conseguir pegar o order tipped express.

**[13:36]** Por quê? Ele vai analisar que eu tenho que ter exatamente uma palavra depois e não mais um ponto com outra, eu teria que colocar assim. Eu poderia trabalhar com esse modelo aqui agora recebendo as mensagens. Posso publicar dessa forma e aqui nos remete a algo bem bacana, porque como a gente vai fazendo essa segmentação, eu posso ter uma fila que é receber, eu poderia colocar assim, tipped com asterisco no começo e asterisco no final.

**[14:25]** Então tem que ter alguma coisa, começo e alguma coisa no final. Eu pego, às vezes, não só o evento de pedido, mas como de outras coisas também. Então ele permite flexibilizar a captura das mensagens, a cópia delas, sem que eu tenha que ficar fazendo binds, melhorando a arquitetura aqui da nossa comunicação. A gente já começa a ver como isso pode ser complexo. Olha que interessante que a gente pode fazer aqui. Eu quero pegar tudo, né? Então, imaginando que a gente usaria mais o nosso sistema ou somente amq topic, ou somente um exchange do tipo topic, eu posso colocar com hashtag. Então, ele pega tudo. Pega todos os eventos, independente se seja a order de outros que eu poderia acrescentar aqui, com que ele vai subindo rápido, o consumidor aqui não vai dar conta, não tem problema, ele vai consumindo conforme ele consegue.

**[15:24]** então não tem problema, ele vai consumindo conforme ele consegue. Então essa exchange aqui, ela permite um roteamento muito melhor do que as outras duas, exatamente por conta dessas duas, esses dois símbolos que permitem trabalhar com esse conceito de expressão regular.

---

← [Fanout exchange](../m05-exchange/f418-m05-a06-fanout-exchange.md) · [Topic Exchange - Prática](../m05-exchange/f418-m05-a08-topic-exchange-pratica.md) →
