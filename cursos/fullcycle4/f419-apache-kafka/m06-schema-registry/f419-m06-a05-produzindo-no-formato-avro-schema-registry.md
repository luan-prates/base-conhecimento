---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Schema Registry"
aula: 5
titulo: "Produzindo no formato Avro + Schema Registry"
duracao: "07:04"
status: transcrita
conteudo_id: 17500
video_id: "f22beb78-2f67-4173-bd20-1450637c2b33"
temas: []
---

# Produzindo no formato Avro + Schema Registry

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Schema Registry](f419-m06-schema-registry.md)

← [AvroGen](../m06-schema-registry/f419-m06-a04-avrogen.md) · [Consumindo mensagens Avro + Schema Registry](../m06-schema-registry/f419-m06-a06-consumindo-mensagens-avro-schema-registry.md) →

## Transcrição

**[00:00]** Nós iremos agora finalmente produzir mensagens no formato Avro. Para isso, nós precisamos alterar primeiro o nosso Docker Compose. Agora nós precisamos subir aqui o Schema Registry, então não precisa se preocupar, basta você dar uma olhada lá no nosso repositório, no repositório dos exemplos, e copiar Stocker Compose. Basicamente, nós estamos expondo a porta 8081, apontamos aqui o Schema Registry para o Kafka, para os brokers do Kafka, especificamos que o tipo de comunicação é em plaintext, E isso porque nós precisamos nos conectar ao Kafka para armazenar os esquemas. Os esquemas que o Schema Registry gerencia estão armazenados no próprio Kafka, e nós damos o nome aqui para esse tópico de underline esquemas. Além disso, nós iremos aqui alterar o cafbet.ui para apontar para o Schema Registry na porta 8081, E nós colocamos um depends on aqui também no esquema registro, certo? Dessa forma, nós conseguimos visualizar as mensagens lá na nossa UI, porque a UI vai conseguir fazer a desterilização a partir do esquema correto da mensagem. Bom, agora nós iremos de fato para o nosso produtor, nós temos aqui a classe programa, já temos o nosso...

**[01:17]** o nosso WriterSchema, que é o nome aqui dessa classe gerada. Nós demos o nome para a classe mesmo de OrderCreated, mas ele é um WriterSchema que nós utilizamos para produzir as mensagens. Bom, a primeira coisa é nós configurarmos o SchemaRegistry. Então, nós iremos aqui... Além de nós termos um ProducerConfig, nós teremos agora um SchemaRegistryConfig, onde nós basicamente passamos aqui a URL Deixa eu importar aqui esse carinha. Ah, e eu esqueci de dizer, nós precisamos também de adicionar um novo package. Aqui em .NET é o Confluent Schema Registry Serds de serialização e deserialização Avro. Então, procure também esse package aqui para trabalhar com o Schema Registry utilizando Avro para a sua linguagem. A versão que eu estou utilizando é 2.6.1. Então, é por isso que nós conseguimos importar essa classe Schema Registry Config.

**[02:15]** Além da URL, existem muitas outras configurações, porém mais relacionadas à autenticação, que não é aqui o foco desse curso. Bom, depois nós criamos uma instância de Cached Schema Registry Client. Isso para garantir que nós não precisamos nos comunicar com o Schema Registry para cada mensagem produzida, tá? Então ele armazena em cache Aquele registry, aquele schema, melhor dizendo. Então, quando é a primeira mensagem que é publicada, nós nos comunicamos com o schema registry, verificamos se o schema existe ou não. Se não existe, ele é criado e um ID é entregue. Se existe, o ID existente é retornado pelo schema registry. Depois, basta nós salvarmos aquele ID aqui em cache, porque o esquema não vai ser alterado. Então, ele verifica se cada mensagem enviada pertence àquele mesmo esquema e utiliza o esquema que está em cache, caso ele exista lá. Então, beleza, temos aqui. Agora, nós precisamos de setar aqui o nosso velho serializer, que nós já conhecemos, velho serializer. Nós não vamos utilizar o key serializer, vamos continuar trabalhando aqui por enquanto, ignorando as keys, já que a ideia é a mesma, não muda em nada.

