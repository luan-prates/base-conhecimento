---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Eventos via Kafka"
aula: 7
titulo: "Adicionando evento ao caso de uso"
duracao: "06:48"
status: transcrita
conteudo_id: 10646
video_id: "ef56d2b2-e345-4f79-9d8a-e09a481f9abe"
temas: []
---

# Adicionando evento ao caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Eventos via Kafka](f325-m06-eventos-via-kafka.md)

← [Criando evento para atualizar balance](../m06-eventos-via-kafka/f325-m06-a06-criando-evento-para-atualizar-balance.md) · [Finalizando wallet](../m06-eventos-via-kafka/f325-m06-a08-finalizando-wallet.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, a gente gerou esses nossos eventos aqui. O que eu vou fazer? Eu vou agora no meu use case, no create transaction, e aqui no meu create transaction, deixar aberto o teste, o create transaction, eu vou fazer uma mudança, na realidade não é significativa, mas ele quebra o nosso código. E qual que é essa mudança aqui? O lance é o seguinte, nós temos o account id, dfrom, a gente tem o nosso output, tudo continua o mesmo. Agora, a única diferença vai ser o seguinte, hoje como output, o que eu vou precisar? Eu vou precisar retornar, perceba, eu vou precisar retornar um output, eu vou ter que ter um DTO, para eu retornar os dados do meu balance.

**[01:00]** Então, o que eu vou fazer? Eu vou criar um outro tipo aqui, só para ficar mais claro, balance updated output DTO, e aqui eu vou ter account id from, legal, que vai ser um string, aí eu tenho que ter um account id to, beleza, e agora eu vou ter um balance account id from, e eu vou ter um balance account id to. Sem isso aqui, deixa eu só arrumar aqui o meu autocomplete, aqui que eu não sei porque ele não está completando, eu vou, mycli, vamos ver se vai agora, aí, beleza.

**[01:47]** Então, o que acontece agora aqui para mim? Com esse DTO aqui, eu consigo mandar esses dados de forma mais organizada para o meu Kafka, legal? Então, agora que eu tenho o transaction created aqui, o que que eu posso ter? Eu posso ter também o nosso balance updated, que vai ser events.eventinterface, legal? E aqui, o que eu vou fazer na hora de a gente criar os dados? Eu vou ter também o nosso balance updated. Então, vou colocar balance updated, que é events.eventinterface, que ele recebe aqui, e aqui o balance updated. Então, agora, se você perceber, o meu teste já quebrou porque está faltando um parâmetro aqui para a gente passar.

**[02:42]** E agora que a gente tem isso, o que que eu vou precisar? Eu vou precisar, aqui no final dos dados, preencher o meu evento, os dados do meu evento, do meu balance output. Então, como que eu vou fazer isso aqui, galera? Então, isso aqui, que é um dos pontos importantes que você tem que ter em mente. Eu vou fazer o seguinte, aqui em cima, junto com o meu output, eu vou colocar o balance updated, balance updated output, que vai ser igual a o balance updated output DTO, e aqui embaixo, eu vou preenchê-lo com o resultado que eu estou querendo, legal?

**[03:31]** Então, como que eu vou fazer isso? Eu vou chegar aqui, vou colocar o balance updated ID from é esse, o balance updated ID account é esse, e agora, eu vou ter que passar o balance que a gente tem, account from balance e o account to balance, ou seja, eu tô pegando essas informações que eu preciso para o meu evento, ok, e preenchendo aqui nesse meu DTO, tá? Então, é account from o ID, ou o input dele, tanto faz aqui pra gente, e o account to o balance novo, porque a gente mudou os balances quando a gente colocou. E agora que eu tenho essa informação, o que que eu vou fazer? Aqui, a gente não tem o transaction created, e a gente mandou pro event dispatcher, eu vou fazer o mesmo esquema, o c.balanceUpdated.setPayload e eu vou passar o meu output, legal? E agora, eu vou chamar o event dispatcher passando o meu balance updated, que é o meu evento que a gente acabou de criar. E com isso, galera, a gente já está disparando um novo evento, adivinha pra quem? Para uma outra, um outro tópico do Kafka. Então, quando a gente executa aqui, a gente manda dois eventos, um com os dados do balance e o outro com os dados da transação, legal? E agora, né, pra facilitar e a gente já terminar essa parte de uma vez por todas, a gente tem que resolver os nossos testes, né? Os testes aqui, eles

**[05:17]** estão clamando para um cara aqui, tá vendo? Tá faltando um parâmetro, se você olhar aqui, né? Se você olhar, tá faltando o balance updated aqui. Então, o que que eu vou fazer aqui no final das contas? Eu vou criar um event balance, dois pontos igual é event.newBalanceUpdated, legal? E aqui, eu vou passar esse dado desse evento aqui. Eu só não sei por que que ele não tá achando o nosso cara aqui, deixa eu só ver. newBalanceUpdated, por que que ele não tá achando o nosso cara aqui? Ah, é porque ele tá usando o mesmo nome desse cara aqui. Então, eu vou chamar isso aqui de eventTransaction, tá? Vou mudar esse cara aqui para eventTransaction e agora eu tô certo aqui, beleza? Agora que eu tenho esse cara, vamos tentar rodar esse teste e ver se ele vai funcionar. Passou o meu teste, então significa que eu tô ok, pelo menos com essa parte, beleza? Próximo vídeo, a gente vai lá no nosso servidor, né? Lá no nosso main, pra gente registrar mais esse evento. Então, vamos nessa, galera!

---

← [Criando evento para atualizar balance](../m06-eventos-via-kafka/f325-m06-a06-criando-evento-para-atualizar-balance.md) · [Finalizando wallet](../m06-eventos-via-kafka/f325-m06-a08-finalizando-wallet.md) →
