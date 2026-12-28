---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 3
titulo: "Entendendo a dinâmica do Kafka Connect"
duracao: "08:59"
status: transcrita
conteudo_id: 7214
video_id: "a6913ce3-e0d4-44a3-a621-4521c2fa77e3"
temas: []
---

# Entendendo a dinâmica do Kafka Connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Kafka Connect](f327-m04-kafka-connect.md)

← [Introdução ao Kafka Connect](../m04-kafka-connect/f327-m04-a02-introducao-ao-kafka-connect.md) · [Workers](../m04-kafka-connect/f327-m04-a04-workers.md) →

## Transcrição

**[00:00]** Bom pessoal, então bora falar um pouco mais sobre o nosso querido Kafka Connect, como é que esse cara funciona, como que ele consegue nos ajudar no dia a dia quando a gente está precisando principalmente integrar aplicações. Você vai conseguir entender um pouco melhor como tudo isso funciona. Então vamos lá, vamos falar um pouquinho sobre o Kafka Connect. Seguinte, o que é, afinal de contas, o Kafka Connect? Vamos lá, o Kafka Connect, ele é um componente gratuito e open source do Apache Kafka, que trabalha como um hub de dados centralizados para integrações simples entre bancos de dados, key-value source, search index e também file system. O que isso significa aqui pra gente?

**[00:53]** Significa que muitas vezes a gente precisa integrar sistemas, e às vezes essas integrações não são nem tão complexas, e pra nesses casos a gente tem o Kafka Connect. O Kafka Connect funciona como um hub, como assim? Ele é um cara centralizador, que ele consegue pegar dados de um lado e jogar dados para outro lado. Lembrando pessoal, o Kafka Connect não é uma ferramenta de ETL, ele não é uma ferramenta para integração de dados mirabolantes, o Kafka Connect não é um Apache NiFi da vida, ele não tem inclusive esse objetivo, mas o Kafka Connect, ele consegue utilizar o Kafka de forma geral, para a gente conseguir jogar dados de um lado para o outro.

**[01:50]** Isso aí nos ajuda demais, eu tenho amigos que trabalham com o Kafka Connect já faz um tempo, em bancos e empresas dos mais diversos tipos, e o mais bacana de tudo isso é o tempo e o esforço que esse camarada nos poupa, porque realmente a utilização desse cara é algo bem simples mesmo. Essa que é a pegada do Kafka Connect, estou deixando aí também pra vocês darem uma olhada no próprio site da Confluent, tem a documentação explicando mais sobre o Kafka Connect, e também no próprio site do Apache Kafka você vai encontrar referências, grande parte da documentação é bem parecida.

**[02:39]** Então vamos lá, agora o seguinte, qual é a dinâmica do Kafka Connect? Como é que esse cara funciona afinal de contas, e como que ele pode nos ajudar e parecer, entre aspas, que ele faz essa mágica? A primeira coisa que a gente tem que entender quando a gente está trabalhando com Kafka Connect, é que às vezes a gente tem o seguinte caso, vamos imaginar o seguinte, vamos imaginar que eu tenho um CRM rodando ali com Salesforce, e vamos imaginar que eu estou migrando, ou estou precisando dessas informações desse CRM, para colocar em algum outro sistema meu, num banco de dados que eu vou trabalhar com, sei lá, ciências de dados, ou num banco de dados aonde eu vou utilizar para jogar para um outro CRM que eu estou fazendo uma migração, ou para algum outro sistema, uma plataforma que eu estou trabalhando.

