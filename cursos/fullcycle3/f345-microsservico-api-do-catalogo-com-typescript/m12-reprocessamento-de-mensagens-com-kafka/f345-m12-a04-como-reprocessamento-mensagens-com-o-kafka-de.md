---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Reprocessamento de mensagens com Kafka"
aula: 4
titulo: "Como reprocessamento mensagens com o Kafka de maneira robusta"
duracao: "06:48"
status: transcrita
conteudo_id: 15362
video_id: "15dc869c-69df-4735-903d-ddce59cff378"
temas: []
---

# Como reprocessamento mensagens com o Kafka de maneira robusta

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Reprocessamento de mensagens com Kafka](f345-m12-reprocessamento-de-mensagens-com-kafka.md)

← [Como o Confluent JavaScript Client implementa reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a03-como-o-confluent-javascript-client-implementa.md) · [Implementação do reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a05-implementacao-do-reprocessamento-de-mensagens.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos a nossa API do catálogo. Agora nós vamos entender como vai ser implementado esse processo de reprocessamento de mensagens no nosso projeto. A ideia é utilizar um reprocessamento de mensagens que não seja bloqueante para fazer com que cada vez que eu tiver um erro no consumo de uma mensagem, o consumidor não fique travado e ele continue consumindo as próximas mensagens. E nós utilizamos ali a estrutura do Kafka para reprocessar isso em outros tópicos. Então, a gente vai acabar tendo esses tópicos auxiliares. E se mesmo assim não conseguir processar com sucesso, nós vamos ter aquele conceito de dead letter, que vai ser aplicado aqui também. nós vamos ter aquele conceito de dead letter, que vai ser aplicado aqui também, mas dead letter kiwi.

**[00:58]** É engraçado porque não tem kiwi no Kafka, tem tópico, mas nós vamos ter tópicos mortos que vão abrigar essas mensagens que não foram processadas corretamente. E o ponto é justamente entender que não existe um modo correto, como eu estava falando antes. Existem várias maneiras de você reprocessar essas mensagens. O correto é o que é de acordo com o seu contexto, com o seu projeto, com as suas necessidades. Mas essa maneira não bloqueante que eu estou trazendo aqui é justamente porque ela é usada por grandes empresas como a Uber então eu quero fazer uma implementação dessa ali no nosso projeto e eu trago o próprio artigo que está no site da Uber deles falando justamente dos problemas de se trabalhar com sistemas distribuídos, uma arquitetura orientada a eventos dentro do contexto deles, esse tópico esse artigo aqui de de 2018, né?

**[01:47]** A Uber é uma das empresas que mais utilizam o Kafka. Imagina, você tem milhões de motoristas espalhados pelo mundo inteiro e produzindo-se eventos o tempo inteiro, tem BI e um monte de coisas acontecendo ali, eles precisam não barrar os consumidores deles, né? E essa imagem que ilustra muito bem um consumidor, por exemplo, de pagamento, se acontecer uma falha aqui no meu serviço, né? Eu fico retentando, retentando, retentando, como a gente tem ali o Kafka.js e até mesmo a Lib da Confluent. É uma forma de lidar, mas ela é totalmente bloqueante. Então eu recomendo que você dê uma lida nesse artigo aqui, mas o que ele vai acabar propondo?

**[02:37]** Ao invés da gente ficar preso ali naquela mensagem, o consumidor não consegue ler próximas mensagens, e isso vai ter uma série de consequências. Você vai deixar de saber os novos eventos que estão acontecendo e deixar de tomar uma série de decisões. Então, a ideia é se acontecer o erro, eu libero o meu consumidor, a gente vai reprocessar em outros tópicos. Então, nós vamos ter aqui exatamente esse cenário. Eu tenho os tópicos correspondentes e o meu consumidor, o meu grupo de consumidores, vamos dizer assim. Se caso acontecer alguma falha ali no meu serviço, então o que o consumidor vai fazer é publicar essa mensagem com falha para um outro tópico.

**[03:41]** Então nós vamos ter tópicos de reprocessamento numerados em N, quantos a gente quiser. Então eu posso tentar reprocessar 10 vezes, então eu posso ter o payment retry 0 1, 2, 3, 4, 5, então ele chegou lá no 0 vai ser consumido novamente aí deu erro vai pro 1, vai pro 2 vai chegar até lá no 10 e aí nós vamos ter um tópico de dead letter em que vai ficar lá esse evento pra análise posterior e tomada de alguma providência. E a questão é que como nós temos uma visão diferente em relação ao ReptMQ, porque o ReptMQ são filas, a gente vai criar filas ali para um projeto, o tópico atende a múltiplos tipos de consumidores diferentes. Então, esses tópicos de retentativas, eles são ligados ao grupo de consumidor.

**[04:35]** Então, se eu tenho um grupo de consumidor NestJS API do catálogo, então vou ter NestJS API do catálogo, vai ser exatamente assim, Se é nest.js, API do catálogo vai ser exatamente assim. nest.api.catalogo.retry. Vou colocar assim, nest.retry1, nest.retry2. O tópico é sempre ligado a um grupo de consumidores. Se eu tiver um outro consumidor ali naquele tópico, vai ter uma sequência também de outros tópicos que vão servir para esses reprocessamentos. E aí, nós podemos trabalhar de formas distintas para poder fazer esses reprocessamentos. Eu posso trabalhar para poder reprocessar com um delay, e isso pode pegar a mesma ideia do Kafka.js, eu posso ter um delay progressivo no retry1 eu vou demorar um segundo já no próximo vai ser 5 segundos, já no próximo vai ser 25 segundos ou eu posso trabalhar apenas com a retentativa em si num tempo fixo então pra cada nova retentativa a gente vai retentar em 60 segundos, enfim, dá para trabalhar de várias formas.

**[05:52]** Obviamente com essa progressão geométrica faz com que cada nova retentativa gaste mais tempo e eu tenha mais tempo para poder recuperar ou para que eu consiga fazer dar certo aquele evento que eu estou tentando processar. Mas a ideia, eu queria passar essa ideia para que você entenda, mas dê uma olhada aqui no artigo para que você veja mais detalhes, que eles justamente falam sobre as necessidades de engenharia dentro da própria Uber. Então é isso, pessoal. Nós vamos implementar essa lógica, tanto com o Kafka.js, quanto com a nova biblioteca da Confluence. Isso vai ficar aí para vocês como opção para que você escolha. A gente tem a situação ali do Kafka.js, a gente não sabe o que vai acontecer com a Libre, talvez ela possa voltar a ter uma manutenção confiável, mas também fica aí com a biblioteca da Confluence.

---

← [Como o Confluent JavaScript Client implementa reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a03-como-o-confluent-javascript-client-implementa.md) · [Implementação do reprocessamento de mensagens](../m12-reprocessamento-de-mensagens-com-kafka/f345-m12-a05-implementacao-do-reprocessamento-de-mensagens.md) →
