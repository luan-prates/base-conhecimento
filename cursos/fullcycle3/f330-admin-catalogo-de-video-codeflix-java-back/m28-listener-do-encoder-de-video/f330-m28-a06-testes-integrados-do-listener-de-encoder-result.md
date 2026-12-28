---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Listener do encoder de video"
aula: 6
titulo: "Testes integrados do listener de encoder result"
duracao: "14:38"
status: transcrita
conteudo_id: 10212
video_id: "6ef78233-3868-41af-8564-75e414f3a754"
temas: []
---

# Testes integrados do listener de encoder result

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Listener do encoder de video](f330-m28-listener-do-encoder-de-video.md)

← [Configuração dos usecases de video media](../m28-listener-do-encoder-de-video/f330-m28-a05-configuracao-dos-usecases-de-video-media.md) · [Criando controller de video](../m29-api-de-video/f330-m29-a01-criando-controller-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na hora de hoje a gente vai fazer os testes integrados do RabbitListener que a gente acabou de criar. Então, bora lá. Vamos, deixa eu colapsar isso aqui, vamos do zero, infrastructure, search, testes, infrastructure, aqui a gente vai inserir um novo pacote chamado amqp, e a gente vai inserir uma nova classe chamada VideoEncoderListenerTest. Esse cara ele recebe a amqp-test e a gente vai começar aqui. Então, vamos precisar do test-rabbit-template, então, rabbit-template, auto-edit, vamos precisar do update-mid-status, que é o use-case, só que esse cara a gente pode usar o arroba mockbin mesmo, porque a gente não precisa da implementação de fato, a gente só precisa dele mockado. A gente deve também trazer aqui o rabbit-listener-hardness, que a gente já viu esse cara, auto-edit, e por último, a gente vai precisar da fila, basicamente, que é o kiwi-properties, auto-edit e video-encoded-kiwi. Perfeito. Vamos lá para o nosso primeiro

**[01:45]** teste, a gente vai fazer um teste com erro e vamos fazer um teste com sucesso. Vamos começar o teste de erro aqui, então, givenErrorResult, when, false, listener, should, truth, test, given, when, ten. Então, given, vamos instanciar aqui video-encoded-error, vamos instanciar agora aqui um new video-message e uma mensagem de erro, então, video-not-found, e aqui a gente pode passar 1, 2, 3, e abc, é indiferente. FinalBar, expectedError, showDeBola, expectedError.

**[03:04]** Legal, agora a gente vai converter esse cara para uma string, então, expectedError para string. Beleza, e agora a gente vai ver para o then, ou melhor, antes do when, então isso, when, dis.ravageTemplate.convertAndSend, a gente vai passar aqui basicamente kiwi-properties.getKiwi e expectedMessage, e aí no then, partners.getNextInvocationData, a gente precisa do video-encoder-listener.listenerID e um timeoutSeconds, a mesma coisa que a gente já fez lá, então, invocationData, invocationData, beleza, esse cara lança interruptedException, beleza, agora da mesma forma que a gente fez lá, então, assertions, assertNotTrue, invocationData.getArguments,

**[04:45]** invocationData.getArguments.0, finalBar, actualMessage, igual, fazer um cache para a string do argumento, e assertions.assertEqualsExpectedMessage igual, actualMessage, vamos rodar esse nosso teste, ou melhor, vou pausar, a gente roda com o modo debug, vou mostrar para vocês caindo aqui, e enquanto está rodando, a gente já pode fazer o do sucesso, vou copiar esse carinha, não, na verdade nem vou copiar, vamos para o do zero, então, public void, opa, o que ele está falando aqui, assertNull, acho que é porque eu passei a kiwi ao invés, é, então, deixa eu ver, convergingSendKiwi, expectedNotNull, tá, a gente já vê isso, enquanto isso vamos preparar o do sucesso, givenCompletedResult, when calls isTenor, should, call, useCase,

**[06:32]** test, given, when, then, o given, ele tem todos aqueles atributos, então vamos lá no video encoder, resultTest, e vamos copiar isso aqui que a gente vai usar, fazer bom uso disso, perfeito, agora a gente vai no newVideoEncodedCompleted, expectedId, expectedOutput, newEmailArray, expectedMetadata, finalVar, aResult, vamos usar o moquito aqui, então, moquito do nothing, when updateMediaUseCase, execute, passando um moquito, deixa eu fazer o import estático aqui, moquito.n, perfeito, e agora a gente basicamente, finalVar expectedMessage, é igual a json.writeValueAsString, então essa é a mensagem que depois a gente vai comparar que chegou, e agora no end, a mesma coisa, dis.RabbitTemplate.convertAndSend, kiwiProperties.getKiwi, e a gente vai colocar aqui o expectedMessage,

**[08:36]** ou seja, a gente vai mandar essa string para cair no nosso lister, no then, a mesma coisa aqui em cima, então deixa eu copiar essa partezinha aqui, invocationData, beleza, então basicamente pega o invocation, verifica que não está nulo, pega a string e compara com o que chegou lá, e além disso, vamos usar o nosso queridinho argumentMatcher, actualCommand, melhor, cmdCapture, porque daí a gente vai precisar do verify, o updateMediaStatus, por padrão ele já é times1, execute, cmd.capture, e aí agora, cmd.capture.getValue, finalVar, actualCommand, e aí sim a gente começa a fazer os assertions, equals expectedId, igual actualCommand.videoId, statusResourceId, folderFileName,

**[10:19]** então status igual a expectedStatus, mediaStatus, vamos usar esse mesmo cara, só que a gente converte ele para mediaStatus.completed, expectedStatus, videoResourceId, folderFileName, então videoResourceId, expectedResourceId, folderExpectedFolder, e filenameExpectedFilePath, então filenameExpectedFilePath, beleza, vamos executar esse teste para ver se vai, mas acho que está com um problema justamente no bind desse cara aqui, do query para o nosso listener que está videoEncodedQuery, deixa eu fechar esse cara aqui que a gente vai precisar dele, fechar esse cara que a gente vai precisar dele, deixa eu ver, é a mesma coisa, ele passou nulo, vamos corrigir esse cara aqui, vamos verificar se é isso mesmo, mas acho que está certo, query, ok, ele vem do encoded, lá no nosso listener está encoded, então está correto, mesmo ele sendo routingKey aqui, tem que ser routingKey,

**[12:08]** deixa eu passar o nome para dar match com o que a gente declarou aqui, o que será que pode estar com problema, vamos verificar aqui, como no testRabbitTemplate, ele aqui pega os possíveis listeners e chama esse invoke, vamos pôr um breakpoint aqui para ver quais os listeners que ele está enxergando, para a gente ver se tem algum outro que está atrapalhando o nosso teste, às vezes pode acontecer isso, porque senão ele deveria cair lá, bom beleza, ele caiu aqui no listener, vamos ver quem que é esse listener, handlerAdapter e void mainInfrastructureMainDummy, opa, acho que a gente esqueceu aqui, ah, esquecemos esse carinha aqui, perfeito, então era isso que estava verificando, vamos rodar agora de novo com o debug, para ver se vai cair no listener correto, acho que como estava com dois listeners, ele estava caindo naquele primeiro em vez do correto, listenerPublicVoidFullCycleInfrastructureMainDummy, ai, agora sim, estava no listener correto, então vou dar F9, olha lá, caiu no nosso listener, continuar, e o result, um erro, então ele vai cair aqui no erro, vai simplesmente logar o erro e vai passar com sucesso,

**[13:48]** e agora no cenário de teste, o completed, vamos executar ele como um teste também, para ver se ele também está passando, e é isso, então, testes integrados feitos com sucesso, olha lá, passou também, olha até o logo aqui, olha o nosso logzinho estruturado, que bacana, bonito e bem feito, excelente, então é isso pessoal, espero que vocês tenham gostado, fizemos aqui um teste bonito do RabbitListener, um teste de maneira integrada, usando o ecossistema do Spring Rabbit, aqui dentro do nosso framework, muito completo, então espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Configuração dos usecases de video media](../m28-listener-do-encoder-de-video/f330-m28-a05-configuracao-dos-usecases-de-video-media.md) · [Criando controller de video](../m29-api-de-video/f330-m29-a01-criando-controller-de-video.md) →
