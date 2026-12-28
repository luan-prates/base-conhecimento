---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 14
titulo: "Lidando com mensagens nao JSON"
duracao: "09:06"
status: transcrita
conteudo_id: 12187
video_id: "8e207ca9-94cd-439e-9c84-a81664cdb722"
temas: []
---

# Lidando com mensagens nao JSON

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Criando consumidor do video](../m26-rabbitmq/f344-m26-a13-criando-consumidor-do-video.md) · [Validação de dados no consumidor](../m26-rabbitmq/f344-m26-a15-validacao-de-dados-no-consumidor.md) →

## Transcrição

**[00:00]** Salve das belezas, continuamos aqui no nosso CodeFlex do catálogo. Nesta aula, eu quero mostrar um comportamento da Lib que nós estamos utilizando desse Go-Level Up, JsWebTeamQ e também do AMQP Connection Manager, que é aquela camada lá em cima do Node, AMQP Lib, como que eles lidam com o JSON. Isso é muito importante, porque é uma que... Se você tiver os fundamentos básicos do WebTeamQ, já ajuda a entender o que vai acontecer e entender também o comportamento da biblioteca faz com que você saiba lidar com mensagens inválidas, que não são JSON, o que vai acontecer no final das contas. Então, bora aqui para o VSCode. Com esse comportamento padrão que nós temos aqui, de ter ali um console.log, se eu chegar aqui e colocar qualquer coisa para ser enviada, nós não vamos ter, infelizmente, o resultado disso aqui e muito menos um erro, ele não mostra nada.

**[01:05]** Olhando aqui para a nossa fila, a gente vê que existe uma mensagem aqui. Olha só esse comportamento. Essa mensagem, ela está aqui em unknacked, o que significa que ela está num limbo. Quando ela está presente aqui, significa que ela foi lida, ou ela está para ser lida, mas ainda nós não definimos o que fazer com ela. E o que acabou acontecendo? Quando ele faz a captura ali por debaixo dos panos, ele não consegue fazer o toJSON.

**[01:58]** Vamos até exercitar aqui a questão de fazer um inspect no código. Vamos colocar aqui allow non-JSON messages. A gente tem aqui uma parte que está no if. Nós temos uma configuração que pode ser passada, que se ele permite mensagens que não são JSON, porque eu posso transmitir isso tranquilamente, se eu permito, ele vai acabar caindo aqui. Agora, se eu não permito, se essa configuração é falsa, ele vai acabar fazendo esse deserializer, que no final das contas é um JSON parse.

**[02:59]** Cadê? Aqui. Esse deserializer é uma configuração que está aqui em cima. Aí, no momento que ele tentar fazer o deserializer da string, obviamente isso vai dar um erro, porque não é um JSON string válido. Ele vai acabar lançando um erro aqui nesse random message. Esse random message está sendo chamado exatamente aqui. No final das contas, ele vai fazer um tratamento de erro padrão, ele vai verificar se cada método do consumidor, nós podemos colocar um tratamento de erro personalizado.

**[03:45]** Caso contrário, a gente não tenha esse tratamento de erro personalizado, ele vai chamar esse método aqui, ele tem esse error handler em algum lugar, vou tentar achar esse cara aqui, ele tem um lugar que ele fica com o error handler, que ele vai acabar fazendo... um NEC, mas eu queria achar isso aqui exatamente. Então, ele tem um error handler.

**[04:35]** É isso aqui. Ele vê o comportamento, você pode ver que ele tem um erro padrão, ele tem um erro personalizado, ele tem um erro padrão, ele tem um erro personalizado, ele tem um erro personalizado, ele vê o comportamento, você pode retornar um resultado aqui, ele vai analisar, veja que a gente não está criando o consumidor manualmente, já está sendo criado de forma automática. Ele vê qual é o resultado, isso aqui é o retorno que você pode colocar ali na função, então ele vê se é aqui, se você faz o requeue, caso contrário, ele vai ter esse comportamento aqui, que vai acabar fazendo um NEC, e vai ficar ali com aquela mensagem, presa.

**[05:23]** E como que eu libero essa mensagem? Matando o meu consumidor, que ele vai desconectar, o que vai acontecer agora? A mensagem voltou para ready. Então, se eu tentar consumir essa mensagem ali, eu vou ver que tem um monte de ASDFs que eu coloquei ali. Então, isso aqui acaba sendo um problema, porque se eu rodo o consumidor ali de novo, ele vai fazer a fila ficar presa aqui, ou melhor, vai fazer a mensagem ficar presa no limbo novamente. Então, eu teria que configurar um discarte dela.

**[06:11]** Eu poderia fazer um descarte, a gente vai conversar sobre isso aqui. Esse comportamento que ele já faz do JSON é legal, porque não está nem chegando aqui no nosso método, não está nem chegando aqui, mas quando você não tem uma dead letter queue, que é um conceito que a gente vai ver aqui, quando você não tem essa fila morta para poder posicionar essas informações, quando você não tem isso aqui configurado, ele fica ali com aquilo preso. A gente poderia até configurar o descarte dessa mensagem, mas o mais interessante seria jogar ela para uma fila dead letter para ela ficar ali e depois nós fazermos uma auditoria das mensagens que chegaram, ele armazena ali de onde ela veio, qual é a exchange e tudo mais.

**[07:09]** Então, eu poderia pedir lá para quem publicou isso, reprocessar, corrigir algum erro, enfim. Não é bom descartar a mensagem, a não ser que você tenha uma situação que a mensagem não é tão importante assim, se você perder a mensagem, importa qual ela, descarta ela, tudo bem, mas nesse caso aqui da nossa aplicação, todas as mensagens que estão sendo trafegadas, tanto a que a gente publica quanto a que é publicada para que a gente consuma, é interessante que a gente guarde um log disso. Então, a dead letter serve, é uma mensagem morta. Se ela chegou na dead letter, a ideia é que não tenha muita coisa mais a se fazer com ela, mas o dead letter pode ser usado também como uma estratégia de retry.

**[07:57]** Então, como a gente vai configurar aqui um tratamento de erro mais apurado, então nós vamos colocar aqui o allow non json messages e got through, porque nós vamos fazer o nosso tratamento, a nossa configuração. Então, agora, ao recarregar, a mensagem sumiu ali, porque ele consumiu e ela foi mostrada aqui, a gente recebeu a mensagem que é string. Maravilha, pessoal. Então, esse comportamento aqui, o padrão dele é muito aplicável, se você não tem um tratamento de erro personalizado, deixe aí que ele valide o json e faça a configuração da dead letter para ele fazer o descarte e jogar para lá, ou coloque a configuração para ele poder descartar a mensagem e ela não ficar presa ali no limbo, isso representa um problema, tem uma mensagem que não está indo para lugar nenhum, ela não está sendo consumida, justamente porque a lib está tratando dessa forma.

**[09:02]** Então, vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Criando consumidor do video](../m26-rabbitmq/f344-m26-a13-criando-consumidor-do-video.md) · [Validação de dados no consumidor](../m26-rabbitmq/f344-m26-a15-validacao-de-dados-no-consumidor.md) →
