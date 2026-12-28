---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 24
titulo: "Teste para criar video com a Thumb"
duracao: "14:46"
status: transcrita
conteudo_id: 9898
video_id: "2bc060d9-ac6d-465b-8f3e-ecaf0067bcf2"
temas: []
---

# Teste para criar video com a Thumb

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Correção do Build do projeto de Infra](../m16-videos-use-cases/f336-m16-a23-correcao-do-build-do-projeto-de-infra.md) · [Implementando o upload da thumb no use case CreateVideo](../m16-videos-use-cases/f336-m16-a25-implementando-o-upload-da-thumb-no-use-case.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui a gente vai partir então para a criação do nosso vídeo, né? Porém, agora aqui nesse Create Video, a gente vai ter o Create Video com Thumb. Create Video with Thumb. E aí, na verdade, tem uns pontos aqui para a gente falar, né? Antes da gente partir aí para essa criação, né? O Create Video, imagina que a gente está falando de vídeos de filmes. E isso é, tipo, um filme pode chegar a ter 500 GB, 600 GB, né? Uma mídia ali. Claro, né? Aqui a gente está fazendo um projeto, né? Para exemplificar. A gente não vai destruir um filme de verdade. Não vai colocar a plataforma para rodar. Mas e se for colocar, né? Então a gente precisa mostrar o mais próximo do mundo real.

**[00:45]** E o ideal é que não fosse uma chamada só mandando o vídeo, né? Então a gente vai fazer exatamente isso. A gente vai fazer duas chamadas. Uma chamada vai enviar o vídeo. Na verdade, os detalhes do vídeo e também as imagens vai ser a primeira chamada. E isso é o fonte que vai orquestrar. Na hora que você clicar no Enviar Vídeo, primeiro vai mandar os dados e as imagens ali. Mandou esses dois, salvou. Na sequência vai mandar o vídeo. E aí esse vídeo vai fazendo upload em paralelo. Então ele não vai bloquear a navegação do usuário ali no fonte. O usuário continua navegando normal. Vai ser tipo o Go Drive, que vai ficar ali no cantinho. O upload do vídeo, 10%, 20%, 30%. Então vai ser bem legal. Aí trazendo aqui para os nossos Use Cases, a gente já conseguiu ver que vai ter dois Use Cases.

**[01:33]** Um Use Case que grava as informações básicas do filme com as imagens. E outro Use Case que vai gravar os nossos vídeos, de fato. Vai gravar ali as mídias. Então, enfim, a gente vai ter esses dois Use Cases. Um que vai gravar ali e outro que vai ser o que a gente vai mandar as mídias, que vai ser o Patch. Pensando na arquitetura REST, vai ser o nosso Patch. A gente vai ter o Post ali que vai só criar e o Patch que vai mandar o vídeo. E também, eventualmente, daqui a pouco, na hora que a gente estiver evoluindo um pouco nos Use Cases, a gente vai voltar aqui e também se o cara quiser criar ali no Create do vídeo, ele quiser mandar a mídia do filme, beleza, a gente vai aceitar. Mas por enquanto a gente vai trabalhar só com as mídias das imagens. Das imagens, na verdade, que são mais de uma.

**[02:18]** Aqui no nosso Use Case do Create Vídeo, ok? Vamos só pegar aqui as imagens. As imagens são essas aqui. A gente tem a Thumb, a Thumb Health e o Banner, ok? Também aqui no Create Vídeo Test, eu vou criar aqui agora, o nosso novo teste aqui. Vai ser o Create Vídeo Thumb. Só para a gente começar a trabalhar com o nosso Storage. Create Vídeo with Thumb. Pego esse cara aqui. Vou renomear aqui, Create Vídeo with Thumb. Aqui, agora, vou ter o meu Storage entrando no jogo. Esse cara vai ser o Storage Service. Vai ser o cara que abstrai o nosso Storage ali. E aqui vai ser o Storage Service Mock.

**[03:11]** E aqui a gente vai passar ele, então, Storage Service Mock.object. Ok. Então, boa. Já vamos criar aí o nosso Use Case. A gente vai ter que atualizar os outros Use Cases, mas a gente faz isso na sequência, na hora que a gente for implementar. Por enquanto, vamos focar nisso. Bom, ok. Para criar o Input também, eu vou ter que passar uma Thumb aqui para o Input. E para isso, eu vou precisar configurar aqui o Input para ele receber uma Thumb também. E aí, outro carinha que vai entrar aqui também vai ser o nosso File Input. Esse File Input, a gente vai falar um pouquinho mais dele, mas vai ser a Thumb.

**[03:56]** Vai ser NULL. Belezinha. File Input, Thumb, NULL. E aí, aqui embaixo, eu coloco a Thumb. Thumb, ok. Esse File Input, por enquanto, ele pode estar aqui junto com o nosso Vídeo. Acho que lá no Vídeo tem um Common, né? Vídeo.common. A gente não tem o Common ainda, deixa eu só ver aqui. Use Cases, Application, Use Cases, Vídeo. Ah, a gente não criou o Common, né? Que normalmente a gente cria. A gente vai ficar no Common aqui. Vídeo.common. Aí a gente vai ter esse carinha que vai ser o nosso File Input, né?

**[04:43]** Que ele vai representar o arquivo que eu estou mandando, ok? Bom, daqui a pouco a gente fala um pouco mais dele, vai ficar um pouco mais claro. E aqui, beleza, ele vai criar. Esse carinha aqui ficou um pouco estranho, mas deixa eu quebrar ele que eu acho que vai ficar melhor. Deixa eu quebrar assim. Pode ficar um pouco melhor de ver ele assim no ar. É, acho que aqui mesmo. Beleza. Ok, então agora tem a Thumb também, mas a gente não tem ela, né? Vamos voltar no Create Video Test. Agora então a gente vai criar o nosso Input com a Thumb aqui. Deixa eu só quebrar para baixo para ficar melhor.

**[05:29]** Vamos lá, Thumb. E a Thumb vai ser um new File Input. E esse File Input vai receber duas coisas. Uma vai ser a extensão, que já está perdida. E o String da imagem, né? Como a gente não tem aqui uma imagem, a gente nem vai criar. A gente vai criar um new Memory String. E esse Memory String a gente vai puxar do Encoding. Depois a gente vai passar isso aqui para o nosso Fixer. Vai ficar melhor, mas por enquanto vamos fazer aqui mesmo. Opa! Como que eu transformo em Base64? Get Bytes?

**[06:17]** Acho que vai ser Get Bytes. Vamos ver. Vou botar um teste aqui. Aqui eu acho que eu preciso puxar o Memory String. Memory String. Faltou o String, né? Beleza! E o File Input ainda não existe. Aqui em cima, vamos ver se eu estou com Use Case Video, Create Video. E também Use. O Column, né? A gente falou Column. A gente vai ter que inclusive vai ter esse cara aqui. Beleza! Agora aqui eu passei uma Thumb. Opa! Não foi necessário aqui não. Foi um bocadinho de baixo. Agora eu passei uma Thumb aqui então. Ela vai ser um JPG com esse Memory String aqui.

**[07:03]** Belezinha! E bom, o que ele vai me retornar na verdade? Ele vai me retornar apenas o nome da imagem. Aqui no Output eu posso colocar aqui que eu vou receber a imagem. Vamos lá! Output.thumb. A gente já não tem, né? Thumb.shouldbe. E aí o que a gente vai fazer? A gente sempre vai chamar, vai ter o ID traço, o nome da propriedade.

**[07:48]** Que no caso aqui é Thumb. Então vai ser o ID traço Thumb ponto a extensão. Então é isso que eu espero. Na verdade esse File Input aqui acaba que eu teria que colocar ele aqui pra cima, né? Vamos criar ele aqui. Tchã tchã! Criei aqui. Meu Memory String. Deixa eu ver aqui. Colocar aqui. var vai ser o nosso File Input. ThumbFileInput vai. ThumbFileInput vai ser igual a New File Input. Colocar aqui.

**[08:34]** Beleza! E aí eu venho aqui no nosso ThumbFileInput. Coloco ele aqui, passo ele aqui. Ah, sendo assim acho que nem precisa dele quebrar. Na verdade eu vou dar um pouquinho de zoom pra vocês. Pra melhorar um pouco pra vocês. Beleza! Esse cara aqui eu vou quebrar só pra também melhorar, pra dar pra ver na tela. Beleza! Criei então. Esse cara, esse cara tem um Thumb aqui. Belezinha! Ahn... Input Configuration Token. Insertinho aqui. No vídeo. Aqui ele vai acabar criando o vídeo, né? É, mas ele vai criar o vídeo de qualquer forma, né? Antes. Beleza! Ahn... E aqui Output Thumb should be. Então a nossa Thumb ela vai ter que ser o ID do vídeo.

**[09:21]** Vai ter que ser o mesmo do Output ID, que é o ID que ele vai ter criado. Should be. Vamos criar aqui. Opa! Na verdade é assim, né? E eu espero que seja o ID aqui. Output.id.thumb. E aí a gente traz a extensão lá do nosso ThumbFileInput. ThumbFileInput.extension E é isso que a gente espera que venha. Então o Thumb vai ser o traço Thumb. Aí depois vai ter o banner, traço banner. E ThumbHalf, traço ThumbHalf. Ok? Bom, penso que aqui está ok.

**[10:08]** Output Thumb. Ok, em tese aí o que a gente está esperando é isso, né? Só que, claro, ele não vai salvar, então isso aqui vai acabar que não vai trazer o Thumb verdadeiro, né? Porque a gente não está criando, então ele vai retornar nu. Ele que eu falo é o nosso mock. Então a gente precisa dar uma alterada aqui no nosso mock. Ok? E o nosso mock, na verdade, vai apenas retornar, né? O nome que a gente colocou aqui. Na verdade nem precisava a gente ter feito assim, né? Pensando agora. Poderia ter colocado para ele retornar o nome. Porque ele vai colocar aqui o nome que foi retornado. Então eu vou colocar aqui, na verdade. Vou puxar aqui. var expectedThumbName Vai ser igual a esse cara.

**[10:58]** Beleza. E aí aqui, então, eu vou mockar o nosso carinha. Vamos lá. Nosso StorageMockService. StorageServiceMock, na verdade, né? .setups E aí a gente já pode pensar o que esse cara vai ter, né? Ele vai ter um upload, né? Então vai ser x.upload x.upload E esse upload, ele vai receber alguns carinhas. Eu penso que ele vai receber o nome do arquivo, né? E esse nome do arquivo até já pode conter a extensão, né? A gente não precisa passar sem a extensão. Então pode ser o nome do arquivo já com a extensão.

**[11:45]** Então vai ser o filename mesmo. Então vamos colocar aqui, né? Que ele vai receber o filename. Então, na verdade, a gente vai pôr it.isany string, né? Que vai ser o filename. E esse cara, a gente já pode esperar que ele vai ser assíncrono, né? Então ele também vai receber, além do string, ele também precisa receber o string. Então vamos pegar aqui o nosso string, né? it.isany string Que é o segundo parâmetro que ele vai receber, que é o string ali do arquivo que ele vai subir. E o terceiro parâmetro será o it.isany cancellation token.

**[12:51]** Ok, então tá tudo aqui. Vamos ver aqui. Se você tá com esse cara, então põe returns async. returns async E aqui ele vai retornar de maneira assíncrona. Esse cara, ele vai retornar a string, né? Ele vai retornar a esse cara. expectedStandName Bom, ok. Acho que aqui, então, a gente já configurou ele certinho. A gente vai ter aí o método upload. Não deve existir, a gente vai ter que criar bastante coisa aí na próxima aula, né? Então, vai ter o método upload, que vai subir, né?

**[13:36]** Por enquanto não vai fazer nada, mas quando a gente implementar vai ser o carinha que vai subir lá no GCP Cloud Storage. Esse carinha vai subir o arquivo ali e retornar o nome que foi salvo lá. Somente o nome do arquivo, né? O URL ali pra acessar o arquivo. Ok, então beleza. Bom, vamos ver aqui. returns async expectedStandName Beleza, expectedStandName. Ok, até aqui. Então ele vai salvar e aí ao final a gente espera que a thumb seja também o expectedStandName. Que ele tenha colocado. Ali no mesmo. Ok. expectedStandName. Perfeito, então. Bom, o nosso teste é isso.

**[14:21]** Não precisa nem rodar, ele tá quebrando, ele já sabe. Vamos puxar aqui. Esse carinha aqui, se a gente tentar rodar, vai quebrar. Opa, quebrou bastante, né? Na próxima aula a gente parte então pra implementar esse carinha, beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Valeu, abração.

---

← [Correção do Build do projeto de Infra](../m16-videos-use-cases/f336-m16-a23-correcao-do-build-do-projeto-de-infra.md) · [Implementando o upload da thumb no use case CreateVideo](../m16-videos-use-cases/f336-m16-a25-implementando-o-upload-da-thumb-no-use-case.md) →
