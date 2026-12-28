---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 3
titulo: "Anatomia dos streams"
duracao: "09:33"
status: transcrita
conteudo_id: 16097
video_id: "013aaf29-d8e9-4743-87b6-8c4b0c273d17"
temas: []
---

# Anatomia dos streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Filas Tradicionais vs Streams](../m08-streams/f418-m08-a02-filas-tradicionais-vs-streams.md) · [Fundamentos do sistema de persistência de mensagens](../m08-streams/f418-m08-a04-fundamentos-do-sistema-de-persistencia-de.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos conhecer a anatomia desses streams. Então nós vamos simular, ver aqui na teoria, como que é o funcionamento deles da publicação e do consumo das mensagens. Logo de cara nós já temos uma diferença em relação ao protocolo utilizado. O ReptMQ utiliza por padrão o protocolo AMQP. Esse protocolo continua compatível, disponível para esse modelo de streams. Então, você pode pegar, aliás, bibliotecas convencionais e fazer a conexão e realizar o seu consumo. Porém, nós não teremos todos os benefícios desse modelo. Então, tem o Stream Protocol que é recomendado de ser utilizado.

**[00:49]** Então, isso aqui já é um alerta, porque muitas vezes você pode encontrar vídeos e exemplos usando a MQP com streams, e é o que não é recomendado. Porque você não vai ganhar os benefícios de alta performance e de um modelo totalmente diferente, até mais simplificado no sentido de toda a comunicação que está acontecendo. Então cuidado na hora de você pegar sua biblioteca, verifique ali se você está trabalhando com esse modelo. Mas vamos simular aqui o cenário então. aqui o cenário então. O producer quer fazer uma publicação, então eu tenho um cluster WebChemQ com três nós. Quando é gerado o stream, nós vamos ter um líder e réplicas. E não é obrigatório que você tenha esse cluster com esses nós, nós já falamos isso lá para as filas coro e nós vamos aproveitar muito dos fundamentos das filas coro para os strings porque muitas coisas são idênticas então esse modelo de líder e réplica é a mesma coisa então teria um nó que vai ter o líder do string, vamos pelo string full, o líder está aqui no nó 1.

**[02:08]** Então nos outros dois nós eu tenho aqui esse como a réplica 1 e o outro como a réplica 2. Da mesma forma eu tenho outro nó que tem um líder e aí nos outros dois nós são as réplicas. os dois nós são as réplicas. Dessa forma, nós fazemos o balanceamento entre os nós para diluir justamente a carga. A mesma coisa que nós vimos com as filas core. Então, de preferência, quando se realizar essa publicação, se publique no leader. Então, vamos supor que eu queira publicar nesse stream-through, se publique aqui, porque aí eu ganho mais performance. Porque se eu publicar nas réplicas, não tem problema nenhum, mas ela vai despachar para o nó 1, que também é bem rápido, mas dependendo da forma que o seu cluster está configurado, nós podemos ter um pouco mais de atraso. Então, quando essa operação é publicada ali no nó, ela só vai fazer parte do estado geral do ReptMQ quando o quórum confirmar essa operação.

**[03:20]** Então, quando nós estamos falando do quórum aqui agora, é em relação ao algoritmo de Rep REFT que nós já falamos sobre ele. Então é o mesmo sistema num nó, ou melhor, num cluster com três nós, se dois nós confirmarem, então aquela operação está valendo. E no caso, estamos falando isso tanto para a produção quanto para o consumo também. Então, isso não muda. Também, o nó acaba devolvendo uma confirmação para esse producer. Mas aqui a gente não tem aquela situação de canal de confirmação. Ele só faz a devolução mesmo via protocolo TCP, então acaba sendo mais simples.

