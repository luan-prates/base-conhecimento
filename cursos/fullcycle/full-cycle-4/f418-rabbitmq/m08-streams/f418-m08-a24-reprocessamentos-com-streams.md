---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 24
titulo: "Reprocessamentos com streams"
duracao: "10:47"
status: transcrita
conteudo_id: 17559
video_id: "70630c72-fb02-4f6f-a574-863616cd97df"
temas: []
---

# Reprocessamentos com streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Configurações básicas dos Streams](../m08-streams/f418-m08-a23-configuracoes-basicas-dos-streams.md) · [Casos de uso para streams](../m08-streams/f418-m08-a25-casos-de-uso-para-streams.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos discutir como fazer tratamento de erros das mensagens que os consumidores não conseguiram consumir com os streams. Fazendo a comparação com as filas clássicas e também com as Quorum, nós temos Dead Letter Exchange, ou Dead Letter Queue. Uma vez que a mensagem é negada no EC, com Requeue False, ela acaba indo para essa Dead Letter e aí nós temos várias opções. Mas com streams isso não é possível, porque o stream é imutável. Se o consumidor não conseguiu processar a mensagem, ela não pode ser removida da fila. O stream só vai aumentando ao longo do tempo. Então o tratamento de erros com streams é bem diferente. Não temos nenhum recurso, pelo menos no momento não nativo do RabbitMQ, que nos facilite essa tratativa de erros. Então, nessa aula, nós vamos discutir algumas alternativas para poder fazer esse tratamento de erro. A primeira alternativa é usar apenas os streams e o número de retentativas já pré-definido. Então, uma vez que o consumidor vai lá e pega as mensagens do stream e nós temos um erro reprocessável, nós já conversamos disso lá atrás, porque se o erro não é reprocessável então posso ter um strings de falha e seria que um vendasString consuma XPTO poderia colocar apenas o nome da aplicação poderia ser apenas XPTO

**[01:48]** mas foi a falha desse grupo de consumidores então acaba enviando ela pra cá se não é um erro processado mas se é um erro processável Então lembre-se que nós estamos no modelo pool, o consumidor tem liberdade, aqui nós não vamos ter uma Dead Letter Exchange ou Dead Letter Queue, não tem nenhum recurso nesse sentido ainda, pode ser que seja criado futuramente, vai ser responsabilidade do consumidor criar esse envio, realizar esse envio para a fila de retentativa. Então, nós vamos fazer aqui esse envio para esse primeiro stream de vendas, chamado de try1, que é o primeiro bloco de retentativas que nós temos, para esse grupo de consumidores, que é o XPTO. O que eu estou falando aqui serve exatamente não só para os streams, mas para os superstreams também.

**[02:51]** Poderia ter um grupo de consumidores ali consumindo as mensagens de forma diluída Então aqui nesse retry 1, não é que eu vou fazer uma retentativa, até poderia fazer uma retentativa caso contrário, passo para o próximo Nós podemos fazer N retentativas, N retries que seja 3, 5, 10, enfim E no caso desse retry aqui, será um retry que é controlado pela própria aplicação. Então terá aqui, pode ser até esse consumidor aqui, pode ser a mesma aplicação, mas teremos aqui um consumer.xpto que ele vai programar isso.

**[03:39]** Então, nesse caso aqui, veja que se eu fizer 5 retentativas, eu faço as 5 retentativas, posso ter até um tempo entre elas ali pra não estar retentando logo em seguida, que isso é desnecessário, mas é programado pelo próprio sistema, não tem nenhum controle do RoutingQueue aí se acontecer mais uma vez o erro processável ele pega e manda pra cá e aí eu tenho n retries e aí nós podemos fazer retries progressivos aqui retry vezes y que seria apenas para que a gente tentasse mais a cada retry então aqui eu teria um Z ou poderia pegar o cálculo anterior aqui e somar mais quantos, enfim vou até pegar aqui, somar mais Y, mais Z, enfim tem várias formas de Calcular isso aqui. A questão é que nós temos que desafogar esse consumidor principal, como nós falamos lá atrás, para que ele continue consumindo as mensagens. A ideia do retry é essa, não ter somente um stream de retry. São os mesmos princípios que nós estávamos conversando lá atrás. Outra alternativa é usar streams com um delay. Então, quando o consumidor pega aqui a mensagem

