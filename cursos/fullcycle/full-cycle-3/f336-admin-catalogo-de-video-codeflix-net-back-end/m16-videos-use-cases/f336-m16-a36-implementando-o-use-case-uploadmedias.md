---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 36
titulo: "Implementando o use case UploadMedias"
duracao: "28:03"
status: transcrita
conteudo_id: 9973
video_id: "e22a7d38-ff1c-4741-8c6f-4a325c2dc3f6"
temas: []
---

# Implementando o use case UploadMedias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Escrevendo o primeiro teste do UploadMedias](../m16-videos-use-cases/f336-m16-a35-escrevendo-o-primeiro-teste-do-uploadmedias.md) · [Refactoring do teste do caso feliz do UploadMedias](../m16-videos-use-cases/f336-m16-a37-refactoring-do-teste-do-caso-feliz-do-uploadmedias.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula a gente vai dar para o segmento então, fizemos o teste, bora lá então fazer o nosso use case de fato. Vou puxar aqui. A gente vai seguir igual a gente fez no vídeo, vai ter o use case, vai ter a interface, vai ter o input e o output. Vamos primeiro criar o output. Na verdade o output, se a gente for pensar, a gente nem precisa retornar um output para este case em especifico. Vai ter um output aqui que ele vai ser apenas um. Na verdade a gente nem precisa retornar um output, porque se der certo não precisa retornar nada, só deixa ali que deu certo. Na verdade deixa eu criar de novo aqui.

**[00:47]** UploadMedias. Vamos criar então a classe de input. Vai ser UploadMedias. UploadMedias. Input. Conforme a gente já vem fazendo vai ser um record. Deixa eu tirar este cara daqui. Beleza. Vai ser public. Em vez de class, record. Record. Não preciso aqui destes caras. E aí a gente vai receber alguns caras. A gente vai receber um vídeo, que vai ser o ID. Vídeo. ID. Além disso a gente vai receber também um FileInput. FileInput. Que está aqui no comum.

**[01:32]** Esse cara pode ser um pós-servo. E esse carinha a gente vai receber o vídeo. Vídeo. File. E a gente também vai receber um outro FileInput. File. Input. Que também pode não ver. Que vai ser o TrailerFile. TrailerFile. Então a gente vai ter esses três carinhas a receber. O vídeo, o trailer. Na verdade o ID, o vídeo e o trailer. Beleza. Aqui a gente vai falar com esse cara. Ele vem no Request. Aqui. Request. Só que sem nada.

**[02:17]** É só a hora desse cara. Perfeito então. Eu digo que sem nada, sem Output. Porque não vai ter Output nesse cara. Perfeito. Vamos criar ali o nosso UseCase então. Vai ser o UploadVideos. E UploadVideos. Vai ser uma interface. Aqui promete a gente clicar em Class. Ele pergunta depois. E UploadVideos. Ok. Vai ser uma interface. Que vai herdar do nosso RequestHandle.

**[03:06]** Que vai receber um UploadVideos. Na verdade é UploadVideos. Deixa eu só ver. UploadVideos. Aqui é um UploadVideos. Só aqui que eu errei. Perfeito. E UploadVideos. Perfeito. UploadVideos. E UploadVideos. Input. O que está faltando aqui? Vamos ver. RequestHandle. UploadVideos. Input. Interface is not an interface. Ah. Preciso trazer a interface. Perfeito. UploadVideos está aí.

**[03:52]** Interface. Ok. Agora então vamos implementar esse cara. Vamos criar aqui um novo cara. Que vai ser de fato o UploadVideos class. E aí vai ser o UploadVideos. Esse cara vai ser public também. A gente pode colocar aqui como public. Class UploadVideos. A gente fala que ele vai implementar o I UploadVideos. Ok. Ele já faz para a gente implementar aqui. Bom. Tudo certo até aqui. Vamos apenas então repensar. A gente já sabe aí as três dependências que esse cara vai ter. Que vai ser o private, videoOnly. Vai ser primeiro o key, videoRepository.

