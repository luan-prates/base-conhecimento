---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Listener do encoder de video"
aula: 3
titulo: "Testes de serialização das models do listener de encoder result"
duracao: "13:25"
status: transcrita
conteudo_id: 10209
video_id: "4cb62d6f-32c9-43ad-91fe-670eddea6a8c"
temas: []
---

# Testes de serialização das models do listener de encoder result

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Listener do encoder de video](f330-m28-listener-do-encoder-de-video.md)

← [Criandos as models do listener de encoder result](../m28-listener-do-encoder-de-video/f330-m28-a02-criandos-as-models-do-listener-de-encoder-result.md) · [Criando o amqp listener de encoder de video](../m28-listener-do-encoder-de-video/f330-m28-a04-criando-o-amqp-listener-de-encoder-de-video.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, como eu comentei, a gente vai fazer os testes de serialização e deserialização do nosso model. Então, vamos abrir a parte de Infrastructure, dentro do módulo de Infrastructure, dentro do package de Infrastructure, dentro de vídeo. E a gente vai criar aqui um package novo chamado Models. E aqui, a gente vai autoinsertar um Java Class VideoEncoderResultTest. Esse cara, a gente vai usar o JacksonTest, que a gente já conhece. Vamos injetar aqui um JacksonTester de VideoEncoderResult.

**[00:48]** Então, JSON. Autolighted. E aí, public void TestUnmartialSuccessResult. E aí, aqui, um testezinho. E como a gente já conhece de prática. Então, GivenFinalVarExpectedId="id-utils.id", FinalVarExpectedOutputBucket. Vou colocar qualquer coisa aqui.

**[01:33]** CodeEducationTest. FinalVarExpectedStatus="completed", FinalVarExpectedEncoderResult="nfolder". FinalVarExpectedResourceId="id-utils.id", FinalVarExpectedFilePath="n.mp4".

**[02:25]** Beleza. O N, e antes do N, a gente precisa criar o nosso JSON. Vou criar aqui um JSON. Pegou corretamente, agora sim. Vamos criar aqui o nosso JSON bonitão. Id="%s", OutputBucketPath="%s", Status="%s", Vídeo="%s", Ele é um JSON.

**[03:27]** Propriedade dele aqui vai ter EncodedVideoFolder, String com %s. Agora aqui, ResourceId, String com %s. E por último, o FilePath, que é uma String com %s também. E a gente vai usar o formato daqui e passar, então, ExpectedId, ExpectedOutputBucket, ExpectedStatus, ExpectedEncodedVideoFolder, ExpectedResourceId e ExpectedFilePath.

**[04:18]** E a gente pode quebrar uma linha aqui. E beleza. O N, dis.json.parse, E aí tem que colocar aqui, Trolls, IOException, FinalVar, ActualResult. E a gente vai simplesmente, do AssertJ agora, AssertDat, IsInstanceOfVideoEncodedCompleted, E aí vamos começar a verificar as propriedades.

**[05:13]** Então, .hasFieldOrPropertyWithValue, Id, ExpectedId, HasFieldOrPropertyWithValue, OutputBucket, que é a propriedade. ExpectedOutputBucket, HasFieldOrPropertyWithValue, Video, NewVideoMetadata, E aí é basicamente, ExpectedEncoded, ExpectedResourceId, ExpectedFilePath. E aí, vamos copiar isso aqui. FinalVar, ExpectedMetadata, igual a isso aqui.

**[06:03]** E a gente usa ele aqui, né, pra ficar bonito e bem feito. Vamos executar o nosso teste. E a gente, já na sequência, também vamos fazendo o de erro, né. Vou copiar aqui, ó. Vou colar aqui embaixo. TestUnmartialErrorResult, ó, o do success funcionou. ErrorResult, o erro é mais simples, né. Então, o status aqui é Error, a gente precisa do... Vamos mudar isso aqui, ó, pra Message, dois pontos, ResourceNotFound, vamos precisar do ResourceId também, deixa eu mover pra cá.

**[06:53]** E esse aqui não precisa, e o FilePath precisa também. O resto não precisa. O JSON é basicamente status, né, então status já tá lá embaixo. Esse aqui também, vamos mover o status pra cima, só pra ficar claro. Status, Error, Message, e o Message tem só o ResourceId e o FilePath. Então, o primeiro deles, Status, ResourceId, FilePath e ExpectedMessage. Perfeito.

**[07:39]** VideoEncodedError, e aí ele vai ter Error com ExpectedMessage e Message equivalente a NewVideoMessage aqui que tem o ExpectedResourceId e o ExpectedFilePath. E aí, assim como a gente fez no outro, vamos colocar aqui, ó, esse cara para um FileVarExpectedVideoMessage igual a isso aqui, que a gente usa aqui embaixo. Ctrl-Alt-O, Ctrl-Alt-L.

**[08:28]** Então, identamos, otimizamos o import e identamos com sucesso. Vamos rodar aqui, vamos rodar o testezinho. Perfeito. Ele também passou com sucesso. Vamos fazer aqui também, ó, vamos aproveitar que a gente tá no embalo. Vamos fazer o inverso também, pra ver se ele tá funcionando, que é basicamente o teste MartialSuccessResult. Ou, na verdade, a gente nem precisa do... não, vamos fazer também aqui, vai. Esse aqui é o nosso JSON, então, ao invés de ser Parse, agora é Read, na verdade, Write.

**[09:28]** Perfeito. E aí, a gente não vai ter um JSON, a gente vai ter um NewVideoEncodedCompleted, que é expectedReg, expectedOutputBucket, expectedMetadata. Opa! FinalVar Aresult, vamos identar. A gente passa o Aresult pra cá, e espera um JSONContent, que a gente vai verificar aqui, ó. HasJSONPFValue, deixa eu ver como a gente estava usando nos outros lugares, é a mesma coisa, exato.

**[10:25]** Então, ID, HasJSONPFValue, OutputBucket, Vamos, aqui, status, expectedStatus, mais um, Video.Encoded, expectedEncoded, expectedResourceID, e o filePath, expectedFilePath.

**[11:10]** Perfeito. E aí, isso aqui, a gente fala que não está usando mais. Vou dar esse testezinho. Então, aqui é o teste reverso, a gente vai pegar o VideoEncodedCompleted e serializar ele. Passou corretamente. E aí, vamos fazer a mesma coisa aqui, ó, copiar esse cara. Não, na verdade, a gente pode copiar esse cara aqui mesmo, trazer pra cá. Error. E aí, o que a gente tem aqui? Vamos trazer esses caras pra cá.

**[11:59]** VideoEncodedError. O error é Message, e o error, então, cadê o Message? O Message a gente vai precisar também. Message, expected. A outra, Message. Beleza, e o result, ok. E a gente vai esperar, basicamente, o status. O status já tem ali embaixo, então, deixa eu tirar isso daqui. Status, Message, o Message tem basicamente aqueles dois ali debaixo, e a gente tem o error aqui, que é o expectedMessage.

**[12:51]** E aí, aqui, ao invés de ser vídeo, é Message, que é a mensagem enviada com resource. Vamos executar. E, perfeito, também passou. Então, testes finalizados, de tanto o Marshall quanto o Marshall do nosso VideoEncoderResult. O que significa que o polimorfismo funcionou, que é uma beleza. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criandos as models do listener de encoder result](../m28-listener-do-encoder-de-video/f330-m28-a02-criandos-as-models-do-listener-de-encoder-result.md) · [Criando o amqp listener de encoder de video](../m28-listener-do-encoder-de-video/f330-m28-a04-criando-o-amqp-listener-de-encoder-de-video.md) →
