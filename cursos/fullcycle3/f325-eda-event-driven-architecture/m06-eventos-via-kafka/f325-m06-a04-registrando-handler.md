---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 4
titulo: "Registrando handler"
duracao: "05:19"
status: transcrita
conteudo_id: 10625
video_id: "6042a564-8026-419b-ab01-a6b4afeb11dd"
temas: []
---

# Registrando handler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Criando TransactionHandler](../m06-eventos-via-kafka/f325-m06-a03-criando-transactionhandler.md) · [Disparando eventos](../m06-eventos-via-kafka/f325-m06-a05-disparando-eventos.md) →

## Transcrição

**[00:00]** Bom pessoal, agora nós já criamos o nosso handler e agora a gente precisa juntar as pontas. Como é que eu vou juntar as pontas? Eu vou aqui no meu cmd, vou aqui em main e olha só que interessante, aqui eu vou estabelecer a minha conexão com o Kafka. Como que eu faço isso aqui galera? Eu vou fazer o seguinte, eu vou criar aqui config-map ckafka.config-map, o que é ckafka Wesley? O que significa isso? Na realidade, aqui eu vou usar o Kafka da Confluent, mas eu vou criar um apelido para ele chamado ckafka, porque para a gente saber que é o Confluent Kafka, que não é a minha biblioteca que a gente criou, legal?

**[00:52]** E aqui eu vou colocar assim então, bootstrap-servers localhost 2.9092, não pode ser mais localhost porque nós estamos rodando dentro do container, né? Então eu vou colocar aqui, ckafka 2.9092, eu acho que é 9094, daqui a pouco a gente checa isso. Groupid eu vou chamar de wallet aqui para mim. E agora com isso, eu vou chamar o meu producer ckafka-producer, dois pontos, igual a ckafka.new ckafka-producer, e aqui eu tenho que passar o nosso config-map, legal? Agora que eu já tenho o meu ckafka-producer, o que que eu vou fazer?

**[01:42]** Eu preciso passar esse produtor no meu handler, lembra? Então o lance é o seguinte, olha só que interessante, eu tenho o event-dispatcher, eu tenho o meu evento, que a gente criou, e agora o que que eu quero fazer? Eu quero simplesmente registrar esse meu evento. Como é que eu registro esse meu evento, simplesmente? Vou registrar assim, event-dispatcher.register, aqui eu vou colocar o nome da minha transação que é transaction-created, é o nome do meu evento, e aqui eu vou passar o handler do meu ckafka, que é handler.transaction, e aqui eu vou passar o meu producer do ckafka que eu acabei de colocar, legal?

**[02:36]** Ou eu poderia fazer handler.new-transaction e passasse o ckafka-producer, também daria na mesma aqui, beleza? Então com isso agora, o que que acontece? Toda vez que a gente chamar o nosso evento transaction-created, legal, se a gente olhar aqui, transaction-created, o que que vai acontecer? Esse nosso handler agora aqui, ele vai ser executado, legal? É basicamente isso que tá acontecendo agora. E agora eu tô feliz, porque em tese, quando eu rodar nossa aplicação, tudo em tese deve funcionar.

**[03:24]** A única coisa que eu não criei ainda aqui, foi o nosso tópico do Apache Kafka, tá? Então o que que eu vou fazer? No nosso próximo vídeo, eu vou executar, fazer os testes que a gente tem que fazer, mas eu vou, nesse momento, acessar esse meu container do Kafka e eu vou criar manualmente esse tópico, tá? Eu poderia até utilizar o Confluent Control Center pra fazer isso aqui, eu poderia até subir ele no Docker Compose, deixa eu ver se a gente consegue subir, às vezes fica até mais fácil, deixa eu ver se o Copilot ajuda. Confluent Control Center, vamos ver se o meu Copilot ajuda aqui.

**[04:17]** Deixa eu ver, se não eu pego um Control Center pronto aqui pra gente. Control Center, e aqui eu tenho a imagem do Control Center, deixa eu ver se eu pego aqui. Deixa eu ver se eu tenho, galera, um Control Center prontinho aqui pra gente utilizar, se não eu pego no próximo vídeo. Pô, seguinte, eu vou pegar no próximo, ah não, aqui ó, ele achou, Enterprise Control Center. Vamos ver se esse cara vai funcionar, eu só vou tirar algumas dependências que a gente não precisa ter aqui, né, que é o Kafka, etc, vamos ver se ele vai conseguir rodar dessa forma.

**[05:05]** Se ele não conseguir rodar, apesar que ele tá chamando aqui ksqlDB, etc, eu vou fazer o seguinte, galera, no próximo vídeo eu já venho com isso pronto pra gente não ficar perdendo tempo na hora de a gente trazer, beleza? Então vamos nessa.

---

← [Criando TransactionHandler](../m06-eventos-via-kafka/f325-m06-a03-criando-transactionhandler.md) · [Disparando eventos](../m06-eventos-via-kafka/f325-m06-a05-disparando-eventos.md) →
