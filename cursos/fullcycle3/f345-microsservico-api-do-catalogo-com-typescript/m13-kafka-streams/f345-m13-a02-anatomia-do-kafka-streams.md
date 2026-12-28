---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Kafka Streams"
aula: 2
titulo: "Anatomia do Kafka Streams"
duracao: "09:48"
status: transcrita
conteudo_id: 15518
video_id: "3cd87e3b-c2e5-443e-b6ab-ae4192da5547"
temas: []
---

# Anatomia do Kafka Streams

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Kafka Streams](f345-m13-kafka-streams.md)

← [Maneiras de sincronizar os dados entre os 2 microsservicos](../m13-kafka-streams/f345-m13-a01-maneiras-de-sincronizar-os-dados-entre-os-2.md) · [Streams vs tables](../m13-kafka-streams/f345-m13-a03-streams-vs-tables.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos a nossa saga, que é a nossa API do catálogo. Nós vamos ver agora a anatomia por trás do Kafka Streams. Antes da gente ver ele funcionando, é necessário entender quais são os componentes, como que ele vai entrar ali na nossa arquitetura, é necessário entender o conceito. Então, bora aqui para a minha tela. Nós temos hoje essa arquitetura do projeto, com o admin do catálogo fazendo tudo no MySQL. O Kafka Connect pega todas as mudanças que estão acontecendo no banco de dados e acaba enviando aqui para tópicos no Kafka. E aí o API do catálogo tem os consumidores e acaba persistindo tudo no Elasticsearch.

**[00:48]** Então dessa forma aqui nós temos uma comunicação assíncrona dos eventos, nós temos menos acoplamento entre essas duas aplicações. Então a ideia de agregar o Kafka Streams é para que a gente continue utilizando nesse contexto o Kafka Connect para poder continuar fazendo essa captura das informações e ajudar a fazer essa transferência de um lado para o outro. justamente para que a gente não tenha lá aquele HTTP de volta, igual eu tinha explicado na aula anterior. Então, como que vai funcionar essa história aqui do Kafka Streams? Kafka Streams vai estar aqui, vai ser uma aplicação Java, e vai estar conectada no Kafka.

**[01:45]** Então, à medida que o Kafka Connect vai pegando determinadas informações, e a gente vai focar aqui no gênero e no vídeo. Então, temos novas informações, novos inserts e updates de genres e vídeos, nós vamos capturar as informações, fazer um reprocessamento dessas informações para gerar um novo stream com os dados completos de gênero e vídeo.

**[02:37]** A ideia é justamente essa. Então não muda nada em relação ao API do catálogo não tem que fazer nenhuma nova configuração, o admin do catálogo nem o API do catálogo. O que vai mudar na verdade vai ser uma nova aplicação que vai ser agregada nesse contexto. Aí esse novo stream, obviamente ele vai para um tópico, a gente vai ter um novo tópico para o gênero completo e para o vídeo continuando a ter os tópicos que o Kafka Connect está capturando as informações do MySQL mas o consumidor aqui do API do catálogo vai consumir os novos tópicos completos não vai consumir os que o Kafka Connect, ele só vai consumir lá para a categoria e para Cast Member.

**[03:32]** Se a gente quiser também pegar a categoria e Cast Member e jogar para o Kafka Streams, não há necessidade nenhuma, mas poderia acontecer também. Então, a ideia é essa. Acho que isso aqui fica bem claro. Agora, falando de Kafka Streams, é uma ferramenta construída pela Confluent, que é uma das empresas que mais ajudam a evangelizar e a manter o Kafka, que é uma ferramenta open source mantida ali pela Apache Foundation. E aí eu queria deixar dois links de referências. Tem aqui a arquitetura do Kafka Streams que nós vamos falar daqui a pouco. Aqui tem uma explicação breve de como que funcionam algumas coisas. Mas você vai encontrar um material muito mais rico no site da própria Confluent.

**[04:19]** Então, você encontra aqui mais sobre arquitetura, tem vídeos, tem links, tem exemplos que vão ser direcionados ali para o GitHub, você pode baixar para a sua máquina. E com a estrutura que a gente vai usar ali com o Docker, para poder rodar esse Java, não vou instalar Java nem nada, aí você pode brincar à vontade, mas nós temos um material muito rico aqui na parte da Confluent. Eu quero falar justamente sobre essa imagem aqui que ela ilustra a arquitetura do Kafka Streams. Então, a primeira coisa que eu quero definir aqui é o que é um Streams. Você provavelmente já viu o módulo de Kafka do Full Cycle, a gente já está trabalhando aqui, um streams é justamente essa sequência contínua de eventos ou mensagens que são enumeradas e elas não têm nenhum limite. que a gente recebe ali na partição do tópico. Então, tudo no Kafka Streams começa com o Input Streams.

**[05:29]** Ele vai estar conectado num tópico de entrada, que ele vai começar a capturar essas informações. E essa informação é capturada através do consumidor, porque o Kafka Streams também é um consumidor. Então, ele vai capturar essa informação. E aqui, onde tem essas bolinhas conectadas nesse desenho, parecendo como se fosse um átomo, nós temos isso aqui chamado de topologia. Topologia. Topologia é justamente, como é que eu posso a palavra correta para isso? Seria a estrutura de processamento dessa informação, porque ela está chegando ali no consumidor, então eu posso fazer inúmeras coisas com essa informação.

**[06:24]** Eu posso fazer uma análise com outro tópico, eu posso fazer joins num banco de dados, eu posso fazer transformações em cima dela e tudo mais. E a partir dessa topologia que você vai pegando o dado, reprocessando, você pode rearmazenar ele no Kafka de volta para que eu consiga fazer esses joins ou até mesmo ter uma tolerância a falhas que quando o consumidor do Kafka Streams você pode inflar o seu Kafka de tópicos ali com os estados dos processamentos que vão sendo feitos mas no final das contas, depois de passar por essa topologia aí eu posso decidir o que eu quiser fazer com isso mas acaba que a gente vai criar um novo dado e publicar de volta no Kafka para que isso possa servir para um outro consumidor de Kafka Streams ou para alguma outra aplicação que é o nosso caso aqui.

**[07:35]** Então vou ter um produtor gerando o que a gente chama de Output Kafka Streams. Não sei se essa imagem aqui está dando para ver. Aqui está escrito Output. E aí nesse contexto, não é só uma lib comum de Java. Quando ela lê mensagens, ela consegue ter um buffer dessas mensagens, eu consigo trabalhar multitrading para poder processar essas mensagens de forma paralela, tem configurações para que você seja tolerante à falha, o próprio Kafka faz toda a implementação ali dividida em partições, quanto mais partições você tiver, você consegue ter mais paralelismo, mais tolerância a falhas, enfim.

**[08:23]** Então, a ideia é justamente essa. Então, esse consumidor aqui é justamente o programa Java, tá? Então, é o Java. Ele conecta lá no tópico de entrada e depois produz a saída baseado na topologia. Um programa Java pode ter múltiplos consumidores, como você quiser. Tem como a gente organizar uma estrutura complexa. Então, o que a gente vai acabar fazendo vai ser isso. Nós vamos ter no nosso teste um consumidor que vai conectar lá no tópico de gênero e de vídeo. Obviamente tem os tópicos relacionados, mas ele vai conectar originalmente no tópico de gênero e no de vídeo.

**[09:12]** E aí ele vai fazer aqui um join, algumas coisas, a gente vai entender isso ao longo do processo e vai gerar um novo evento e publicar no novo tópico, que aí o nosso consumidor vai acabar ouvindo, tá? Maravilha! Então, a gente já entendeu aqui esse conceito inicial, nós vamos na próxima aula entender sobre streams e tables, vai mudar a forma como você vê muitas coisas em tecnologia e aí nós vamos chegar ali na parte da prática. Então, vamos seguir a nossa saga, é isso aí e até a próxima!

---

← [Maneiras de sincronizar os dados entre os 2 microsservicos](../m13-kafka-streams/f345-m13-a01-maneiras-de-sincronizar-os-dados-entre-os-2.md) · [Streams vs tables](../m13-kafka-streams/f345-m13-a03-streams-vs-tables.md) →
