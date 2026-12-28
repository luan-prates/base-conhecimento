---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 2
titulo: "Direct Exchange"
duracao: "12:41"
status: transcrita
conteudo_id: 15911
video_id: "741efa3b-ddf3-4edd-94ed-9b27e6678d3f"
temas: []
---

# Direct Exchange

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Introdução as exchanges](../m05-exchange/f418-m05-a01-introducao-as-exchanges.md) · [Asserção de exchanges](../m05-exchange/f418-m05-a03-assercao-de-exchanges.md) →

## Transcrição

**[00:00]** Vamos começar pela exchange mais simples de todas, mais direta, que é a Direct. O nome não é à toa, porque é a exchange mais simples de se utilizar. E já temos aqui a MQDirect como padrão que pode ser utilizada. Eu quero mostrar como funciona cada exchange utilizando esse Reptime Queue Simulator, porque vai ser bem legal ver a arquitetura desse funcionamento para depois vermos a implementação. Então, imaginando que eu tenho uma aplicação de pedidos, pode ser um e-commerce da vida, e aí vai ter lá o produtor de order do pedido que foi feito. E aí eu teria uma fila de nota fiscal eletrônica, preciso fazer todas as declarações, então NFE Kiwi com seu devido consumidor ou consumidores. Então NFE Consumer 1.

**[00:59]** Nós vimos que é possível publicar diretamente na fila, mas aí que está a questão também. Eu vou querer publicar diretamente na fila, sendo que daqui a pouco outras filas podem estar interessadas quando um pedido é criado, aí eu não preciso ficar acoplado, meu producer não precisa conhecer as filas. Ele só publica na Exchange. Então está aí uma outra vantagem da Exchange. Então, eu teria aqui a MQDirect ou qualquer outra que seja Direct. Nós temos aqui os três tipos principais. Essa aqui eu vou excluir. Vou puxar um pouquinho para cá. E essa aqui eu puxo para cá. e essa aqui eu puxo para cá.

**[01:47]** Então a primeira coisa a se definir é como que esse... Vamos fazer a ligação, na verdade, aqui antes do consumidor com a fila. Agora, como que a fila se relaciona com essa exchange? Porque quando a gente fizer a ligação, vai ter que ter aqui uma binding key, na verdade, que é a routing key. Vamos supor que eu queira definir order created. O que pode ser aqui? Pode ser qualquer coisa que você quiser, pode usar traço em vez de ponto, pode ser um nome maior, mas é como se fosse um nome de rota. Pode usar barra. É uma forma que a Exchange vai saber para rotear a mensagem para cá. Então, vamos ligar essa Exchange com o produtor. E aqui eu vou publicar a mensagem.

**[02:38]** Vamos supor que tenha lá o JSON, que não é um JSON válido, que eu não estou colocando aspas nem nada, mas o payload da mensagem vai lá a order que eu acabei de criar, aí teria lá o status de pago então aqui tem que ser order created para ela poder chegar lá na minha fila aí eu posso colocar aqui o tempo para ele poder fazer essa publicação então olha só a bolinha ela chegou lá no meu consumer. Vamos colocar um segundo. De um em um segundo ele vai ficar mandando as mensagens para cá. em key de publicação, bate com a da Exchange ligada com a fila que nós chamamos de binding.

**[03:26]** Nós falamos isso lá atrás. Aqui embaixo ele vai mostrando todas as mensagens que estão sendo enviadas. Então é bem direto. Se eu tiver uma fila que necessita, vou colocar aqui uma fila XPTO, fila XPTO, que ela também pode ter aqui um bind com Exchange Direct, mas esse bind aqui ela quer pegar apenas as orders que estão atualizadas. Ela vai receber aqui essa mensagem? Ela vai receber aqui essa mensagem? Não. Eu posso pegar esse produtor aqui, ou um novo, vou pegar esse aqui.

**[04:16]** Se eu mudar aqui para order updated, o que vai acontecer? Eu vou fazer um send. Vou colocar aqui um segundo. Agora as mensagens que tem essa nova routing key só são roteadas para cá, e obviamente eu tenho nove mensagens acumuladas e não tenho o consumer, que está esperando que eu coloque um consumer para poder consumir essas mensagens. Essa interface aqui é bem legal. Então ela funciona assim. Se a mensagem publicada tiver a mesma routing key que é feito bind entre exchange e fila, ela vai chegar lá. Ah, e se eu tiver uma outra fila que tem um bind order created também.

**[05:07]** Será que a mensagem vai ser duplicada? Vamos colocar aqui xpto1. Fazer o bind. Daqui para cá. Então aqui também eu coloco order created. Vejo que a mensagem não chega aqui, mas vamos mudar aqui para order created de um em um segundo. Olha só o que acontece. A mensagem é duplicada para as duas filas. Então se eu tiver mil filas com order created, as mil filas vão receber essa mesma mensagem. É simples assim. Agora vamos para o código. Neste exemplo 08 direct exchange, tem esse arquivo directexchange.ts, nós temos um exemplo aqui de como fazer a publicação utilizando uma exchange do tipo direct.

