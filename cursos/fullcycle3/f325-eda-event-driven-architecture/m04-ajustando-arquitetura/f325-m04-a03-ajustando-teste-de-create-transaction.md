---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 3
titulo: "Ajustando teste de create transaction"
duracao: "04:16"
status: transcrita
conteudo_id: 10543
video_id: "7d3004ac-a3ad-47ec-b586-a8bbc006cc9f"
temas: []
---

# Ajustando teste de create transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Implementando eventos no create transaction](../m04-ajustando-arquitetura/f325-m04-a02-implementando-eventos-no-create-transaction.md) · [Subindo mysql](../m04-ajustando-arquitetura/f325-m04-a04-subindo-mysql.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente botou esse cara aqui, mas a gente viu que os nossos testes pararam de funcionar, né? Então vamos tentar fazer esse cara funcionar aqui. Bom, uma coisa para a gente está muito clara, né? Nós não temos parâmetros o suficiente para a gente conseguir trabalhar. Então nós vamos precisar fazer esses ajustes e provavelmente criar alguns outros mocs aqui. Então a primeira coisa que eu vou fazer aqui, eu vou criar um moc, a gente já tem um moc account, um moc transaction, beleza? Então o que eu vou fazer? Eu vou criar um dispatcher aqui para a gente. Então vamos aqui ó, dispatcher, dois pontos igual a event.newEventDispatcher, beleza?

**[00:51]** E aqui eu vou criar event, dois pontos igual a event.newTransactionCreated, tá? Mas esse cara aqui eu não tenho, tá? Por quê? Porque nós não criamos. Então o que eu vou fazer assim? Eu vou fazer o seguinte, eu vou chegar aqui, criar uma pastinha aqui para mim, tá? Dentro de interno, chamada de event. E dentro desse event aqui, eu vou criar um evento chamado de transactionCreated.go. E dentro desse arquivinho aqui, muito simples, o que eu vou fazer? Eu vou implementar aquela interface. Então eu tenho o package event, type transactionCreated, name é uma string, né?

**[01:43]** E o nosso payload é uma interface vazia aqui para a gente. Aqui não tem vírgula, confundindo com Rust. Então agora eu vou dar um transactionCreated e eu vou dar um return aqui para mim, né? E eu vou colocar o name como transactionCreated, dessa forma aqui vai ser o nome do meu evento quando eu quiser pegar o nome do meu evento. Então aqui ó, eu vou ter um getName, que vai trazer o meu name, eu vou ter um getPayload, que ele vai trazer o resultado do meu payload, eu vou ter um setPayload, que ele vai trazer aqui o meu payload, então eu vou e.payload é igual ao payload que está sendo passado, e o getDateTime, opa, func e transactionCreated getDateTime, que eu vou colocar .time, .time aqui para mim, e ele vai retornar um time.null.

**[03:01]** Baseado nisso aqui, agora eu tenho esse meu evento, legal? Então eu vou colocar event.newTransactionCreated, legal? E agora que eu tenho esse meu evento, o que eu vou fazer? Eu vou passar aqui o meu dispatcher e o meu evento. E agora, feito isso aqui, vamos ver se vai funcionar. Funcionou, passou o meu teste, porque eu passei esses caras aqui, e ele está conseguindo a ser executado. Show de bola? Agora, tem uma coisa aqui que é bem importante a gente entender, galera. Toda vez que você estiver trabalhando com um evento, você cria o seu cara do evento, legal?

**[03:52]** Por quê? Porque se você for disparar isso para um Kafka, para um RabbitMQ, para qualquer outro tipo, você vai ter todos os dados do evento que você vai precisar para enviar esse tipo de coisa. Nesse caso, a gente tem data, a gente tem os dados e o nome do evento, que é o suficiente aqui da forma como a gente está trabalhando. Maravilha? Então, já criamos o nosso evento, fizemos o nosso teste passado. Até o nosso próximo vídeo.

---

← [Implementando eventos no create transaction](../m04-ajustando-arquitetura/f325-m04-a02-implementando-eventos-no-create-transaction.md) · [Subindo mysql](../m04-ajustando-arquitetura/f325-m04-a04-subindo-mysql.md) →
