---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 12
titulo: "Produtor indepotente"
duracao: "04:11"
status: transcrita
conteudo_id: 7192
video_id: "379920da-8691-41f5-a16f-d208afca6f72"
temas: []
---

# Produtor indepotente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Garantia de entregas parte 2](../m01-introducao/f327-m01-a11-garantia-de-entregas-parte-2.md) · [Consumers e Consumer groups](../m01-introducao/f327-m01-a13-consumers-e-consumer-groups.md) →

## Transcrição

**[00:00]** Olá, pessoal, tudo bem? Agora a gente vai falar sobre um nome muito bacana. A gente vai falar sobre indepotência. A gente vai falar sobre o produtor indepotente. O que isso significa? Para que serve? Vamos tentar entender como é que funciona essa história aqui. Isso é importante. Seguinte, vamos imaginar que a gente tem essa situação. Deixe-me tentar explicar aqui. Eu tenho um produtor, ele vai mandar mensagem para o broker. Então, o que acontece? Ele manda a mensagem 1, o broker retorna para ele falando que ok. Deu um X. Mandou a mensagem 2, recebeu um X. Mandou a mensagem 3, recebeu um X.

**[00:50]** O grande ponto é que na hora que ele mandou a mensagem 4, adivinha o que aconteceu? Houve um problema de rede. E não tem jeito. Se tem uma coisa que a gente tem absoluta certeza é que em algum momento você vai poder ter esse problema de rede. É inevitável. E ele tem um teste. Como o produtor tentou mandar, teve esse probleminha de rede, etc. O que aconteceu? Ele enviou essa mensagem novamente e recebeu o Acknowledge. Porém, o que acontece? Aquela mensagem que ficou lá, ali na rede, que teve aquele problema, houve um retry de alguma forma. A mensagem acabou indo também. E aí, o que acontece? Mensagem duplicada.

**[01:37]** Então, o que acontece? A mensagem 4 pode ter ido mais do que uma vez. Exatamente por esse tipo de situação. Nesse caso, quando acontece esse tipo de situação, a gente pode dizer que o produtor indepotente, a indepotência é off. O que isso significa? Significa que se acontece isso, duplica mesmo e abraça, que dói menos. O grande ponto é o seguinte. Nesse caso, ele vai gravar a mensagem 4 duplicada e o consumer vai ler a mensagem duas vezes. É o que vai acontecer. E aí, a culpa não é do Kafka, é do produtor que mandou a mensagem duas vezes. Entende? O produtor mandou a mensagem duas vezes. De uma forma ou de outra, é isso que o Kafka acabou entendendo.

**[02:28]** Porém, o grande ponto aqui é como a gente consegue evitar esse tipo de problema. E, de uma certa forma, é um baita problema. Então, nesse tipo de caso, a gente tem algo que a gente chama de produtor indepotente. O grande ponto aqui é o seguinte. Quando a gente fala que o produtor é indepotente, a gente manda a mensagem e pode acontecer exatamente aquela situação. O Kafka vai se ligar que isso aconteceu e ele vai descartar uma das mensagens. Então, é algo que gera mais lentidão, mas o Kafka consegue descartar a mensagem e também, ao mesmo tempo, ele consegue garantir que aquela mensagem caia na ordem correta ainda.

**[03:28]** Porque ele tem os timestamps. Então, ele consegue fazer todo esse esquema para a gente trabalhar. Então, a gente consegue trabalhar com essa tal da indepotência. Então, se você tiver com o modo indepotência ON, você também garante, mesmo que você mande a mensagem duas vezes, o Kafka vai conseguir fazer esse descarte automaticamente. Então, esse é mais um detalhe super importante. E, no nosso próximo vídeo, a gente vai começar a falar alguns pontos de quem? Do consumer. Chega de falar muito tempo de produtor, de produtor, quantas entregas, indepotência e tudo mais. Vamos falar agora um pouco mais sobre o consumidor. Vamos nessa!

---

← [Garantia de entregas parte 2](../m01-introducao/f327-m01-a11-garantia-de-entregas-parte-2.md) · [Consumers e Consumer groups](../m01-introducao/f327-m01-a13-consumers-e-consumer-groups.md) →
