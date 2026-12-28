---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Básico sobre produção e consumo de mensagens"
aula: 1
titulo: "Formato das mensagens"
duracao: "05:58"
status: transcrita
conteudo_id: 15884
video_id: "27333d59-11d8-4aaa-8563-ba9b8d7f3ad1"
temas: []
---

# Formato das mensagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Básico sobre produção e consumo de mensagens](f418-m04-basico-sobre-producao-e-consumo-de.md)

← [Primeiro exemplo de producer e consumer](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a07-primeiro-exemplo-de-producer-e-consumer.md) · [Asserção de filas](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a02-assercao-de-filas.md) →

## Transcrição

**[00:00]** Vamos falar nessa aula sobre o formato das mensagens no RabbitMQ. O RabbitMQ não se importa com o formato da mensagem que você quer armazenar, porque todas as mensagens são armazenadas de forma binária. Então, você pode enviar um JSON, uma string ou qualquer outro formato. Ele vai ser armazenado de forma binária. Por isso que no caso do Node.js é necessário passar um buffer from, um conteúdo, que eu preciso pegar esse conteúdo e convertê-lo para bytes, que depois ele vai armazenar em binário. Aqui é um novo exemplo, esse 03 formato mensagens, Aqui é um novo exemplo, esse 03 formato mensagens, em que agora nós temos uma fila de produtos e a mensagem que vai ser enviada pelo produtor é um JSON. No caso do TypeScript, ele não vai deixar passar essa mensagem, vai dar um erro de tipagem, exatamente porque esse formato de um objeto nativo do JavaScript não é compatível com o que esse from aceita. Esse from aqui pode ser alguns tipos, mas essencialmente ele tem que ser uma String. Então eu teria que fazer um JSONStringWrf aqui, ou melhor um JSONStringWiFi aqui, ou melhor, aqui, para converter esse objeto para um string.

**[01:31]** Então ele vai ser um JSON nativo. Agora eu consigo publicar essa mensagem. Mas o RabbitMQ não se importa com esse string JSON. Você pode armazenar qualquer coisa, ele não vai fazer nenhuma manipulação com esse formato da mensagem. Do outro lado, nós temos o consumidor. Então a mensagem que vai ser recebida aqui, que é desse tipo ConsumeMessage, nós conseguimos acessar o content que é um buffer então vou precisar converter para um objeto do JavaScript eu terei que colocar aqui o objeto fazendo um JSON parse passando o conteúdo como string estou convertendo o buffer para string depois faça a conversão e aqui eu posso passar o objeto.

**[02:28]** Então, o produtor e o consumidor já podem ter um acordo de qual é o formato da mensagem que vai ser transmitida de um lado para o outro. Mas eu posso melhorar mais ainda essa comunicação passando aqui opções. Dentro dessas opções nós já temos o ContentType, ele já vai estar presente inclusive lá na interface do ReptMQ, então eu posso colocar aqui application.json ou qualquer coisa que eu quiser. Também o ReptMQ não vai fazer a verificação disso. Se eu quiser colocar aqui o formato XPTO, ele não se importa. É você que define essa informação. Então aqui em Consumer, nós conseguimos pegar essa informação também. Vamos pegar aqui de Message.Properties is the content type.

**[03:29]** Inclusive esse objeto aqui, seria interessante, na verdade, fazer de novo o string.ify, porque senão ele vai mostrar um object, object, e nós não vamos conseguir ver de fato aqui, e já prova aqui, porque eu estou fazendo um JSON parse, ele iria dar um erro se não fosse um objeto. Então aqui eu consigo ver o valor de fato. Vamos fazer a publicação da mensagem e depois o consumo. Então eu rodo o npx apontando para o arquivo do producer, ele vai produzir a mensagem. E agora eu faço o consumer. E agora eu faço o consumer. Está aqui a mensagem já formatada corretamente com o seu devido tipo, que é o ApplicationJson.

**[04:18]** Então, estou fazendo uma troca de mensagens, eu posso fazer uma validação. Além de verificar se a mensagem não é null, eu posso verificar se a mensagem tem um content type aceitável, ou até se ela não tem, eu posso negar a mensagem, e aí tem outras providências a serem tomadas. Eu não vou falar sobre isso nesta aula, mas eu posso criar aqui um diálogo de comunicação expressivo, mais complexo, não simplesmente aceitando necessariamente a mensagem. Agora, vamos fazer diferente. Eu vou apenas publicar a mensagem sem consumi-la, e nós vamos ver aqui na fila de products, que terá uma mensagem disponível aqui em ready, total de 1.

**[05:09]** Ao fazer aqui o getMessage, nós vemos aqui que tem 39 bytes. O WebTmq não está nem aí para o payload que você está armazenando. E aqui na parte de properties, nós temos o header content type com a application JSON. Então a mensagem carrega todas essas informações. essas informações. Na verdade, na parte de headers eu posso acrescentar outras coisas também no momento que eu faço a publicação. Eu tenho a parte de headers aqui e aí nós podemos adicionar custom headers.

---

← [Primeiro exemplo de producer e consumer](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a07-primeiro-exemplo-de-producer-e-consumer.md) · [Asserção de filas](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a02-assercao-de-filas.md) →
