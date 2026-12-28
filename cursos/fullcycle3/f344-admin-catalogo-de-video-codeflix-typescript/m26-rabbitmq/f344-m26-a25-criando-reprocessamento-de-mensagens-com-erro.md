---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 25
titulo: "Criando reprocessamento de mensagens com erro parte 1"
duracao: "14:09"
status: transcrita
conteudo_id: 12198
video_id: "439c18f8-f18d-4d44-8b0a-ad99a01900a4"
temas: []
---

# Criando reprocessamento de mensagens com erro parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Instalando plugin de delayed messages](../m26-rabbitmq/f344-m26-a24-instalando-plugin-de-delayed-messages.md) · [Criando reprocessamento de mensagens com erro parte 2](../m26-rabbitmq/f344-m26-a26-criando-reprocessamento-de-mensagens-com-erro.md) →

## Transcrição

**[00:00]** Continuando a nossa saga aqui no nosso CodeFix, assistindo o catálogo, nós vamos começar a construir aqui o nosso retry com o retmq, então, toda vez que eu tiver um erro recuperável, nós vamos tentar reprocessar a mensagem algumas vezes, reentregando ela para a fila depois de um tempo de atraso, utilizando aí o nosso plugin de delayed exchange. Exchange. Então, bora começar aqui com o VS Code. A primeira coisa que eu vou fazer é chegar aqui no retmq e eu vou criar uma nova exchange para ter essa configuração do delay.

**[00:51]** Então, vamos colocar assim, eu vou continuar utilizando uma exchange do estilo direct, então, para poder ficar bem claro o que ela faz, eu vou colocar amq.direct.delayed, acho que fica claro a intenção dela. Aí, o tipo dela, enquanto eu coloco ali direct ou topic, vai ser aquele tipo do xDelayedMessage. Aí, eu tenho que colocar aqui nas opções, senão ele vai chiar comigo, que ela é do tipo direct, então, aqui nos argumentos, o xDelayedType é igual a direct. Pronto. Então, pessoal, a gente vai fazer o seguinte, para poder manter essa configuração aqui bem simples, dele já criar tudo o que é necessário, nós vamos ligar agora a nossa fila a essa nova exchange, porque aí, quando alguém quiser publicar, acaba publicando com a exchange delayed, e se eu não passar o xDelayed na hora de publicar a mensagem, ela chega instantaneamente na fila, a gente não perde o comportamento.

**[02:11]** Mas essa configuração aqui, ela ajuda muito, porque nós já vamos ter o bind com a fila, então, não precisa fazer mais nada. Quanto mais a gente minimizar essas configurações, vai ser melhor. Aí, a gente tem que chegar aqui no REBT e matar a fila, porque é aquela situação que eu falei do assert. Na verdade, eu já tinha resetado o REBT MQ, eu não rodei aqui ainda, então, ótimo. Vamos rodar a nossa aplicação para ver se ele vai chiar na hora de criar a fila, se vai dar algum pitim, algum pitim, e ele deu. É que ele está chiando aqui.

**[03:06]** Ah, é verdade, eu não posso colocar MQ. Vamos colocar aqui direct.delayed. E aí, eu vou precisar mudar aqui para esse nome. Recarregou, beleza. Então, nós temos aqui a nossa fila. Está ali com a configuração de Exchange e está... ligada aqui a nossa Exchange delayed.

**[03:57]** Show de bola. Então, nós sabemos, nós já vimos isso aqui acontecer, quando qualquer tipo de erro acontecer, ele vai lá para o filter. Nós temos o nosso filter aqui, que captura todo tipo de erro. E também, nós já temos uma listinha de erros que não são reprocessáveis. Ele já vai descartar aqui na hora, vai cair lá na nossa dead letter. Aí, pessoal, para a gente poder ver aqui essa questão de processamento, a gente vai pegar aqui o contexto que nós estamos trabalhando. Vou pegar aqui o host.switchToRPC.

**[04:48]** RPC. Para, justamente, eu conseguir capturar a mensagem. Vou pegar a mensagem que o consumidor recebeu. Então, olha que legal, que esse getContext aqui, eu consigo capturar a mensagem, eu posso colocar o tipo dela, que vai ser constantMessage, a gente já usou isso aqui durante as aulas. Então, a gente importa ali do mqplib e fica legal para poder trabalhar aqui com as informações dela, tá? Aí, eu quero criar um método para saber se eu preciso, se eu deveria fazer, vamos colocar assim, se eu deveria fazer o retry.

**[05:36]** Então, vai ser um método privado, que eu vou chamar de shouldRetry, shouldRetry. Passo aqui, na verdade, a gente precisaria apenas dos headers da mensagem, porque aí vem uma coisa com que o Bob fala no Clean Code, se você passa a mensagem inteira, se imagina que você está usando várias coisas da mensagem, mas a gente vai precisar apenas dos headers. Então, vamos colocar aqui messageHeaders, eu acho que o tipo é messagePropertyHeaders. Eu consigo importar esse tipo aqui. Aí que está. Vamos ver.

**[06:27]** Vou pegar o tipo aqui de baixo. Vamos ver se a gente consegue ver a definição dele. Nossa, será que o ConsumeMessage também não conseguiu pegar? Peraí, tem alguma coisa bem errada aqui. Deixa eu ver, message... Eu não peguei o ConsumeMessage? Ou será que eu estou sem type? Ah, é isso. Só está faltando aqui, que eu esqueci de instalar. A tipagem do mqp-lib é separada? Vamos ver agora se ele vai me dar.