**[04:38]** Que vai ser o nosso repository. Vai ser videoRepository mesmo. Outro cara que a gente vai ter. Vamos ver se ele já cria aqui. É. Não. Private, videoOnly. E StorageService. Que vai ser o nosso StorageService. Ok. E o nosso private, videoOnly. E a gente já tem aí o nosso videoRepository, StorageService. E a gente vai ter também o nosso UnitOfWorks. UnitOfWorks que vai ser o UnitOfWorks. Perfeito. Agora vamos criar aqui o construtor com esses carinhas.

**[05:32]** GenerateConstructor. Ok. Com todo mundo. Perfeito. Bom. Ok. Vai criar com esses carinhas todos aqui. Vamos só quebrar para ficar mais fácil ver os atributos. Atributos não. Os parâmetros do construtor. Ok. E aqui a gente já sabe que esse cara vai ser Async. Conforme a gente já planejou ali. Primeira coisa que a gente vai precisar verificar se esse cara existe. Então var video vai ser igual ao nosso repository. Get. E aí eu pego o id. Porém aqui eu preciso de um await. E aqui eu já recebi o cancelation token. Então cancelation token passa para frente.

**[06:18]** E o nosso input. Aqui a gente chama o request, mas vamos usar para o input. Aí eu pego o input aqui. Input. VideoId. Ok. A gente já sabe que a gente não precisa verificar porque vai dar um exception se ele não encontrar o nosso vídeo. Então tudo certo. Na sequência aqui a gente vai verificar se a gente recebeu cada vídeo. Então vai ser igual a gente fez ali da outra vez no createVideo. Vai ser if input. VideoFile is not null. Vamos subir esse cara. Perfeito.

**[07:04]** Se o VideoFile não é null, a gente vai subir ele. E para subir ele a gente vai usar o nosso service. StorageService. Await.StorageService. Upload. E aí eu passo alguns carinhas. Primeiro a gente vai passar o nome do arquivo. FileName. Nesse FileName a gente pode pensar um pouco em como a gente pode criar esse FileName. Vamos usar o create para ver como a gente fez. createVideo. Ok. Aqui a gente criou os nomes aqui com id traço que é o item que a gente vai criar. id traço o item que a gente vai criar e a extensão. id traço é o item que a gente vai criar a extensão.

**[08:02]** Bom, a gente pode subir com com essa estrutura. id traço e aí a extensão. É. Perfeito. Só pensando que a gente pode acabar distraindo essa criação aqui para enfim, para algum lugar. Vamos pensar. Será que a própria entidade de vídeo, mas ele está envolvendo o nome dos arquivos, mas ok. Poderia envolver, mas talvez o nosso próprio servidor. A gente pode ter um cara um cara aqui que consiga lidar com a questão de nomenclatura para subir.

**[08:52]** Ok. Só para a gente não precisar ficar criando a nomenclatura em cada ponto. Seguindo esse traço o banner, traço ThumbHouse. Mas bom, por enquanto a gente vamos seguir aqui. Deixa eu só ver como está a nossa application aqui. Use case. Ok. Exceptions. A gente tem um common aqui. A gente pode criar um cara aqui um cara que seja até mesmo estático para a gente trabalhar com esse cara aqui. Porque a gente pode pegar o ID pega o nome daquele item e a extensão e vai montando os nomes aí.

**[09:44]** A gente não tem perigo de criar nada que fique divergente em um lugar e em outro. Então eu vou vir nesse common que a gente tem aqui. Vou criar um novo cara, uma nova classe. Depois a gente acaba criando um teste com esse cara. Na verdade vamos seguir ainda o TDD. Vamos criar o teste com esse cara primeiro. Vamos lá no teste. Application. Application. Ok. Já tem todos aqui. Vou criar o common. Add. Class. Na verdade.

