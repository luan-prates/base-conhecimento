---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 5
titulo: "Teste serviço de publicação de mensagens"
duracao: "23:02"
status: transcrita
conteudo_id: 12178
video_id: "0087a64f-7247-4bc8-ba22-6b553f7df641"
temas: []
---

# Teste serviço de publicação de mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Criando abstração para publicação de mensagens](../m26-rabbitmq/f344-m26-a04-criando-abstracao-para-publicacao-de-mensagens.md) · [Eventos de integração vs eventos de domínio](../m26-rabbitmq/f344-m26-a06-eventos-de-integracao-vs-eventos-de-dominio.md) →

## Transcrição

**[00:00]** Salve das belezas. Continuamos acessando aqui o nosso CodeFix, assistindo o catálogo. Agora, vamos testar aquele serviço construído na última aula, o nosso serviço ali de publicação de mensagens. Ele pode servir para outras coisas também, mas, por enquanto, só se está publicando, na verdade, não são mensagens, comum são os eventos de domínio. Então, bora aqui para o VS Code. Eu já fiz uma implementação, teste de unidade e o teste de integração. Nós vamos fazer do zero. Então, pensando aqui em termos do que seria necessário testar, eu quero ver se o evento é passado, se ele vai chamar certinho o que eu tenho lá em config e vai publicar com a exchange certinha, a routing key certinha e o objeto do evento certinho.

**[00:54]** Tudo certinho. Então, aqui no teste, o que eu acabei fazendo? Criei aqui um serviço para poder receber a instância do ReptMqMessageBroker e ele vai receber um connection que, na verdade, vai ser uma instância mockada. Nós temos aqui o publish, que está com just-fn. Então, eu não recebo aqui a conexão do ReptMq padrão. Aqui em cima, eu tenho a simulação de um evento de domínio simples. O id do agregado, o event version. Na verdade, esse event version aqui poderia ter até um. Vou fazer uma mudança aqui. A gente nem está trabalhando com ele, então, fica aqui como um.

**[01:44]** O constructor fica mais simples. E eu vou retirar ele daqui. Então, eu tenho um evento que está sendo criado aqui. No nosso teste, eu quero ver se a gente está fazendo a publicação de eventos. Depois a gente vai falar sobre eventos de integração. Publish events. O channel. Vou simplificar assim. Então, eu crio o evento, passo para o meu serviço. Então, o meu objetivo é saber se o meu connection foi chamado com a exchange correta e com a routing key correta.

**[02:29]** Observe que está sendo passado aqui como key daquelas configurações o test event. Eu acabei acrescentando um test event só para que a gente possa usar nos testes. Então, eu tenho a exchange dele, então, eu tenho a exchange dele e a routing key dele. Ele vai acabar passando, então, a instância do objeto, que vai ser o test event. Ele tem que pegar a exchange e a routing key correta. Então, eu quero ver se o publish foi chamado com essas configurações. Então, isso aqui, apesar de ser bobo, mas é importante. A gente pode considerar erros também. Se não existir, o que eu vou fazer? Eu não tomei nenhuma providência também, mas beleza.

**[03:16]** Vamos, agora, criar um novo teste. Eu vou duplicar esse carinha aqui e agora a gente vai ter um int spec. É pela primeira vez que a gente vai fazer um teste de REPT-MQ pro Valer aqui. Aí, isso aqui vai ser um integration test. Vamos ver se a gente vai precisar desse evento aqui. Então, eu tenho a instância do meu serviço. Aqui, a minha conexão, na verdade, vai ser o amqpconnection. Agora, no meu before each, toda vez eu quero criar uma conexão ali com o REPT-MQ, então, nós vamos fazer aqui um new amqconnection e aqui eu vou passar a URI.

**[04:06]** É bem parecido com o que a gente fez aqui no appmod. Essa configuração acaba sendo passada pra esse cara. Aqui, como nós estamos trabalhando com teste, é bom que não fique sendo passada a string, né? Então, posso melhorar lá o meu config. Vamos colocar aqui. Um static REPT-MQ URI. Então, eu tenho o readenv e aqui a minha variável. Então, agora, essa variável vai vir pra cá.