**[05:27]** E deu um erro processável, ele vai publicar no primeiro stream E aqui nós temos um stream de 5 segundos, outro de 5 minutos e outro de 30 minutos Também isso vai de acordo com a sua arquitetura Então quando chega aqui, eu posso também ter esse AnyRetries Mas eu vou dar 5 segundos de intervalo entre eles ali programado na minha própria aplicação. Aí caso deu errado, aí ele foi lá pro consumidor, do consumidor vem pra cá. Aí eu tenho any retries aqui também. Mas aí o intervalo entre eles vai ser de 5 minutos. A mesma coisa. Aqui pro 30 minutos, o consumidor pegou de novo.

**[06:20]** e veio pra cá anyRetries caso ali em cima e aqui também esses retries tenham excedido vai ter lá a fila de falha vamos colocar aqui... o string de falha legal que nós conseguimos ver aqui tudo histórico ao contrário das filas convencionais aqui é preservado enquanto estiver no tempo de retenção eu teria aqui esse carinha pra cá ok então essa criação aqui ela tem que ser feita toda pela aplicação nós temos que... o modelo Pwn põe isso ele fica sobre o seu controle, o consumidor então cada consumidor poderia ter a sua forma ao contrário das filas tradicionais que se você configura a dead letter acaba ficando a configuração ali diretamente no RabbitMQ, intrínseco ali a fila. Daqui a pouco se eu quiser mudar isso aqui, acrescentar mais configurações, eu posso. Então, a vantagem desse modelo é esse. Mas nós podemos ter um modelo híbrido. Essa ideia que também eu acho interessante.

**[07:44]** que é trabalhar com os streams, se você realmente tem que trabalhar com eles e aconteceu um erro, na verdade você vai começar a fazer o trabalho com dead error exchange e aqui nós podemos usar as filas quorum em vez das filas clássicas, é porque nós temos mais confiabilidade, essa é a recomendação, então quorum aqui, aqui e aqui Esse modelo aqui é parecido com o que a gente viu lá atrás, né? Já tem muito material construído aqui pelo curso. Seria exatamente esse material aqui. Eu posso criar esse reprocessamento progressivo. Entre as dead letters, tem o tempo de expiração da mensagem. Então posso começar com 30 segundos, 10 minutos, 1 hora. E ali dentro eu posso ter quantos retries eu quiser.

**[08:47]** Então, fica ao seu critério como realizar essa configuração aqui. Então, usar expiration e reprocessamento progressivo. Nós podemos ter aqui 10 minutos. Uma hora e cinco horas. E assim vai. Depois vem aqui a fila de falha.

**[09:45]** E aí eu posso mandar, se eu quiser continuar trabalhando com os streams, eu posso mandar essas falhas para o stream. Então seria um modelo misto. É interessante esse caso porque como nós temos vários tipos de filas no ReptMQ, é possível fazer isso. Não há parte gráfica que só tem streams, que é muito parecido com o ReptMQ. Nós não conseguimos usar esse modelo. Então que com Deadlier Exchange teríamos uma situação mais sob controle do Raptime Queue, para quando eu fizer aqui o NEC com Recue e False, ele vai mandar, facilitando esse processo e essas configurações ficam lá na fila. Às vezes você não quer criar essa estrutura aqui e ter mais controle sobre o seu projeto, aí você pode fazer esse balanceamento. O ponto é, quanto mais filas eu tenho, mais vazão, mais diluído vão estar esses reprocessamentos

---

← [Configurações básicas dos Streams](../m08-streams/f418-m08-a23-configuracoes-basicas-dos-streams.md) · [Casos de uso para streams](../m08-streams/f418-m08-a25-casos-de-uso-para-streams.md) →