**[07:15]** Sim, agora sim. E aqui, messagePropertyHeaders. Vou voltar essa parte aqui. Pronto. Então, eu tenho os headers na mão, qual que é o meu objetivo aqui? É verificar... Eu já sei que são erros reprocessáveis, mas a gente vai ter uma quantidade máxima para poder reprocessar. Isso aqui vai ser definido por padrão. A gente poderia criar uma configuração por mensagem e tudo mais, mas eu vou definir um valor simbólico aqui como 3. Então, a gente vai verificar aqui em messageHeaders.

**[08:04]** Sim, isso aqui vai ser a gente que vai criar. Não existe isso nesse delayedMessage ali, ele não vai criar isso. Nós vamos ter um xRetryCount, que eu vou contando a cada vez que a mensagem vai passando aqui. Aí, eu poderia ver se esse xRetryCount é menor que 3, o máximo de retentativas. Então, isso aqui seria apenas uma operação lógica. Então, até para poder ficar mais fácil de não ficar trabalhando com aquelas strings ali, vamos definir aqui mais uma variável estática, que vai ser o máximo de retentativas.

**[08:50]** Eu vou colocar o maxRetries, vai ser igual a 3. E readOnlyRetryCountHeader, pode ser. Com esse nomezinho aqui. Aí, a gente vai fazer a seguinte análise. Eu já vou colocar um return direto. Não tenho garantias que eu vou ter headers, então, na verdade, headers eu tenho. Eu não tenho garantia que a primeira vez que a mensagem está chegando aqui, eu não vou ter esse header lá. Então, eu tenho que verificar se eu tenho esse header. Eu vou fazer assim. Vamos colocar isso aqui na variável. Então, eu coloquei ali a constante.

**[09:40]** Aí, eu quero ver se eTryHeader está presente em messageHeaders, que, na verdade, esse messageHeaders aqui, ele acaba sendo... Eu coloquei errado? Ah, eu coloquei errado. Ele acaba sendo um messageHeader, que é o mesmo que o tryHeader, mas ele acaba sendo um messageHeader. Coloquei errado? Ah, coloquei errado. Ele acaba sendo um objeto chave-valor. Ele tem algumas linhas definidas, mas é key-value, objeto simples. Eu quero ver se eu tiver o retry em headers. Aí, eu posso fazer a análise.

**[10:29]** Na verdade, se eu não tiver esse header dentro de messageHeaders, então, é para eu poder fazer o reprocessamento ou, sim, messageHeaders na posição eTryHeaders por menor que o máximo de retentativas. Se ele não estiver aqui, ele vai ser a mensagem que está passando pela primeira vez, essa primeira cláusula. A segunda já tem, e eu tenho que verificar se o valor é menor. O que ele está achando comigo? Vamos colocar... Isso aqui sobre parênteses, porque eu só quero verificar se o valor é menor.

**[11:22]** Isso aqui sobre parênteses, porque é só essa análise que eu quero fazer. Então, eu vou fazer aqui um if, shouldRetryMessagePropertiesHeaders. É aqui que a gente pega os headers. Então, significa que se eu entrar nesse if, é para eu poder fazer o reprocessamento. Caso contrário, eu já excedi o número de tentativas. Então, o que eu vou fazer? A mesma estratégia aqui de cima. Um neck.requeueFalse. Para que essa mensagem, que era reprocessável, mas a gente tentou fazer e não deu certo, ela vai lá para a dead letter. Algo que precisa ficar bem claro aqui na nossa cabeça, esse número de retentativas que eu estou colocando aqui, ele é bem simbólico.

**[12:12]** E eu recomendo, inclusive, que ele possa ser até maior, porque é grande o número de falhas que podem acontecer no meio de um projeto. Você pode ter um banco de dados que está fora do ar, pode ter um monte de outras coisas acontecendo, e três tentativas vai aumentar muito a chance dela ir para a dead letter, sendo que a gente poderia retentar mais com a chance dela ser reprocessada. Quanto mais cair na dead letter, vai dar mais trabalho para poder fazer uma auditoria dessas mensagens. É claro que esse número aqui é um número que é um chutômetro aqui no momento, e você pode criar alguns critérios para poder fazer essa definição.

**[13:05]** Você pode ter algumas métricas na sua aplicação para poder fazer essa definição. Você sabe, baseado em alguns dados, que se você tentar umas 10 vezes já é suficiente para poder... Agora, quando você não tem nenhum tipo de dado, coloque um número bem alto. Se você colocar um número 10 com o intervalo de tempo que a gente vai definir ainda, pode ser até progressivo ou constante, com um tempo razoável, já vai ser interessante, já vai ficar minutos retentando com a chance de ser um erro que é reprocessável.

**[13:51]** Então, vai aumentar a chance de você conseguir se livrar dessa mensagem. Maravilha, pessoal! Fizemos aqui a primeira parte. Na próxima aula, nós vamos terminar o método aqui para ter tempo de testar, tudo bonitinho, e a gente encerra essa parte aqui de tratamento de erro. Então, é isso aí e até a próxima.

---

← [Instalando plugin de delayed messages](../m26-rabbitmq/f344-m26-a24-instalando-plugin-de-delayed-messages.md) · [Criando reprocessamento de mensagens com erro parte 2](../m26-rabbitmq/f344-m26-a26-criando-reprocessamento-de-mensagens-com-erro.md) →
