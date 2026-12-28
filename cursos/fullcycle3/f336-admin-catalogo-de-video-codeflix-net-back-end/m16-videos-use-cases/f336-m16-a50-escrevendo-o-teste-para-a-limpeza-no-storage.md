---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 50
titulo: "Escrevendo o teste para a limpeza no storage referente aos videos"
duracao: "16:31"
status: transcrita
conteudo_id: 10080
video_id: "bc86a741-1dd6-4e77-92c2-33032c338436"
temas: []
---

# Escrevendo o teste para a limpeza no storage referente aos videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o CreateVideo recebendo o trailer](../m16-videos-use-cases/f336-m16-a49-implementando-o-createvideo-recebendo-o-trailer.md) · [Implementando a limpeza do storage de videos no use case CreateVideo](../m16-videos-use-cases/f336-m16-a51-implementando-a-limpeza-do-storage-de-videos-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e bem-vindas a mais uma aula. Na última aula, a gente fez aqui o nosso teste com o trailer também. Está tudo certinho, você vai ver aqui no teste, tudo passando bonitinho. Agora, a gente vai partir para fazer tanto o teste quanto a implementação, referente aos... se eu mandar um vídeo e, por acaso, der algum erro, eu quero que ele volte, limpando o vídeo. Então, vamos voltar lá no nosso teste. Create Video Test, beleza. Aqui eu tenho alguns testes, né? Exception, no caso do upload, né? Os casos de erro no upload. Esse aqui, Trailer Exception and Rollback Upload Error Cases.

**[00:49]** Isso aqui, ele vai dar o rollback, né? Eu tenho um rollback para cada. Vamos ver aqui esse rollback. Deixa eu ver aqui os testes que a gente já tem. É esse cara aqui mesmo, né? Então, boa! Eu retornei ele a Thumb, né? O Banner, a Thumb e a Thumbhouse. E a Thumbhouse, boa, né? Retornei eles. Ah, tá! No último upload, aqui vai dar o loop.

**[01:34]** Porém, vamos pensar, né? Vamos fazer o teste somente dos vídeos mesmo, por enquanto. Eu vou subir um vídeo, né? E aí, não vou fazer com que ele dê algum erro. E aí, eu verifico se ele arrancou o outro vídeo. Vamos fazer isso primeiro. Vou pegar esse cara aqui mesmo, de exemplo. Pode ser? Throw, Accept and Rollback Upload in Error Case. É, mas aqui acho que vou usar esse teste que a gente já tem mesmo. Porque ele já descreve todos, né? Rollback Upload in Error Case.

**[02:20]** Então, bom, se o último der erro, ele volta limpando tudo. Então, o último aqui, a gente vai alterar um pouquinho esse teste, né? Porque o último aqui, na verdade, vai ser... Vamos voltar lá no nosso case e ver qual vai ser o último upload. Primeiro, eu faço o upload das imagens, depois o vídeo. E o último vídeo é o trailer. Então, é no trailer que eu vou dar um erro, né? Vamos voltar nos nossos testes. Isso, ok. Rollback Upload in Error Case. Eu tenho dois meses desse. Throw, Accept and Upload in Error. Throw, Accept and Rollback. Vou pôr esse cara aqui de novo. Throw, Accept and Rollback in Error Case.

**[03:07]** Aqui eu vou pôr Image in... Images in Error Case. Image Upload, na verdade. Image Upload in Error Case. E aqui a gente vai fazer um só focado em mídia. Vamos fazer diferente, então. And Rollback Upload in... Mídia Upload in Error Case. Ok? Então, bom. Na verdade, eu vou pôr em Commit Error Case. Commit Error Case. Aqui a gente vai subir os dois vídeos. Eles vão dar o upload com sucesso. E na hora do commit que eu vou jogar o erro aqui. A gente vai fazer um pouco diferente do de cima, mas é um teste complementar também ao de cima.