**[04:13]** Quando ele garante que a mensagem foi armazenada, então ele vai lá e devolve a resposta, aí você tem os callbacks nas bibliotecas para tomar alguma providência, aquela situação de timeout são aqueles mesmos fundamentos que nós já aprendemos antes mas e quando se consome? Quando se consome também é o que a gente já viu com as filas core eu posso plugar em qualquer um dos nós e fazer questão de ter um balanceamento e há várias formas de fazer isso, mas posso plugar em qualquer um dos nós e fazer questão de ter um balanceamento, e há várias formas de fazer isso, mas posso plugar em qualquer um dos nós para poder fazer o consumo porque esse estado do stream é replicado entre essas réplicas. Mas num cenário convencional, lá das filas quórum e clássicas, enquanto eu tenho que receber a mensagem.

**[05:10]** E até eu coloquei a seta até no modo correto, porque no cenário tradicional, quem que envia a mensagem, na verdade, é o ReptMQ. Então, nós temos aquele modelo pushing, que é o broker sendo o maestro. Ele que vai controlar o ritmo dos consumidores. À medida que ele vai recebendo o acknowledgement, ele vai enviando essas mensagens. Mas aqui o modelo é diferente. Não é o consumidor que recebe, é ele que requisita. Então nós chamamos isso de modelo pool, porque é ele que vai ficar fazendo aqui, muitas vezes, aquele modelo long pooling, de você ficar fazendo as chamadas lá para o servidor, a gente implementa isso muito em sistemas web, você fica fazendo ali chamadas de tempos em tempos para poder consultar informações, por exemplo, se você não está usando o WebSocket da vida, então ele que faz essa chamada, o ReptMQ vai lá e devolve envolve aqui não uma mensagem, mas ele vai devolver chunks. O chunk vai ser um bloco de mensagens.

**[06:45]** Nesse bloco eu posso ter milhares de mensagens. Então o consumidor já fica com um buffer de mensagens como nós já vimos nos modelos tradicionais para que ele faça o processamento. E como que fica a confirmação que ele leu? Primeiro, ele não é obrigado a confirmar. Ele pode ler todo o stream e não confirmar nada. Não tem nenhuma obrigação dessa. Mas ele pode querer fazer esse controle de onde ele leu, porque ele pode falhar e aí ele quer voltar de onde ele está. Então nós temos o conceito de offset, que eu já falei na aula anterior, que vai ser o índice da mensagem.

**[07:35]** Através dele, o consumidor pode guardar ele mesmo onde ele está, ou o RabbitMQ também, mas é uma informação muito simples de ser armazenada. Não é necessário na hora que ele faz ali, ele pode armazenar a informação, ele pode fazer uma chamada aqui para o nó, falando assim, olha, guarda aí para mim o offset. Guarda o offset. Isso é armazenado de forma muito simples, depois nós vamos ver mais sobre isso. Então não é aquela situação de remover a mensagem da fila que vai envolver armazenar no disco, fazer essa exclusão mesmo ali no disco e replicar isso, replicando essa exclusão para todos nós.

**[08:29]** Então é muito mais simples. Cada mensagem vai ter o seu índice e você guarda onde você está se você quiser. Então esse aqui é o nosso modelo. Nós vemos aqui que há muito do que tem nas filas quorum, como o conceito do quorum, o algoritmo de draft, para poder fazer essa replicação. Mas, de uma forma geral, a produção e o consumo é muito mais simples. E é justamente essa simplicidade, depois nós vamos ver mais sobre o armazenamento interno, é que garante esse throughput. Não tem segredo, não tem mágica que é inventar um novo modelo. Não, tudo é usando os fundamentos de computação.

**[09:16]** Então, aqui nós abdicamos de certas coisas para ter esse throughput maior, mas depois nós vamos ver também que se tem limitações em relação a esse modelo. Mas vamos seguindo para que a gente avance na nossa mini saga aqui de streams.

---

← [Filas Tradicionais vs Streams](../m08-streams/f418-m08-a02-filas-tradicionais-vs-streams.md) · [Fundamentos do sistema de persistência de mensagens](../m08-streams/f418-m08-a04-fundamentos-do-sistema-de-persistencia-de.md) →