**[10:30]** O common aqui. Common. E nesse common a gente vai criar um cara que vai ser o nosso filename. Storage filename. Storage. Storage path name. É. Storage path name. Só pra esse cara auxiliar a gente. Storage path name. Esse cara pode ser public mesmo. Na verdade. Aqui é o teste. Storage path name test.

**[11:26]** Storage name. Storage name test. Storage name mesmo. Storage name test. Beleza. E ai nesse cara que eu vou receber? Ele vai ser um cara estático. Static class. E aqui a gente vai ter um fact mesmo. E esse cara também vai estar lá no trait. Vai ser. Application. Storage name. Class. Common.

**[12:12]** Ok. E ai vai ser public. Void. Create. Storage name. For. File. É o que ele vai fazer. Ele vai criar. Ok. Aí aqui eu pego. Create storage name for file. Certo. Ele está assim. Certo. Na verdade eu viajei aqui na estática. Vai ser a classe. Mas vai ser lá a hora que a gente for criar. Ok. Create storage name for file. E ai eu vou puxar ele. Criar um nome aqui. Var name igual. E ai eu vou usar o nosso Storage name.

**[13:00]** Create. E ai ele vai receber alguns carinhas. Primeiro vai ser o id daquela entidade. Vou gerar um id aqui também. Var example id. Igual. Guide.newGuide. Vou colocar aqui também. Var example extension. Vai ser mp4. E o a gente pode colocar também. Vou criar aqui um vídeo. Var vídeo.

**[13:46]** Igual. E aqui eu vou precisar de criar um vídeo de fato. Aqui ele vai acabar não criando. Mas acho que a gente não precisa criar um vídeo. Ok. Com o example id e o example extension a gente já vai conseguir. Então vem aqui no example id e vou colocar o example id. Também o example extension. E no meio a gente teria ali o tipo. Então vai ser o type. E aqui eu vou fazer var string var type. Seria um tipo.

**[14:32]** Mas talvez não seja type. Seria a propriedade. Property name. Vai ser igual por exemplo. Se é um mp4 vamos colocar aqui vídeo. Então aqui vai ser o property name. Vou pegar o id de exemplo. O property name. E um exemplo de extensão. E aí ele vai me gerar um cara que vai ser o name. Should Should. Deixa eu só trazer esse cara. Deixa eu colocar aqui o front assertion. Ok.

**[15:20]** Should be. E é isso que eu espero que esse cara me retorne. Espero que ele me retorne o seguinte. Me retorne o GUI que eu passei. Primeiramente o exemplo GUI. Exemple id traço. E aí aqui eu espero que ele coloque também a property name. Só que em esses small caps aqui. Lower case. Lower. Ponto. A nossa example extension. Example extension. Bom, aqui haveria duas maneiras de a gente seguir.

**[16:06]** A gente poderia seguir. Criar esse padrão. E avisar pra todo mundo. E todos os use cases seguir. Mas acaba dando uma brecha pra em algum lugar ser criado diferente. Pode acabar dando algum problema. E aí acho que vai realmente ficar um pouco melhor. E aí a gente vai trabalhando isso aqui. Conforme a gente for precisando trabalhar melhor, a gente vai trabalhando. Mas boa. Então aqui eu quero criar um storage name. Storage name aqui. Ok. Esse cara nem existe ainda. Storage name create. E aí eu crio aqui. Belezinha. Bom, o teste não vai passar. Não existe ainda. Não posso vir aqui no teste. Vamos ver o teste que eu criei agora. Vai ser o nosso a história de teste.