**[03:54]** Então, Throw, Accept and Rollback in Mídia Upload, Commit Error Case. Verdade? And Rollback... Mídias. And Rollback. And Rollback, Mídia Upload in Commit Error Case. Beleza, né? Porque, na verdade, vai dar Rollback no Mídia Upload, né? No erro de commit, não no erro de upload. Ok? Bom, então vamos lá. Criei aqui um Storage. Criei o Storage Mock. A Storage Service aqui. Quando for subir algo que tenha... Na verdade...

**[04:40]** And if... Aqui a gente pode pôr Mídia. And if Mídia. Ok. E aqui... And if... Data. Aqui na verdade vai ser em P4. Ok. Aí vai retornar aqui. Na verdade, eu vou acabar gerando aqui, né? Vou criar uma expected. Vamos criar aqui. var expected Na verdade, eu assim preciso gerar uma expected, né?

**[05:27]** Eu posso... O input vai vir com... Na verdade, vai vir com File Stream, né? E aí, eu vou... Eu que vou criar o nome, né? Lá dentro, usando o meu... Storage Name Service. Então, vai ser var, né? Mídia... Mídia Name To Save. Vai ser igual pegar o nosso Service. Na verdade, é o Storage Service. Storage Name... É Storage File Name. Ponto. Create. E aqui...

**[06:13]** Vamos pensar. Eu vou, na verdade, já criar o input. Acho que o input está aqui para baixo. Acho que eu já vou precisar criar ele. O input. A gente vai fazer um CreateValidInputWithAllVideos WithAllMidias Aqui a gente já tem. WithAllMidias Então, vamos lá nele. A gente vai criar ele, né? GenerateMethod Ok. Esse cara... Ele vai ser um internal mesmo. Aqui, em vez de obvious, vai ser um CreateValidInput A gente pode até copiar esse cara aqui. Peguei.

**[07:01]** Isso. Então, o que a gente vai criar aqui? Até aqui tudo certo. Aqui, o que ele está dando no mesmo? É no... Categoria de IDs. Beleza. Os IDs aqui, ok. Não preciso por enquanto. Aqui também. Não preciso desse cara. Nem desse cara. Nem desse cara, por enquanto. E aqui vai ser a nossa mídia. E aqui eu preciso sim. GetValidMediaFileInput Aqui também. GetValidMediaFileInput Beleza. Vai um input válido para os dois aqui, né? E aí, boa.

**[07:47]** Vamos voltar lá no nosso teste. Teste, teste, teste. Beleza. Aqui eu só vou inverter esse input. Eu vou ter que passar ele lá para cima. Cadê o input aqui? Ah, já está lá em cima. Mas com todas as mídias, ok. Então, ele veio com as duas mídias, né? E aqui, então, o MediaToSaveFileName vai ser a primeira a receber o ID. É, porém, a gente não tem o ID, né? Então, a gente vai remover a parte do ID. Vamos pensar aqui. A gente vai remover ali a parte do ID. Na verdade, é só o final que eu preciso realmente acertar. Então, aqui eu já tenho a extension, né, e também o propertyName. Então, eu posso fazer o seguinte.

**[08:37]** Eu venho aqui nesse cara e eu até crio ele. Eu poderia criar sem o ID também, né? Vou criar sem o ID, então. Na verdade, eu vou acabar criando aqui na mão mesmo. Vamos lá. Se algo mudar depois, a gente altera, né, o nome aqui. Mas por quê? Eu sei que no final, ele vai pôr o ID e ele vai pôr o name, né? Então, aqui, vai ser nameOf é só corrigir a propriedade interna. Então, vamos já colocar aqui direto media, vai ser media mesmo, ponto, e aí aqui, né, o nosso input, ponto, media, ponto, extension.

**[09:25]** Mas esse cara a gente tem que colocar aqui mesmo. Então, vamos já colocar aqui. Media, input, media, extension. Então, eu passando o nosso media aqui, aqui eu posso dar um exclamação, que eu sei que vai ter, eu estou passando aqui no teste. Extension, qualquer stream, qualquer cancellation token, ele vai retornar, aqui ele vai retornar só um .jpg, a gente vai criar um cara novo aqui. Atualmente a gente vai precisar desse nome, né? Apesar que aqui a gente nem colocou o nome, vamos ver só como que a gente testou.

