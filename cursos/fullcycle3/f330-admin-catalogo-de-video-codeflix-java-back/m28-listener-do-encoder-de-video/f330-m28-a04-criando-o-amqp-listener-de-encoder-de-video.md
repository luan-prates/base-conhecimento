---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Listener do encoder de video"
aula: 4
titulo: "Criando o amqp listener de encoder de video"
duracao: "09:41"
status: transcrita
conteudo_id: 10210
video_id: "32a8a5d2-25d9-45f7-b810-b8c7bd069abb"
temas: []
---

# Criando o amqp listener de encoder de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Listener do encoder de video](f330-m28-listener-do-encoder-de-video.md)

← [Testes de serialização das models do listener de encoder result](../m28-listener-do-encoder-de-video/f330-m28-a03-testes-de-serializacao-das-models-do-listener-de.md) · [Configuração dos usecases de video media](../m28-listener-do-encoder-de-video/f330-m28-a05-configuracao-dos-usecases-de-video-media.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o listener do nosso querido vídeo encoder. Então, bora lá. Vamos abrir aqui a parte de infrastructure. Só que dentro do package src, mesmo já o package principal. E a gente vai usar o outinsert para criar um novo pacote chamado amqp. Então, da mesma forma como a gente tem o api aqui, o api, a gente vai ter agora o amqp outinsert video encoder listener. Perfeito. Esse cara, ele é um arroba component. E aí, ele vai ser, a gente vai declarar aqui o rabbit listener para a fila de vídeo encoded com sucesso e com erro, basicamente, a fila de vídeo encoded.

**[00:58]** Então, bora lá. public void onVideoEncodedMessage. Aqui a gente vai receber arroba payload finalStringMessage. Estou usando string para que a gente possa também tratar aqui, para que a gente possa fazer a conversão, o unmarshall dessa mensagem na mão e poder tratar algum tipo de erro de unmarshall. Então, é super importante. A gente vai precisar injetar aqui o updateMediaStatusUseCase.

**[01:43]** Então, updateMediaStatusUseCase. Final. Beleza. E aí, aqui, no nosso cara, ele tem um rabbit listener, cujo id é igual a listenerId. É uma constante. A gente pode colocar aqui qualquer coisa, não precisa de nada muito rebuscado. Então, vamos colocar vídeoEncodedListener. Perfeito. Vamos também incluir aqui já. A gente vai precisar do private static final logger.

**[02:33]** Não é esse logger, é do sl4j. log igual a loggerFactory.getLoggerVideoEncodedListener.class. Ok. E, aqui, claro, né. Objects.requiresNonNull. Garantir que esse cara não é nulo. E agora, sim, a gente pode... Ah, não. Na verdade, faltou definir aqui qual a fila. A gente precisa definir qual é a fila que ele vai escutar. E é a fila do nosso querido AMQP. .queries.videoEncoder.query Vamos ver se é isso mesmo.

**[03:24]** Vamos lá no resource.application.amqp.queries.videoEncoded.query Perfeito. E essa é a fila que a gente vai consumir. E agora a gente pode começar a implementar. Então, basicamente, a gente vai fazer o que? json.readValue.messageVideoEncoderResult. finalVar aResult igual a isso aqui. Agora a gente pode brincar. Então, result.instanceOfVideoEncodedCompleted.

**[04:20]** Vou colocar aqui o DTO. Else if a result instanceOfVideoEncodedError. Else faz alguma coisa aí, caso seja alguma estratégia desconhecida. O que a gente vai fazer aqui? .updateMedia.executeNewUpdateMediaStatusCommand. Então, vamos instanciar a finalVar ACMD. Igual aqui fora. O que ele recebe aqui? Status.ID.ResourceFolder.Name.

**[05:08]** Então, vamos fazer um split lateral, pra gente poder só lembrar aqui. Então, a gente vai precisar, basicamente, de DTO. Na verdade, DTO não. MediaStatus.Completed. Opa! Porque a gente recebeu uma instância de Completed. Aí vamos precisar de DTO.ID. DTO.Video.ResourceID. DTO.Video.EncodedVideoFolder. E, por último, o FileName. Então, DTO.Video.FilePath.

**[05:58]** Show de bola! E a mesma coisa a gente vai fazer... Na verdade, quando for erro, a gente não tem nenhuma estratégia pra isso. Deixa eu ver aqui. Ah, sim! Porque a gente recebe o status. Então, quando for erro, a gente vai... Vamos deixar como Processing ainda. É, não tem nenhum status erro aqui, né? Acho que a gente pode colocar, na verdade... A gente pode criar aqui um erro. Vamos criar um status erro aqui mesmo. Error. E aí, basicamente, a gente vai passar apenas o que veio aqui de VideoMessage, que é o ResourceID e o FilePath.

**[06:48]** ResourceID e o FilePath. Aqui é nulo. Message. E aqui é nulo. Deixa eu só ver se isso tá certo. Se não vai dar... Não vai dar nenhum tipo de problema. Porque... Cadê? Ecom.ResourceID. Ecom.VideoID. É, como aqui não tem... A mensagem de erro não tem o VideoID. De fato, não daria. Então, vamos por hora só ignorar esse cara mesmo.

**[07:38]** Não vai fazer muita diferença aqui pra gente. Mas, depois a gente pode vir e corrigir a assinatura. Então, vamos colocar aqui. Error. Vamos criar um log estruturado. Então, Message. Video.Listener.Ecom. Status.Error. E aí, a gente até pode passar o payload. Que é basicamente o Message. Aqui é a mesma coisa. Ecom.Status.Unknown.

**[08:30]** Ok, a gente já encheu desse cara então. E aqui a gente vai colocar Status.Completed. Perfeito. Bom, simples assim que a gente faz a parte de... Cadê? VerificationTest. A parte de Listener do RabbitMQ. E aí, na próxima aula, eu vou ensinar vocês a como fazer um teste deste Listener aqui do RabbitMQ. Um teste bem bacana. Um teste integrado pra garantir que a gente vai estar enviando corretamente e recebendo de maneira integrada. NoSearchBeamDefinition.

**[09:16]** UpdateMediaStatusUseCase. Interessante. Então, vamos aproveitar pra... Na verdade, na próxima aula a gente faz isso. A gente volta a fazer a configuração dos nossos queridos use cases de vídeo e de update. Então, é isso. Vejo vocês na próxima aula.

---

← [Testes de serialização das models do listener de encoder result](../m28-listener-do-encoder-de-video/f330-m28-a03-testes-de-serializacao-das-models-do-listener-de.md) · [Configuração dos usecases de video media](../m28-listener-do-encoder-de-video/f330-m28-a05-configuracao-dos-usecases-de-video-media.md) →