**[16:56]** Application. Vídeo. Vídeo. Vai ser lá embaixo. Domain. Ah, vai ser no column. Então vai estar aqui pra cima. Column. Perfeito. Se eu venho aqui. Bom, esse cara não vai rodar. Porque não existe. Tem até algo quebrando lá no outro teste, mas vamos resolver isso aqui primeiro. Então, perfeito. Eu vou criar um storage name. Vou vir aqui no column. Deixa eu criar uma nova classe. Vai ser um storage name aqui. Storage name. E por que eu não vou salvar isso lá na nossa entidade no nosso agregado, né?

**[17:42]** Porque esse carinha pode ser usado pra outros caras também, né? Então acaba ficando melhor fazer um cara aqui que a gente vai acabar usando pra outros caras também. Então, aqui, boa. Storage name. Beleza. Vai ser public. Static class. Posso remover esse cara aqui. Então a gente já sabe que vai ter um create aqui. Public. Static. Create. E aí a gente vai receber alguns caras, né? A gente vai receber aqui uma string. Na verdade é um vid, né? Que vai ser o id. A gente vai receber aqui uma string que é o property name. E uma string que é a extensão.

**[18:30]** String. Que vai ser a extension. E aí a gente vai retornar, então, uma string que vai ser o seguinte. Vai ter o id. Class. Property name. E aqui, ponto extension. Opa, esqueci aqui. Avisar que ia retornar uma string, né? Perfeito, então. Uma string, né? Create. Create cache, lembra? Que loucura. Create. Que vai receber id. Property name. Extension. Vai retornar ali, né? O nomezinho formatado do arquivo como a gente espera que escreve. Perfeito. Então, aqui também só trazer. Vamos ver se esse teste aqui vai passar.

**[19:16]** Não sei se ainda tem algo quebrando lá no outro. Vai afetar isso? Sim. Mais boa. Então, bora resolver esse teste aqui, né? Primeiro. Claro, né? Ia ter bastante coisa quebrando aqui. E aí a gente testa os dois. Bom, string. File name. Aí a gente já consegue usar o nosso filename. Create. Opa. Na verdade é storage name, né? Storage. Deixa eu só abrir aqui. Storage. Na verdade é storage filename, né? Storage filename. Ok. Storage filename. Beleza. Vamos lá no teste também. Só garantir aqui.

**[20:04]** Storage filename test. Ok. Beleza. Vamos voltar lá no nosso upload media. Storage filename. Create. E aí aqui eu passo, né? O id, que vai ser o nosso... A gente pode pegar o vídeo, né? Que a gente já trouxe. Então, vídeo.id. Depois, a gente espera que o próprio string, que a gente pode usar nameof, e aí a gente passa vídeo. Vídeo, né? Vídeo. É, esse é o vídeo. Então, realmente é vídeo.vídeo. Ah, vídeo.media. É verdade, né? A gente chamou de mídia o vídeo, né? O arquivo de vídeo em si.

**[20:52]** Então, vídeo.mídia. Começava como mídia. E aqui, a gente vai precisar do extension, né? E aí a extensão a gente traz a extensão que veio ali, né? No arquivo. Que vai ser o input.videofile.extension. Ok? E aqui, na verdade, a gente vai criar var filename, só pra ficar melhor. Storage create, né? Criar esses carinhas aqui. Só pra manter um padrão, né? Manter um cara responsável por fazer essa criação de nome, pra não nenhum lugar vai ter de um jeito e outro lugar vai ter de outro. E aqui no upload, então eu passo o filename, depois do filename eu passo o stream, que também veio ali no input, que vai ser o input.

**[21:42]** videofile. stream. file stream. E o cancelation token. Perfeito. E aqui eu vou receber o nome, né? Uploaded file path. E aí com o uploaded file path eu atualizo o meu vídeo. video.update media. . Uploaded file path. Uploaded file path. Ok. Então, perfeito. Esse aqui é o vídeo. E a gente vai fazer a mesma coisa para o nosso trailer.

