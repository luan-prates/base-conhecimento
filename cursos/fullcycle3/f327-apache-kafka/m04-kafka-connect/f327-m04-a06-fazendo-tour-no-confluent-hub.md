---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 6
titulo: "Fazendo tour no Confluent Hub"
duracao: "05:52"
status: transcrita
conteudo_id: 7217
video_id: "8067909c-f3cb-46d2-b2ec-b0e4a9f8da74"
temas: []
---

# Fazendo tour no Confluent Hub

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Kafka Connect](f327-m04-kafka-connect.md)

← [Converters e Dead Letter Queue](../m04-kafka-connect/f327-m04-a05-converters-e-dead-letter-queue.md) · [Inicializando serviços](../m04-kafka-connect/f327-m04-a07-inicializando-servicos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a nossa saga para a gente conseguir trabalhar aqui com o Kafka e o Kafka Connect, legal? Mas antes de a gente já sair colocando a mão na massa, eu queria mostrar algumas coisas aqui pra vocês, tá? E uma dessas coisas é algo que a gente chama de Confluent Hub, tá? O que é o Hub da Confluent? O Hub da Confluent, basicamente, é um local, né? É como se fosse um repositório onde você pode buscar tipos de plugins que você consegue trabalhar com o Kafka Connect. Então, quais são esses tipos de plugin, meu povo? A gente tem Sync, que é um lugar onde a gente vai jogar os dados, mandar os dados. A gente tem Source, que é de onde a gente vai pegar os dados para gravar no Kafka. A gente tem Transform, e eu já vou falar um pouco mais sobre esses caras pra vocês. E também a gente tem Converter, tá? Então, o que acontece?

**[01:03]** Existe muita, mas muita coisa mesmo quando você vai trabalhar com esses caras, né? Já tem conector para tudo quanto é coisa. Então, olha só que eu vou colocar aqui, marcar tanto Sync quanto Source, você vai perceber que nesse caso a gente tem 190 conectores e você pode, inclusive, submeter um plugin, né? E o mais bacana aqui é que ele consegue marcar e mostrar aqui pra você se esse plugin é oficial, se a Confluent está suportando esse cara, se tem algum partner suportando esse camarada, ou se esse cara foi feito com uma pessoa, sei lá, aleatória e joga essa informação. Então, se você olhar aqui, eu tenho plugin para Google Functions, Data Jam, Google PubSub, tem muita informação mesmo, Azure, JDBC, Amazon Kinesis, Amazon S3 Sync, eu posso pegar os dados e jogar para o S3, para o Redshift, cara, tem muita coisa, mas eu vou, ó, Elasticsearch Sync Connector, esse conector é muito útil porque você pode pegar dados de um lugar e jogar para o Elasticsearch, aqui, Salesforce, esse conector funciona tanto como o Source como o Sync, cara, tem muita coisa aqui, e algo que é muito comum você buscar é, por exemplo, uma SQL, banco de dados, de forma geral, e você vai perceber que tem esse cara que é chamado de Debian, esse cara aqui é um dos caras mais utilizados do mercado hoje em dia, quando

**[02:43]** você está trabalhando com o Kafka Connect, por quê? Porque ele suporta uma grande variedade de bancos de dados, inclusive a gente vai utilizar esse cara aqui, tá? Então, olha só que interessante quando a gente está falando aqui do Debian, deixa eu colocar aqui, eu vou até colar esse cara aqui, ó, aqui no Google, Debian Connector for MySQL, mas eu vou colocar aqui no próprio site aqui do Debian, depois você acessa, tá? É Debian.io, e esse cara aqui, ele fala que o Debian é um set de serviços para conseguir capturar mudanças em bancos de dados e ele é feito em cima, baseado no Kafka, então ele tem conectores para MySQL, Mongo, Postgres, Oracle, SQL Service, DB2, Cassandra e Vitas, tá? Então esses caras aqui, ele consegue trabalhar e ele consegue trabalhar com diversos tipos de serialização e tudo mais, então é bem bacana, a gente vai utilizar esse cara aqui, inclusive, para trabalhar com MySQL, tá? A gente vai utilizar, a gente vai fazer uma brincadeira aqui com MySQL, aqui ele dá todas as formas de como que você vai trabalhar, tá? A gente vai utilizar o Docker como confluente a Control Center, então fica até mais fácil para a gente trabalhar, mas de forma geral, cada conector e etc, é um Java, um ponto class do Java ou um ponto jar, que você vai poder trabalhar, legal?

**[04:19]** Então, pessoal, saiba que aqui é o local onde a gente vai trabalhar, então a gente tem aqui o Debian MySQL, eu vou colocar aqui MongoDB Connector, esse cara aqui é o MongoDB, ele funciona tanto com o Source, quanto com o Sync, esse cara é bem bacana aqui para você trabalhar e esse conector aqui, ele é suportado pela própria MongoDB, tá? E eu tenho, quando eu coloco o Mongo também aqui, eu tenho o Source do Debian também, aqui para a gente trabalhar com o Mongo, tá? Normalmente com o Mongo eu utilizo o que é suportado pela própria Mongo, tá? E é tudo num conector só e tudo mais, mas eu queria é fazer rapidamente esse tour aqui, somente para você saber que existem diversos conectores, aqui você consegue pegar os conectores e eu vou mostrar também para você como é que você faz esse processo de instalação, principalmente se você estiver utilizando a Confluent, ele tem um client da Confluent que você faz a instalação, ou caso você não queira fazer isso, você pode baixar o conector, entrar, sei lá, via SSH no server, descompactar o conector e na hora que você for subir o Kafka Connect, você apontar o caminho desse conector para ele já reconhecer, legal?

**[05:46]** Então basicamente é isso meu povo, vamos que vamos, porque a gente vai começar a colocar a mão na massa agora.

---

← [Converters e Dead Letter Queue](../m04-kafka-connect/f327-m04-a05-converters-e-dead-letter-queue.md) · [Inicializando serviços](../m04-kafka-connect/f327-m04-a07-inicializando-servicos.md) →
