---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Conceitos básicos na prática"
aula: 5
titulo: "Introdução aos consumer groups"
duracao: "06:47"
status: transcrita
conteudo_id: 7198
video_id: "cf5df272-764a-4077-a267-29c815a1e61e"
temas: []
---

# Introdução aos consumer groups

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Conceitos básicos na prática](f327-m02-conceitos-basicos-na-pratica.md)

← [Consumindo e produzindo mensagens](../m02-conceitos-basicos-na-pratica/f327-m02-a04-consumindo-e-produzindo-mensagens.md) · [Por dentro de um consumer group](../m02-conceitos-basicos-na-pratica/f327-m02-a06-por-dentro-de-um-consumer-group.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior, a gente fez o que no final das contas? A gente conseguiu produzir mensagens e consumir essas mensagens também. Agora, eu quero fazer algo um pouquinho diferente para a gente entender uma coisa aqui. Olha só que interessante! A gente tem aqui um Kafka console, aqui desde o início, e eu vou copiar isso aqui e vou colar aqui. Então, estou criando um outro consumidor aqui para a gente. Então, vou dar um enter aqui e esse nosso consumidor vai ler desde o início também as mensagens. Então, se você perceber, a gente está aqui com dois consumidores lendo cada coisa aqui pra gente. Legal? Agora, o que eu vou fazer? Eu vou adicionar mais um cara aqui e esse nosso cara vai ser o nosso producer, onde a gente vai produzir uma mensagem. Então, vou dar aqui um Kafka console, producer, menos menos bootstrap, praço server, é igual a localhost 2.90.92, menos menos top, é igual a teste.

**[01:15]** Legal? Então, olha só que interessante agora! Eu tenho dois consumidores e a gente vai começar a produzir as mensagens. Então, eu vou colocar aqui produzido. Mandei a mensagem e os dois consumidores, nesse momento, receberam a mensagem. Agora, vou colocar de novo 1, 2, 3, 4, 5. Então, perceba aqui, nesse momento, que esses dois caras estão lendo essas mensagens de conjunto. Cada um lê todas as mensagens, porque eles são consumidores totalmente independentes.

**[02:06]** Um pode ser um software financeiro, o outro pode ser o software lá na parte de suporte. Então, cada software, por exemplo, tem que ficar lendo eventos e eles lêem todas as mensagens. Mas, a gente tem aquela situação que é um pouquinho diferente, que é quando a gente quer colocar mais workers lendo os nossos softwares. E aí, nesse caso, pra fazer isso, a gente tem que trabalhar com Consumer Groups. Quando eu falo que dois consumidores fazem parte do mesmo grupo, cada consumidor vai ler de uma partição diferente. Então, vamos fazer isso aqui na prática, para a gente entender como que essa parada funciona. Deixa eu matar esse processo. E aqui, eu vou fazer o seguinte, eu vou colocar menos, eu vou colocar aqui, GROUP é igual a X. Igual ao exemplo que eu dei lá nos nossos slides. Vou dar um ENTER aqui, e agora ele está lendo. Ele começou a ler desde o início, eu deveria até ter tirado o FROM BEGINNING. Deixa eu tirar o FROM BEGINNING, para não nos atrapalhar aqui na leitura.

**[03:23]** Vou tirar aqui o FROM BEGINNING, para ele continuar onde a gente está. Deixou? Vou dar um ENTER, e ele vai começar a consumir. Agora, aqui, eu vou fazer exatamente a mesma coisa. Eu vou até recopiar esse comando aqui, e eu vou colocar ambos consumidores no mesmo grupo. Legal? Então, agora a gente vai começar a perceber algumas coisas aqui interessantes. Por exemplo, eu vou mandar uma mensagem aqui, Z, e você vai perceber que somente esse cara leu, esse cara não leu. Por quê? Provavelmente, quando eu digitei Z, essa mensagem foi para uma partição, e quem estava lendo essa partição, era esse consumidor. Esse consumidor está lendo alguma outra partição, então a mensagem não apareceu para ele. E agora, eu vou colocar aqui, X.

**[04:31]** Opa, esse cara leu, e esse cara não leu. Provavelmente, quando a gente mandou a mensagem, caiu em uma partição que esse cara estava lendo. Então, você percebe que não interessa quantos consumers você tenha. Quando cada um está lendo de uma partição diferente, não tem perigo de os nossos consumidores lerem a mensagem duas vezes. Por quê? Porque cada consumidor fica ali atribuído para uma partição. Então, vamos lá, fazer de novo aqui. Vou colocar C. Esse cara leu, e esse não leu. Vou colocar V. Esse cara leu, e esse não leu. Vou colocar B.

**[05:20]** Esse cara leu. Então, olha, olha só que interessante, esse cara que leu mais do que uma vez, talvez, talvez, simplesmente talvez, esse cara esteja lendo duas partições, e esse cara esteja lendo apenas uma. Por quê? Porque a gente tem três partições e dois consumers. Então, um consumer, nesse caso, está lendo duas partições, e o outro consumer está fazendo o quê? Lendo apenas uma partição. Então, vamos continuar aqui. VBNM, ponto, barra, tá? Então, você vai perceber que a gente tem aqui esse comportamento sempre. Então, ó, vírgula e ponto, vírgula e ponto, caiu aqui.

**[06:07]** Então, eu acredito que esse cara está lendo duas partições, e esse cara está lendo uma. Maravilha? Então, agora, a gente iniciou uma outra etapa aqui, para a gente entender sobre consumer groups, porque uma vez que a gente entende isso aqui, vai ficando mais fácil da gente entender aqueles conceitos que estão por trás ali do caso. Maravilha? No nosso próximo vídeo, a gente vai começar a monitorar esses consumer groups, tá? Para a gente entender como está o funcionamento aqui do caso. Maravilha? Um grande abraço, tudo de bom, e até o nosso próximo vídeo.

---

← [Consumindo e produzindo mensagens](../m02-conceitos-basicos-na-pratica/f327-m02-a04-consumindo-e-produzindo-mensagens.md) · [Por dentro de um consumer group](../m02-conceitos-basicos-na-pratica/f327-m02-a06-por-dentro-de-um-consumer-group.md) →
