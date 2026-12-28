---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Básico sobre produção e consumo de mensagens"
aula: 5
titulo: "Comunicação assíncrona"
duracao: "04:18"
status: transcrita
conteudo_id: 15888
video_id: "9ca519ed-591f-48f2-9aca-54262cb4d74a"
temas: []
---

# Comunicação assíncrona

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Básico sobre produção e consumo de mensagens](f418-m04-basico-sobre-producao-e-consumo-de.md)

← [Confirmação de entrega das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a04-confirmacao-de-entrega-das-mensagens.md) · [Padrão Queue](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a06-padrao-queue.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre comunicação assíncrona. O Reptime Q implementa essa comunicação, nós já vimos ela funcionando, mas vamos deixar isso aqui bem claro. Entender esses fundamentos é importante, porque vai te dar mais conhecimento, você vai saber o que você está falando, vai saber usar melhor o Reptime Q e outras ferramentas, vai saber identificar esses padrões, vai sair melhor nas entrevistas e dentro da sua profissão do que você desempenha dentro da empresa também. Então pegando o cenário síncrono, que é muito fácil de a gente entender, nós temos o protocolo HTTP funcionando como síncrono, porque toda vez que eu faço uma chamada, eu fico esperando ali a resposta. Nesse meio tempo aqui, eu não continuo trabalhando. Para fazer a próxima chamada eu tenho que esperar essa requisição acontecer. Foi para isso depois que surgiu o ajX e aquelas requisições background nos browsers, porque não se permitia fazer mais nada, o trabalho de forma assíncrona, mas adicionando paralelismo.

**[01:13]** Mas esse aqui é o comportamento síncrono. Agora, num comportamento assíncrono, eu faço uma chamada, continuo trabalhando e depois eu posso pegar a resposta em qualquer momento. Nesse meio tempo aqui eu posso fazer outras chamadas. Aí entra aqui um pouquinho do próprio Ajax, que foi introduzido ali nos anos 2000. Mas o WrappedMQ está aqui também, porque quando um produtor está publicando uma mensagem, ele não espera um resultado, ele só vai publicando. Ele pode publicar 10 mil mensagens, quantas mensagens forem necessárias. Enfim, depois nós podemos pegar a resposta utilizando também um meio assíncrono.

**[02:00]** Imagina que eu tenha uma aplicação produtora que publica alguma coisa na fila e aí o consumidor faz algum processamento, ele vai publicar numa outra fila de resposta para que a minha aplicação produtora, que vai ser consumidora também, consuma essa mensagem se dá dessa forma. Então o RabbitMQ está implementando esse princípio de comunicação. Uma vez que eu tenho comunicação assíncrona, eu tenho independência entre produtor e consumidor, eles nem se conhecem na verdade, posso ter um produtor em Java, um consumidor em Python, um produtor em Node.js e um consumidor em .NET.

**[02:49]** Também eles têm independência sobre os pré-requisitos para poder rodar as duas aplicações. Enquanto o produtor às vezes está exposto na web, ele vai precisar de um hardware memória e CPU maiores do que o consumidor que não precisa ficar sendo exposto na web, eu posso rodar de forma bem modesta, então vou utilizar menos memória e menos CPU também, não importa se eu tenho várias réplicas do produtor ou várias réplicas do consumidor. Então traz toda essa independência entre eles, trazendo esse desacoplamento. E obviamente traz também tolerância a falhas, porque se eu tenho aqui as 10 mil mensagens, elas podem ser lidas daqui 5 minutos, daqui uma hora, vamos supor que aconteceu qualquer problema elas vão estar armazenadas aqui, esse também é outro princípio que nós temos, então essas ferramentas todas que nós conversamos lá atrás, ReptMQ, Nux Apache Kafka, Redis, eles trabalham com essa comunicação assíncrona, se você vê o padrão PubSub que a gente vai conversar ainda, nós estamos trabalhando com comunicação assíncrona.

**[04:12]** Porque o padrão PubSub incorpora esse princípio.

---

← [Confirmação de entrega das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a04-confirmacao-de-entrega-das-mensagens.md) · [Padrão Queue](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a06-padrao-queue.md) →
