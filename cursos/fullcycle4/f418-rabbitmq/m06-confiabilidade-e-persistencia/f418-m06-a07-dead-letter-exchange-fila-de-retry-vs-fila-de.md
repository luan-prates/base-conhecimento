---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 7
titulo: "Dead Letter Exchange - Fila de retry vs fila de error"
duracao: "13:33"
status: transcrita
conteudo_id: 15989
video_id: "24f88ff4-a43e-4922-9d15-ffc162d47b30"
temas: []
---

# Dead Letter Exchange - Fila de retry vs fila de error

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Dead Letter Exchange - Primeiro exemplo](../m06-confiabilidade-e-persistencia/f418-m06-a06-dead-letter-exchange-primeiro-exemplo.md) · [Expiration e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a08-expiration-e-dead-letter-exchange.md) →

## Transcrição

**[00:00]** Agora que nós já fizemos o nosso primeiro exemplo com o Dead Letter Exchange ou Dead Letter Kiwi, vamos pensar um pouco mais nesse cenário de reprocessamento de mensagens. Como eu disse lá na aula teórica, é necessário ter um olhar mais amplo para esse recurso, porque não existe uma forma correta de implementá-lo. O objetivo, no final das contas, é livrar a fila principal de ficar com mensagens presas. Quanto mais essa fila ficar liberada, melhor vai ser para que mensagens que vão chegando sejam processadas pelo consumidor e as que estão com falha vão para outras filas, então eu tenho mais dinamismo ao processar essas mensagens.

**[00:50]** Num cenário mais simples, nós podemos ter o consumidor conectado diretamente com a DDR Queueing, recebendo aqui as mensagens, que seriam de dois tipos, mensagens não reprocessáveis, aquelas que chegam ali com o formato inválido, ou com os dados inválidos, e as reprocessáveis. Então, o consumidor, esse aqui, vai descartar a mensagem, ele está falando que o recue é falso, ela vai vir para cá. a mensagem, ela está falando que o recuee é falso, ela vai vir para cá. Então, se acontecer um erro aqui também, que é possível, nós podemos mandar de volta para a DLX e ela vem para cá.

**[01:42]** E aqui nós temos a mesma questão de ficar encalhado, mas com a DLX eu tenho o retry count, nós já vimos essa informação, eu tenho ali o número de retentativas e depois essa mensagem poderia ser descartada totalmente ou poderia ir para outra fila. Se for um erro não reprocessável, ela poderia ser descartada ou ir para outra fila. Então, a gente já está vendo aqui uma necessidade de que vai ter uma situação que mensagens que eu não consigo processar, qual providência que eu vou tomar no final das contas? Não estou conseguindo. Seria bom ter uma fila de auditoria, uma filha que depois eu vejo o que está acontecendo?

**[02:34]** Isso seria importante, né? Então, esse consumidor aqui, ele poderia, depois de retentar algumas vezes, Ele poderia, depois de retentar algumas vezes, ou de mensagens não processáveis recebidas, ele poderia colocar aqui um fail queue. Já manda para cá. Quando ele identificar, ah, tentei cinco vezes, não deu certo, então manda para cá. Recebeu uma mensagem não processável, um JSON invál certo, então manda para cá. Recebeu uma mensagem não reprocessável, um JSON inválido, já manda para cá. Depois fazemos ali a auditoria, que é reprocessamento de não reprocessáveis, não dá. Mas dessas reprocessáveis, depois daria para poder ir lendo dessa fila e processando novamente.

**[03:22]** lendo dessa fila e processando novamente. Enfim. Então, quando a gente olha aqui para essa dlx, na verdade, ela está mais para uma fila de retry, né? Ela está mais para uma fila de retry. Então, por isso que a gente não deve se apegar à questão do dead letter nos nomes da exchange em si ou da fila. Então, é bom colocar o nome para você poder identificar o contexto. Mas o nome em si, esse nome, ele é apenas um recurso do ReptMQ. Ele não muda em nada a fila e a Exchange em si. É você que está atribuindo um significado para ela. Então, nesse cenário que eu tenho uma fila de falhas, quando eu tentei não conseguir, ele poderia estar aqui presente também, nesse cenário que ainda nós não testamos, de voltar, na verdade eu não vou ter um consumidor aqui quando chegar nessa fila, podemos colocar uma expiração que é um delay de N segundos e aí ela vai voltar para cá e ela vai sendo processada, mais uma vez eu tenho try count para poder fazer essa análise agora quando eu receber uma mensagem que é do tipo

**[05:05]** não processável, tem sentido ela vir para cá? Porque aqui eu não tenho consumidor para poder descartar ela. Então agora o descarte ele fica a cargo desse consumidor aqui. Desse que já está com a fila principal. Ele já recebeu um não-reprocessável, ele não vai usar a deadlier. Ele já pode publicar na fila de falha. Então, aqui é uma abordagem diferente. Eu quero que você tenha essa visão de que todos esses cenários são possíveis. Aqui nesse retry com o consumidor, nós vamos ter, se mensagens ficarem muito tempo aqui, elas podem demorar para serem reprocessadas.

