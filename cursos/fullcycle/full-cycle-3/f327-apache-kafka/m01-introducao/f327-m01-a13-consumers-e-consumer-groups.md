---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 13
titulo: "Consumers e Consumer groups"
duracao: "07:22"
status: transcrita
conteudo_id: 7193
video_id: "15130137-0af9-4db4-a813-e2cbc3d35481"
temas: []
---

# Consumers e Consumer groups

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Produtor indepotente](../m01-introducao/f327-m01-a12-produtor-indepotente.md) · [Repositório do módulo](../m02-conceitos-basicos-na-pratica/f327-m02-a01-repositorio-do-modulo.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar agora sobre consumer, é isso mesmo, a gente vai falar sobre os consumers e como que esses caras também têm esse papel no Kafka. A gente entendeu como o Kafka funciona, como que as mensagens são enviadas para o Kafka, agora a gente vai entender a dinâmica de como que os consumidores trabalham aí nesse nosso caso. Vamos nessa. Seguinte, consumers. Então eu tenho o meu produtor, eu tenho o meu tópico, que a parte são 0, 1 e 2, e aí eu tenho o meu consumidor. O que que acontece? Quando eu mando a mensagem, o meu consumidor, ele vai ter que ler, nesse meu caso, na parte que são 0, na 1 e na 2, porque eu tenho o que? Apenas um consumidor. Então essa dinâmica é extremamente importante, porque às vezes a gente fica pensando, poxa Wesley, eu tenho 5 partições, mas eu só tenho um consumidor. O que será que vai acontecer? Vai dar problema? Ele só vai ficar lendo de uma partição?

**[01:05]** Não. O que vai acontecer é, você tem um monte de partição, você tem um consumidor, na prática, em relação à velocidade de processamento de mensagem, não vai mudar nada, porque no final das contas você tem apenas um cara e ele vai ter que processar todas as mensagens. Então isso aí é um fato que a gente tem. Por outro lado, a gente pode ter uma sensação, um ponto muito importante, e é isso que eu quero que você preste atenção, que é algo que a gente chama de Consumer Groups, ou seja, grupos de consumidores, e preste muito bem atenção nessa parte, é muito importante mesmo. Seguinte, eu mandei a mensagem, eu tenho 3 partições, e aí eu tenho um grupo, eu vou chamar esse grupo de X, e o grupo X aqui. Nesse grupo X eu tenho o Consumer A e o Consumer B.

**[01:59]** Então Wesley, o que é o Consumer A e o Consumer B? O Consumer A e o Consumer B pode ser exatamente o mesmo software, rodando em máquinas diferentes, ou em processos diferentes. Eles fazem a mesma coisa. Já que eles fazem a mesma coisa, eu vou colocá-los dentro do mesmo grupo. E na hora que eu coloco esses caras dentro do mesmo grupo, o que vai acontecer? A partição A vai ser lida pelo Consumer A, a partição 0 e 1 vai ser lida pelo Consumer A, e a partição 2 vai ser lida pelo Consumidor B, aqui nesse caso. Então quando eu tenho um grupo de consumidores, e eu falo que os consumidores estão dentro de um grupo, aí a coisa muda de figura. Por quê? Porque daí esses consumidores, o Kafka consegue ajeitar para que os consumidores consigam fazer o bem bolado das leituras da partição.

**[03:04]** Agora eu vou dizer uma coisa, se eu tivesse, por exemplo, um Consumer Y, não quero nem falar C para não misturar, um Consumer Y, e ele não estivesse no grupo X, esse Consumer Y ia estar lendo a partição 0, 1 e 2. Só está havendo a leitura da partição 0 e 1 por um Consumer, e a 2 pelo Consumer B, porque eles estão no mesmo grupo. Se não tiver grupo, basicamente o Kafka trata que o próprio consumidor é o próprio grupo, ou seja, só tem um no mesmo grupo dele, então ele vai ler de todas as partições.

**[03:51]** Então a coisa mais comum do mundo mesmo, quando você está trabalhando com o Kafka, é na hora de você consumir, você falar qual é o grupo que você está consumindo, porque daí todo mundo que estiver no mesmo grupo vai ser distribuído para ler de partições diferentes para conseguir ter uma melhor performance nessas leituras. Então olha só que interessante também aqui, eu posso ter nesse momento, o meu grupo X agora, com três consumidores. Então olha só o que vai acontecer, agora cada consumidor lê uma partição, e nesse caso eu tenho o melhor dos mundos, porque cada cara está lendo de um, então eu tenho a melhor performance, está todo mundo bonitinho.

**[04:39]** E daí com certeza, eu sei que já deve ter passado pela sua cabeça. Wesley, mas e se eu adicionar mais um cara aqui, o que vai acontecer? Sabe o que vai acontecer? Nada, ele vai ficar idle, ele vai ficar parado. Não tem como dois consumidores que estão no mesmo grupo lerem a mesma partição. É sempre um consumer por partição, não tem como dois consumers no mesmo grupo lerem a mesma partição.

**[05:26]** O que pode acontecer é eu ter dois consumers em grupos diferentes, esses caras sim vão poder ler a mesma partição, porque eles estão em grupos diferentes. Agora dentro de um mesmo grupo, cada consumer lê sempre uma partição no máximo. Se tiver mais consumer do que partição, o consumer vai ficar parado ali sem ler nada enquanto isso. Então isso aí é extremamente importante, porque já deu para perceber que não adianta sair criando um monte de partição, se você tem pouco consumer, porque seus consumers vão ter que sair lendo um monte de partição. Mas também não adianta encher de um monte de consumer, se a quantidade de consumers que você tem é maior do que a quantidade de partições.

**[06:14]** Então o melhor dos mundos é sempre você ter a mesma quantidade de partições, ser a mesma quantidade de consumidores. Se for menos, alguém vai ficar mais supercarregado, se for mais, alguém vai ficar parado. Então isso aí é um ponto importantíssimo, coloque bem na sua cabeça. Trabalhar com grupos de consumo é muito comum, você sempre vai ter que citar. Se você não falar qual é o seu grupo, o grupo está sendo o próprio consumidor, é um grupo de um. Sabe aquele usuário? Eu tenho um usuário Wesley, qual é o grupo do Wesley? Ah, não tem grupo, então o nome do grupo é ele mesmo. Então o Wesley tem um grupo Wesley, onde ele tem as permissões do grupo, porque o Wesley faz parte do próprio grupo dele.

**[07:03]** Então é mais ou menos essa pegada aqui. Então preste bem atenção, assista novamente esse vídeo se você achar necessário, mas tente entender esse raciocínio, porque realmente faz muita diferença lá na frente se você não entender. Fechou? Um grande abraço e até o nosso próximo vídeo.

---

← [Produtor indepotente](../m01-introducao/f327-m01-a12-produtor-indepotente.md) · [Repositório do módulo](../m02-conceitos-basicos-na-pratica/f327-m02-a01-repositorio-do-modulo.md) →
