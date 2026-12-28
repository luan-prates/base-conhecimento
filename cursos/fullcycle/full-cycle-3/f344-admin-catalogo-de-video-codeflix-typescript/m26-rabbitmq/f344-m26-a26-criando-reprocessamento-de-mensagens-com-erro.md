---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 26
titulo: "Criando reprocessamento de mensagens com erro parte 2"
duracao: "15:17"
status: transcrita
conteudo_id: 12199
video_id: "e7b13fe9-4e16-4599-9fce-15ccbe21bf0f"
temas: []
---

# Criando reprocessamento de mensagens com erro parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Criando reprocessamento de mensagens com erro parte 1](../m26-rabbitmq/f344-m26-a25-criando-reprocessamento-de-mensagens-com-erro.md) · [Corrigindo erro de criação da dead letter queue](../m26-rabbitmq/f344-m26-a27-corrigindo-erro-de-criacao-da-dead-letter-queue.md) →

## Transcrição

**[00:00]** Continuando a nossa saga aqui no nosso CodeFlix, ou seja, no catálogo. Na última aula, nós começamos a fazer ali a nossa estratégia de reprocessamento das mensagens que se resultaram em erros, que nós entendemos que são reprocessáveis. Nós criamos ali um método que eu consigo saber se deveria ser reprocessável ou não. Então, nós vamos terminar a lógica nessa aula, e aqui vamos fazer uma revisão do que foi feito na última aula. Nós pegamos a mensagem aqui do contexto do host do filter do NestJS para acessar os headers dessa mensagem, e a partir do header é que nós vamos saber se eu posso reprocessar ou não.

**[00:48]** A primeira vez que essa mensagem deu erro, ela não vai ter o nosso header, xRetryCount, então, ela vai ser reprocessada novamente, ou seja, ela vai voltar para a fila. Então, a gente verifica. Deveria reprocessar? Se não tiver o header, sim. Ou se eu tiver o header e o valor desse header for menor que o número máximo de retentativas, que nós colocamos esse número simbólico aqui de 3, deixa eu deixar 3 para ficar fácil aqui. Depois que ela passar 3 vezes, esse if aqui vai ser falso, vai fazer com que a gente negue a mensagem com requeue falso, e uma vez que essa fila tem uma dead letter, ela vai lá para a zona morta e fica disponível para a gente poder fazer uma análise depois.

**[01:48]** Beleza, então, agora nós vamos criar aqui o nosso retry. E o retry vai ser um método, também vou colocá-lo como privado, e, no caso, eu recebo aqui a mensagem. Nós vamos republicar a mensagem de novo na fila. Então, a primeira coisa que eu quero pegar aqui é o message headers, então, acesso properties, headers. Aí, eu quero acessar o meu header específico, que é o meu header aqui do retry header.

**[02:34]** Eu já sei que, se chegou aqui, ou eu tenho um header, ele está menor que o número de retentativas, ou não tenho ainda. Independente disso, eu vou falar que o meu headers na posição retry header vai ser igual. A gente poderia colocar... Eu vou ter que somar isso aqui. Eu vou olhar assim. Eu posso tentar acessar o header dessa forma. Se ele não existir, vai ser undefined.

**[03:22]** Se ele existir, então, eu pego ele e somo mais um. Caso contrário, o valor padrão vai ser um. Pode ser dessa forma aqui. Porque mesmo um objeto, se eu tentar acessar um aqui que não existe, isso aqui vai ser undefined, ele vai cair para o else da nossa operação ternária. E, como eu quero republicar essa mensagem de novo, com o meu atraso, aí eu vou colocar o ex-delay e eu posso colocar aqui cinco segundos. Estou usando a sugestão do Co-Pilot. Aí, pessoal, nós vamos ter que republicar essa mensagem, ou seja, nós vamos ter que acessar o AMQP Connection.

**[04:10]** Então, é uma dependência que nós vamos declarar aqui no construtor. O exception filter pode, sim, acessar serviços do NEST. Então, nós vamos fazer aqui o AMQP Connection. Publish. Aí, vou passar que a gente vai publicar, na verdade, o ex-delay, na verdade, é direct.delete. Aí, a próxima informação é a routing key que eu tenho dentro da mensagem.

**[04:56]** Eu tenho todas as informações dentro da mensagem. E o conteúdo dela já está presente na própria mensagem. Eu posso também, se eu estiver trabalhando com estratégias como o Correlation ID, a gente acaba tendo aí um ID que é rastreável ao longo de microserviços, eu posso capturar também. Eu tenho que passar o headers, que eu fiz essas definições aqui. Então, nós vamos publicar novamente isso aqui. Eu vou até retornar esse resultado. E o headers, na verdade, eu defini errado. Headers, ou a message headers. Beleza.

**[05:43]** Então, aqui em cima, cadê o nosso if aqui? Eu vou fazer um await this retry message. E eu retorno. Então, o catch vai ser async também. E esse retorno aqui, ele é muito importante, porque se a gente retorna alguma coisa, a biblioteca lá que está habilitando o Consume está pegando o retorno do NEC. Então, aqui também, eu tenho que tomar cuidado com o que eu estou retornando. Dessa forma, esse retorno aqui, na verdade, como eu estou com o Else aqui, nem precisa. Mas como eu não estou retornando nada, o que ele vai acabar fazendo com a minha mensagem? Eu já publiquei ela, acabei de publicar ela na fila com atraso.

**[06:35]** Logo em seguida, a nossa Lib vai fazer um hack na mensagem, ou seja, vai remover aquela mensagem atualmente da fila. Então, é importante que a gente saiba esse comportamento que está aqui implícito. Tudo que eu retornar aqui vai ser capturado lá pela Lib. Show de bola. Então, vamos... rodar aqui a nossa aplicação. E a gente vai acabar tendo um erro aqui, e esse erro é normal, porque no construtor do exception filter, nós definimos o amqp-connection como dependência.

