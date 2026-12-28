---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 11
titulo: "Exchanges e filas duráveis"
duracao: "04:13"
status: transcrita
conteudo_id: 16002
video_id: "329a44bf-1505-4591-a29b-ea56c2459510"
temas: []
---

# Exchanges e filas duráveis

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Dead Letter Exchange - Argumentos vs Policies](../m06-confiabilidade-e-persistencia/f418-m06-a10-dead-letter-exchange-argumentos-vs-policies.md) · [Mensagens persistentes](../m06-confiabilidade-e-persistencia/f418-m06-a12-mensagens-persistentes.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre exchanges e filas duráveis. Esse conceito também é muito importante para que a gente tenha confiabilidade, que nós não vamos perder mensagem. Estamos falando muito sobre confiabilidade, é o assunto aqui do capítulo. E nós temos dois tipos de exchanges e filas. As duráveis, em que elas são armazenadas em disco, e as transientes, que são armazenadas apenas na memória. Então, todos esses tipos, até o momento que foi criado aqui no curso, sempre vai ter aqui o durable igual a true, tanto para a fila, quanto para exchanges. Aschanges padrões do ReptMq sempre são durables. Aquela exchange da dead letter também é durable, então significa que ela está armazenada em disco. Isso significa que se o ReptMq falhar, se acontecer qualquer problema e ele tiver que ser reiniciado, então o que está armazenado nele vai continuar sendo persistido. Nós não vamos perder. E muitas pessoas não se tocam nesse detalhe. Eu já vi empresas que, caso até de exchanges, não é tanto risco porque acaba se usando alguma exchange default, mas vai lá e define a fila e não verifica se está Durable. Então o que acontece? Vamos pegar aqui o caso de uma fila de teste e aí ela vai ser transiente. Então vou adicionar ela aqui. Pronto. Então ela não tem o D.

**[01:50]** Se eu chegar aqui e fazer um docker compose, wrap-tmq stop, não estou desculpando, na verdade, ele deu, na verdade, stop e wrap-tmq, contrário, né? Sempre, às vezes, comandos do docker, dá pra confundir a ordem dos parâmetros. Então eu só parei, o container ele não morreu, porque o container tem todo o armazenamento dele e etc. Então se eu fizer o up-d novamente, então isso aí já é o teste de reinício. Aquela morreu. Então se eu tivesse lá mil mensagens ou o que seja, teria perdido tudo. Não fica em nenhum lugar, tá?

**[02:35]** Porque estava apenas na memória. A mesma coisa para Exchange. Então por isso que aquela acerção que nós já vimos, ela é importante para você poder garantir as configurações que você quer. E tem que tomar muito cuidado com as stacks. Quando eu falo stacks, é voltado para as bibliotecas de qualquer linguagem de programação. Porque normalmente tem que se criar tanto exchanges e filas com durable. No caso do mqplib sempre é criado dessa forma. Mas se a gente quiser passar aqui um durable igual a true, é possível também, tanto para a fila quanto para a exchange. A mesma coisa, aqui é o terceiro parâmetro no caso da exchange.

**[03:23]** A gente tem essa garantia. Então, para que de fato eu resista, eu sobreviva a reinícios do ReptMQ, eu tenho que ter filas e exchanges durables. Fique atento nisso, porque senão você vai estar apenas em memória. Por que eu vou estar apenas em memória? Pode ter cenários que você está criando filas dinâmicas, ou que você está fazendo e precisa de grande velocidade, você não se importa em perder mensagens, porque às vezes você iria fazer de novo a tarefa, enfim. A gente tem esses contextos. Quando a gente usa esse modo transiente, Quando a gente usa esse modo transiente, então o ReptMeQ não precisa ficar fazendo I.O. Então ele só vai lá para a memória e o throughput é muito mais veloz.

---

← [Dead Letter Exchange - Argumentos vs Policies](../m06-confiabilidade-e-persistencia/f418-m06-a10-dead-letter-exchange-argumentos-vs-policies.md) · [Mensagens persistentes](../m06-confiabilidade-e-persistencia/f418-m06-a12-mensagens-persistentes.md) →