**[04:52]** A gente vai replicar ela ao longo dos lugares e vamos pegar o valor que já está aqui. Prontinho pra ser usado. Então, agora é só replicar para todo mundo. A gente não tem configuração de REPT-MQ diferente, então, é só colocar pra tudo que é lado. Aí, aqui também e aqui também. Beleza. Então, agora o meu config vai ler essa variável, vai ficar disponível e a gente pode chegar aqui, então, e fazer o config.env.

**[05:37]** Como que a gente está fazendo, na verdade? Não, é direto, né? Não é env, é REPT-MQ URI. Pronto. Passamos aqui a nossa configuração. Esse mq-connection, um cuidado que nós temos que ter é que ele tem camadas em cima do connection do mqp-do, a mqp-leading, que é o default que a comunidade utiliza, ele cria a instância, mas ele fica esperando se conectar. Então, aqui, por causa do nosso teste, eu não posso usar esse comportamento. Eu vou passar aqui o wait true. Nós não vamos...

**[06:22]** No momento que a gente fizer aqui o init, que vai ser a próxima linha, eu quero que ele se conecte, porque senão, se eu for ficar esperando, eu não vou conseguir me... não vou conseguir capturar um canal, não vou conseguir fazer nada. Beleza. Então, aqui, eu vou pegar um canal, porque a gente faz tudo a partir de um canal, então, eu pego connection, ponto, que ele cria um canal padrão ali. Aí, vamos pensar de modo geral, igual a gente tem um banco de dados. A gente tem que trabalhar com alguma tabela, vou ter que criar essa tabela, tem que ter alguma coisa ali para poder lidar.

**[07:08]** Então, se eu quero ver aqui se uma mensagem é publicada, a gente tem que ter exchange, tem que ter fila, não adianta nada. Então, tem que criar alguma... essas estruturas sempre quando o nosso teste iniciar. Então, a gente vai fazer o processo do zero aqui. Então, channel, a search exchange, para poder criar a exchange. Será que ele não está me dando o autocomplete? Por quê? Aqui eu tenho o channel. A instância do channel. Bom, vamos continuando aqui, depois eu investigo por que não tem.

**[07:57]** Então, eu vou chamar de teste exchange. Posso definir ela como... OMQ, ou melhor, do tipo direct. OMQ direct é o nome da exchange. E aqui eu vou passar uma informação muito importante. É o durable igual a falso. O OMQ garante que se ele cair, as mensagens continuam lá, você não perde, desde que as suas exchanges, as suas filas sejam durables. Isso significa que se ele restartar, se ele reiniciar, elas vão continuar vivas.

**[08:43]** Mas, para o caso do nosso teste, se o OMQ morrer, seria bom não ter isso lá. Então, eu gosto de trabalhar sempre deixando as coisas não efêmeras, igual os containers que a gente tem aqui. Beleza. Então, nós temos aqui a exchange, aí tem que lembrar que sempre isso aqui é uma promessa. Aí agora vem a versão da fila. Então, eu quero colocar um teste aqui, exatamente o que ele já percebeu aqui, que não é durable também. E aí vamos pensar que a cada teste, nós podemos ter mensagens nessa fila que podem influir no resultado do teste, pode atrapalhar. Então, eu quero sempre que essa fila seja limpa.

**[09:31]** Então, eu posso fazer um purge queue, passando a minha fila, ela vai ficar limpinha. E no final, eu tenho que fazer um bind. Então, eu vou fazer um bind da minha fila para a exchange, colocando... A gente pode colocar, por exemplo, um test event, que é o que a gente tem ali no nosso mapa, como a... Cadê o mapa nosso? Já a routing aqui está definida dessa forma, então eu vou definir ali no teste, assim. Beleza. Ficou de bola. A gente criou tudo aqui, tudo bonitinho. Agora, jogando a conexão para o nosso serviço.

**[10:23]** Ficou de bola. E agora que eu vou testar a minha publicação, só que aqui agora, a minha publicação é diferente, porque estou com conexão real e eu acredito que tem alguma coisa errada aqui. Vamos ver. Vou rodar aqui o meu teste, porque até o do VS Code está preso. E aqui vem um primeiro problema que a gente tem nos testes, que como está rolando ali a lib com o nest, ele acaba jogando aqueles logs verdinhos e a gente não tem que ter esses logs verdinhos. Então, nós vamos desabilitar totalmente o log, para ele não ficar mostrando aquilo ali e ficar ruim. Então, a gente vai jogar essa configuração aqui, porque eu posso passar aqui para esse cara o logger de debug, de erro e tal.

