---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 10
titulo: "Testando os valores das imagens e dos vídeos no Insert"
duracao: "14:45"
status: transcrita
conteudo_id: 10299
video_id: "bf51023b-01da-41ea-bf17-5956f7c59bfa"
temas: []
---

# Testando os valores das imagens e dos vídeos no Insert

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Assertions dos relacionamentos nos testes do Insert](../m17-videos-repository/f336-m17-a09-assertions-dos-relacionamentos-nos-testes-do.md) · [Adicionando os Includes ao teste do Insert](../m17-videos-repository/f336-m17-a11-adicionando-os-includes-ao-teste-do-insert.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e bem-vinda a mais uma aula. E bom, nessa aula aqui a gente vai dar prosseguimento, então. Aqui na parte do insert, falta somente a questão ali dos arquivos, né? E aí a gente fecha. Eu vou dar um control ponto aqui, só pra já remover tudo o que a gente está usando aqui. Belezinha, então vamos lá pra questão dos arquivos. Acho que a gente pode, talvez, até usar esse teste aqui, né? Como funciona a questão dos arquivos UV? Nosso DBVideo vai ter... nossa... Entidade, na verdade, do vídeo aí, vai ter ali as mídias, né? Que é o trailer e a própria mídia. Aí a gente vai inserir aqui e verificar se...

**[00:45]** Enfim, se depois retornou, né? Então é bem tranquilo também, acho que não vai tomar muito tempo aqui. E acho que a gente pode fazer aqui mesmo, porque diferente dos relacionamentos não é tão diferente, né? Então eu venho aqui no DBVideo, ponto. E aí eu tenho aqui a mídia, né? E a mídia tem alguns carinhas aqui dentro dela, né? FilePath, EncodePath, Status. Então tudo isso aqui eu tenho que verificar se está certinho, né? Então, bom, essa mídia aqui, eu tenho que usar o FilePath, então. ShouldBeExampleVideo, mídia, FilePath, né? Tem que bater com o FilePath que veio lá do nosso cara. Se ele está assim... Ah, é que a mídia pode ser nu, né?

**[01:32]** Quer dizer que eu posso falar que... Na verdade, é, uma boa também, né? Aqui eu acho que a gente até passa o mídia aqui, né? Mídia e trailer. Então, quando eu não passei nada, garantir que seja nu. Acho que a gente pode deixar esse cara aqui, então. Na verdade, vamos deixar esse cara, né? Quando não passa nada, deixa ele garantindo que é nu, né? Então, a gente vai pegar um segundo cara. Mandando as mídias, né? Não só as mídias, mas também Thumb, ThumbHouse, Banner, que aqui a gente deixou tudo nu. Ok? Vai ser aqui, né? Insert with Mídias and Images. Ok, Insert with Mídias and Images.

**[02:18]** E aí nesse cara aqui, a gente vai arrancar tudo, né? Os relacionamentos aqui não precisa. Daqui pra cima também a gente não precisa mais checar. E a gente vai verificar somente ali as questões das mídias, né? Então, a Thumb aqui, agora, na verdade, a gente vai ter que testar o que veio nela. Então, na verdade, vai ser Thumb.path should be example video ThumbPath, ok? E assim vai. ThumbHousePath should be example video ThumbHousePath. Mesma coisa aqui também, Banner, também bater. Então, já foi ThumbHouse, Banner, né? Agora a gente tem as mídias, né? Então, também, vamos fazer a mesma coisa pra mídia.

**[03:03]** dbVideo, dbVideo.mídia. E aí, o FilePath, né? Tem que bater, should be example video FilePath, ok? Bater com o FilePath. Mas também tem mais coisas aqui na mídia, né? dbVideo.mídia. EncodePath should be example video mídia EncodePath, ok? dbVideo.mídia. Should be encoded, né? Encoded aqui é true ou false, né? Mídia dos atos condicionados.

**[03:49]** Como que era mesmo? True ou false, filePath, id, status. Should be status e ok. Eu acho que é isso, né? E a gente faz a mesma coisa pro Trailer também. Então, vamos lá pro Trailer. Vai ser dbVideo, Trailer, FilePath. Além do FilePath, também vai ter o EncodePath e o status. Exato. Comparamos, entendeu? O que a gente tava buscando ali. Aqui, eu só vou, então, garantir, né? Primeiro, ponto. Pra ele não dar exception embaixo. Should not be null. E aqui eu posso dar a exclamação.

**[04:34]** A mesma coisa pro ThumbHouse. dbVideo.ThumbHouseShouldNotBeNull. Ok? Só que aqui, a gente tá exclamação esse cara aqui, na verdade, né? ThumbHouse, primeiro eu testei. Então, eu venho aqui e posso dar a exclamação. Bom, vou testar o Banner também, né? Vamos ver se o compiler explica bem pra gente. BannerShouldNotBeNull, beleza. Aí, eu já posso colocar a exclamação aqui também. BannerShouldNotBeNull. Aí, depois tem a questão da mídia, a mesma coisa. A gente tem que confirmar aqui se a mídia não é nula primeiro. Ok. E aí, eu venho aqui, exclamação. E o trailer, a mesma coisa. A gente confirma, né? dbVideo, ponto. E aí, vem o trailer. Trailer.ShouldNotBeNull, beleza.

**[05:22]** E aí, exclamação. E, belezinha. Esse carinha daqui, eu já posso dar exclamação, porque, bom... Vou mandar ele, né? Isso aqui é uma coisa que eu tenho certeza que eu vou mandar, porque a ideia que eu quero fazer agora é mandando, né? Então, eu já deixo assim. E vamos mandar aqui esse cara, pra ver o que ele vai dar pra gente. Vamos mandar esse carinha. É pra tudo passar, exceto esses InsertWithMediaAndImages, né? Esses carinhas dá pra eles darem progresso. Porém, não é pra ser necessário que a gente faça praticamente nada, né? De forma de produção. É pra ele já estar inserindo, né? Porque faz parte da nossa entidade, da nossa agregação. E é, né? Diferente dos nossos velho Robots, né? Esses carinhas aqui.

**[06:07]** Apesar de que tem imagens aqui, né? Imagens são velho Robots. Então, a gente já configurou. E o que é entidade, né? O Entity Framework já sabe lidar bem tranquilo, né? ShouldNotBeNull, né? Expect dbVideo to be... Not to be null, né? Não fosse null, mas veio null. Que é isso mesmo que a gente não colocou, né? Então, vem aqui no example video. E a gente pode dar um get na example video with medias, né? Igual a gente tinha lá, acredito eu, nos testes diretários. Vamos ver aqui. E antes de testes, pode ser até outros use cases, né? Vídeo. Aí eu tenho aqui o createVideo. E eu posso vir aqui no createVideoTestFixer. CreateVideoInput.

**[06:54]** Ah, é. Aqui eu vou ter o createVideoInput. Eu não precisava mesmo. Era do... Não sei. Na verdade, eu acho que tem um common aqui, né? Vamos ver. Onde está o common mesmo? VideoTestFixer. Só relembrar aqui onde está esse cara. Lá no common. Fixers. VideoTestFixer. Beleza. GetRedVideo. GetRedVideoWithAllProperties. Ah, ele já manda a banda aqui. Beleza. Então, vamos fazer isso aqui. Só que aí eu acho que vai ter que termos get zero de imagePath, né? Que eu não sei se a gente vai ter, mas vai ter que a gente pegar isso também sem problemas. VideoTestFixer. É aqui que é a nossa fixer. Então, vamos lá embaixo e colocar esse cara.

**[07:41]** Tchã, tchã, tchã. Não precisamos mais disso aqui. Nem disso aqui. E é. GetValue de imagePath a gente não tem. GetValue de mediaPath a gente não tem. Mas é só isso, então tá tranquilo. Aqui não precisamos adicionar os IDs de categorias. Mas vamos pegar esses getValues aqui, então. CreateVideoTestFixer. Esse cara aqui a gente não precisa mais. Vamos ver cadê o nosso carinha que a gente abriu. VideoTestFixerBase. Beleza. Vamos ver cadê esse getValue de imagePath. GetValue de mediaPath a gente só vai clicar aí embaixo e a gente fez.

**[08:28]** Colocar aqui embaixo esse cara. Belezinha, então agora tá pegando? Aqui os IDs, né? Se for salvar ele vai reclamar. Porque não tá referenciando nada e era pra estar referenciando. Belezinha. É, acho que creio que é isso aqui, então. Aqui eu já tô UpdateBanner, UpdateThumb, UpdateThumbHouse, UpdateMedia, UpdateTrigger, né? E aí o mídia eu vou fazer como se o mídia foi encodado. O mídia eu vou fazer como se ele tivesse sido encodado. E aí a gente pode fazer isso aqui mesmo, né? É pra já gerar um exemplo sempre.

**[09:13]** Vídeo. Set UpdateAsEncoded Mas na verdade tem um outro cara, né? Que é o UpdateAsEncoded. UpdateAsEncoded Encoded E aí aqui a gente pode passar um GetValidMediaPath Só pra ele passar um path pra mídia encodada. Então o que ele vai fazer? Ele vai mudar os status, né? UpdateAsEncoded, né? Valid Esse UpdateAsEncoded do vídeo, né? Ah, ele passa pra mídia, na verdade. Ele tá fazendo esse comportamento.

**[09:59]** E aí UpdateAsEncoded aqui na mídia, status mídia, né? Completed. E EncodedPath, né? Recebe ali. Então beleza, vamos ver agora se isso aqui ou na verdade a gente tem que pegar esse cara lá no nosso teste. Então aqui vai ser Get ExampleVideo apenas, vai ser o Get Vamos voltar lá que a gente criou esse cara e ele não tá aparecendo. GetValidVideoWithoutProperties Por que será que ele não tá aparecendo? Vamos voltar no nosso teste Ah, era só questão do inteligência que ele devia estar carregando.

**[10:45]** Mas vamos rolar então, ver se deu tudo certo nesse cara. Run Opa, deu um erro. DeveVideoMidiaNotToBeNull Porém estava nulo. Ah, esse é um problema então. Vamos ver, DeveVideo DeveVideoMidiaShouldNotBeNull Esse aqui deve ter esse erro, né? DeveVideo.Midia ShouldNotBeNull É, de fato. Não deveria ser nulo. Vamos só ver aqui onde a gente pegou ExemploVideo, GetValidVideoWithoutProperties Ok, pegou.

**[11:35]** Deu UpdateBanner, UpdateTime e UpdateMidia Vamos repassar aqui e vamos lá. Só dar um debug nesse cara pra ver o que aconteceu. Beleza, de fato aqui a gente deu UpdateBanner UpdateTime UpdateMidia, UpdateTrailer E aí, chegando aqui Se a gente vier aqui nesse cara Vier aqui na mídia Mídia A gente abre o objeto EncodePathNull, mas a gente tem um FilePath A gente tem um ID e statusPendent, ok. Até a gente fazer o UpdateAtEncode, então agora a mídia tem que estar encodada, se a gente vier aqui no mídia EncodePath tá aqui a FilePath tá aqui a ID tá aqui statusCompleted Só vai se ver aqui que eu pus GetValid imagina que a gente altera que é GetValidMediaPath Ok Mas vamos ver ali o que vai acontecer na sequência Repository, temos um Insert desse cara Ele vai vir aqui, e aí esse vídeo que chega aqui, vamos lá configurar Confirmar o mídia, belezinha, completed Beleza A gente continua Cadastrou Assert the context DBVideo, ok E aí esse vídeo que veio dele a base, vamos ver como que ele tá

**[13:15]** Será que ele passou tudo, né? Banner, tudo e etc. Só lá no mídia que ele deu ruim Vamos ver como que ele veio aqui Thumb, Title vieram preenchidos aqui, né com seu velho obj ok Trigger nu Mídia nu É, realmente o Trigger e a mídia vieram nu nesse cara É bem estranho, né? Acho que no fim, por eles serem entidades Acho que o F acabou não Acabou criando um relacionamento, mas nem nem colocando eles Porque não teve um include ou algo assim Talvez a gente precisaria dar um include aqui pra trazer esses caras também Mas, bom A aula já tá dando 15 minutos aí E na sequência eu faço a parte 2 Então resolvendo esse probleminha, eu vou só confirmar aqui o que aconteceu ali Mas, pelo menos a gente viu aqui que a Thumb, etc tá trazendo bonitinho E a gente vai verificar então também a mídia e o Trigger Que são entidades, a diferença é que esses caras são entidades Enquanto os outros eram velhos Era bem mais fácil Agora esses caras são entidades mesmo e a gente vai verificar por que ele não trouxe essas entidades, beleza?

**[14:37]** Na próxima aula a gente faz esse fix e já fecha aí o nosso insert e parte para os próximos, belezinha? Obrigadão por estar comigo e até a próxima aula. Valeu!

---

← [Assertions dos relacionamentos nos testes do Insert](../m17-videos-repository/f336-m17-a09-assertions-dos-relacionamentos-nos-testes-do.md) · [Adicionando os Includes ao teste do Insert](../m17-videos-repository/f336-m17-a11-adicionando-os-includes-ao-teste-do-insert.md) →
