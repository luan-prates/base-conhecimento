---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 7
titulo: "Inicializando serviços"
duracao: "05:02"
status: transcrita
conteudo_id: 7218
video_id: "8e113582-e981-41f4-8554-632f98dd92d4"
temas: []
---

# Inicializando serviços

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Kafka Connect](f327-m04-kafka-connect.md)

← [Fazendo tour no Confluent Hub](../m04-kafka-connect/f327-m04-a06-fazendo-tour-no-confluent-hub.md) · [Verificando Kafka Connect no Control Center](../m04-kafka-connect/f327-m04-a08-verificando-kafka-connect-no-control-center.md) →

## Transcrição

**[00:00]** Bom, meu povo, agora que a gente já fez o nosso tour aqui no Confluent Hub, a gente vai começar a subir os nossos revistos para a gente entender como tudo funciona, legal? E, por conta disso, eu vou chegar aqui no Visual Studio Code com um Docker Compose bonitão, que eu vou deixar, inclusive, aí para você baixar e trabalhar, legal? Bom, primeira coisa que a gente vai ter aqui no ar, uma SQL, eu até dei um fork nesse MySQL Kafka, porque eu já trouxe o MySQL aqui configurado com os logs no formato binário, porque ele precisa dos logs no formato binário no MySQL, para que ele consiga pegar as modificações, tá? Mas apenas para facilitar um pouco nossa vida, para a gente não ter que ficar configurando o MySQL e tudo mais. Aí eu tenho o Database Full Cycle, Password Root, o User Root, eu acho que a gente nem precisa mais colocar nas versões mais novas do MySQL, eu vou deixar aqui, mas se não me engano, nas versões mais novas do MySQL, a gente nem precisa mais informar o User, acho que pode até dar erro. A gente tem o Zookeeper, a gente tem o Kafka, ok? A gente tem o Control Center, legal?

**[01:17]** E agora chega o grande ponto, que a gente tem o Kafka Connect, então a gente está subindo o serviço aqui do Kafka Connect para a gente, você vai perceber aqui que grande parte do que a gente vai trabalhar para converter aqui, a gente vai utilizar o padrão aí como JSON Converter, a gente não vai trabalhar com esquema fixo ou com esquema registry, mas de forma geral a gente vai trabalhar com esse cara aqui. Mas o mais importante que eu quero que você veja aqui nesse momento é o seguinte, quando você, por algum motivo, não for utilizar Docker ou quando você estiver lá com o seu Kafka Connect Bare Metal rodando, você for instalar os plugins que você for utilizar, você tem alguns caminhos que você pode setar aonde esses caras estão, legal? Mas o mais bacana de tudo é que você pode instalar de uma forma um pouco mais simples os pacotes, ao invés de você ficar baixando, descompactando e etc. Apesar que é algo bem comum também, tá? Um ponto importante aqui, você vai perceber que eu vou utilizar aqui um command-line interface o software da própria Confluent para instalar os nossos conectores.

**[02:42]** Então eu estou rodando aqui um Confluent Ruby em Sol, no prompt, para ele não pedir nenhuma mensagem, quer confirmar e etc. Aí eu vou falar que eu quero instalar o Debian para o MySQL e eu quero instalar o Kafka Connect MongoDB. Perceba que esse MongoDB não é o do Debian que eu estou usando, eu estou utilizando o homologado pela Mongo e aqui ele já vai botar para subir o nosso Word. Lembrando pessoal, um ponto importantíssimo, esse curso aqui, isso que a gente está vendo de Kafka, não é algo que a gente está fazendo para a gente administrar Kafka, para a gente ser um cara de SRE de Kafka ou qualquer coisa desse tipo. É algo para a gente conseguir ter uma noção geral de como o Kafka funciona, como que a gente consegue fazer alguma coisa, porque o nosso foco aqui não é uma formação de Kafka aqui para vocês, obviamente. Mas eu acredito que o que vocês estão vendo aqui, vocês já vão estar na frente de muito desenvolvedor, vocês já vão estar conseguindo realizar integrações concretas realmente com esse camarada. Fora que hoje em dia é muito mais comum você utilizar serviços gerenciados do que você sair administrando as máquinas com o Kafka. É muito mais comum mesmo.

**[04:08]** Então a gente tem esses caras aqui que a gente instala, tem o MongoDB, tem o MongoExpress para a gente poder entrar no MongoDB, visualizar as coisas do MongoDB para a gente conseguir trabalhar. Então essa que é a grande pegada que a gente vai fazer. Eu nem dei docker-compose-app-d, eu estava esperando vocês aqui, então vou dar um docker-compose-app-d para ele subir tudo isso aqui, para a gente conseguir trabalhar e a gente conseguir fazer as nossas, vamos dizer, as nossas brincadeiras, as nossas integrações que a gente vai realizar. Então isso é um ponto extremamente importante aqui. Então estou aguardando esse cara subir, ele demora um pouquinho e tudo mais. No próximo vídeo a gente continua daqui. Um grande abraço pra você e até a próxima!

---

← [Fazendo tour no Confluent Hub](../m04-kafka-connect/f327-m04-a06-fazendo-tour-no-confluent-hub.md) · [Verificando Kafka Connect no Control Center](../m04-kafka-connect/f327-m04-a08-verificando-kafka-connect-no-control-center.md) →