**[22:30]** Ok? Então aqui vai ser input.trailer file. Certinho. filename. Vou pegar porque agora vai ser do trailer. Trailer. E aqui também, né? videofile. Na verdade vai ser trailer. File. Vou pegar a extensão. No upload file path eu faço o upload com o filename, que aqui vai ser também trailer. Trailer file. Cancelation token. E aí eu atualizo o trailer. Update trailer. Perfeito. Atualizei os dois, né? Caso eles tenham vieram aí certinho. E aí na sequência eu vou atualizar o vídeo, né? No meu repositório, então videorepositório.update E aí a gente passa pra ele aqui no nosso agregado que é o vídeo e o cancellation token.

**[23:28]** Eles querem A5, então await. E na sequência também vamos fazer o await ali no nosso unitofwork .commit Só... Vou pegar aqui o nosso cancellation token que ele ficou meio estranho. Isso foi. Nossa, ficou muito desordem aqui. E aqui também o cancellation token. Beleza. E aí eu dou return value unit .value, na verdade. Que é o do próprio, né? Do próprio que a gente tá usando aqui. O próprio mediator, né? A gente tem esse unit.value que não tem retorno, é só retornar esse cara.

**[24:18]** Esse carinha aqui era assíncrono mesmo. Ok. Tudo aqui. Fiz o upload de um, fiz o upload de outro e perfeito, né? E aí eu posso quebrar aqui, né? Caso seja legal. Posso vir aqui. Stretch. Stretch method. Upload. Vídeo. E faço mais uma coisa pro outro. Upload. Trailer. Ok. Então, beleza. Salvo o vídeo, salvo o trailer e mando o retorno. Vamos ver se o nosso teste agora passa. Se ambos os testes passam agora, né? Primeiro vamos testar ali o nosso stored filename que a gente fez o teste.

**[25:14]** Ainda tá com algum erro. Vamos ver o que que houve. Upload medias. Ah, tá. Vamos ver. Vídeo, stored serves e unit of work. Aqui a gente colocou invertido, né? Mas não dá nada. A gente só altera. Perfeito. Vamos ver aqui. Tentava dar primeiro o nosso teste do stored filename. Outro errinho. Vamos ver. 14 medias. Handle. Nossa. Handler. E esse cara precisa de um await aqui. E aí pra chamar o await eu preciso desse synchro.

**[26:04]** Synchro na verdade, né? Async. Ok. Vamos ver agora. Agora tudo certinho. Opa, deu um erro aqui. Vamos ver aqui o nosso upload medias. O upload medias tá passando. Ele já fez aquele teste que deu certinho. Vamos ver o que que houve nesse cara. Então quer dizer que ele não coloquei o toLoader aqui.

**[26:54]** Property em toLoader. Tá o toLoader aqui. Na verdade, ok. O que a gente espera, mas não tá aqui. .toLoader E aqui só pra garantir a gente dá um replace em qualquer... Se por acaso vir um ponto, né? Uma extensão com ponto, a gente dá um replace pra remover o ponto da extensão, né? Vai que acaba vindo por algum motivo. Perfeito, então vamos rodar esse cara novamente. Rodar esse teste aqui. Tá lá, tá passando.

**[27:40]** Bom, ambos passando, né? Na próxima aula a gente parte aqui pra dar uma verificada melhor nesses testes e fazer os próximos testes, as próximas implementações no upload medias. Já tá quase fechando aí, era mais isso mesmo. E também tentar fazer as aulas por volta de 10 minutos. Perdão, essa aula acabou indo um pouquinho além que a gente teve bastante coisa pra fazer, mas vamos que vamos. Obrigadão pela presença e até a próxima. Abraços, valeu!

---

← [Escrevendo o primeiro teste do UploadMedias](../m16-videos-use-cases/f336-m16-a35-escrevendo-o-primeiro-teste-do-uploadmedias.md) · [Refactoring do teste do caso feliz do UploadMedias](../m16-videos-use-cases/f336-m16-a37-refactoring-do-teste-do-caso-feliz-do-uploadmedias.md) →