**[07:25]** Então, a gente vai ter que usar o amqp-connection como dependência. E é um erro claro aqui do construtor. Vou retirar essas outras dependências daqui. O construtor depende do amqp-connection. E eu só consigo pegar o amqp-connection acessando o container de serviços do Nesta. Então, a gente vai ter que trabalhar com esse carinha aqui de uma forma diferente. Nós vamos chegar no modo do REPT-MQ. Vamos pensar assim, se ele precisa acessar o amqp-connection e eu vou precisar... que ele fique no container de serviços do Nesta, que é isso que a gente vai fazer, eu vou ter que registrar ele aqui em providers, de forma global.

**[08:22]** Porque não pode ser local que a gente quer que esse exception filter seja acessível em qualquer módulo da nossa aplicação. Então, a gente vai passar aqui o REPT-MQ Consume Error Filter. Agora, ele é um serviço e ele pode ser um serviço. E aqui a gente vai mudar o uso dele, que vai ser apenas a referência da classe. Eu posso tanto instanciar quando eu tenho um exception filter, isso serve também para os guardiões, para os interceptors. Quando ele é muito simples, eu só instancio direto. Quando ele é um serviço, eu passo só a referência dele. Agora ele vai ter acesso lá.

**[09:09]** Ficou de bola. Então, pessoal, vamos fazer o seguinte, seria interessante que a gente tivesse um log aqui das coisas que estão acontecendo. É. Porque senão, na hora de testar, vai ser ruim. Vamos colocar pelo menos um log. Error aqui da exceção. Colocar sim. Exception em WPT-MQ Consume Error Filter.

**[09:57]** Aqui a gente sabe o número de vezes que está passando ali. Isso até seria interessante também que a gente colocasse... Mas isso aqui eu não vou colocar como erro. Vou colocar como log. Aqui também como log. E aí eu quero colocar... Colocar sim exception. E aqui o retry out. Que vai ser message.properties na posição lá do nosso header. E, na verdade, isso aqui vai ter que ser depois. Pode ser aqui.

**[10:45]** Prontinho. Então, vamos lá. Nós temos que ter um erro que seja reprocessável. Não adianta eu forçar um erro de validação que ele vai cair lá e já vai para a dead letter. Então, qualquer outro tipo de erro que eu colocar aqui, vamos criar... Vamos criar... um fake error. Expand aqui de erro. Então, eu faço um throw. Independente do que chegar aqui, só para a gente poder brincar com isso. Beleza.

**[11:32]** Depois eu removo aquilo ali. Agora, para poder fazer esse teste, eu tenho que publicar a mensagem na Exchange porque essa publicação permite se fazer com a Routing Key. Então, eu tenho que colocar aqui a mesma Routing Key e ligamos a fila com a Exchange. Então, videos.convert. Aqui é o bind, coloquei no lugar errado. Aqui, e eu posso publicar qualquer coisa. Beleza, a mensagem foi publicada, vamos dar uma olhada. Rapidinho. Então, o primeiro log que nós tivemos, olha só o retryCount. Agora foi para 1, depois foi para 2, foi para 3, e aí ela vai voltar de novo e tem que ir para a dead letter.

**[12:31]** Será que eu tenho mais coisas na minha dead letter aqui? Depois eu tenho que fazer essas filas genéricas aqui por conta da configuração lá da biblioteca da dead letter que está criando nomes aleatórios aqui. Deixa eu fazer um purge nessa fila. Vou fazer o que é purgeMessages. Aí ele vai limpar. Eu não quero ter nada aqui. Então, não tenho nada. Vamos tentar fazer a publicação de novo aqui. Só para ver ela indo para a dead letter. Então, eu chego aqui, coloco qualquer coisa, faço a publicação. Então, vai começar. retryCount undefined, retryCount 1, 2, e o 3.

**[13:26]** Então, no final das contas, ela acaba indo lá para a dead letter. Cadê? Aqui. A gente vai ver a letrinha A. E está aqui a letrinha A. E a gente tem todas as informações ali, a exchange que ela veio. Está vendo que a dead letter também tem um count? Só que ele coloca ali um xdef e coloca esse count aqui. Aí tem o xdelayer também que foi adicionado. Beleza, pessoal. Então, nós temos agora um processamento de erros bacana que nos permite processar algumas vezes e tudo centralizado.

**[14:22]** Como eu falei para vocês, daria para a gente poder adaptar essa implementação se cada consumidor quisesse definir o seu valor, se tivesse algo bem diverso, diversificado na aplicação, poderia ter um valor para cada um, daria para poder fazer decorator aqui, colocar essa configuração, captura aqui, enfim, daria para fazer um monte de coisa para poder tornar esse tratamento de erro mais adequado ao contexto que você tem. Mas isso aqui já está excelente. A gente reprocessa algumas vezes, manda lá para a zona morta, depois faz a auditoria do que não está vindo, não vão ficar mensagens presas. E aqui a gente fecha o WrappedMQ, mas eu quero ainda trabalhar com os testes só para a gente poder fechar essa parte aqui.

**[15:15]** Então, é isso aí e até a próxima.

---

← [Criando reprocessamento de mensagens com erro parte 1](../m26-rabbitmq/f344-m26-a25-criando-reprocessamento-de-mensagens-com-erro.md) · [Corrigindo erro de criação da dead letter queue](../m26-rabbitmq/f344-m26-a27-corrigindo-erro-de-criacao-da-dead-letter-queue.md) →