**[05:56]** Da mesma forma, nesse ciclo aqui, como eu tenho uma DLx, elas vão ter um certo encalho, elas vão ficar encalhadas um certo tempo também. Então, se eu quero sempre desafogar filas, eu posso ter várias filas de retry que acabaria sendo aquele cenário que nós temos aqui em cima. Então, na verdade, a gente pode mudar todo esse nome aqui para retry, fica bem melhor. Na verdade, a gente pode mudar todo esse nome aqui para retry, fica bem melhor. O recurso de deadlier é que permite esse descarte e ela vai pulando para a próxima fila. Só essa é a questão. Então, naquele exemplo que nós tínhamos mexido na aula anterior, vamos simular aquele cenário ali.

**[06:54]** aula anterior, vamos simular aquele cenário ali. Vou fazer aqui uma acessão de uma fila chamada de fail queueing. Ela não precisa de nenhum bind a princípio, mas pode ter um bind com alguma exchange. Então aqui nesse cenário que eu recebo uma mensagem que é NULL, que aí foi erro ali do canal, mas que é uma mensagem que pode vir vazia ou no estado inválido, eu quero representar justamente que você entenda esse conceito. Aqui eu não vou rejeitar com recue. Falso. Porque senão ela vai disparar a dead letter. Eu quero usar a dead letter. Ele ia querer usar para fazer retry no cenário em que eu tenho as duas filas. A fila de retry e a fila de falha. Então, se eu tiver a mensagem aqui...

**[07:51]** Então, se eu tiver a mensagem aqui, seria até bom fazer com um if, eu vou fazer um channel publish na fila de falha. Então aqui eu coloco... Na verdade, não preciso usar o publish, né? Eu só quero publicar diretamente ali na fila. Então eu coloco aqui fail queue. Pronto. E a mensagem... seria... content... message.content. seria content, message.content, que aqui eu tenho o buffer, né? Aí ele aqui não tem await.

**[08:37]** Aí aqui embaixo, então, vai ser essa linha, que é quando aconteceu um erro, que às vezes pode ter um erro aqui, pode acontecer um erro na minha aplicação, que é um erro não reprocessável também. Então, se aconteceu um erro não reprocessável, publicar na fila de falha. E aí, quando eu tenho uma publicação nessa fila, eu tenho que fazer alguma coisa com a mensagem, eu não posso esquecer disso. Então, primeiro eu publiquei lá, mandou para ela, beleza. Então, agora eu faço um lack na mensagem porque eu não posso fazer nem o lack nem o reject porque se eu fizer um recue e false pros dois, ele vai pra dead letter, então veja que eu estou fazendo um A que não é uma mensagem que eu não processei com sucesso.

**[09:52]** Isso é absolutamente normal, faria a mesma coisa aqui. Então, show de bola. Vamos fazer aqui agora o levantamento do consumidor. Então eu tenho aqui a DLX, que ainda a mensagem não voltou, mas vamos fazer aqui um purge dela para que eu não tenha nenhuma mensagem, fique limpo aqui. Tenha nenhuma mensagem, fique limpo aqui. Pronto. Então, agora eu venho aqui na Exchange Direct. Nós vamos publicar com a Routing Key Order. Posso colocar um vazio.

**[10:43]** Então, olha para onde ela veio aqui. Não tenho nada no meu payload. E aí, é claro, se eu estou fazendo uma publicação dessa aqui, eu não vou fazer uma publicação tão simples. Eu poderia colocar um JSON mais personalizado com um erro, porque nessa fila de falha, depois eu tenho que saber os motivos, o que aconteceu. Então, aqui seria interessante que a gente colocasse um erro, error received empty message pode ser e aí eu poderia ter um payload vazio aqui então tem a mesma nova mensagem e aqui eu converto ela para buffer uma nova mensagem e aqui eu converto ela para buffer. Só que aqui eu vou chamar de new message porque já tem a mensagem ali em cima e aqui eu passo ela para new message.

**[12:01]** Aqui continua a mensagem anterior. Pronto. Agora, se eu publicar um número maior que 5, ou seja, no caso 6, aí sim ela vai para deadLayer, que ela está vazia no momento. Então tem lá uma mensagem de falha, então vamos mais uma vez aqui na Exchange, Direct, Order, colocar um 6 aqui, pronto. Então vamos ver para onde que ela vai. Pronto, está aqui a dlx, eu tenho 6, e é a primeira vez que ela está passando ali na dlx.

**[12:53]** Ok, então ótimo. Então assim, a gente poderia fazer agora o processo de voltar a mensagem para a fila original, mas eu não vou fazer isso nessa aula. Eu tentaria processar de novo, negaria se desse falha, vem aqui para o retry, enfim. Aí depois de N retentativas, vem para a fila de falha. Então eu acho que a partir dessa aula agora, esclarece muito bem uma boa prática de como a gente configura todo esse ambiente.

---

← [Dead Letter Exchange - Primeiro exemplo](../m06-confiabilidade-e-persistencia/f418-m06-a06-dead-letter-exchange-primeiro-exemplo.md) · [Expiration e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a08-expiration-e-dead-letter-exchange.md) →
