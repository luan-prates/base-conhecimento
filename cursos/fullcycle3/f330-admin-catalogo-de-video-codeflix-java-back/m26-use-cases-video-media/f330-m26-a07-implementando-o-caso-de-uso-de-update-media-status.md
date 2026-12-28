---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases video media"
aula: 7
titulo: "Implementando o caso de uso de update media status"
duracao: "20:10"
status: transcrita
conteudo_id: 10045
video_id: "d751ad38-8916-439f-9699-c3bf95367513"
temas: []
---

# Implementando o caso de uso de update media status

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases video media](f330-m26-use-cases-video-media.md)

← [Testes unitários do caso de uso de update media status](../m26-use-cases-video-media/f330-m26-a06-testes-unitarios-do-caso-de-uso-de-update-media.md) · [Limpando storage no caso de uso delete video](../m26-use-cases-video-media/f330-m26-a08-limpando-storage-no-caso-de-uso-delete-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar de fato o nosso caso de uso de UpdateMedia, que até então ele não existia. Então bora lá, vamos lá em cima, deixa eu fechar isso aqui, vamos aqui em cima criar um novo pacote, que é o do Update, e aí esse cara a gente já vai criar um comando que é o UpdateMediaStatusCommand, esse cara dá um record class, que recebe aqui então o MediaStatus, ele recebe um String VideoID, um String ResourceID, um String FolderLocation e um String FileName, FolderLocation, public static UpdateMediaStatusCommand, o if, e aí aqui a gente basicamente recebe esses caras aqui, beleza, então return new UpdateStatusCommand

**[01:41]** Status VideoID ResourceID Folder FileName, foi de bola, então o nosso comando tá criado. Agora, vamos criar o nosso caso de uso, então o UpdateMediaStatusUseCase, esse nosso caso de uso, então abstrato, ele vai estender de UnityUseCase, ou seja, ele é um caso de uso que não retorna nada, ele é um caso de uso que só tem um comando. Agora, aqui na implementação, default, a gente fala que estende desse cara aqui, foi de bola, e como será a implementação do nosso querido DitoGudo, então vamos lá, PrivateFinalVideoGator, vamos começar com as implementações aqui, Objects.RequiresNonNull, beleza, e além disso, UpdateMediaStatus, beleza, UpdateMediaStatus aqui, beleza, agora a gente pode partir direto para o que importa aqui então, vamos lá, vamos começar com o nosso ResourceID, FinalVar Folder igual a Acommand.Folder e FinalVar FileName igual a Acommand.FileName, beleza, agora, Gis.VideoGator e .FindByID,

**[04:08]** e o nosso famoso NotFoundException, NotFound passando o ID do nosso vídeo aqui, vamos criar este método, ele retorna um NotFoundException, e é simplesmente NotFoundException.WithVideo.class e .FindByID aqui, beleza, então estamos retornando aqui o nosso querido NotFound, FinalVar e vídeo, com o vídeo em mãos, a gente pode partir para o que importa, partir para a parte da atualização, então primeiro a gente vai fazer o seguinte, vamos concatenar o nosso querido Folder ao nosso querido FileName, a gente pode fazer desta forma ou podemos fazer desta forma aqui que também fica bem bacana, FinalVar EncodedPath, igual aqui, EncodedPath aqui, beleza, agora, a gente vai precisar verificar, vamos criar o método helper aqui, if matches aVideo.getVideo.else

**[06:07]** no, e aí com o A Resource ID aqui, ou seja, se der match no Resource ID que está vindo com o que a gente tem para vídeo, a gente vai fazer alguma coisa, se não, a gente vai ver se dá match, ou else if, com o GetTrailer, se der match com o GetTrailer também faremos alguma coisa, se não, não faremos nada, porque ele não deu match com nada, o matches é um FinalStringId e FinalAudioVideoMedia aqui, então, ID, Amedia, if Amedia, igual, igual a nulo, return false, do contrário, a gente vai retornar Amedia.id.equals, ignore case, an ID, e na verdade é equals direto, e aqui só para ficar no padrãozinho, então, beleza, se for nulo, é falso, se não, compara o ID, se for true, ele vai entrar no matches, e aí, ao entrar no matches, é basicamente, diz .videogate, .update, e vídeo, ponto, ponto, vídeo, completed, e aí, encoded path.

**[08:04]** do contrário, a gente vai passar o trailerCompleted, e o encodePath, o de bola, e claro, é interessante a gente verificar se o status que está vindo aqui, por exemplo, esse status, é de fato um completed, porque se não for um completed, ele pode ser, por exemplo, Processing, aí a gente não vai setar informação alguma, então, a gente tem que também fazer essa verificação aqui.

**[08:52]** Então, vamos lá, switch.keyCommand.status, case.pending, a gente não vai fazer nada, então, case.pending, vamos fazer nada, case.processing, vídeoProcessing, beleza, e por último, é o completedVideoCompleted, e aí, aqui, vamos andar aqui só para Processing, e passar aqui, o videoMediaType.video, e aqui, completed, é a mesma coisa, beleza, e aí, por último, a gente vai simplesmente chamar o update aqui no vídeo.

**[10:12]** A mesma coisa, a gente vai fazer lá, só que a gente vai, vamos extrair, deixa eu ver como é que faz aqui, vamos extrair isso aqui para um método de reutilizar. Um, era Ctrl, Alt, M, ué, tinha apertado, não estava funcionando, então, updateVideo, beleza, então, ele está recebendo aqui o comando, só para poder passar o status, mas na verdade não precisa, a gente vai receber aqui o status direto, e aí, aqui, a gente vai passar aqui direto, finalAVideo, e finalEncodingPath, beleza, e aí, faltou também aqui, o type, então, esse é o mais importante, finalVideoMediaType.

**[11:19]** E aí, type aqui, e aqui, a gente vai passar, o type é vídeo, e a gente pode fazer o import estático aqui, o comando, status, o vídeo, e o encodedPath aqui, é a mesma coisa, mas a gente vai fazer para o trailer. Beleza, agora a gente precisa fazer isso aqui, né, então, vamos criar estes métodos, criar o método processing dentro de vídeo, final, e aqui a gente vai fazer a mesma coisa, então, getVideo == type, setVideo, getVideo.ifPresent, então, media, então, a gente vai usar aqui o setVideoMedia.processing, ou seja, a gente vai criar este método aqui também dentro do nosso querido áudio e vídeo,

**[13:12]** que é basicamente, retornar uma cópia deste nosso cara, passando todos os parâmetros, mas mudando apenas o status, né, então, id, cadê, qual é o outro? checksum, name, raw, encoded, status, então, checksum, name, raw, encoded, e o status, que é o processing, beleza, vamos voltar lá para o vídeo, então, a gente já fez este cara, else if videoMediaType.trailer == aType, e aí é basicamente a mesma coisa, mas getTrailer, e aqui setTrailer, show de bola.

**[14:21]** E aí agora, vamos fazer a mesma coisa para o completed, que é muito parecido no caso, aqui a gente também pode fazer um return de disso, final, e final, a gente vai precisar deste cara aqui também, então, quando for vídeo, a diferença é que a gente vai chamar o completed, e passando encoded path, e é aqui a mesma coisa, passando completed, e a gente vai criar este cara aqui, que é a cópia, opa, que é a cópia deles, aqui para completed, e passando o encoded location, show de bola.

**[15:33]** Um ponto importante, que vale ressaltar aqui, é o seguinte, é importante, como a gente só tem dois caras, o vídeo e o trailer, não tem problema algum a gente fazer desta forma, mas, conforme for aumentando estes caras, é interessante a gente explorar algum outro pattern, como por exemplo, de repente um visitor da vida, para fazer esta atualização de uma maneira mais inteligente, assim que a gente tem aqui, toda vez que tem uma alteração, a gente precisa aqui vir e mexer nossos ifs e else ifs, assim por diante, então este cara pode ser algo mais inteligente deste ponto, mas, a título aqui do nosso simples exemplo, este cara funciona muito bem.

**[16:26]** Agora vamos voltar lá para o teste, vamos ver aqui o que está quebrando, updateMediaStatusCommand, updateMediaStatusCommand, updateMediaStatusCommand, perfeito, vamos executar aqui todos os testes agora, para ver se todos estão passando corretamente. Excelente, todos estão passando corretamente, seria interessante também, a gente aproveitar estes dois aqui de cima, para fazer o teste do Processing, já que a gente também fez.

**[17:12]** Given command for video when is valid for processing, expected filename, este cara vai estar nulo. Nulo, e aqui nulo. Estou supondo que este cara vai estar nulo, mas pode não estar. Set video when is valid for processing, expected status, quando vier este cara, a gente espere que este cara vai estar nulo.

**[18:09]** A sorte é nulo, e o status vai estar igual ao que a gente colocou lá em cima. A gente só tem que ver, porque como aqui está nulo, então muito provavelmente lá no nosso caso de uso, a gente vai dar um NullPointer. Aqui, perfeito. Expected Null, but was vazio. In assert true, actual video, ponto is blank. Perfeito, e aí a mesma coisa a gente vai fazer para este cara aqui.

**[19:10]** Que é basicamente, given the command for thread when is valid for processing, string, string, null, aqui é nulo também. E aí a diferença aqui, assert true, e este cara é is blank. Vamos rodar todos os testes agora da nossa classe. Esperar que tudo passe com sucesso, e é isso, terminamos mais um caso de uso, excelente, passou com sucesso.

**[20:00]** Terminamos mais um caso de uso, eu espero que vocês tenham gostado, e vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de update media status](../m26-use-cases-video-media/f330-m26-a06-testes-unitarios-do-caso-de-uso-de-update-media.md) · [Limpando storage no caso de uso delete video](../m26-use-cases-video-media/f330-m26-a08-limpando-storage-no-caso-de-uso-delete-video.md) →
