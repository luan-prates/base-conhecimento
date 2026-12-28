---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 9
titulo: "Retry count e Dead Letter Exchange"
duracao: "12:27"
status: transcrita
conteudo_id: 15991
video_id: "ffcf7146-b014-4054-a2f7-9b5cd05d2951"
temas: []
---

# Retry count e Dead Letter Exchange

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Expiration e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a08-expiration-e-dead-letter-exchange.md) · [Dead Letter Exchange - Argumentos vs Policies](../m06-confiabilidade-e-persistencia/f418-m06-a10-dead-letter-exchange-argumentos-vs-policies.md) →

## Transcrição

**[00:00]** Depois de termos implementado o cenário com o expiration, que a mensagem volta para a fila principal, depois de ter ido para a dead letter, nós podemos... Na verdade, nós podemos não. Nós estamos caindo aqui no ciclo infinito, que é algo muito comum, que a mensagem nunca tem um fim. Porque se ela está com algum erro ali, e pode ser um erro reprocessável, mas alguma coisa da minha aplicação que eu tenho que resolver, ela fica dando voltas diminuindo o throughput de processamento, porque eu posso imaginar que é uma mensagem só, mas podem ser várias, quando você está lidando com milhares de mensagens, nós podemos ter milhares de mensagens sendo descartadas, vindo aqui para retry e voltando de novo.

**[00:48]** Então nós temos que ter um limite, temos que ter uma estratégia para colocar uma limitação em que a partir daí ela vai para a mensagem de auditoria de falhas. Nós já conversamos isso aqui, existem muitas formas de fazer essas estratégias de retry. Se eu quero algo mais complexo, a gente acaba indo para aquele cenário de várias filas. Quanto mais filas tivermos para poder fazer retry, eu tenho uma vazão muito maior, mas é muito mais complexo também. Depois, com as mudanças que vão acontecendo, de fazer alguma configuração errada, é de até se perder mensagem, perder mensagens nas filas.

**[01:35]** Então vamos fazer aqui o nosso retry. Vamos supor que depois de três retentativas, aí o consumidor vai acabar mandando a mensagem aqui para o fail queuing. Nós já vimos isso aqui nas aulas, que quando ela está passando aqui na retry queueing, que está se comportando como a deadlier queuing, a mensagem... Na verdade a fila está vazia. Na verdade a fila está vazia, dá para poder pegar, como é que ela fica pulando aqui de galho em galho, mas consegui pegar essa aqui. Ela já passou 12 vezes pela dead letter. Então tem aqui na parte de properties, tem headers, que são aqueles headers que nós já vimos. Então tem esse xdef, que em relação ao conceito de deadlier, tem o count, que é o número de cada vez que ela passa aqui, conta-se mais um. Então essa informação é acessível na mensagem como um todo, não interessa se a mensagem está aqui no retry queue ou se está aqui na fila principal.

**[02:49]** Então, o que nós vamos fazer no nosso exemplo aqui? Primeiro, se a mensagem é inválida de qualquer forma, nós já vimos aqui que é na publica, seja na fila de falha direto. Se aconteceu um erro, a gente tentou processar a mensagem, ela veio com conteúdo, mas não deu certo, e um erro não é processável também, então, publicar na fila de falha. Isso já está presente aqui também. Mas passou disso, então, eu quero avaliar agora se eu já tentei o número de vezes máximas determinadas para poder mandar para a fila de falha também. Então vamos colocar assim que o max retries é 3, pode ser qualquer número, um número totalmente aleatório. Então, nós conseguimos pegar aquele xdef pegando message properties ponto headers. Agora, o que eu tenho que me ligar aqui é esse headers aqui pode ser undefined, o bom de TypeScript é que ele me dá, ele tem esse message property headers ou undefined.

**[04:08]** E aí eu tenho aqui os headers, posso ter outros headers e tenho aqui o xdef. Então aqui eu vou colocar um optional chain com ponto xdef ou array, porque o xdef é um array. Nós podemos ver aqui na tipagem, isso tem que tomar muito cuidado. Está vendo? Eu posso ter vários dele. Então eu tento pegar headers, tento pegar ele aqui também, se caso for undefined, é um array vazio, de qualquer forma a gente vai ter um array aqui. Aí eu quero pegar o retry count, que vai ser o xdef na posição 0, count ou zero.

**[05:10]** Aqui também eu estou colocando optional chain, porque essa posição zero, se eu peguei aqui um array vazio, eu não tenho posição zero. Então ele me protege de causar um erro, de eu estar acessando alguma coisa de undefined. E aí coloco o ponto count, que é um número já. Ele já traz para mim um número ou vai ser zero. Então se o retry count for menor que o número de retentativas, beleza, ainda estou dentro. Então, o que eu vou fazer? Um NEC com RequeueFalse, que é essa terceira propriedade aqui, que é igual a RejectFalse.

