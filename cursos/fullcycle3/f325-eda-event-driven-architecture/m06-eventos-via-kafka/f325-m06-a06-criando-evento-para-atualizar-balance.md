---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 6
titulo: "Criando evento para atualizar balance"
duracao: "05:57"
status: transcrita
conteudo_id: 10645
video_id: "60a40d57-3415-43a4-a9b6-324d3092dc8e"
temas: []
---

# Criando evento para atualizar balance

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Disparando eventos](../m06-eventos-via-kafka/f325-m06-a05-disparando-eventos.md) · [Adicionando evento ao caso de uso](../m06-eventos-via-kafka/f325-m06-a07-adicionando-evento-ao-caso-de-uso.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora pra gente finalizar totalmente o nosso raciocínio, pra gente criar uma transação e essa transação conseguir mandar os dados, tanto para um Kafka, com as informações da transação, mas também conseguir transmitir qual é o balance final, o que a gente vai fazer? A gente precisa de mais um evento aqui. Deixa eu até aumentar um pouco aqui a minha tela. O que acontece? Hoje, quando a gente executa uma transação, a gente tem esse handle aqui que manda os dados para as nossas transactions, para o nosso tópico de transaction. O que eu quero fazer agora é um pouco diferente.

**[00:46]** Eu quero pegar os dados dos balances, da conta que enviou e da conta que recebeu, e a gente consiga também publicar essa informação. Bacana? Então, vamos fazer isso, galera. Primeiro ponto que a gente precisa fazer, isso sem dúvidas, é o seguinte. A gente precisa criar um evento aqui, vou chamar de balanceUpdated.go, legal? Esse nosso balanceUpdated.go, como é que vai ser? Ele vai ser um evento normal, como qualquer outro. Então, vou criar assim, tipo balanceUpdated, vou colocar o nome do balance, que é uma string, vou colocar aqui o payload desse cara, que é uma interface vazia, e vou deixar esse cara aqui.

**[01:39]** E agora, o que eu vou fazer? Eu vou pegar o nome do evento que a gente precisa, eu preciso dar um setPayload, getPayload aqui também, que a gente precisa. Eu preciso dar um setPayload func e balanceUpdated getDateTime, que ele vai retornar para mim um time.time aqui para mim, e ele vai retornar um time.now aqui para a gente. Então, eu tenho o getName, o getPayload, o setPayload e o getDateTime.

**[02:29]** E agora, eu vou criar aqui a função construtora, que é o func new balanceUpdated, onde eu tenho o nome do evento, que eu vou chamar ele de balanceUpdated. Não é tão diferente do que a gente já fez. Agora, o que eu preciso fazer? Eu preciso criar o handler desse cara aqui, de quando nós fizermos a atualização, a gente envia o nosso handler aqui, que vai mandar os dados para o Kafka. Então, eu vou colocar balanceUpdated Kafka. Legal? E esse balanceUpdated Kafka, como é que ele vai funcionar?

**[03:16]** Ele vai funcionar da seguinte forma. Eu vou ter um type chamado balanceUpdated Kafka handler, tá bom o nome desse cara, e ele vai precisar de um Kafka, Kafka producer, aqui para a gente. Legal? Então, até agora, estamos bem. E agora, eu vou precisar também daquele método de new, para ele criar um novo Kafka aqui para a gente. Nada mudou aqui para a gente até agora, então isso aí que é um ponto importante que a gente tem que saber, então a gente tem update balance, eu vou chamar, na realidade, não vou chamar esse nome não, vou chamar update balance Kafka handler, só para ficar melhor aqui.

**[04:03]** Então, vou ter esse cara aqui, new, esse cara aqui, e esse cara aqui, para ficar melhor o nome. E agora que a gente tem o new, a gente vai ter aquela nossa função de handle, né? Então eu vou colocar fh update balance Kafka handler, o método handle, e aqui eu tenho que ter a minha mensagem, aqui events.event interface, e o meu waitgroup, que é sync.waitgroup, aqui para a gente. Beleza? E agora, o que eu vou fazer? Eu vou dar um defer, wg.done, e agora que vem o lance para a gente publicar os dados no Kafka.

**[04:56]** Como é que eu vou fazer? Fh.kafka.publish, message, e aqui, o nome da minha fila, eu vou chamar de balances. Beleza? E somente para a gente saber que esse cara foi chamado, eu vou colocar aqui um fmt.println aqui mesmo, não vou nem trabalhar com o log, aqui para a gente, e eu não preciso call, só para a gente saber que esse cara foi chamado. Então agora eu tenho o meu evento e o handler desse evento agora aqui. Então o que eu vou precisar fazer com isso? Eu vou precisar, agora, mudar o meu caso de uso, legal?

**[05:45]** Vou mudar os testes do meu caso de uso, e depois a gente vai ter que registrar esse evento também no event dispatcher, legal? Então vamos lá, até o nosso próximo vídeo.

---

← [Disparando eventos](../m06-eventos-via-kafka/f325-m06-a05-disparando-eventos.md) · [Adicionando evento ao caso de uso](../m06-eventos-via-kafka/f325-m06-a07-adicionando-evento-ao-caso-de-uso.md) →
