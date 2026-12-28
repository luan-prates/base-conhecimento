---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Conceitos básicos na prática"
aula: 2
titulo: "Criando primeiro tópico"
duracao: "10:10"
status: transcrita
conteudo_id: 7195
video_id: "113ab38d-f123-4b4d-a80d-30ad3eefce27"
temas: []
---

# Criando primeiro tópico

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Conceitos básicos na prática](f327-m02-conceitos-basicos-na-pratica.md)

← [Repositório do módulo](../m02-conceitos-basicos-na-pratica/f327-m02-a01-repositorio-do-modulo.md) · [Detalhando nosso tópico](../m02-conceitos-basicos-na-pratica/f327-m02-a03-detalhando-nosso-topico.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a colocar a mão na massa aqui com o Kafka, tá? E o nosso primeiro ponto é entender como é que tudo isso funciona, como que a gente pode subir o nosso Kafka localmente. Então, por conta disso, eu estou deixando já aqui pra gente um Docker composo prontinho para que a gente possa subir o Kafka, tá? Então vamos lá, vamos entender o que esse camarada faz. Primeiro ponto, a gente tem aqui o ZooKeeper, tá? O ZooKeeper é aquele camarada que eu falei pra vocês que em breve, ou em algum momento, você já vai perceber que você não precisa mais dele para subir o Kafka, tá? Mas até o momento, aqui no momento que eu estou gravando, a gente precisa do ZooKeeper ainda. Um outro camarada aqui é o próprio Kafka, tá? Então isso aí é um ponto super importante aqui pra gente entender, é o Kafka. Eu sei que é bastante configuração porque ele utiliza a conexão com o ZooKeeper, tem bastante coisa aqui, mas não se preocupe, aqui é o serviço do Kafka, legal? E aqui a gente tem um camarada chamado de Control Center, tá? A Confluent, que é uma das empresas principais que mantém o Kafka, tá? O que acontece é que ela tem um Control Center.

**[01:13]** O Control Center ajuda a gente a ver, administrar ou trabalhar com alguns serviços do Kafka de forma mais visual. Então a gente também vai dar uma pincelada nesse cara, mas inicialmente a gente vai utilizar ali tudo por linha de comando, porque eu quero que você entenda a essência aqui da coisa, legal? Então o seguinte, eu vou botar esse cara aqui pra subir. Maravilha? Então vamos lá, deixa eu aumentar, eu acho que a fonte aqui fica melhor pra gente ver. Então eu vou fazer o seguinte, tá? Eu vou dar um docker compose-app-b e ele vai começar a iniciar aqui o meu, o Kafka aqui pra mim. Então temos o Keeper, o Kafka e o Control Center.

**[02:04]** Vamos lá, show de bola! E agora a gente tem que aguardar alguns segundinhos aí, tá? Então deixa eu dar aqui um docker compose-ps, vamos ver se os nossos containers estão de pé. E agora se eu dou um docker logs o Kafka, olha só o que está rolando aqui. Tem todos os logs aqui que o Kafka está subindo aqui pra gente. Então a gente tem que aguardar aqui alguns segundinhos aí, e daí na hora que esse cara subir, o que que a gente vai fazer? A gente vai dar uma brincada e entender alguns conceitos básicos pra gente. Fechou? Então vamos lá, vamos aguardar mais alguns segundinhos aqui. Show de bola! Vamos lá!

**[02:55]** Agora pessoal, tem um ponto importante, inclusive, que enquanto ele sobe, eu queria falar pra vocês, tá? O que que acontece? Basicamente o Kafka, ele tem internamente toda a sua interface de comunicação. Então o que que acontece? A gente pode acessar, entre astros, o Kafka. Tanto pelas aplicações que a gente desenvolve, e também pela linha de comando, por algumas, vamos dizer, há um software também, linha de comando, que a gente vai acessar. Então esse exemplo inicial, a gente vai utilizar isso pra gente entender como que o Kafka funciona ali na sua essência. Show de bola? Então vamos ver aqui esse cara, eu acho que já deve dar tudo em ordem. Vamos ver, agora, como que eu vou fazer aqui pra gente? Eu vou dar um docker compose ps, a gente vai ver o nome do nosso serviço, agora eu vou dar um docker, deixa eu ver como é que ficou o nome do nosso container, se já está forçado aqui. Não está forçado, então deve ser Kafka Kafka mesmo. Então vamos lá, então docker exec-it, Kafka 1, bash, e agora eu estou dentro do meu container Kafka.

**[04:17]** Legal? Ele, inclusive, não tem o bendito clear, se não me engano, era comand-space. Toda vez eu me confundo, mas ok, não tem problema. Se você olhar e eu digitar aqui Kafka, ele já vai começar a trazer diversos caras aqui pra gente começar a trabalhar. Um dos caras aqui que a gente utiliza bastante é o camarada que a gente vai utilizar para criar os nossos tópicos. Aqui, Kafka topics, e a gente tem aqui o Kafka console consumer e o Kafka console producer.

**[05:13]** Então, esses caras aqui são os caras iniciais que a gente vai brincar aqui em grande parte aqui do nosso histórico. Então, eu vou dar aqui um Kafka topics somente para você saber a quantidade enorme de opções que a gente acaba utilizando. Então, olha só a quantidade de caras. Mas, a nossa ideia aqui, quando a gente vai criar um Kafka topics, a gente precisa entender que toda hora que você for criar algum Kafka ou vai trabalhar a linha de comando, você vai ter que passar o que? Um cara chamado de bootstrap server. Basicamente, é o servidor que você vai utilizar para trabalhar com o Kafka. Então, esse aí é o nosso primeiro cara e você vai ver aqui que ele é required, você precisa ter esse cara na hora que você vai passar. Um outro cara aqui que você vai verificar que a gente vai ter que passar nesse caso é o create. O create vai ajudar e vai falar aqui nesse cara que a gente vai ter que criar um novo topic.

**[06:33]** Um outro cara que a gente vai querer passar aqui também é o partitions, onde a gente vai falar o número de partições que a gente vai trabalhar. Um outro cara que provavelmente a gente vai ter que passar aqui é o nome do nosso topic, que é esse cara aqui. O que mais que a gente vai utilizar de comando aqui, por enquanto é isso. Então, vamos lá. Kafka topics menos menos create, menos menos topic é igual, eu vou colocar test-t, menos menos bootstrap-server é igual. E agora, como a gente está na própria máquina, você vai ver que a gente vai falar aqui, a gente vai utilizar o próprio serviço, então vou colocar localhost e a porta aqui 9092, que é padrão. Então, vou colocar localhost 2.9092. O que mais que a gente precisa é o número de partições, menos menos partitions. Eu vou falar que a gente precisa, por exemplo, de três partições aqui pra gente. Show? Vou dar um enter. Se a gente não fez nada errado, ele acabou de criar o nosso tópico chamado de teste. Agora que a gente tem esse tópico, vamos fazer o seguinte, eu vou dar um Kafka topics menos menos list

**[08:20]** aqui, mas eu preciso sempre passar quem? O bootstrap-server. Sempre, qualquer coisa que a gente vai falar, a gente tem que indicar pra ele qual é o cara que a gente vai trabalhar. Inclusive, se você for utilizar o Kafka linha de comando, você pode até baixar esses arquivos de Kafka topics, Kafka consumer, etc, na sua máquina, mas você pode especificar um servidor externo, por exemplo, para você conseguir trabalhar. Então, vou dar um enter aqui e você vai ver que um monte de tópico que ele tem. Somente alguns pontos aqui pra você saber. Quando a gente sobe o control center, ele cria um monte de tópico mesmo aqui pra gente. Então, tudo que é control center, a gente vai ignorar aqui nesse momento, porque é o control center que depois eu mostro pra vocês aqui.

**[09:21]** A gente tem aqui também o consumer offset. Esse cara aqui, o que ele faz? É onde ele guarda qual offset determinado consumer está no momento da leitura dos tópicos. E é assim que ele consegue saber se o cara para de ler e volta, ele consegue continuar a leitura a partir do momento aonde ele parou. E, obviamente, aqui a gente tem o nosso tópico que a gente criou. Maravilha? Então, o que a gente vai fazer? No nosso próximo vídeo, a gente vai continuar. Vamos tentar mandar uma mensagem, vamos tentar receber uma mensagem, pra gente entender como é que as coisas funcionam. Maravilha? Um grande abraço pra vocês, tudo de bom e até o nosso próximo vídeo.

---

← [Repositório do módulo](../m02-conceitos-basicos-na-pratica/f327-m02-a01-repositorio-do-modulo.md) · [Detalhando nosso tópico](../m02-conceitos-basicos-na-pratica/f327-m02-a03-detalhando-nosso-topico.md) →
