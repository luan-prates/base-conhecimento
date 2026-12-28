---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Conceitos básicos na prática"
aula: 3
titulo: "Detalhando nosso tópico"
duracao: "03:44"
status: transcrita
conteudo_id: 7196
video_id: "b1f28e91-634e-41a7-badb-0d38d0a1297b"
temas: []
---

# Detalhando nosso tópico

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Conceitos básicos na prática](f327-m02-conceitos-basicos-na-pratica.md)

← [Criando primeiro tópico](../m02-conceitos-basicos-na-pratica/f327-m02-a02-criando-primeiro-topico.md) · [Consumindo e produzindo mensagens](../m02-conceitos-basicos-na-pratica/f327-m02-a04-consumindo-e-produzindo-mensagens.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente fez o que? A gente criou o nosso tópico, o nosso primeiro tópico aqui utilizando o Kafka. Então o que eu quero fazer aqui? Eu quero entender e mostrar aqui pra vocês como é que ficou a ideia aqui do nosso tópico. Um outro ponto importante é que a gente tem esse tópico teste e eu quero fazer o que? Entender como que o nosso tópico ficou em relação as configurações dele. Então se eu chegar aqui no Kafka Topics, você vai ver que eu tenho uma opção que eu consigo dar um describe aqui. E por que eu estou utilizando toda hora os comandos, pessoal? Pra você ver aqui como ele deixa muito claro as opções que a gente quer trabalhar.

**[00:47]** Esse cara a gente sempre vai usar, você sabe, ele é o required, mas olha só, eu posso passar o nome do tópico e eu posso dar um menos menos describe. Cadê o describe aqui? Tópico. Cadê o bendito do describe? Ele tem que aparecer aqui. Describe, tá? Então o que acontece? Vamos lá, eu vou fazer o seguinte, eu vou dar um Kafka Topics, menos menos bootstrap-server, eu vou colocar localhost 2.90.92, menos menos topic, topic é igual a teste, menos menos describe aqui pra gente. Vou dar um enter. E olha só que maneiro, galera. Deixa eu limpar essa tela aqui, ctrl L, tá? Só pra você saber. Olha só que maneiro aqui, olha o que ele está falando. Ele está falando assim, o tópico é teste, ele tem três partições, ele tem o replication factor de um, e isso aí é interessante você saber.

**[01:54]** Quando eu estou criando um tópico, eu também escolho o meu replication factor. E o grande ponto é que nesse caso a gente está rodando o Kafka como apenas uma máquina, o nosso cluster de Kafka. Então eu não vou passar o replication factor de três, porque ele não vai ter três cópias no mesmo cara. Mas vamos imaginar que eu tivesse três máquinas, eu quero o replication factor de dois, então ele vai fazer a cópia dessas partições nas outras máquinas. Legal? Então isso aqui é importante você saber. Então aqui ele vai falar o nome do tópico, a partição, o líder, a quantidade de réplicas, e essa parada está online aqui pra gente. Então o que acontece nesse momento aqui?

**[02:41]** Aqui a gente consegue entender como que o nosso tópico funciona. Então isso aqui é um dos pontos mais importantes que você tem que conseguir se ligar, porque a gente começa a amarrar todo aquele conhecimento que a gente teve na parte mais teórica aqui do nosso módulo, com a parte prática. Então sempre a gente tem que ter em mente o tópico, ele tem a partições, a gente fala quais são as partições líderes, quantas réplicas ela tem, se ela está online ou não, e qual que é o replication factor aqui pra gente. Então esse é um dos pontos principais na hora que a gente está fazendo a descrição de um tópico.

**[03:27]** Com isso você já consegue ter uma visão um pouco mais geral de tudo que está acontecendo. Maravilha? No nosso próximo vídeo a gente vai começar a consumir uma mensagem e enviar uma mensagem aí pra esse tópico. Um grande abraço pra você, tudo de bom, e a gente se vê no próximo vídeo.

---

← [Criando primeiro tópico](../m02-conceitos-basicos-na-pratica/f327-m02-a02-criando-primeiro-topico.md) · [Consumindo e produzindo mensagens](../m02-conceitos-basicos-na-pratica/f327-m02-a04-consumindo-e-produzindo-mensagens.md) →
