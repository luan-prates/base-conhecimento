---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Produzindo mensagens"
aula: 7
titulo: "Compression"
duracao: "04:15"
status: transcrita
conteudo_id: 17356
video_id: "f8d8d70a-20f3-43fa-a2b0-2c0c07953cb0"
temas: []
---

# Compression

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Produzindo mensagens](f419-m04-produzindo-mensagens.md)

← [Serializers](../m04-produzindo-mensagens/f419-m04-a06-serializers.md) · [Poll Loop](../m05-consumindo-mensagens/f419-m05-a01-poll-loop.md) →

## Transcrição

**[00:00]** Pessoal, nós já sabemos que o Kafka é utilizado principalmente em aplicações de grande porte por empresas que produzem uma quantidade absurda de dados por dia. Por isso, o custo de armazenamento costuma ser um custo bastante alto. Além disso, devemos levar em consideração também que quando a mensagem é persistida no broker, ela será replicada. Em produção, nós costumamos configurar um replication factor de pelo menos 3 ou de 5. Então, aquelas informações produzidas ainda serão replicadas dentro do broker. Para que a gente amenize um pouco esse custo aqui com armazenamento, nós podemos utilizar um compression type, que nada mais é do que um algoritmo de compressão que será utilizado pelo produtor. Então, nós temos aqui disponível o Gzip, o LZ4, o Snap e o ZSTD, além de none, que é o padrão, ou seja, sem compressão. Bom, podemos utilizar aqui qualquer um, mas é importante de, no momento de utilizar aqui esse algoritmo, avaliar o equilíbrio entre a utilização de CPU para compressão das informações e a taxa de compressão. Porque você poderia utilizar, por exemplo, o Gzip, que oferece sim uma taxa de compressão bem interessante, porém que requer uma utilização de CPU bem mais intensa. Então, você pode prejudicar a performance da sua aplicação. É importante fazer esse equilíbrio, considerar isso no momento de escolher o algoritmo.

**[01:20]** Nós temos também o compression level, que ele vai depender aqui do tipo de compressão que você está utilizando. Por exemplo, para Gzip, os valores disponíveis, se eu não me engano, são de 0 até 9. Nós podemos verificar aqui na documentação que é isso mesmo. para Gzip de 0 até 9, de 0 a 12 para LZ4, somente 0 para Snap e o "-1", ele é o valor padrão para aquele algoritmo. Então, cada algoritmo, ele tem um valor default e se você colocar "-1", esse será o valor utilizado independente do compression type, ou melhor dizendo, cada compression type tem o seu próprio valor. Bom, acontece o seguinte. Você pode imaginar que ao definirmos aqui o algoritmo de compressão, cada mensagem será comprimida. Mas o que na verdade é comprimido é todo o batch de mensagens. Então, se você tem um lote com 100 mensagens, todo esse lote em conjunto será comprimido. E junto com esse lote de mensagens é enviado também o algoritmo de compressão. Dessa forma, o nosso consumidor não precisa saber de antemão qual é o algoritmo utilizado. Quando ele obter aquele batch de mensagens, ele já verifica qual é o algoritmo e já faz a descompactação, a descompressão, utilizando aquele algoritmo específico. Então, a configuração de compressão acontece aqui no produtor somente. Não precisamos nos preocupar com isso do lado do consumidor.

**[02:49]** Beleza? Então é importante também que você considere isso quando estiver desenvolvendo o seu produtor, porque se você tem uma produção síncrona, onde você vai ter ali o envio de uma mensagem de forma individual, você pode ter uma taxa de compressão de forma geral bem inferior. Agora, quando você tem um lote maior de mensagens, a compressão De uma forma geral, ela costuma ser mais vantajosa, certo? Então, considere aqui o Linger, considere a produção assíncrona, como eu estou mostrando neste exemplo. E esse valor, ele pode alterar através do tempo. Não é porque você começou a produzir as mensagens utilizando Gzip que esse algoritmo deva ser utilizado para sempre, tá? Depois você pode alterar aqui para um outro algoritmo qualquer. E aí o próprio consumidor, como eu já disse, recebeu o batch, verifica o algoritmo, que pode se alterar a qualquer momento, e realiza a descompressão necessária. Bom, vamos rodar aqui só para nós vermos se funciona, tá? Não dá para nós fazermos muitas verificações, até porque se nós olharmos lá no kaf batch UI, nós já veremos a mensagem descomprimida, né? Então, produzimos aqui várias mensagens, podemos alterar.

**[04:01]** para gzip e produzir de novo no mesmo tópico e não teremos nenhum problema, certo? Então, utilize aqui, considere esse algoritmo de compressão ou um desses algoritmos de compressão para a sua aplicação.

---

← [Serializers](../m04-produzindo-mensagens/f419-m04-a06-serializers.md) · [Poll Loop](../m05-consumindo-mensagens/f419-m05-a01-poll-loop.md) →
