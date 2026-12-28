---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 1
titulo: "Introdução a confirmação de publicação e leitura de mensagens"
duracao: "07:44"
status: transcrita
conteudo_id: 15983
video_id: "07bd593a-94a7-4442-ba8f-9b7d69804262"
temas: []
---

# Introdução a confirmação de publicação e leitura de mensagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Comparativo das exchanges e quando criar novas](../m05-exchange/f418-m05-a11-comparativo-das-exchanges-e-quando-criar-novas.md) · [Consumer Automatic Acknowledgment](../m06-confiabilidade-e-persistencia/f418-m06-a02-consumer-automatic-acknowledgment.md) →

## Transcrição

**[00:00]** Neste capítulo nós vamos nos preocupar agora mais com confiabilidade do manuseio dessas mensagens, tanto na publicação quanto na entrega. Nós já entendemos a base do RebtMQ, os fundamentos básicos, já sabemos publicar mensagens e roteá-las e também consumi-las. Agora, nós precisamos nos preocupar se isso tudo está funcionando mas por que? porque tem uma máxima, tá? que eu quero que você guarde sempre, que vale pro ReptMQ, pro Apache Kafka pro Redis, pra todo mundo, nada é garantido nesse contexto mas por que que nada é garantido? porque nós estamos trabalhando com rede, e rede falha, falha por que? por N motivos não convém nem a gente citar, mas aqui quando eu por vários lugares até chegar no meu RabbitMQ.

**[01:14]** Quantas possibilidades de falha não podem acontecer? Também da mesma forma, quando o RabbitMQ envia a mensagem da fila para o consumidor, também eu estou usando rede. N possibilidades podem fazer com que a mensagem não chegue. Aqui há tantos problemas também, porque às vezes a mensagem pode chegar e aí quando o consumidor quer fazer a confirmação, a gente já viu que é possível fazer confirmação com ele, a confirmação aqui de volta não chega também no ReptMQ. Então, o ReptMQ não libera as próximas mensagens porque ele está achando que o consumidor ainda não leu as mensagens, elas ficam represadas.

**[02:03]** Da mesma forma que dá para poder trabalhar com a confirmação de volta aqui, mas mesmo essa confirmação, ela pode nunca chegar para o producer. Então, para que a gente tenha mais garantias nessa comunicação assíncrona e comunicação de forma geral também, nós vamos precisar implementar mais tarefas para poder ter essa garantia. Então, esse é o primeiro ponto. Quando nós estamos querendo essa confirmação de que ou a mensagem foi publicada ou o consumidor leu a mensagem, nós estamos querendo trabalhar com o conceito de ACK ou Acknowledgement.

**[02:57]** Acknowledgement. Que é o reconhecimento, o reconhecimento que você recebeu aquela solicitação. Isso acontece com o protocolo HTTP, que usa o TCP por debaixo dos panos. Quando eu tenho um cliente e o servidor, quando o cliente envia uma requisição para o servidor, o servidor envia esse AQ, que é exatamente, isso aqui é um sinal, apenas para o cliente falar, ó, recebi. Então, significa que ele vai processar alguma coisa. Depois, o servidor envia a resposta HTTP, e aí o cliente envia o sinal dele de volta, ó, recebi sua resposta, então isso aqui chega ao fim como é de praxe da conexão HTTP, pois que a requisição terminou, ela é encerrada. Então nós podemos trabalhar com esse conceito aqui também.

**[04:10]** Nós já vimos que é possível fazer isso aqui do consumidor para o ReptimeQ, mas é possível também fazer do ReptimeQ para o producer. Então o ReptimeQ envia uma confirmação para o producer, olha, eu recebi sua mensagem, ela está correta. Inclusive, não só isso, mas como se a mensagem chegou em uma fila, porque às vezes você pode ter publicado na Exchange e tem alguma regra que impediu que ela chegasse na fila também. Então, tem erros que podem acontecer dentro do próprio RabbitMQ. Então, a gente precisa de um aque aqui, esse sinal, aqui e aqui. Mas isso sempre é necessário? Não necessariamente. Até o momento nós não fizemos nenhuma confirmação do ReptMQ para o producer, publicamos e estamos confiando, cruzando os dedinhos que a mensagem foi bem manipulada. Mas nós não exigimos isso.

**[05:07]** Agora, já para o consumer, eu posso trabalhar com os dois modos que nós vamos ver aqui nesse capítulo, que é o modo automático ou manual. Nós já vimos como funciona o modo automático. Quando o ReptimeQ manda a mensagem para o consumer, ele já tira ela, o objetivo é ele tirar. Então, ele já vai descartando a medida que ele já enviou. Agora, o problema é que a gente não sabe se a mensagem de fato chegou no consumer. Pode não chegar. Então, você pode estar perdendo mensagens. Agora, quando eu faço o ACK manual, então, o consumidor tem essa responsabilidade aqui. Se o ACK chegou no Web Team Q, sim, eu tenho garantia que a mensagem foi de fato lida e processada conforme o consumidor quis.

**[05:52]** Então, esse entendimento aqui é importante. Agora, vamos entender que no momento que eu tenho que ter um AQ, que é muito comum do consumidor para o Web Team Q, obviamente eu estou utilizando o RAID o tempo inteiro. Esse AQ está usando o protocolo TCP. Então, tem ali uma latência. Se o AppChemQ precisa devolver um AQ para o producer, também tem latência. Então, nós temos que estar cientes disso. Então, se eu quero esse AQ para o producer, a publicação de mensagens vai ser um pouco mais lenta. Quanto mais lenta? Depende. Se você tem uma fila totalmente em memória, com a mensagem que não precisa ser armazenada, então as confirmações lá, o processamento do Reptimate que é mais rápido, a confirmação também é mais rápida.

**[06:40]** Se a fila é durável, a mensagem é persistente, tem que escrever em disco. Então, até que esse processo seja feito, não é devolvido o ACK. Então, isso vai atender? Agora, no caso aqui também do consumer. Às vezes, eu posso querer o modo alto. Se eu tiver perca de mensagens, não tem problema. Esse cenário, ele acontece. Então, isso torna a comunicação, o throughput das mensagens muito maior. Agora, se eu tiver que fazer o A, eu tenho que estar ciente que, dependendo das vezes, se você estiver em uma rede muito distante do ReptMQ, então esse A que é mais lento, que faz com que o processamento de mensagens seja mais lento, porque você vai confirmar a mensagem para depois consumir a próxima. Mas também é até possível fazer o modo de confirmação em batch, é possível adotar algumas estratégias para poder fazer essa aceleração. Mas o ponto é isso, nós vamos trabalhar com esse conceito que vai deixar muito mais claro agora essa comunicação, ela não faz mágica à toa, tem todos esses fundamentos por trás.

---

← [Comparativo das exchanges e quando criar novas](../m05-exchange/f418-m05-a11-comparativo-das-exchanges-e-quando-criar-novas.md) · [Consumer Automatic Acknowledgment](../m06-confiabilidade-e-persistencia/f418-m06-a02-consumer-automatic-acknowledgment.md) →