**[06:07]** Vamos pensar agora em um caso um pouco mais real. Nós teríamos um uso do RabbitMQ para poder transmitir dados de um lado para o outro. Podemos trabalhar com eventos, que são fatos no passado que ocorreram no sistema. milhares de fatos no passado que ocorreram no sistema, milhares de fatos ocorrem o tempo inteiro, então eu teria essa order criada ou atualizada, ou enfim, outras coisas, seriam os eventos, sempre quando eu estou falando atualizada ou criada, sempre no passado. Então eu publico isso para que outras aplicações interessadas possam fazer as suas tarefas. Então aqui eu tenho a conexão com o Raptime Queue, abro o canal da mesma forma, a Exchange que eu vou utilizar é a padrão lá do Raptime Queue, e aqui eu tenho três eventos para serem publicados. Aí nesse for de zero até o total de eventos, eu quero pegar a ordem específica, a routing key.

**[07:09]** Pode ser o próprio dado do evento, às vezes eu posso programar a minha aplicação para que ela tenha ali o evento que ocorreu, fica claro o que esse dado representa. E o nome do evento pode ser a própria routing key, isso é muito comum nas aplicações. Então tem a mensagem convertida para streamGiFi então ao invés de usar o sendToKey, usamos o publish que já foi usado aqui no curso, passando a exchangeMkDirect a routing key que vai ser orderCreated ou orderUpdated com o dado no próprio JSON e o buffer com a mensagem e ainda se for necessário passar Correlation ID, Reply To, essas outras informações, essas informações podem ser repassadas aqui nesse quarto argumento. Depois de um tempo vai ser fechada aqui a conexão e fecha o processo como nós já estávamos fazendo antes, então ele vai lá e faz aqui a chamada dessa função.

**[08:12]** Se nós fizermos essa chamada, isso é importante de entender nesse momento agora, eu não criei o bind nem as filas. Ele vai fazer a publicação, não vai dar nenhum erro. Eu tenho aqui o meu ReptMq com filas antigas, mas não vai acontecer nada. Então o ReptMQ não se importa de perder filas. Depois a gente vai falar sobre confirmações e outras questões. Então eu vou ter que configurar aqui, vamos lá, uma fila. Vamos criar por aqui a fila lá do NFE, colocar NFE Kiwi e vou criar também vai que tem uma fila de logs, que eu quero armazenar os logs disso tudo aqui, então logs Kiwi beleza, agora em NFE Kiwi eu vou fazer o meu bind, eu posso fazer o bind tanto pela exchange ou pela fila, então, seleciono a fila, NFQ e aqui está o bind. Então, amq direct. Esse amq está sempre, até não comentei, é do amqp que nós estamos trabalhando aqui o tempo inteiro. Então, aqui vem order created, fiz o bind.

**[09:27]** Agora, vamos pensar aqui nessa fila de logs. Na verdade, eu não quero só receber o order created, eu quero receber ele sim também. Então na verdade aqui é a exchange com order created mas eu quero receber também o order updated, então não tem limite para quantos bindings eu tenho não tenho somente um, posso ter vários quando eu olho aqui pra tabelinha agora eu vou ter dois bindings cadê a parte de bindings vários. Quando eu olho aqui pra tabelinha, agora eu vou ter dois bindings. Cadê a parte de bindings? Tem um terceiro bind, a gente tá vendo aqui, né? Depois nós vamos falar sobre esse cara, mas eu tenho dois bindings. Então agora, quando eu rodar novamente o meu programa, nós vamos ter algo interessante.

**[10:30]** Por quê? A parte aqui de Kiwi, na verdade vamos fazer um purge para poder tirar tudo que tem nas filas. Eu vou tirar essa fila aqui de Work Kiwi. Essa de RPC que já foi utilizada. E essa aqui também. Na verdade essa aqui é exclusiva, depois eu tenho que retirar porque tem algum processo rodando. Aí aqui eu vou fazer o purge. Aí tem que ficar zerado nas duas. Pronto. Então aqui vou matar o meu processo e vou rodar novamente. Ok.

**[11:20]** Pronto. Então aqui na NFEQ eu tenho duas mensagens, eu posso colocar aqui o getMessages para poder pegar as últimas duas. Então são as duas com orderCreated, a primeira e a terceira das três que eu coloquei aqui, a primeira e a terceira. E essa outra não veio. Já na fila de logs, ela pegou as três mensagens. Então eu posso fazer getMessage com três, eu tenho a primeira orderCreated, orderUpdated e orderCreated de novo. Mas aí nós já vemos aqui algo que é complicado, porque se essa fila for de logs de forma geral e ela tiver necessidade de outros agentes, produtos, clientes e etc, vai logar tudo, então vou começar a fazer um tanto de bindings, pode ficar um pouco difícil controlar, às vezes eu estou perdendo algum dado que deveria vir para ela. Aí entra outros tipos de exchanges. Mas é assim que funciona o trabalho com exchange do tipo direct.

**[12:31]** Foi bom também que nós vimos aqui um pouco de como fazer essa manipulação e criar o bind pela própria interface, apesar que a gente já tinha feito isso antes.

---

← [Introdução as exchanges](../m05-exchange/f418-m05-a01-introducao-as-exchanges.md) · [Asserção de exchanges](../m05-exchange/f418-m05-a03-assercao-de-exchanges.md) →