**[03:24]** Então, nós vamos passar aqui o serializer como sendo um avro serializer, aqui ele fala string, mas nós precisamos, na verdade, de setar aqui um order created, que é o nosso evento, e passamos aqui para dentro o nosso esquema registry config. Mas bom, nós precisamos aqui de alterar o nosso producer builder para order created, E aqui, assim, na verdade, é esquema registry que eu preciso passar, tá? Então, é essa instância aqui de cached, esquema registry client. Beleza? Temos o nosso velho serializer aqui. E agora nós precisamos alterar o nosso message, né? O nosso message agora é do tipo order created, o value da mensagem order created. E agora nós vamos aqui criar um order, né?

**[04:10]** qualquer aqui com valores arbitrários. Então, nós temos aqui um id, que é gerado a partir de um uuid. Temos o customer aqui, onde nós colocamos o i como sufixo. Incrementamos aqui o amount com o i também a partir do valor 100. Colocamos algum valor aleatório para as observações e currency brl. Beleza, estamos setando aqui o value e eu acho que é isso, tá? Basta nós ajustarmos aqui também no producer exception, porque agora nós vamos ter uma exceção de order created caso exista essa exceção. Nós podemos também colocar aqui, melhorar um pouquinho esse log, né, para mostrar as informações da mensagem que foi enviada.

**[04:58]** Deixa eu ver aqui. Por que está dessa forma? Deixa eu só ajustar aqui. Value. E aqui está como order created. Beleza. Só ajustando então esse log. Ajustando aqui essas interpolações que estão incorretas. Eu acabei copiando errado aqui. Então, aí. Agora ficou certo. Beleza, agora nós vamos testar, né? Então, vamos rodar aqui o nosso producer, já está configurado aqui no meu debugger. Eu vou colocar para rodar e nós vamos verificar se roda com sucesso ou não. Vamos aguardar alguns instantes. Beleza, as mensagens começaram a ser então... produzidas, tá? Nós vamos interromper aqui a produção e vamos dar uma olhada lá na nossa UI. Aqui no Chrome, não temos consumidores aqui, mas observe que nós já temos aqui um esquema registry e aqui nós temos o nosso... O nosso subject, tá? Então, cada esquema ele é salvo aqui como sendo um subject.

**[05:57]** Nada mais é do que o nome do tópico e aqui ele coloca como padrão, ele coloca um traço velho porque nós estamos utilizando ele para serializar os valores da mensagem e não as keys. Nós podemos acessar aqui, temos exatamente aquele esquema que nós havíamos definido sem nenhuma alteração. Temos aqui, muito importante, a compatibilidade que é backward, falaremos sobre isso depois. Nós temos aqui agora os nossos tópicos, né? Temos o tópico Underline Schemas, onde, de fato, os esquemas estão salvos, e temos aqui o AvroTeste. Podemos agora verificar as mensagens e aqui estão as mensagens, tá? Nós só conseguimos visualizar as mensagens dessa forma porque a nossa UI conhece o SchemaRegistry e utiliza, então, o SchemaSalvo lá para realizar essa descerilização. Caso contrário, nós não entenderíamos nada, né? Nós teríamos ali um valor binário e nós provavelmente só conseguiríamos ler aqui o que é de valor string, né? Esse customer, notes e currency. Beleza? Então, nós já aprendemos como produzir mensagens em Avro utilizando o esquema registry.

---

← [AvroGen](../m06-schema-registry/f419-m06-a04-avrogen.md) · [Consumindo mensagens Avro + Schema Registry](../m06-schema-registry/f419-m06-a06-consumindo-mensagens-avro-schema-registry.md) →
