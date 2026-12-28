---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Conceitos básicos na prática"
aula: 4
titulo: "Consumindo e produzindo mensagens"
duracao: "08:26"
status: transcrita
conteudo_id: 7197
video_id: "4da01378-cc62-4369-b377-65aa77386510"
temas: []
---

# Consumindo e produzindo mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Conceitos básicos na prática](f327-m02-conceitos-basicos-na-pratica.md)

← [Detalhando nosso tópico](../m02-conceitos-basicos-na-pratica/f327-m02-a03-detalhando-nosso-topico.md) · [Introdução aos consumer groups](../m02-conceitos-basicos-na-pratica/f327-m02-a05-introducao-aos-consumer-groups.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a parada está ficando bacana para a gente aqui. Por quê? Porque a gente vai começar a consumir as nossas mensagens. A gente já sabe que o tópico já foi criado, agora a gente tem que entender como que a gente consegue mandar mensagens e como que a gente consegue ler essas mensagens. Então a gente tem aquele conceito do produtor e do consumidor. Então se você olhar aqui, eu tenho um camarada chamado Kafka Console Consumer. Esse cara aqui é o cara responsável para começar a consumir um tópico. Lembrando galera, esse processo aqui a gente faz e é muito normal a gente fazer com o nosso software. Então o que eu vou fazer? Vou dar um ENTER aqui e se você olhar a gente vai ter aqueles grandes pontos que a gente falou.

**[01:01]** Primeira coisa, a gente tem que escolher o tópico que a gente quer consumir. Um outro ponto, a gente vai ter que passar o Bootstrap Server aqui pra gente. Se a gente quiser consumir uma partição em específica, a gente pode escolher também aqui. Um outro caso aqui é, lembra que a gente falou de Consumer Group. O Consumer Group nos ajuda a agrupar diversos consumers para a gente ter aquele processo de leitura. Depois a gente vai fazer uma experiência aqui, porque isso aqui é extremamente importante. O From Beginning é algo bem importante também. Por que? Vamos imaginar que eu começo a mandar mensagens ali para aquele meu consumidor.

**[01:47]** Na hora que eu começo a ler, eu começo a ler as mensagens a partir das novas mensagens que vão chegando. As antigas eu não leio por padrão. Se eu quiser ler as mensagens antigas por padrão, o que eu faço? Eu coloco aqui o From Beginning e aí ele vai me apontar para o Offset 0 e aí eu começo a ler a partir das principais. E o que mais eu preciso é o Bootstrap Server, o tópico que eu quero ler, se é From Beginning ou não, o nome do grupo e OK aqui para a gente. Então vamos lá. Kafka, Kafka, Console, Consumer, menos menos Bootstrap, traço o server, é igual ao Localhost, 2.90.92, menos menos Topic é igual a Consumer, Consumer não. O nosso Topic é teste aqui pra gente. O que mais que a gente precisa? Eu acho que só isso está bom na realidade.

**[02:51]** Vamos lá, vou dar um Enter aqui e show de bola, eu acredito que ele está consumindo o nosso tópico agora. Agora a gente tem que começar a enviar mensagens para esse tópico. Então a gente precisa do nosso querido producer. Então o que eu vou fazer, eu vou criar mais um Shellzinho aqui, não vai ter jeito. E eu vou entrar aqui no nosso Docker, para ver se eu consigo separar esse cara aqui, eu tenho um Ok. Então vou fazer o seguinte, eu vou entrar aqui de novo, vai, só para a gente ver. Então agora o que eu vou fazer? Eu vou fazer a configuração do nosso Kafka Producer, legal? Então o que vai acontecer? Eu vou dar um Kafka, console, producer, aqui pra gente, menos menos Bootstrap, traço o server, é igual ao Localhost, 2.90.92. E agora eu vou colocar o que pra gente também? A gente vai produzir a mensagem, e a gente vai produzir a mensagem aonde? Para o nosso tópico.

**[04:21]** Então vou colocar menos menos tópico, é igual a teste aqui pra gente. Então vou dar um Enter, e agora se você perceber, a gente tem esse carinha aqui pra gente. Então a nossa ideia é que todas as vezes que a gente manda uma mensagem aqui, essa mensagem apareça aqui embaixo pra gente. Então essa que é a nossa ideia. Então eu vou fazer o seguinte, testando, vou dar um Enter, e apareceu testando aqui. Então agora você pode perceber que a gente conseguiu fazer, no final das contas, o nosso primeiro teste. É um teste extremamente simples, e daí você deve estar pensando, poxa Wesley, tudo isso que a gente fez, foi simplesmente pra gente mandar uma mensagem aqui, e a mensagem sair do outro lado? Sim, nesse momento sim, mas você vai perceber que isso aqui é uma das coisas mais importantes que a gente tem nesse momento, que a gente consegue trabalhar com essa mensagem.

**[05:23]** Agora a gente vai fazer um teste, vou mandar a mensagem A, B, A, e agora eu vou sair do meu aqui, Consumer, e eu vou começar a mandar a mensagem aqui, C, D, E, e agora eu vou acessar o meu Consumer de novo. Então vamos lá, você consegue perceber que ele não leu a mensagem C, D, E, vou colocar F, G, perceba que ele partiu da onde eu estava, então parece que ele perdeu essas mensagens, mas é aquilo que eu falei pra vocês, não é que ele perde as mensagens, ele começa a ler a partir da onde o produtor começa a mandar as mensagens aqui pra gente.

**[06:21]** Agora se eu quiser ler aquelas mensagens do começo, o que eu vou ter que fazer? Eu vou ter que rodar aquele comando ali pra gente, se você olhar, é o Kafka, console, consumer, ele tem aqui o nosso querido from beginning, eu quero mostrar aqui, from beginning, esse cara aqui é o cara que vai nos ajudar, legal? Então vou fazer o seguinte, vou colocar o meu from beginning, e olha só o que vai acontecer agora, ele leu todas as mensagens aqui pra gente, e agora ele começa a trabalhar. Wesley, mas como assim ele leu todas as mensagens?

**[07:13]** Cadê a mensagem testando? Cadê a mensagem A? Cadê a mensagem B? Aquelas mensagens iniciais que a gente trabalhou e tudo mais? Elas estão aqui. Wesley, mas elas estão totalmente fora de ordem? Sim, elas estão fora de ordem. E por que elas estão fora de ordem? Porque cada mensagem foi pra uma partição diferente, então na hora que ele vai ler, ele vai ler um pouco de uma partição, um pouco de outra, um pouco de outra, e aí ele vai mostrando essas mensagens de acordo com o que ele foi lendo. Então a gente não garante a ordem das mensagens, a gente só consegue garantir a ordem das mensagens quando a gente tem uma key, e aqui a gente garante que a mensagem foi para a mesma partição, logo a gente consegue garantir essa ordem. Maravilha! Então agora a gente já conseguiu ler uma mensagem, a gente já conseguiu produzir mensagens, a gente começou a trabalhar aqui from beginning e é isso que a gente queria ver nesse momento. Maravilha? Um grande abraço pra você, tudo de bom e a gente se vê no próximo vídeo.

---

← [Detalhando nosso tópico](../m02-conceitos-basicos-na-pratica/f327-m02-a03-detalhando-nosso-topico.md) · [Introdução aos consumer groups](../m02-conceitos-basicos-na-pratica/f327-m02-a05-introducao-aos-consumer-groups.md) →
