---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 8
titulo: "Verificando Kafka Connect no Control Center"
duracao: "04:24"
status: transcrita
conteudo_id: 7219
video_id: "984b385b-92f3-49df-b583-62524522e686"
temas: []
---

# Verificando Kafka Connect no Control Center

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Kafka Connect](f327-m04-kafka-connect.md)

← [Inicializando serviços](../m04-kafka-connect/f327-m04-a07-inicializando-servicos.md) · [Configurando MySQL](../m04-kafka-connect/f327-m04-a09-configurando-mysql.md) →

## Transcrição

**[00:00]** Olá meu povo, tudo bem? Bom, continuando da onde a gente parou, eu não digitei nenhuma vírgula até agora. Então vamos esperar, vamos torcer aqui para todos os serviços eles já terem aqui subido com sucesso aqui pra gente. Legal? Um dos serviços super importantes que eu quero que suba aqui, que a gente vai utilizar como base, é o Confluent Control Center. Então vamos entrar aqui no Control Center do Confluent, é a porta 9021. Legal? Então vamos lá, vamos chegar aqui. Localhost 2.9021. Subiu aqui e ele está falando aqui pra gente que a gente tem um health cluster.

**[00:52]** Legal? E aqui a gente já consegue ver algo um pouco diferente se você perceber. Ele está falando que a gente tem aqui 53 tópicos, a gente tem um monte de tópicos mesmo por conta do próprio Confluent Control Center, porque ele cria vários, mas são tópicos que a gente ignora. Mas olha só que interessante, Connect Clusters, e a gente tem um Connect Cluster. Então ele reconheceu aqui pra gente o Kafka Connects. Então vou clicar aqui e você vai ver aqui, olha, eu tenho brokers aqui, 53 tópicos e os tópicos iniciais aqui que o Kafka utiliza. E esses tópicos iniciais aqui são os tópicos do Connect, ou seja, o próprio Kafka Connect utiliza tópicos pra trabalhar aqui pra gente. E esse monte de outros tópicos aqui é do Control Center, do Confluent Control Center. E aqui a gente vai dar uma olhada e a gente vai chegar no Connect. E aqui tem um Cluster Name que é Default e se a gente entrar aqui ele vai mostrar que a gente não tem nenhum conector rodando, ou seja, está tudo zerado aqui pra gente. Se a gente quiser trabalhar com algum conector, eu posso adicionar e aqui ele vai trazer pra gente os conectores que nesse momento ele tem instalado. Então você vai perceber que ele tem o Mongo Sync, o Mongo Source, o MySQL Connector e aqui são outros caras que ele já tem aqui por padrão. Mas basicamente a gente vai

**[02:37]** utilizar o MySQL Connector pra pegar os dados, que é o Source, e a gente vai pegar o Mongo Sync Connector para pegar os dados que estão no MySQL e jogar no Mongo aqui pra gente. Então esse que é o nosso objetivo nesse momento. Você vai poder perceber também que se eu clicar aqui ele vai poder fazer um assistente comigo aqui, pra que nós possamos seguir todo o processo de configuração. Mas são muitas opções e no final das contas tudo aqui que ele gera é um arquivo de configuração que ele faz um post. Somente pra você saber o Kafka Connect, ele tem uma API REST e nessa API você pode ver o status dos conectores, você pode rodar um post com um conector, você consegue fazer bastante coisa ali. Aqui a gente tem essa abstração aqui pra gente. E se você olhar, ele está mostrando pra gente qual que é o connector class. Lembra que eu falei pra vocês que no final das contas tudo é uma classe, é tudo Java aqui? Então a gente tem um conector aqui do MySQL.

**[03:45]** A gente não vai utilizar dessa forma uma coisa que está aqui. A gente vai criar o nosso próprio arquivo de configuração e a gente vai fazer o upload desse arquivo aqui. Mas o mais importante de tudo é a gente conseguir entender como que todas essas coisas aí funcionam de cara. Legal? Então esse era o rápido tour que eu queria fazer aqui no Control Center, somente pra você conseguir já se familiarizar. No próximo vídeo a gente vai seguir em frente pra trabalhar com MySQL, fazer as configurações e tudo mais. Maravilha? Um grande abraço pra você, tudo de bom e até o nosso próximo vídeo.

---

← [Inicializando serviços](../m04-kafka-connect/f327-m04-a07-inicializando-servicos.md) · [Configurando MySQL](../m04-kafka-connect/f327-m04-a09-configurando-mysql.md) →