**[11:11]** Então, a gente está colocando tudo vazio, uma função vazia, ele não vai mais fazer nada. Agora só vai mostrar o erro em si. Beleza. Então, a gente tem aqui o nosso evento sendo gerado como foi feito no teste lá de unidade. Aí, eu vou fazer aqui a publicação. Esperei a publicação. E aí... Aqui nós vamos fazer de uma forma diferente, porque eu quero consumir essa mensagem de volta e a gente vai acabar fazendo assim, connection.channel.consume.

**[11:58]** Inclusive, deixa eu até ver se eu desabilitar isso aqui, se ele vai... retirar todos os erros, tá? Aparentemente, deu tudo certo. Vamos dar uma olhada aqui no RaptimeQ. 15.6.7.2. Vamos ver se ele criou a fila. Olha lá, está ali o nosso teste Q. E a exchange, teste exchange também. Olha o bind feito. Deixa eu dar mais um zoom aí. Então, está tudo ok. Nosso teste está fazendo aqui. Eu não sei porque o autocomplete não está funcionando, mas aqui a grande questão é que o nosso método para consumir vai ser algo assim.

**[12:55]** connection.channel.consume. Aí, eu quero consumir da fila. E aqui eu recebo a mensagem. E aí, eu posso fazer, por exemplo, um console.log aqui. O problema da dinâmica desse teste que ele está com async é como que eu vou fazer, como que eu vou fazer exatamente para poder lidar com... Eu vou fazer a sessão aqui dentro. Eu tenho que ver se a mensagem veio para cá. Mas se isso aqui executar, o teste vai morrer e o consumo não vai acontecer porque o meu teste já finalizou.

**[13:49]** Então, uma alternativa que nós podemos trabalhar aqui. Eu posso transformar isso aqui em uma promessa. Jogando isso aqui para cá. Fazendo com que eu resolva, por exemplo, a mensagem. Na verdade, eu não preciso nem necessariamente resolver a mensagem. Por enquanto, eu só quero ver se o teste, se a mensagem vai ser consumida corretamente. E aqui eu coloco um await. E aí, a trava do nosso teste vai ser justamente os cinco segundos porque ele vai esperar isso aqui acontecer enquanto não tiver o resolver e não vai sair dessa linha. Mas, passar os cinco segundos, ele vai lançar o erro no teste, que é o timeout dele.

**[14:38]** Na verdade, vamos só... Ele está executando os outros aqui. Vamos pegar somente esse teste. Então, aqui vai ser barra core, carriage, infra, message broker, tests, eu quero o intspec, só. Ele vai ficar rodando os outros testes ali, não tem necessidade nenhuma. Ele vai rodar os cinco segundos aqui. Se a gente tiver feito errado, ele vai dar o erro de timeout, que é justamente o que ccdeu aqui. Mas, será que a gente está tendo essa mensagem publicada lá na fila? A princípio, não. Não. E um bom termômetro disso aqui é justamente se eu rodar somente o publish.

**[15:34]** A princípio deu certo, mas não tem nada aqui. Deveria vir uma mensagenzinha pra cá. A gente está usando a mesma parte do teste de unidade, ele fica um pouquinho travado ali, que é a extensão aqui do VSCode. A princípio, vamos dar uma olhada aqui no serviço. E eram dois problemas que a gente tinha por não publicar. Primeiro, o await. Sempre a gente esquece o await, quem nunca esqueceu. E a exchange, eu tinha colocado o amqdirect, como eu estou trabalhando com essa exchange de teste, então, eu mudei aqui, senão ele vai publicar na exchange errada e não vai lá pra fila.

**[16:20]** Então, agora, a gente consegue ter uma publicação de mensagem. Olha só o que a gente tem aqui no RabbitMQ, tem a mensagem. E sempre vai ter uma porque ele faz o purge, que limpa a fila. Então, isso é muito bom pra que a gente não tenha surpresas. Então, olha só. Agora, vamos pegar aqui o caso do nosso consumo. Vou pegar aqui o caso do nosso consumo. Então, eu tenho aqui a mensagem, que foi consumida, porque ela foi resolvida aqui, e vamos fazer um console.log pra ver a mensagem, tá vendo?