**[10:13]** Ah, é que ele vai dar o wait e vai dar o rollback, né? Mas aqui a gente acabou colocando sim. Mas eu vou criar aqui, então, var, né, storage, history, media, path. E aí eu vou gerar esse cara, random mesmo, vai ser a nossa picture. get valid media, get valid media path, melhor, storage media path. Ok.

**[10:59]** E aí no caso desse outro carinha aqui que é o trailer, que vai ser trailer, e aí a extensão que vier. Input, ponto, na verdade, trailer, ponto extension. E aqui eu posso dar certeza que ele vai vir com qualquer stream, com qualquer extension, ele vai retornar também, o nosso a gente vai criar aqui storage, trailer, path. Storage, trailer, path. Só dar uma corrigidinha aqui, o path maiúsculo, beleza. Aqui também, path maiúsculo, belezinha.

**[11:45]** Storage, trailer, path, aí o trailer ali, beleza, vai retornar aqui. Storage, trailer, path. Bom. E aí, aqui se vier o thumbhalf, ele quebra, mas não vai quebrar, então é isso que a gente quer aqui. A gente vai pegar a unit of work aqui, e vai acabar criando o mock dele, esse cara já não vai ser, não vai ser aqui, vai ser, na verdade a gente vai criar ele aqui também. var unitOfWorkMock igual a new mock e unitOfWork, ok. Vamos só fazer aqui, ele agora retorna o meu, então o nosso unitOfWorkMock.

**[12:37]** setup eu pego o setup do commit. x.commit esse cara vai receber só um id.xn qualquer cancellation token qualquer cancellation token que ele receber, ele vai dar um exception, então eu venho aqui e dou processing e aí o new exception aqui something went wrong with the commit something went wrong with the commit beleza e boa, e aí aqui então passa o nosso unitOfWorkMock unitOfWorkMock.obj show, até aqui unitOfWorkMock.obj ok, eu vou ter uma action vou chamar a action, eu espero que ela opa, something something went wrong with the commit a mensagem fez parece mesmo something went wrong with the commit, ok aí depois estou ali no service mock, vou dar um verify e vou verificar se ele chamou delete, só que agora ele chamou delete com as nossas duas mídias, né aqui eu posso fazer dar aquela simplificada eu tenho os dois aqui, eu posso criar uma lista, né new list

**[14:17]** stream e aí eu tenho um storage media path e um storage preview path show opa na verdade, né var storagePathList então aqui, storagePathList.contents aqui, path storagePathList.contents e aí eu passo a escala path ok transaction token times exactly two eu espero que ele se chame duas vezes porque vai dar o erro duas vezes só que eu espero que no total ele tenha chamado só duas vezes então eu vou vir aqui na omit is n e eu espero que ele tenha chamado só duas vezes porque eu só passei esses dois itens não tem mais o que ele chamar então, beleza, vamos rodar esse teste ver se ele está pulando a acho que eu mexi no outro também, né mas vamos rodar os dois e ver se está tudo certo opa algo ah, tá não mudei o nome, né e aqui também acho que eu estou esquecendo que tem algo ah, não, coloquei sim perfeito, vamos rodar o teste então e ver

**[15:57]** o teste foi um pouquinho demorado de escrever, né então na próxima aula a gente parte para de fato implementar implementar essa limpeza no storage para ela não ficar tão grande boa, né, então o track set and rollback media deu erro aqui por que ele está falando? ele está falando que esperava que tivesse sido chamado duas vezes e foi chamado zero vezes, por que? porque a gente não implementou, então realmente não vai chamar o clear para as mídias, e é o que a gente vai testar aí na próxima aula, beleza, na verdade a gente vai implementar na próxima aula, o teste já está feito aqui e perfeito, muito obrigado por estar comigo mais uma aula e até a próxima, abração, valeu

---

← [Implementando o CreateVideo recebendo o trailer](../m16-videos-use-cases/f336-m16-a49-implementando-o-createvideo-recebendo-o-trailer.md) · [Implementando a limpeza do storage de videos no use case CreateVideo](../m16-videos-use-cases/f336-m16-a51-implementando-a-limpeza-do-storage-de-videos-no.md) →