**[03:37]** Vamos imaginar que eu tenho dados do Salesforce, e eu quero gravar num banco mais sequer, então o que eu posso fazer no final das contas? Eu posso conectar o Kafka Connect no Salesforce, pegar os dados do Salesforce jogar para o Kafka, vai ficar gravado no entópico do Kafka, aí o que eu posso fazer, eu posso pegar esse tópico do Kafka, e jogar essa informação no MySQL, legal? E o mais bacana de tudo, é que eu não preciso programar nada, isso aí é o mais bacana, vamos imaginar quanto tempo você não gastaria para fazer uma integração desse tipo, ou mesmo uma integração, eu tenho um dado no banco de dados MySQL, eu quero jogar no Mongo, quanto tempo você demoraria para fazer isso? Dá um trabalhinho, não tem jeito, não dá pra negar, mesmo nós sendo desenvolvedores, mesmo a gente, como eu posso dizer, trabalhar bastante tempo nessa área ou não, tudo dá trabalho quando a gente vai desenvolver, desde criar um pipeline de CI-ST, criar os testes, e eu não estou falando nada disso em relação ao desenvolvimento, então perceba que desenvolver sempre vai dar trabalho, sempre quando você puder evitar desenvolver algo do zero, e utilizar alguma ferramenta que pode te ajudar, com certeza isso vai ser bem-vindo em qualquer lugar que você for, legal? Então como é que funciona a dinâmica do Kafka to Net? Vamos imaginar o seguinte, eu tenho o Apache Kafka, e isso é o ponto principal, a gente já falou do Apache Kafka, a gente entendeu a ideia dos tópicos, consumidor, produtor e tudo mais,

**[05:19]** aí o que acontece? Eu tenho algo que eu vou chamar de Kafka Connect, e o Kafka Connect, o que ele vai fazer? Ele vai ficar falando o tempo todo com o Kafka, então todos os dados que o Kafka Connect for persistir, vai ser persistido ali no Kafka, agora vamos imaginar o seguinte, eu tenho algo que eu vou chamar de conectores, um connector, e esses conectores, eu posso ter diversos conectores, de diversos tipos de conectores, e quando eu falo tipos, eu posso ter conector com MySQL, com Mongo, eu posso ter conector com Elasticsearch, eu posso ter conector com Salesforce, com sistema com AWS Lambda, eu posso ter conector de tudo quanto é tipo de coisa, agora o grande ponto que a gente tem que entender dessa ideia dos conectores, é o seguinte, eu tenho de um lado, conectores focados em data source, o que isso significa? São conectores que pegam dados de algum lugar e vão jogar para o Apache Kafka, então vamos imaginar que eu tenho um conector do MySQL, então vou pegar dados do MySQL, através desse conector, utilizando o Kafka Connect, e guardar no Kafka para mim, eu posso ter um conector do MongoDB, eu posso ter um conector do Salesforce, como eu já falei para vocês, então entenda que esse tipo de conector, é um conector de source, é um conector de data source, ele vai pegar dados de um lugar e vai jogar aqui para o Kafka, por outro lado, adivinha só, a gente tem um outro tipo de conector, e esse tipo de conector a gente chama de

**[07:03]** SYNC, basicamente o que o SYNC vai fazer, é pra onde a gente vai jogar essa informação, pra onde que a gente vai dar vazão para essa informação, então vamos imaginar que eu tenho ali um JDBC, vou imaginar que eu tenho um Elasticsearch, vamos imaginar que eu tenho um AWS Lambda, então o que acontece aqui pra mim, eu posso pegar o dado de uma MySQL, e pegar cada informação dessa, e jogar para o AWS Lambda, ou eu posso pegar um dado do Salesforce, mandar lá para o JDBC, e aí eu vou persistir, sei lá, em um banco de dados, da forma como eu quiser, ou eu posso pegar o dado do MongoDB, e jogar no Elasticsearch, ou eu posso pegar do MySQL e jogar para o AWS Lambda, ou posso jogar para o JDBC, então o grande ponto é que não interessa como eu peguei esses dados, mas eu consigo, através dos conectores, jogar esses dados para onde eu quiser, porque esses dados, eles vão estar guardados num tópico do K, e o que o K fica conectado, ele vai fazer, ele vai ficar pegando a todo momento esses dados, ele vai ficar rodando uma tarefa, onde ele fica pegando o dado e jogando o K, aí ele tem uma outra tarefa, que ele vai ficar pegando o dado K, e vai ficar jogando em outro lugar. Então, essa que é a dinâmica básica de como que o K Konect funciona. No próximo vídeo a gente vai entender um pouco melhor como é que a anatomia de tudo isso, mas o grande ponto que você consiga entender

**[08:44]** é o que o Konect faz. Se você entender isso, a coisa já vai começar a ficar um pouco mais simples aí, em todo o caso. Maravilha? Então, até o nosso próximo vídeo!

---

← [Introdução ao Kafka Connect](../m04-kafka-connect/f327-m04-a02-introducao-ao-kafka-connect.md) · [Workers](../m04-kafka-connect/f327-m04-a04-workers.md) →