**[05:56]** Aí é questão justamente de como você quer simbolizar o enviar para o DeadLayer. Você quer usá-la para o Reject para o dead layer. Você quer usar o reject ou o neck? Eu considero que o neck é conceitualmente melhor. Aí eu posso colocar um console.log depois, que seria retry count. E caso eu excedir o máximo, aí vem o cenário aqui de cima. Eu vou determinar a mensagem e enviar para a fila de falha. Então, crio aqui a minha nova mensagem e o erro recebido aqui pelo JavaScript pode ser qualquer coisa, mas eu estou escapando aqui com o TypeScript porque eu estou considerando que ele sempre vai vir um message, daí eu vou poder ficar fazendo verificações aqui, enfim, isso seria outra sear, mas aí eu coloco então o erro que aconteceu, o payload da mensagem para eu continuar tendo acesso aos dados dela, e publico na fila de falha, e aqui eu tenho que fazer o ACK, porque já excedeu, eu não posso fazer REJECT e nem NEC com RQ e FALSE, senão ela volta pra dead letter então pronto agora vamos fazer aqui a execução

**[07:37]** e como ela já tinha 12 tentativas ela já foi direto pra fila de falha. Então agora nós vamos ter aqui mais uma mensagem, duas mensagens. Vamos chegar aqui na Exchange e fazer a publicação mais uma vez usando o order. E aqui eu coloco 6. Vai dar para a gente poder ver porque o retry vai subindo. Ele vai demorar 5 segundos para voltar para a fil poder ver, porque o retry vai subindo, ele vai demorar 5 segundos para voltar para a fila original. Então retry 0, 1, 2... São as três tentativas. E aí nós vamos conseguir ver a mensagem aqui na fila de falha.

**[08:33]** Vamos pegar a última mensagem publicada. Na verdade tem quantas mensagens aqui? São três, né? Vou pegar as três mensagens disponíveis. As últimas duas. Colocou-se o erro ali, que é o erro que eu declarei aqui no tipo do JavaScript, Processing failed. Aqui nós temos a nossa trava, então não tem mais esse ciclo infinito. Então, que interessante essa questão. Então, para poder fechar essa parte, a gente viu que é apenas um conceito, um recurso do ReptMQ, que na verdade ele só está mudando o comportamento quando a mensagem é descartada, nós vimos motivos pelo qual ela é descartada, e aí ela vai sendo roteada pelas filas e pode fazer todo o arco que você necessitar.

**[09:40]** O que a gente tem que tirar de lição é que quanto mais throughput você quiser, mais você vai ter que liberar sua fila. Então, em cenários muito complexos de grandes empresas, nós vamos ter esse cenário progressivo aqui. Eu posso colocar cada dead letter com um tempo maior, de acordo com o meu contexto, e aqui quando ela vai processar de 30 em 30 segundos, 10 em 10 minutos, em uma hora, de 5 em 5 horas, nós podemos delimitar para cada um deles, pode ter um número também, mas pode ter 5 retentativas dentro ainda desse cenário ou para cada fila também nós podemos fazer 5 retentativas sem tempo enfim, dá para fazer todo o arco, mas se você tem esse cenário aqui você aumentou em muito o throughput, porque a sua fila que fica muito liberada.

**[10:53]** Então, quem vai ficar... Quando eu tenho essa dead letter, como está aqui, uma vai passando para a outra, que vai acontecer justamente isso aqui. E aí depois desse quarto iria para a fila de falha. Já nesse cenário aqui, nós não vamos mandar de volta a mensagem para a fila principal. Nós vamos ter consumidores plugados nessas filas aqui. Porque aqui eu vou ter uma DLX configurada para poder publicar na fila de cá, porque a dlx não tem como falar assim, olha, vai ali para dlx queue 2 e vai para queue.

**[11:57]** Claro que dá para usar exchange para isso, mas eu vou querer mandar essa mensagem para essa fila e não para a fila principal, justamente para não dar vazão para essa fila aqui. Então deixa ela sempre liberada. Então a configuração é ligando uma com a outra e tendo os consumidores plugados, vai negando, vai indo para a próxima, aí no final das contas vai para a fila de falha.

---

← [Expiration e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a08-expiration-e-dead-letter-exchange.md) · [Dead Letter Exchange - Argumentos vs Policies](../m06-confiabilidade-e-persistencia/f418-m06-a10-dead-letter-exchange-argumentos-vs-policies.md) →
