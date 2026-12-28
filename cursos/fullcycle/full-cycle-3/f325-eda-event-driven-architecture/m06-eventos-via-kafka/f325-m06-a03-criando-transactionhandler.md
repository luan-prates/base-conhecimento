---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 3
titulo: "Criando TransactionHandler"
duracao: "06:26"
status: transcrita
conteudo_id: 10624
video_id: "ba906391-eccc-4971-87a0-2e42447a6854"
temas: []
---

# Criando TransactionHandler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Apresentando o pacote do Kafka](../m06-eventos-via-kafka/f325-m06-a02-apresentando-o-pacote-do-kafka.md) · [Registrando handler](../m06-eventos-via-kafka/f325-m06-a04-registrando-handler.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente já tem a lib aqui, que a gente pode consumir mensagens do Kafka, ou que a gente pode produzir mensagens para o Kafka, nesse nosso caso a gente vai produzir mensagens, quando a gente cria uma nova transação, a gente manda uma mensagem, a gente vai começar a fazer essa integração, e na realidade ela é bem simples de forma geral. Olha só que interessante, quando nós estamos aqui no nosso interno, a gente tem os nossos eventos, e a gente tem um evento que é TransactionCreated, e até aí está tudo bem, não tem problema, mas esse evento ele tem que ter o que? Handlers, o que um handler faz? Quando o evento é disparado, o handler é executado, e a gente vai ter um handler que vai fazer o seguinte, ele vai falar que uma transação é criada, então vou criar uma pastinha aqui dentro mesmo, chamado de handler, e aqui eu vou criar um arquivo chamado de TransactionCreatedKafka.go E aqui o que eu vou fazer? Eu não sei se você lembra, mas quando nós estamos aqui no nosso evento, o nosso handler ele tem o que aqui no final das contas? Um método chamado handle, e é essa interface que a gente quer trabalhar. Então o que eu vou fazer aqui no meio dessa história?

**[01:26]** Eu vou criar aqui, para a gente, um tipo chamado TransactionCreatedKafkaHandler Legal? Que vai ser uma struct, e nessa struct aqui, adivinha só quem que eu vou chamar? Eu vou chamar o nosso produtor do nosso Kafka, que é o cara que vai mandar a mensagem. Então eu vou colocar assim, Kafka, Kafka.producer Mas não é esse Kafka aqui galera, tá? Somente para a gente se lembrar, é o Kafka baseado nessa lib aqui. Então o que eu vou fazer?

**[02:13]** .com, como que é o nome do nosso pacote? O CycleMicroserviceWallet. Então o que eu vou fazer? Eu vou colocar aqui, legal? Barra PKG barra Kafka, legal? Então isso aqui é o cara que a gente está querendo trabalhar. E agora eu vou criar uma função construtora aqui pra mim, né? Vamos lá, func new TransactionCreated, pra gente conseguir trabalhar. Basicamente é isso, né? Estou criando uma função, eu tenho que passar no construtor aqui, vamos dizer, qual que é a minha instância do meu produtor do Kafka e ele retorna aqui, né? A nossa TransactionCreatedKafkaHandler aqui pra gente, beleza? Agora, aonde está o pulo do gato? O pulo do gato está no nosso método handle, né? O método handle é o cara que vai fazer com que a gente implemente a interface que a gente está querendo. Então eu vou fazer o seguinte, ó. H, eu vou colocar aqui, ó, TransactionCreatedKafkaHandler, o nome do nosso método vai ser handle, a gente vai ter a mensagem que é vende event.eventInterface, legal? Além disso, a gente tem que passar um WaitGroup, né? Sync.WaitGroup

**[03:59]** e aqui pra gente, legal? Então, com isso aqui, eu começo a poder trabalhar. Por quê? Eu pego a mensagem, publico no Kafka e falo aqui que a mensagem, que o WaitGroup acabou. Então, pra fazer isso, eu vou fazer o seguinte, eu vou dar um defer wg.dono. Por que esse cara dá um dono? Porque depois que ele executar tudo, ele dá esse dono no meu WaitGroup, legal? E depois, agora, eu quero mandar a minha mensagem no Kafka. Como é que funciona, então? Vou colocar h.kafka.publish e aqui eu vou ter que passar o nome da mensagem, se você perceber, aqui pra gente, tá? O nome da mensagem não, a mensagem em si e qual é aqui que essa mensagem for mandada e qual é o tópico que essa mensagem ela foi enviada aqui pra gente. Então, qual que é a mensagem que a gente vai receber? Então, eu vou pegar aqui a nossa mensagem. Então, eu vou colocar aqui a mensagem, legal? Qual que é aqui? Eu vou trabalhar com aqui em branco, aqui. A gente não precisa daqui do Kafka, por enquanto. E aqui o tópico, tá? Eu vou chamar de transactions, que vão ser todas as nossas transações.

**[05:20]** Tudo que acontecer de transação vai pra cá, legal? Somente para nível de saber, tá? O que que eu vou fazer? Eu vou colocar o seguinte, eu vou colocar um fmt.fprintln Eu acho que nem preciso fazer fprintf, pode ser. Vou dar um fprintf e eu vou fazer o seguinte aqui pra mim. Eu vou pedir pra ele imprimir, sabe de uma coisa, galera? Então, eu vou dar um ftprintln falando que foi chamado a nossa mensagem com Kafka aqui pra gente e eu vou colocar qual que é a mensagem que a gente estava querendo aqui, beleza? Só para saber que foi chamado esse nosso evento aqui. E agora a gente já implementou o nosso handler. Se você pensar bem, ele é bem simples de ser implementado. O que que nós vamos fazer? No nosso próximo vídeo, a gente vai amarrar as pontas agora aí, beleza? Então, vamos nessa!

---

← [Apresentando o pacote do Kafka](../m06-eventos-via-kafka/f325-m06-a02-apresentando-o-pacote-do-kafka.md) · [Registrando handler](../m06-eventos-via-kafka/f325-m06-a04-registrando-handler.md) →
