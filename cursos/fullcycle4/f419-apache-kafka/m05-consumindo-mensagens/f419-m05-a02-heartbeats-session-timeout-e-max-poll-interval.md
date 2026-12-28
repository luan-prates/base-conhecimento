---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Consumindo mensagens"
aula: 2
titulo: "Heartbeats, Session Timeout e Max Poll Interval"
duracao: "05:49"
status: transcrita
conteudo_id: 17358
video_id: "518acf86-c25b-4229-9a4b-27685eb68300"
temas: []
---

# Heartbeats, Session Timeout e Max Poll Interval

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Consumindo mensagens](f419-m05-consumindo-mensagens.md)

← [Poll Loop](../m05-consumindo-mensagens/f419-m05-a01-poll-loop.md) · [Commit](../m05-consumindo-mensagens/f419-m05-a03-commit.md) →

## Transcrição

**[00:00]** Pessoal, é possível nós alterarmos o intervalo com o qual o consumidor envia os Heartbeats para o Kafka através da propriedade HeartbeatIntervalMilliseconds. Então, nós temos aqui essa propriedade que nós podemos setar, por exemplo, para 3.000, que é igual a 3 segundos, e esse daqui é o valor padrão. Então, sendo bem honesto, geralmente nós não alteramos esse intervalo, tá? 3 segundos aqui é um intervalo interessante para nós mantermos como HeartbeatInterval. Agora, o que é importante mesmo é esse session timeout em milissegundos. Significa o seguinte, olha. Depois de quanto tempo após o envio do último hotbit, o Kafka vai considerar esse consumidor ativo. O que significa isso? Significa que se nós não enviarmos o hotbit durante 10 segundos, o Kafka vai entender que esse consumidor aqui caiu, ele não está mais consumindo mensagens e ele vai fazer o rebalance. Então, essa daqui é a ideia. Geralmente, nós não colocamos um valor extremamente alto, tá? Porque se nós colocarmos um valor aqui muito alto e o nosso consumidor cair, nós vamos demorar muito tempo para fazer o rebalance e aí nós vamos deixar muita mensagem acumulada em algumas partições. Então, um valor interessante aqui nesse caso seria, por exemplo, 10 segundos. O valor padrão que ele coloca aqui, se eu não me engano, são 45, tá? 45 segundos, deixa eu dar uma olhada aqui sim. Então são 45 mil milissegundos ou 45 segundos. Bom, nós vamos entender isso na prática, tá? Vamos ver isso funcionando. Pra este exemplo, eu estou utilizando aqui o tópico Heartbeat Test, que eu já criei com duas partições, porque nós vamos subir dois consumidores.

**[01:33]** Eu já alterei aqui também o meu producer para utilizar esse mesmo tópico, e alterei aqui o linger para ele produzir mensagens a cada 500 milissegundos, já que eu estou produzindo aqui de forma síncrona. Então vamos lá, nós vamos subir aqui primeiro o nosso produtor. Vamos aguardar alguns instantes aqui até ele subir, beleza. Já está produzindo mensagens, agora nós precisamos subir o nosso consumidor. Como nós temos somente uma instância, esse consumidor aqui vai receber mensagens das duas partições. Então, tudo certo, nenhum problema. Agora nós vamos subir no segundo consumidor e agora o Kafka vai fazer o rebalance. Então, ele vai distribuir as partições. Então, agora ele entregou aqui a partição 1 para o primeiro consumidor e a partição 0 para o segundo consumidor. Observe que eles recebem mensagens de uma única partição.

**[02:24]** Agora, nós vamos interromper aqui esse último consumidor que nós subimos. Então, nós vamos parar. O primeiro consumidor continua recebendo somente mensagens da partição 1, porém, depois de 10 segundos, ele precisa começar a receber mensagens da partição 0. Vamos aguardar aqui alguns instantes e beleza. Deu os 10 milissegundos e nós podemos ver aqui várias mensagens da partição 0, que foram as mensagens acumuladas durante esse período de 10 segundos em que não havia consumidor para essa partição. Então, beleza, nós estamos aqui, já temos esse consumidor aqui recebendo mensagens dessas duas partições. Eu acho que ficou claro, né? Ficou claro aqui a ideia do session timeout em milissegundos. Porém, eu falei também na aula anterior que o Kafka, ele verifica se de fato as mensagens estão sendo consumidas, porque pode acontecer de nós termos um problema aqui no nosso poll loop, as mensagens não serem consumidas, ou seja, nós não chamarmos aqui o consume, mas termos aquela thread ainda disparando os heartbeats. Então, nós temos uma outra propriedade aqui, que é a propriedade maxPollIntervalInMilliseconds, onde nós vamos configurar aqui o máximo de tempo permitido para que o nosso consumidor chame o consume, o máximo intervalo de tempo entre uma chamada e outra. Bom, vamos colocar aqui também 10 mil milissegundos ou 10 segundos. Ou seja, nós não podemos passar mais de 10 segundos sem chamar esse consumo. Se nós tivermos um processamento aqui que demora mais de 10 segundos, nós vamos ter um problema, porque o Kafka vai desconectar esse consumidor, vai considerar esse consumidor aqui inativo. Então, esse valor aqui, geralmente, nós vamos colocar um valor que ele seja suficiente para realizar o processamento de uma mensagem.

**[04:06]** Bom, nós vamos simular aqui, então, o caso em que isso não acontece, tá? Deixa eu salvar aqui. Eu vou subir de novo o produtor, então vamos lá. Producer e eu vou subir aqui uma instância do consumidor somente com essa alteração e nada mais. Vamos lá, Consumer, ok. Vamos verificar aqui se ele vai consumir certinho. Beleza, está consumindo aqui sem nenhum problema. Agora eu vou fazer uma alteração. Eu vou colocar aqui, depois do consumo da primeira mensagem, nós vamos colocar um intervalo, tá? Um task delay de 20 segundos. Dessa forma, quando nós subirmos esse consumidor, nós vamos consumir a primeira mensagem, porém nós vamos esperar 20 segundos ociosos. Vai ultrapassar esses 10 segundos que nós definimos aqui. E mesmo que o nosso consumidor esteja enviando os heartbeats, o Kafka vai precisar fazer o rebalance. Nós veremos se isso vai acontecer na prática. Então eu vou subir aqui.

**[05:05]** Essa nova instância, ok? Observe que nós consumimos aqui uma mensagem, porém paramos, né? E o nosso primeiro consumidor aqui está somente recebendo mensagens da partição zero. Vamos aguardar alguns instantes. Recebemos uma mensagem aqui, um warning, falando que nós atingimos o máximo intervalo e agora aconteceu o rebalance e a partição 1 foi entregue novamente ao nosso primeiro consumidor. E nós tivemos aqui esse erro, porque quando ele fez o consumo novamente, depois dele esperar os 20 segundos e chamar o consumo de novo aqui, nós verificamos que esse consumidor já foi desconectado. Certo? Então, essas aqui eram as propriedades, as configurações sobre as quais eu gostaria de falar nesta aula.

---

← [Poll Loop](../m05-consumindo-mensagens/f419-m05-a01-poll-loop.md) · [Commit](../m05-consumindo-mensagens/f419-m05-a03-commit.md) →
