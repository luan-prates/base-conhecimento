---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 8
titulo: "Expiration e Dead Letter Exchange"
duracao: "08:31"
status: transcrita
conteudo_id: 15990
video_id: "78d06384-a71f-4ade-9e26-34b4a7312431"
temas: []
---

# Expiration e Dead Letter Exchange

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Dead Letter Exchange - Fila de retry vs fila de error](../m06-confiabilidade-e-persistencia/f418-m06-a07-dead-letter-exchange-fila-de-retry-vs-fila-de.md) · [Retry count e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a09-retry-count-e-dead-letter-exchange.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre expiração de mensagens e já que nós conhecemos agora a Dead Letter Exchange, a expiração tem a ver com essa Dead Letter, que inclusive eu já expliquei lá na aula teórica. Tanto a fila como um todo, quanto a mensagem que é publicada, todos esses dois podem ter um tempo de expiração. Se é configurado para fila, então todas as mensagens publicadas terão aquela expiração. Se você passa somente para mensagem, cada mensagem tem o seu tempo de expiração. Se a mensagem não for consumida naquele tempo determinado, então ela vai ser descartada e isso é muito perigoso.

**[00:57]** Por isso que nós temos que ter uma configuração assertiva da deadlier, uma configuração assertiva da dead letter, porque se acontecer da mensagem expirar ou pelo tempo da fila ou pelo tempo da própria mensagem, então ela vai cair na dead letter. E é aí que nós temos um recurso do delay, que eu já tinha explicado. Eu posso ter o tempo de expiração aqui na minha fila principal, mas se eu atribuo um tempo de expiração para a minha fila de retentativa ou para a minha fila morta, aqui a gente já entendeu que tanto faz o conceito. O ponto é, se está caindo aqui na nossa fila dead letter e tem um tempo de expiração, então eu posso dar esse delay, esse atraso, para que ela volte para a minha fila principal.

**[01:56]** Ou que ela até vá para outra fila. Às vezes eu tenho arquitetura aqui que não é para voltar para a fila principal, ela vai para outra fila. Às vezes eu tenho arquitetura aqui que não é para voltar para a fila principal, ela vai para outra fila. Então, se eu combinar o expiration com a configuração de dead letter, nós conseguimos fazer esse ciclo aqui de reprocessamento. Então, nós vamos ter que mexer na deadlier queuing, porque vai ser necessário fazer uma nova configuração. Então eu vou chegar aqui na fila, vou excluí-la, como nós já tínhamos criado. Eu só tenho que tomar o devido cuidado de parar, o meu consumidor está parado aqui, porque senão ele ia ficar fazendo o reset.

**[02:44]** O meu consumidor está parado aqui, porque senão ele ia ficar fazendo o reset. Então, aqui na configuração da fila, aqui, exatamente aqui, nós temos o message.ttl, que é o time to leave. Eu passo aqui em milissegundos. Vamos passar aqui 5 mil milissegundos. Vamos passar aqui 5 mil milissegundos, que dá 5 segundos. Mas aí, eu posso passar aqui na própria DLX, ou a fila de retry. Vamos, na verdade, chamar ela agora de retry que eu acho que vai ficar... Nós estamos aqui vamos colocar assim, consertando o nosso exemplo, montando o nosso exemplo.

**[03:33]** E aí, quando a mensagem expirar nesse tempo que está colocado aqui, então, a minha deadlier exchange será a amq direct para ela poder fazer esse ciclo novamente. Essa é a mudança. Então, vamos fazer aqui a execução e a DLX Queue, na verdade, como eu mudei o nome dela, precisa... deixa eu mudar o nome aqui também... pronto. Então agora está ok. Vamos dar uma olhada primeiro na fila, agora chamo fila de retry, então ela vai ter a configuração do xMessageTTL, que no caso a biblioteca do Node cria a configuração ali mais facilmente.

**[04:31]** Então mais uma configuração aqui para a fila. Ela acaba aparecendo também aqui, tem o TTL, que na hora que você vai criar uma nova fila tem essa opção do Expiration aqui. O MessageTilt é a mesma coisa. Ok. Quando eu quero publicar a fila, só para a gente poder ver essa opção, eu faço o Publish ou Send to Key query, tem as configurações aqui, no caso eu tenho o expiration também, que eu posso passar um tempo específico para aquela mensagem em si. A fila de retry agora vai fazer uma dead letter para a mqDirect, então ela volta para a fila principal, porque vai usar a mesma routing key.

**[05:31]** Então nós podemos fazer aqui a publicação em mqDirect com routing key order e aqui eu posso colocar 6. e aqui eu posso colocar 6 só que ela vai ficar fazendo um retorno infinito aqui, mas não tem problema ela já foi aqui pra retry kill o lance aqui tem os 5 segundos de expiração da mensagem acho que vai ser difícil de expiração da mensagem. Acho que vai ser difícil a gente não mudar esse número aqui, porque mesmo 5 segundos, quando ela vai para a fila principal, ela já vai voltar ali logo em seguida.

**[06:18]** Mas nós podemos ver com os logs. Antes, nós tínhamos os logs em sequência, que é um erro bem comum, agora eles estão demorando na média um pouco mais de 5 segundos. Também porque o meu terminal tem essa configuração aqui diferente do scroll, parece que não está vindo nada, mas está vendo que ele está aumentando? Nós temos aqui esse ciclo. Essa aqui também é uma DLX. Ela está se comportando, não é uma DLX, ela está se comportando como uma DLX. Qualquer exchange pode ter a configuração de dead letter e qualquer fila também pode ter essa configuração de dead letter, e qualquer fila também pode ter essa configuração.

**[07:08]** Então a expiração causa esse efeito. E aí a gente poderia ter várias filas de retrial, várias dead letters, cada uma com um tempo definido. Porque a gente tem que lembrar que a configuração da fila é imutável. Então, se eu coloquei aqui a minha retry queue com um delay de 5, para esperar a fila, e aí dá esse tempo para ela poder voltar, eu não consigo mudar, a não ser que eu destrua a fila, não tem um tempo dinâmico. Quando a mensagem é descartada para ela vir aqui para a DLX, DLX Exchange, não tem como esse tempo fazer dinâmico. Então, se eu quero fazer progressivo, então vou criar uma fila para cada tempo, então aí ela pode, eu posso usar esse mesmo princípio, em vez dela pular e voltar para a fila principal, ela vai pulando aqui para cada fila.

**[08:09]** E aí eu posso ter um número de retentativas, a gente não viu essa questão ainda das retentativas, mas aqui nós estamos nesse ciclo infinito, que nós temos que tomar cuidado, a mensagem nunca tem uma solução, que aí é o retry count que nós vamos ver na próxima aula.

---

← [Dead Letter Exchange - Fila de retry vs fila de error](../m06-confiabilidade-e-persistencia/f418-m06-a07-dead-letter-exchange-fila-de-retry-vs-fila-de.md) · [Retry count e Dead Letter Exchange](../m06-confiabilidade-e-persistencia/f418-m06-a09-retry-count-e-dead-letter-exchange.md) →
