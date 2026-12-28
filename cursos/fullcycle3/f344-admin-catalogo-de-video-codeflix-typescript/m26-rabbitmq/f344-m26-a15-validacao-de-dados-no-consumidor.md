---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 15
titulo: "Validação de dados no consumidor"
duracao: "13:51"
status: transcrita
conteudo_id: 12188
video_id: "775894a6-04b6-459b-8b3e-8b73a2d5b57a"
temas: []
---

# Validação de dados no consumidor

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Lidando com mensagens nao JSON](../m26-rabbitmq/f344-m26-a14-lidando-com-mensagens-nao-json.md) · [ACK vs NACK vs UNACKED](../m26-rabbitmq/f344-m26-a16-ack-vs-nack-vs-unacked.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuamos aqui no nosso CodeFix assumindo o catálogo. Agora vamos nos preocupar em validar as informações dessa mensagem. Não é porque nós estamos recebendo as mensagens ali de um outro sistema, que ele é confiável, se ele está acessando o WebTMQ, que ele conseguiu se autenticar e tudo mais, que a gente vai, de fato, só tentar passar isso para os nossos casos de uso. Nós temos que sempre lembrar que erros acontecem, as aplicações publicam mensagens, às vezes, que nós não conseguimos ler no momento, por qualquer motivo que seja. Então, nós temos que validar essas mensagens que estão chegando. Então, bora aqui para o VS Code.

**[00:45]** Nós vamos fazer o seguinte aqui. Vou abrir o Process Audio, Vídeo, Mídia, Input, que já tem toda a validação que a gente precisa fazer. Ele vai ver ali se tem um Video ID com o UID 4, se tem um Coded Location que é uma String, inclusive tem uma validação que eu não coloquei aqui, que eu posso acrescentar. Tem que ser uma String. E, no máximo, 255 caracteres também. Show. E aí o Field tem que ser Trailer ou Vídeo e o Status Completed ou Failed.

**[01:32]** E aí tem ali a posição das informações nos campos com o construtor. Então, esse aqui é o nosso validador. Porém, a gente recebe aqui esse Resource ID, ele vai ter o Video ID ponto qual é o Field. Então, a gente vai ter que quebrar isso. E eu posso receber, na verdade, eu posso ter recebido aqui nem um Vídeo e nem um Resource ID. Eu tenho que fazer essa quebra para poder gerar a instância desse Input aqui. Então, no começo, a gente pode fazer aqui o seguinte.

**[02:20]** Eu quero receber aqui o Vídeo ou um objeto vazio que a gente vai acabar tendo. Na verdade, até seria interessante aqui colocar um ponto Vídeo, Resource ID. Eu posso colocar o Optional Chain e o Optional Chain aqui também.

**[03:08]** Não, aqui dá com Optional Chain somente nesse. Aqui não importa se eu não tiver o Vídeo e se eu não tiver o Resource ID. Não interessa, a gente vai acabar tendo um Undefined aqui. Aí, no caso, eu poderia colocar aqui uma String vazia. Aí, eu quero pegar os dois campos que eu preciso. O Vídeo ID e o Field. Fazendo um Resource ID ponto. Vamos brincar agora com a publicação dessa mensagem. Então, vamos ver. Se eu publicar aqui, ou melhor, acho que é interessante que a gente veja aqui o resultado.

**[04:04]** Vamos colocar um Field e um Vídeo ID no console.log. Então, se eu publicar aqui uma mensagem qualquer na fila, eu vou ter aqui Undefined. Vou colocar aqui Vídeo ID e o Field embaixo, que vai ficar melhor. Pronto. Então, Vídeo ID acabou sendo quando a gente faz esse Split aqui desse vazio, né?

**[05:00]** Ele acabou ficando com o vazio e o outro como Undefined. A gente tem que ter pelo menos uma String aqui para poder trabalhar. Então, um bom formato passando lá para o nosso validador, não vai acontecer nenhum problema. Se eu quiser ainda melhorar, fazendo aí com que se Vídeo ID for vazio, virando Undefined, enfim. E também, se eu passar um JSON, aqui, se eu passar um JSON em que eu tenha Vídeo. Dessa forma, vamos ver o resultado que a gente vai acabar tendo.

**[05:51]** Então, eu tenho o Vídeo vazio e o Field Undefined. Que aqui vai ser Undefined, né? E aí, se eu passar aqui, Resource ID. Fecha aqui. E aqui, fecha aqui. Se eu passar o número 1. Aí, ele deu um errinho ali, ó, para...

**[06:38]** Ele fica tentando processar, mas no faso A, que lá com o RepChemQ, a mensagem acabou voltando para a fila, ele tenta reprocessar e acaba entrando num loop infinito. Isso aqui é absolutamente normal, né? Aí, nesse caso, o que a gente poderia fazer aqui? Colocando um template string Seria até uma forma de resolver isso aqui, né?

**[07:23]** Porque sempre vai ser convertido a string. Vamos rodar de novo aqui, que ele vai consumir a mensagem. Ó. Fica até melhor. Ou até se eu quisesse criar aqui um erro específico, que se eu não tivesse valores, aqui também eu poderia acabar colocando, tá? Eu só quero demonstrar aqui a ideia de validação. É a mesma ideia de validação que a gente tem com as nossas aplicações, porém aqui o resultado, o que a gente vai fazer com essa validação, que vai ser um pouquinho diferente. Então, a questão é que a gente consiga ter ali um video ID e um field corretos.

**[08:09]** Aí, a gente poderia colocar aqui, ó, por exemplo, um video ID.field. Que seria o formato correto que a gente está esperando. Recebi os valores ali. Aí, o que eu vou acabar fazendo agora? Eu chamo o meu Process Audio Video Media Input. Nós vamos passar o video ID, o field, aí vem o encoded. Eu coloquei... Como que essas informações estão? Por que ele não está me dando autocomplete?

**[08:59]** Importei correto isso aqui? A princípio, sim. Não, não importei. Então, era isso. Aí, vem o encoded.location, mas ainda assim ele está... Tem aqui o input que está com as propriedades aqui. encoded.location. Vamos colocar aqui. encoded.location. Vai ser o video. Eu não posso garantir que ele exista, né? Então, vou pegar aqui dessa forma.

**[09:47]** E o status que está presente ali em cima. Agora aqui, ele vai chear que o meu field não é do tipo trailer ou video. A gente faz só o casting aqui. E no caso do status, também a mesma história. Então, eu coloco... Como é que é o áudio, o video, midi, status. A gente faz aqui a conversão. Beleza. Então, aqui eu tenho o meu input criado. Aí, como que a gente vai fazer a validação? Eu posso fazer a validação utilizando aquela classe que está disponível lá para poder brincar com o ValidateSync.

**[10:39]** Mas aqui, a gente pode mais uma vez usar aquele ValidationPipe. Ele vai ter o benefício de fazer a validação já automática e nos beneficiar com o tratamento de erro. Então, lembra o que a gente fez lá no VideosController? Vou pegar aquele código que já está aqui. A gente vai pegar exatamente esse código. Então, vou importar o ValidationPipe. O meu método agora vai ser async, não tem problema nenhum. Então, aqui nós vamos ter... Eu já tenho o input criado ali, não preciso armazenar ele novamente.

**[11:24]** Então, aqui eu vou passar o meu input. Falando que o meu metatype é a própria referência aqui dessa classe. E aqui o type vai ser Bore. A gente vai ajustar isso ainda melhor nas próximas aulas. Nós vamos ver as consequências disso. Eu só estou preocupado com a validação aqui no momento. Então, se eu publicar agora uma mensagem dessa forma que está aqui, ela vai ser inválida, porque está faltando informação. O VideoID não é UUID, o Field não é Video ou Trailer. E aparentemente ele consumiu.

**[12:13]** Ela está presa ali, né? Ele acabou lançando um erro. A gente vai lidar com isso aqui ainda. A gente não decidiu o que fazer com a mensagem, como eu estava explicando lá na questão do JSON, ela ficou presa. Mas o que eu quero ver é só o erro que ele está lançando aqui para mostrar que a gente está fazendo a validação agora no consumidor. Agora eu consegui capturar o meu erro. Ele deu um ProcessEntityException que acabaria gerando um 422 lá no browser. Mas aqui não tem browser, quer dizer, não tem resultado de resposta HTTP. Nós temos uma validação acontecendo no contexto do consumidor.

**[12:58]** Mas esse ValidationPipe ele vai nos ajudar bastante, porque ele já vai entregar para a gente essas mensagens aqui bonitinhas para poder fazer log e tudo mais. E nós vamos conseguir fazer o tratamento de erro na camada de ExceptionFilter. Mas a questão é justamente essa aqui. Já temos a nossa validação. Eu só vou processar o meu caso de uso se essas mensagens de fato forem válidas. E os erros que ele acabou lançando foram VideoEdit precisa ser um UUID, o EncodedLocation está vazio, o Field precisa ser Trailer ou Video e o status não foi passado. Então, ótimo. É isso que a gente precisava. Então, nas próximas aulas, a gente vai ajustando isso aqui, vai falando sobre o tratamento de erros e também vai chamar ali o nosso caso de uso.

**[13:48]** Vamos evoluindo, pessoal. É isso aí. E até a próxima.

---

← [Lidando com mensagens nao JSON](../m26-rabbitmq/f344-m26-a14-lidando-com-mensagens-nao-json.md) · [ACK vs NACK vs UNACKED](../m26-rabbitmq/f344-m26-a16-ack-vs-nack-vs-unacked.md) →
