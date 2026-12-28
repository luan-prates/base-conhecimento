---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Desenvolvendo produtor e consumidor"
aula: 8
titulo: "Parâmetros importantes"
duracao: "10:22"
status: transcrita
conteudo_id: 7209
video_id: "4201f72a-1de0-48fd-b10c-17a9c77b0925"
temas: []
---

# Parâmetros importantes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Desenvolvendo produtor e consumidor](f327-m03-desenvolvendo-produtor-e-consumidor.md)

← [Recebendo report de forma assíncrona](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a07-recebendo-report-de-forma-assincrona.md) · [Trabalhando com keys](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a09-trabalhando-com-keys.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente entendeu um pouco melhor essa história de manda mensagem, recebe o retorno que a mensagem foi enviada e coisas desse tipo, a gente vai começar a pensar, meu, será que é só isso no Kafka? E aquela história, por exemplo, dos acknowledgments? Como que eu consigo saber quem enviou a mensagem? Qual que é o client ID que está mandando essas mensagens? E aquela, toda aquela história de produtor indepotente, né, indepotência, né, e tudo mais. Então, se você perceber, né, o Kafka e algo que gera muita diferença de, quando você sabe trabalhar com o Kafka ou não, são esses pequenos detalhes que mudam completamente o nível de confiabilidade, o nível de granularidade e certeza de entrega que você quer ou que, algumas vezes, você também não quer. E por conta disso, o que acontece? Nós temos, deixa eu pegar aqui pra você, nessa própria biblioteca, é uma série de configurações. Está vendo tudo isso que eu estou passando aqui pra você?

**[01:11]** Tudo isso aqui são configurações, realmente, que você pode passar na hora que você vai criar, por exemplo, o seu produto. Então, somente para você entender um pouco melhor. Aqui eu tenho a propriedade, aqui eu tenho se é consumer ou se é producer e, se for um asterisco, serve tanto para o consumer quanto para o producer. Por exemplo, eu quero saber a bootstrap service. Isso aqui serve tanto para o producer quanto para o consumer, legal? E essa importância desse parâmetro é muito importante. Então, o que acontece aqui? Se você voltar no nosso programa e, quando a gente configurou o nosso producer, você vai ver que eu tenho aqui bootstrap.servers, onde eu estou passando os caras aqui. Eu posso passar uma vírgula e passar vários servers aqui pra mim, legal? O que mais que eu preciso saber? Client ID. Eu posso criar uma identificação do cliente que está criando essa mensagem. Serve tanto para o consumer quanto para o producer. Então, já deu para perceber que aqui eu consigo setar o tamanho de bytes de uma mensagem, eu consigo setar quantas mensagens, sem confirmação, eu posso enviar antes de receber. Então, isso aqui é chamado de max inflight request per connection. Então, eu tenho uma conexão mandando mensagem e eu tenho, se eu não me engano, até cinco mensagens. Obviamente, eu consigo colocar, por exemplo, olha, eu posso estar enviando mensagens, mas eu quero que a cada 100

**[02:58]** mensagens, quando bater 100 mensagens, por exemplo, eu quero que você pare de enviar, enquanto a gente não receber a confirmação dessas mensagens. Então, tem muita, muito caras aqui. Então, tem muita opção. Obviamente que eu não vou passar por todas elas, inclusive tem muitas aqui que eu não sei, que eu nunca utilizei, mas eu quero passar por algumas aqui, somente para você entender o quão importante essas coisas são quando você está configurando o Kafka. Uma opção aqui, que é super importante, é esse cara aqui, delivery.timeout.ms. O que isso significa? Significa é o tempo máximo de entrega de uma mensagem.

**[03:53]** Então, o que acontece? Na hora que eu vou mandar uma mensagem, eu tenho que aguardar um certo tempo para receber o retorno que essa mensagem foi entregue. E eu posso setar esse tempo aqui para mim. Qual é o tempo máximo? Depois disso, eu recebo já um erro falando que a mensagem não foi entregue. Se eu colocar esse valor como zero, esse tempo é infinito. Eu aguardo para sempre o resultado. Mas, olha só como é importante você pensar. Vamos imaginar que tem que ter alguma mensagem que eu envie, e se demorar muito para enviar, não faz nem mais sentido essa mensagem ser entregue. Então, eu posso colocar um tempo máximo. Se bater esse tempo máximo, eu nem vou tentar de novo. Ou tem uma mensagem que é tão importante, e ela é tão importante, ela tem tanta prioridade de chegar logo no lugar, que eu tento o seguinte. Olha, meu amigo, se em um segundo eu não receber a confirmação dessa mensagem, eu vou fazer um ifzão aqui no meu programa e vou reenviar ela, porque ela tem que chegar rápido quanto antes.

**[04:54]** Então, isso aí é um ponto importantíssimo para a gente colocar. Um outro parâmetro que a gente não pode esquecer, e que a gente falou disso na parte teórica, é a parte do X, o Acknowledge. Lembra? A gente tem Acknowledge, 0, 1 ou All. O que é o 0? Eu mando a mensagem e eu não preciso receber o retorno de que a mensagem foi entregue. O 1, eu aguardo pelo menos que o líder retorne para mim falando que ele já persistiu a mensagem. E se eu coloco All aqui, é que eu espero que o líder e todos os in-sync brokers, ou seja, os brokers que estão sincronizados com aquele líder, e que tenham uma cota dessa partição, também tenham sincronizado essa mensagem que a gente está colocando.

**[05:59]** Esse caso aqui, quando você coloca All, é o menos performático, porque você está aguardando todos os in-sync brokers para receber a confirmação das mensagens. Agora, se eu colocar 0, é a mais performático, porém, sem retorno. E aí você vai medir. Se eu colocar 1, eu tenho algum retorno aqui pra mim. Então, isso aí é super, mas super importante você levar em conta. Perceba, galera, um parâmetro muda completamente o comportamento de como que você vai trabalhar e a lógica de toda a sua aplicação. E, por último, aqui um outro parâmetro que eu queria passar aqui pra você, é o famoso enable.indepotence, que é a indepotência.

**[06:56]** Por padrão, esse cara é falso. E o que isso significa? Que o produtor não é indepotente. Então, muitas vezes, a mensagem pode chegar mais uma vez, ou ela pode chegar, pular algumas mensagens e perder alguma mensagem no meio do caminho. Então, a gente tem o at least, o once, a gente tem o at most e o once. Mas, se você quiser ter certeza que a mensagem foi entregue na ordem que você estava esperando e que, ao mesmo tempo, ela foi entregue apenas uma vez, você vai colocar essa opção aqui como true. E, lembrando, se você utilizar essa opção como true, o x aqui tem que ser all. Não tem outra opção.

**[07:47]** Eu não posso colocar zero aqui e o meu produtor ser indepotente. Então, a indepotência aqui do meu produtor, ela depende também do acknowledge ser all. Vamos tentar mandar uma mensagem assim, somente para ver se funciona. Mandar. Enviei a mensagem e está tudo ok aqui comigo. Mandei a mensagem. Estou recebendo as mensagens. Ok. Mas, eu sei que, por trás disso, que não foi a mensagem, não deu tempo ou acabou, a mensagem demorou mais que um segundo para bater. Então, o que acontece aqui pra mim? Saiba que essas configurações, elas vão mudar drasticamente a forma de como que você vai enviar as mensagens. E, conforme você for tendo necessidades, o que eu recomendo que você faça?

**[08:45]** Depois, dê uma olhada com calma aqui nessa documentação e veja, pelo menos, as opções que tem a prioridade aqui, a importância como high ou eventualmente como medium, aqui também, para que você tenha uma ideia do que é possível fazer com Kafka em relação a leks de opções. Por exemplo, eu vou utilizar a autenticação para o meu Kafka. Então, vou precisar utilizar o username, vou precisar passar o password, o formato de autenticação e tudo mais. Então, perceba, galera, que é super importante. O grupo de consumidores, lembra? Então, pode ver que aqui é um C, porque esse C aqui indica que é um consumidor e esse parâmetro é super importante, porque eu posso ter diversos programas rodando, como consumidor, e cada um lendo uma partição diferente. Então, assim, fica ligado, porque realmente tem muita coisa aqui. É muita opção, galera. Eu já adianto para você que eu não sei todas. Eu sei as principais que eu já precisei trabalhar quando eu estava utilizando o Kafka, mas, aos poucos, você vai pegando malícia e tudo mais, conforme você vai trabalhando com o Kafka.

**[10:12]** Fechou? Maravilha, meu povo! Então, esses foram alguns parâmetros que você se ligou aí, que você aprendeu quando estava trabalhando com produção de mensagens utilizando o Kafka.

---

← [Recebendo report de forma assíncrona](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a07-recebendo-report-de-forma-assincrona.md) · [Trabalhando com keys](../m03-desenvolvendo-produtor-e-consumidor/f327-m03-a09-trabalhando-com-keys.md) →
