---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Conceitos básicos na prática"
aula: 6
titulo: "Por dentro de um consumer group"
duracao: "09:44"
status: parcial
conteudo_id: 7199
video_id: "d85e93f6-91c5-4549-a740-a71b6c4c4bab"
temas: []
---

# Por dentro de um consumer group

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Conceitos básicos na prática](f327-m02-conceitos-basicos-na-pratica.md)

← [Introdução aos consumer groups](../m02-conceitos-basicos-na-pratica/f327-m02-a05-introducao-aos-consumer-groups.md) · [Navegando pelo Confluent control center](../m02-conceitos-basicos-na-pratica/f327-m02-a07-navegando-pelo-confluent-control-center.md) →

## Transcrição

> A legenda da plataforma termina em 06:13 de 09:44. O restante está pendente.

**[00:00]** Olá pessoal, tudo bem? O que acontece é o seguinte, no nosso vídeo anterior, a gente entendeu agora que quando eu tenho dois consumidores no mesmo grupo, esses consumidores, eles ficam ali incumbidos de ler partições diferentes. Agora, eu quero ver isso com os meus próprios olhos, como assim? Como que eu consigo ver, ali no meu Consumer Group, cada cara que está conectado e o que ele está lendo? Então, eu vou fazer o seguinte, eu vou chegar nesse cara aqui, e se você olhar, eu tenho uma opção chamada de Kafka Consumer Group. Se eu entrar aqui, eu tenho diversas opções. Uma opção que eu quero aqui é o Describe, e eu tenho que passar o nome do grupo e o bootstrap 7. Então, vamos fazer essa parada aqui, mas para a gente descrever melhor, eu vou diminuir um pouco a minha fonte, e eu espero que você consiga ler. Se você não estiver conseguindo ler, bota em Full Screen, etc, para ficar um pouco melhor, porque a gente vai precisar ver isso aqui com um pouco mais de espaço aqui na minha tela. Então, o que eu vou fazer agora aqui?

**[01:12]** Vou dar um Kafka Consumer Group, menos menos bootstrap-server é igual localhost 2.90.92. Eu vou falar agora aqui, menos menos group, que é igual a x, menos menos topic, que é igual a text. Legal? Vou dar um Enter, opa, não preciso passar o topic, né? Aqui. Não, na realidade, eu preciso passar o menos menos describe, aqui. Vou dar um Enter, e olha só que muito louco, tá? Inclusive, dura que ele crie o nome do meu consumer, muito grande aqui, então fica um pouco difícil de a gente entender, tá?

**[02:03]** Deixa eu tentar diminuir mais. É, galera, vai ficar difícil de vocês conseguirem entender, mas vamos lá. Ele vai falar qual que é o host, qual que é o tópico, e aqui a gente tem o tópico text, ele vai falar qual é a partição, qual é o current offset, o que significa? Lembra que na hora que ele está lendo, o que vai acontecer? A gente fala qual o offset que ele está lendo naquele momento? Então, esse é, vamos dizer, o offset que ele vai estar trabalhando. O outro cara que ele tem aqui é o log end offset, ou seja, a gente está lendo o offset 9, mas vamos imaginar que tem 20 mensagens, então o log end offset é 20, ok? E o lag aqui está zero, porque ele, de nove mensagens, ele já conseguiu ler as nove, mas vamos imaginar que eu estivesse lendo o offset 10 e estivesse vendo 20 mensagens, então o lag que eu tenho é de 10, é a diferença, basicamente, da mensagem que eu estou para o final daquele, das mensagens que eu tenho, legal? E aqui eu tenho um camarada chamado de quem? O consumer ID. Cada consumer ID são os consumers que eu estou conectado nesse momento, legal? E o que você vai perceber, e aqui é um pouco difícil de você ver, mas o que acontece? Esse consumer ID ele começa aqui e vai até essa linha. Perceba que esse consumer ID, ele termina com D30F, ele está lendo a partição número 0, ok? E, novamente, esse

**[03:56]** mesmo cara, o final D30F, ele está lendo a partição número 1. E esse cara aqui, com o final B521, está lendo a partição número 2. Então, aqui fica claro para a gente que eu tenho um consumer lendo duas partições e um outro consumer lendo apenas uma partição. E é aqui que eu consigo ver qual partição cada consumer está lendo. É bem bacana que, quando a gente está desenvolvendo o nosso software, a gente consegue controlar melhor o nome desse consumer ID. É que, como que a gente está trabalhando aqui, fica um pouco mais complicado, porque ele vai gerando esses nomes aqui pra gente e tudo mais e etc.

**[04:45]** Inclusive, eu nunca percebi, eu nunca vi, se dá pra gente escolher o consumer ID, tá? Tráfico, console, consumer. Será que eu consigo escolher o consumer ID? In Partition, Offset, Message Isolation, Group, From Beginning, Formatter, Consumer.Config, Consumer Properties. É capaz de eu conseguir passar nas properties dele aqui. Mas não vem o caso nesse momento agora, galera. O mais importante, realmente, aqui nesse momento, é a gente conseguir entender que eu tenho os caras, um cara lendo duas partições, outro cara lendo uma, e a gente consegue ver isso claramente agora, quando a gente vai dar um Describe nos nossos Consumer Groups, e a gente consegue ver isso na prática.

**[05:48]** E o mais bacana é que a gente consegue ver ali, basicamente, em tempo real, qual mensagem cada um está lendo e qual mensagem é a última, e quantas mensagens faltam para a gente terminar toda a leitura ali pra gente. Show de bola, meu povo! Então, um grande abraço aí pra vocês, até o nosso próximo vídeo.

---

← [Introdução aos consumer groups](../m02-conceitos-basicos-na-pratica/f327-m02-a05-introducao-aos-consumer-groups.md) · [Navegando pelo Confluent control center](../m02-conceitos-basicos-na-pratica/f327-m02-a07-navegando-pelo-confluent-control-center.md) →
