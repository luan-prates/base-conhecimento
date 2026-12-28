---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 15
titulo: "Offset Auto Tracking - Pratica"
duracao: "17:05"
status: transcrita
conteudo_id: 16109
video_id: "5f29361c-370d-4a9d-a6fb-73cca785031d"
temas: []
---

# Offset Auto Tracking - Pratica

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Offset Tracking - Teoria](../m08-streams/f418-m08-a14-offset-tracking-teoria.md) · [Offset Manual Tracking - Pratica](../m08-streams/f418-m08-a16-offset-manual-tracking-pratica.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ter a primeira aula prática para fazer o rastreamento do offset, o rastreamento de onde que o consumidor quer começar a ler e a sua continuidade de leitura. Para isso é interessante publicar mais mensagens do que apenas uma, então acabei acrescentando mais um exemplo Java aqui que que se chama ProducerBatchApplication. A diferença para o Producer convencional, a gente vê aqui que o código é a mesma coisa, faz aqui a conexão, cria aqui o testString, que nós vamos ter a publicação de várias mensagens. Então nessa variável inteira, está aqui definido como 10, posso definir qualquer valor e esse int string, que não tem nada a ver com o string do ReptMq, é apenas uma classe do próprio Java, que é uma maneira mais moderna, vamos dizer assim, de fazer um for. Poderia justamente colocar apenas um for convencional, e se tem um tipo desse for no já. Então ele vai de zero até o número das mensagens, cria a mensagem com hello world mais o índice ali, só para a gente poder ver depois as mensagens que são consumidas, e aqui tem o envio delas para o WrappedMQ, é aquele mesmo código ali de mostrar se foi enviado com sucesso.

**[01:26]** E o countdown, e aqui como eu tenho o countdown let, eu posso passar qualquer valor, e aqui está sendo passado 10, quando ele chegar aqui embaixo, porque ele já vai processar isso aqui muito rapidamente, vai processar isso aqui muito rapidamente e já vem pra cá. Nós vimos que esse callback aqui vai ser assíncrono. Então ele fica ali os 10 segundos esperando, mas quando ele fizer o countdown chegando a 0 então ele libera o await então essa forma aqui serve pra poder publicar quantas mensagens forem necessárias, mas é interessante, porque ele vai ter que executar esse callback aqui 10 vezes.

**[02:12]** Então, que vai bater com a trava que nós colocamos. Então, vamos executar aqui esse código. Aí aqui na... Vou fazer o npm run dev, menos menos, npm class, vai ser igual a org.example.producer.batapplication. bat application ele vai publicar as 10 mensagens, então nós vamos ver aqui eu tinha excluído o string que eu tinha ali antes então nós temos aqui as 10 mensagens agora nós vamos montar o consumidor mas eu quero deixar aqui o producer fora porque senão a cada atualização no arquivo Java ele vai acabar gerando novas mensagens ali no ReptMQ. Então nós vamos lidar com o comportamento nessa aula interessante, que isso é provido pela biblioteca. Nem toda biblioteca provê esse comportamento. As bibliotecas mantidas pela própria equipe do ReptMQ normalmente provê esse comportamento de autotracking, que é o autorrastreamento do offset, ou seja, ela vai identificar o consumidor, ver lá no ReptMQ se tem algum offset já armazenado de onde ele parou de ler, então ela continua provendo para o consumidor a leitura de onde ele parou. Nós temos a primeira consulta e o armazenamento ao longo que você vai consumindo. Na verdade, ela acaba abstraindo

**[03:56]** toda essa complexidade. Em outras bibliotecas, você vai ter que implementar isso manualmente, mas também essa implementação manual até ajuda a fazer um entendimento melhor de como isso funciona, apesar que a gente já viu, nós já discutimos sobre isso na aula anterior. Então, eu vou pegar aqui o consumidor, vou duplicá-lo e vou chamá-lo de Consumer Auto Tracking. Vou colocando todos os exemplos aqui nessa pasta, porque fica mais fácil para poder rodar. Aqui também eu tenho que mudar. Pronto. Vou deixar somente ele aberto aqui. É o mesmo código do outro consumidor, da primeira aula de Consum, e esse comportamento de AutoTracking.

**[05:10]** Ele vai mostrar o consumo das 10 mensagens. Então, consumiu as 10 mensagens. E aqui em String Connector, nós vamos ver o Locator, que é o environment conectado, e aqui o consumidor. Então, ele tem ali o consumo das 10 mensagens. Toda vez que eu reiniciar esse consumidor, ele vai voltar a consumir as 10 mensagens, mesmo com esse auto-rastreamento ativado. Porque se eu quiser armazenar o offset no ReptMQ, nós falamos sobre isso, é necessário ter o nome do consumidor. Então, logo aqui depois do string, eu vou colocar o name, vou colocar test-consumer-auto-tracking.

**[06:04]** Vou colocar teste consumer auto tracking. Então, ele reiniciou aqui e vai consumir todas as mensagens. Agora, veja só que aqui em consumer, nós temos agora em properties o name com o nome do consumidor e ele consumiu as duas mensagens, é um novo consumidor. Mas agora nós temos a décima primeira mensagem armazenada no stream, que é exatamente aquela mensagem verdinha que nós tínhamos falado lá atrás. Essa mensagem aqui. lá atrás. Essa mensagem aqui. É a posição daquele offset.

**[06:53]** Então, eu fiz um store do offset. Então, agora, quando eu subtrair esse consumidor e iniciá-lo novamente, como esse comportamento está ativo, a primeira coisa que ele vai fazer é o carry do offset, se não existir. Aí ele vai considerar o que nós colocamos aqui como a especificação dele, que é o first, ele vai pegar lá o primeiro bloco. E à medida que as mensagens vão sendo consumidas, ele vai lá e faz esse store. Então, olha só, eu tenho aqui o meu consumidor novamente plugado. Vamos fazer a publicação das mensagens.

**[07:51]** Então aqui, producer bat application. A gente vai ver aqui que vai consumir as últimas mensagens. O que importa é o offset. Aqui tem mensagem 0, 1, 2, porque nós estamos sempre começando do zero ali com o Hello World. Mas olha só os offsets. Mas qual que é o offset antigo aqui? Qual foi o último que eu consumi? Foi o 9. Mas aí ele pulou para o 11. Então significa que o offset 10 não foi enviado, que representa justamente esse armazenamento ali do consumidor. Então nós temos essas lacunas. Imagina que eu tenho vários consumidores utilizando o stream do ReptMQ para poder armazenar o seu posicionamento, nós podemos ter lacunas bem grandes.

**[08:43]** podemos ter lacunas bem grandes. Às vezes estou no offset 100, aí veio para mim o 120. Isso não tem problema nenhum, isso já é um comportamento esperado. Vamos voltar aqui agora e ver no consumidor, aqui nessa parte de métricas, eventualmente não temos a informação correta, porque quando a gente olha aqui, eu estou no offset 20, e provavelmente nós vamos ter 22 mensagens, porque temos duas mensagens que é armazenamento do offset lido pelo consumidor. Então, aqui ele está dizendo, vamos agora ver aqui essas informações.

**[09:32]** Eu tenho 10 mensagens consumidas nesse momento, porque o meu consumidor, apesar dele já ter armazenado lá a informação, ele voltou a consumir agora, então foram as últimas 10 mensagens. Ele está no offset 11, apesar que nós estamos no offset 20. À medida que novas mensagens vão chegando, essas informações vão sendo ajustadas e também em novas versões do OptimQ isso aqui vai sendo melhorado também. Já o offset lag é exatamente qual é o último offset que tem aqui no stream, menos o último que foi despachado para o consumidor.

**[10:23]** Vamos acrescentar essa informação. Offset lag é a diferença do último offset é a diferença do último offset armazenado e o offset do consumidor. Acho que fica melhor assim. Então na conta dele aqui, nós podemos ver que ele está...

**[11:12]** Aí está vendo que agora já fez uma mudança porque não é exatamente instantâneo. Então eu tenho que pegar exatamente qual o offset do stream e diminuir pelo qual o consumidor está. Então esse lag serve como uma referência para saber quantos ainda nós temos a consumir, mas ele tende a ficar sempre maior que zero, uma vez que nós temos essas mensagens que são armazenamento dos offsets dos consumidores, que nós não vamos consumir. O ReptimeQ acaba fazendo essa filtragem. Essas informações aqui, inclusive, que estão no painel, não são de responsabilidade da UI. Tem o comando que pode ser executado dentro do container do ReptimeQ,, o próprio Raptime Queue, que é o Raptime Queue Stream, que você consegue pegar essas informações. Então a UI só está mostrando.

**[12:15]** Se você deixar aqui parado, ele vai atualizando também. Esse comportamento de AutoOffset é legal justamente para que a gente não tenha que fazer nenhum controle. Eu só queria que o consumidor me preocupe de onde ele vai começar. Foi do zero. Eu poderia colocar aqui o next se eu quisesse que apenas novas mensagens publicadas fossem consumidas a partir de novas mensagens. fossem consumidas a partir de novas mensagens. Mas aqui a cada consumo, que nós já vimos lá atrás, tem o channel.eq, não preciso fazer, é a biblioteca que está fazendo isso. Se eu quiser expor de forma explícita esse autotracking, depois aqui do nome nós podemos colocá-lo, mas ele é o default.

**[13:07]** Então, tem o AutoTrackingStrategy. Aí depois tem que passar aqui Builder. Aí ficaria exatamente dessa forma, especificando, deixando tudo explícito. Mas esse AutoTracking, ele tem duas formas de fazer o Store do offset lá no ReptMQ. Por número de mensagens consumidas e por um timeout. Por padrão, quando você consome 10 mil mensagens, ele vai lá e faz o offset. Caso contrário, ele vai por tempo, que é 5 segundos.

**[13:56]** Então é por tempo ou por número de mensagens. Você pode mudar isso aqui, Você pode mudar isso aqui, colocando o message, count before storage, que é o padrão 10 mil, se você quiser colocar um valor maior ou menor, vamos por 5 mil, ou 100 mensagens, pronto. E aí tem o flush interval, que pode ser passado com duration of seconds, só não pode ser menor que 1 aqui, tá? Tem que ser pelo menos 1, porque senão ele vai lançar um erro. A ideia aqui é justamente não afogar o string para que a gente tenha esse auto-traumput, não ficar fazendo esse armazenamento toda hora.

**[14:44]** Então, vamos supor que você queira fazer armazenamento de 10 em 10 segundos. Beleza, esse duration é a classe do próprio Java. Enfim, então, não preciso fazer... Nós temos a forma manual de fazer todo esse controle, mas o auto-tracking vai servir a maioria das situações. E aí que nós temos que entender como funciona em cada biblioteca. Eu consigo fazer esse controle aqui de AutoTracking, mas vai acabar sendo manual, porque vai ter leads que não têm esse controle. Aí vamos pensar no algoritmo. Primeira coisa, você vai montar lá a estrutura, carry do offset. Essa carry do offset pode retornar a posição atual, você vai usar ela. Caso o contrário retorne um erro, nós podemos começar do first, se for esse caso, ou do next.

**[15:55]** Então, uma vez que você fez isso, pega o valor e vai ter lá uma parte de criar o consumidor com as opções de offset. consumidor com as opções de offset. Então você passa ali o offset processado e aí vai ter o seu handler ali. E aí para criar essa lógica aqui, aí tem que programar um pouco mais, porque você vai ter que ter um contador de mensagens, ou até mesmo esse plush interval aqui, ele vai ficar vendo ali um intervalo. A gente pode olhar na atividade do consumer também. Enfim, as libs ali de Node.js e Python você vai ter que programar um pouco mais.

**[16:43]** Isso aqui é só um algoritmo para outras bibliotecas. Estou de bola. Então, terminamos aqui o nosso comportamento. Vamos agora para o manual tracking.

---

← [Offset Tracking - Teoria](../m08-streams/f418-m08-a14-offset-tracking-teoria.md) · [Offset Manual Tracking - Pratica](../m08-streams/f418-m08-a16-offset-manual-tracking-pratica.md) →
