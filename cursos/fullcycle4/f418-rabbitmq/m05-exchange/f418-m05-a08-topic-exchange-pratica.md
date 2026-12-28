---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 8
titulo: "Topic Exchange - Prática"
duracao: "07:58"
status: transcrita
conteudo_id: 15917
video_id: "1ffb8233-fd3f-4528-810b-c422482bf6cd"
temas: []
---

# Topic Exchange - Prática

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Topic Exchange - Teoria](../m05-exchange/f418-m05-a07-topic-exchange-teoria.md) · [Topic Headers - Teoria](../m05-exchange/f418-m05-a09-topic-headers-teoria.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver o exemplo prático da Exchange Topic. Eu acabei deixando um readme.markdown para poder entender todo o processo, exatamente o que nós vimos na aula anterior de teoria. Nós vamos trabalhar com essas routing keys que está se fazendo analogia com eventos. Então, a order criada, a order paga e o envio do pedido, separado ainda mais sub-eventos, vamos dizer assim, o econômico e o express. E as filas que vão receber. Então, o log de a fila que vai pegar todas as orders usa o símbolo hash, que ele consegue pegar tudo que começa com order ponto. Já a fila de NFA só quer a order paga, então a routing key order.paid.

**[00:53]** Já o caso do e-mail, que nós falamos também na última aula, ele pode usar essa anotação aqui dos dois asteriscos, então caberia pegar esses dois tipos de eventos aqui também, mas aí poderia usar o próprio hash, mas vai que daqui a pouco eu tenha aqui mais um ponto, vou colocar aqui mais um ponto XPTO, aí seria um evento mais específico, talvez eu não queira pegar isso, então colocando o hashing iria pegar tudo isso. Então dessa forma aqui eu pego exatamente quando tem três partes, ou melhor, começa com o order e tem mais duas partes. Então também nós podemos ter esse entendimento. Aqui está o cenário para onde vai a mensagem para cada fila quando eu publico com a routing key e os arquivos específicos.

**[01:49]** Então tem o arquivo de publicação, e aí eu quero levantar aqui a bola para o exemplo que nós vimos na aula anterior, que seriam aplicações diferentes fazendo a publicação. Eu poderia ter arquivos diferentes aqui para publicar, mas isso não é necessário. A gente precisa entender a didática aqui do exemplo. Mas eu poderia ter ali a aplicação de pagamentos, a aplicação de order, a aplicação de shipping, todas publicando no Web Team Q para outras aplicações poderem consumir. Eu teria a aplicação de logs das orders, que faria alguma estatística, a aplicação de NFE. Aqui, trabalhando um pouco com o conceito de microserviços, a aplicação de envio de e-mails e uma aplicação que loga tudo, enfim. Vamos levantar todos os consumidores. Então, vou começar aqui pela ordem dos arquivos mesmo. Então, vou começar pelo cat all consumer ele vai criar a fila cat all queue. Ok.

**[02:56]** Depois a gente levanta para poder consumir, eu só quero que as mensagens cheguem lá. Então tem o e-mail consumer log all orders lá então tem um e mail consuma blog ao odours consuma ea nf é consuma pronto nós temos aqui todas as filas vamos olhar o b bind de cada uma, então o cat all ele tem aquele hashing com a mqtopic, que é a própria exchange topic que é recomendada para uso se você não quiser criar uma nova, como nós já falamos aqui durante o curso.

**[03:44]** Então, para e-mail, nós queremos pegar tudo que tem order.alguma coisa, porque a gente quer pegar os eventos existentes ali, todos cabem para poder enviar o e-mail. O login já quer pegar todos mesmo, porque aqui pode ter quantos pontos seguintes for, tudo que começa com o ponto order. E o consumer de NFE que quer pegar quando está pago. Então, essa aqui é a nossa configuração. Vamos fazer agora a execução do publisher, eu chamei assim o arquivo, ele vai publicar os eventos. Coloquei alguns eventos para serem publicados, atendente criação, pago e etc. Então vamos ver aqui como ficou. Olha que interessante. O catchall tem 4.

**[04:50]** O de log all orders também tem 4, porque se eu tivesse outros eventos que fossem publicados na MQTópica, aqui teria muito mais que o log all orders. Aqui bate. O e-mail que está pegando a order criada e apaga, então são dois, e aqui no NFE Consumer a order paga. A gente pode ver aqui. Então a gente já faz esse roteamento mais flexível. Como que se dá isso nas aplicações? Vamos começar aqui pelo cat all. É o mesmo que a gente já viu aqui durante o curso, então está aqui a nossa exchange, o nome da fila e a binding key.

**[05:41]** Então é só fazer o bind key, passando qual é a routing key. A gente pode até colocar aqui routing key ao invés de binding key, que não está errado também. E-mail consumer, vou mudar aqui também para routing key. Aí se passa também a dar a mesma história, a gente faz o consume também. Eu estou usando o eq manual, que as mensagens ali estão aguardando ser consumidas somente depois que fizer isso aqui, que ele vai de fato remover da fila. Então, ok, aqui também já é o order.hashtag e aqui routingKey.

**[06:30]** Prontinho. Então, basta fazer aqui o consumo de todas, né? Então, posso ter quatro consumidores executando. Já vi, eu ali alguns logs? Aí o outro é o de logs-awarders e por último o NFA consumer. O objetivo final é ter as filas zeradas aqui. O último foi o NFConsumer, que acabou demorando um pouquinho mais. Então pronto, todas as mensagens já foram consumidas.

**[07:18]** E aí nós temos esse resultado. Então essa aqui no momento é a Exchange que é mais flexível de todas. Muitas empresas acabam utilizando logo de cara a Topic por conta dessa flexibilidade, mas é aí que eu acho que tem que tomar cuidado, porque apesar dela trabalhar como uma Direct, você deve usar um cenário como esse quando você tem algo com conceito de tópico, você está lidando com um assunto que pode ter uma variedade de possibilidades que é justamente o que está acontecendo com essa ordem, aí sim cabe muito bem.

---

← [Topic Exchange - Teoria](../m05-exchange/f418-m05-a07-topic-exchange-teoria.md) · [Topic Headers - Teoria](../m05-exchange/f418-m05-a09-topic-headers-teoria.md) →