**[17:05]** Então, a mensagem não é só os dados da mensagem, nós temos também os fields, as propriedades, e aqui que está o conteúdo dela. Então, se eu quiser ver aqui o resultado, é o content-to-string, se eu não me engano. Olha lá. E aí, eu poderia fazer, ficaria mais fácil criar, tipo, um message object. Fazendo um json.parse da minha mensagem. Ele está achando por causa de quê?

**[17:50]** Que a mensagem tem um tipo... Vamos colocar aqui como uma string, que ele não sabe. Melhor que uma string não, a gente tem um tipo message aqui. Aqui em cima a gente consegue encontrar o message a partir do... do connection. Eu consigo pegar... Tenho aqui o channel, eu tenho o consume, aí eu tenho ali, ó, mqp, consume message. Se a gente consegue importar ele aqui.

**[18:39]** Não sei como é que o compiler deve estar me ouvindo, né? Eu acho que está assustador. Então, aqui a gente coloca consume message, beleza, aí não deu nenhum probleminha. Aí vem a expectativa aqui, né? Porque a gente vai ter... o aggregate id, que vai ser... o uid que foi passado, o event version vai ser 1, e aqui a data, ele converte para iso, né? Vamos fazer a avaliação aqui. Caso, porque que ele...

**[19:26]** O restante está ok. A gente não tem o aggregate id desse ano passado pra cá, como... que eu tenho uma string. Ah, na verdade, eu tenho um id interno, né? Porque a gente está publicando o objeto de valor diretamente. Então, na verdade, aqui vai ser id igual ao valor ali. Então, passou. Se eu tiver qualquer outra discrepância, a gente já viu que vai acabar acontecendo um erro.

**[20:14]** Então, olha só a diferença, a forma mais apurada para poder fazer o teste, justamente por conta que nós... temos o consume, que é um callback. O callback sempre dá um pouco mais de trabalho. Mas aqui, pessoal, tem um detalhe que a gente tem que fazer. Como nós temos... essa conexão aberta lá com o WebChemQ, tudo que há tem que fechar. Então, é bastante que a gente faça aqui um afterEach. E aí, como eu guardei a instância do connection, nós vamos pegar aqui a conexão gerenciada e faz um close, e ele vai fazer o close da conexão e do canal.

**[21:12]** E aqui eu faço um await e eu vou colocar um tryCatch na volta dele, porque às vezes pode acontecer algum erro na hora de fechar a minha conexão. E aqui tem que ter um async, porque isso aqui retorna uma promessa. Ah, eu coloquei no lugar totalmente errado. Eu estou dentro do beforeEach, né? Aqui. Pronto. Viram que não deu aquele detectOpenHandles? Porque são execuções, são alguma coisa que está executando ali ainda na memória. Então, lembre-se de tudo que você estiver executando, abriu, conexão, feche.

**[22:02]** A extensão minha deu pau se eu reiniciar aqui o VS Code dar certo, porque ele provavelmente tentou fazer várias conexões ali e a extensão bugou de alguma forma. Então, é um teste que não é difícil de ser criado e que já nos garante aqui uma certeza dessa publicação. Isso aqui é muito importante. O teste de unidade tem a sua devida importância também para poder garantir o comportamento normal, se não tem nenhum rolo aqui com a nossa constante de configs, se o publish está sendo passado, se os parâmetros do método estão corretos. Então, nós já temos o nosso serviço funcionando aqui 100%. Vamos colocar agora um teste watch.

**[22:50]** Gerar o zoom aqui. Tá, todos os testes passando. Então, bora continuar a nossa saga aqui no WebMQ. É isso aí e até a próxima.

---

← [Criando abstração para publicação de mensagens](../m26-rabbitmq/f344-m26-a04-criando-abstracao-para-publicacao-de-mensagens.md) · [Eventos de integração vs eventos de domínio](../m26-rabbitmq/f344-m26-a06-eventos-de-integracao-vs-eventos-de-dominio.md) →
