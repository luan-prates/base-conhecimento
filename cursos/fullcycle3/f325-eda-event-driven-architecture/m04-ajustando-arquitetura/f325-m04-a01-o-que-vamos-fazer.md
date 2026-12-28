---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 1
titulo: "O que vamos fazer"
duracao: "01:43"
status: transcrita
conteudo_id: 10541
video_id: "7e7e8e28-9a46-410b-972a-2d69584accad"
temas: []
---

# O que vamos fazer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Adicionando go routine no event dispatcher](../m03-manipulando-evento/f325-m03-a12-adicionando-go-routine-no-event-dispatcher.md) · [Implementando eventos no create transaction](../m04-ajustando-arquitetura/f325-m04-a02-implementando-eventos-no-create-transaction.md) →

## Transcrição

**[00:00]** Bom, pessoal, e agora a gente vai voltar a colocar a mão na massa no nosso projeto da Wallet Core, legal? Agora você entendeu como que a gente consegue trabalhar com eventos, pelo menos criar um event dispatcher para que a gente consiga realizar eventos assíncronos. E como o próprio nome já diz, arquitetura baseada em eventos, a nossa ideia é que tudo que aconteça, todas as transações que aconteçam na nossa aplicação, elas tenham um evento como resultado, legal? Então o que acontece? Deixa eu até aumentar um pouco a fonte aqui para a gente conseguir olhar.

**[00:45]** No nosso capítulo onde a gente falou sobre especificamente microserviços, nós tínhamos aqui essas quatro caras, e um desses caras aqui que são os nossos use cases, e nesse nosso use case, por exemplo, createTransaction, esse use case aqui, o que ele faz? Ele cria uma nova transação, ou seja, ele tira o dado de uma conta e coloca o dado em outra conta. Algo extremamente simples mesmo aqui para a gente, por fins didáticos. Qual que é o nosso objetivo agora aqui, meu povo? O objetivo nosso aqui vai ser fazer com que após essa transação acontecer, nós possamos gerar um evento. Uma vez que um evento é gerado, a gente pode, por exemplo, publicá-lo em um Apache Kafka aí, legal?

**[01:33]** Então vamos seguir daqui para frente para que a gente consiga organizar o nosso software aqui para ele começar a disparar eventos. Então vamos nessa!

---

← [Adicionando go routine no event dispatcher](../m03-manipulando-evento/f325-m03-a12-adicionando-go-routine-no-event-dispatcher.md) · [Implementando eventos no create transaction](../m04-ajustando-arquitetura/f325-m04-a02-implementando-eventos-no-create-transaction.md) →
