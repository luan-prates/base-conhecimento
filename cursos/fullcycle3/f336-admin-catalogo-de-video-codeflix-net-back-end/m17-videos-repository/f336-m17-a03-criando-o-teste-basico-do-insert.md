---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 3
titulo: "Criando o teste básico do Insert"
duracao: "16:26"
status: transcrita
conteudo_id: 10288
video_id: "14f41fef-3a8f-491c-8421-2126c9668da2"
temas: []
---

# Criando o teste básico do Insert

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Criando a estrutura base para os testes do VideoRepository](../m17-videos-repository/f336-m17-a02-criando-a-estrutura-base-para-os-testes-do.md) · [Criando a estrutura base do VideoRepository](../m17-videos-repository/f336-m17-a04-criando-a-estrutura-base-do-videorepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Na sala que a gente vai descartar o nosso primeiro teste dos repositórios, na verdade do repositório de vídeo por enquanto. Então, bom, temos aqui o nosso vídeo repositório de teste e aqui a gente vai trabalhar com ele. Porém, o que eu vou fazer? Eu vou lá no nosso genre, eu vou pegar aqui um exemplo aqui no genre. Deixa eu só vir aqui, insert, é o que a gente vai fazer. Vou pegar aqui como exemplo, fechar esse carinha e vamos colocar aqui. Por enquanto, esse insert vai ser bem simples, vai ser sem os relacionamentos. Então, com certeza eu precisarei de um context aqui. Ah, na verdade, faltou aqui eu trazer o nosso private video only, a nossa fixture, vídeo repositório fixture, beleza.

**[00:49]** E aí aqui, eu vou ter o meu construtor. Vamos ver se o Copilot conseguiu gerar certinho. Meu construtor que recebe a nossa fixture, passa a fixture aqui pra dentro e eu vou usar ela. Então, perfeito. Fixture created context, beleza, criamos um DB context aí. Aqui eu posso até usar um var, talvez, uma abordagem um pouco mais minimalista, menos fódiga. Example genre aqui, na verdade, eu vou precisar do example video. Example video, ok. Fixture getExampleGemma, na verdade, vai ser getExampleVideo. E aí aqui, a gente pode gerar esse método lá. Por enquanto aqui, a gente deixa ele, pode ser public mesmo, public.

**[01:35]** Porque a gente já fala que ele vai retornar um vídeo, mas eu acho que o vídeo não vai dar certo por enquanto, né? Ah, também enche, belezinha. Beleza, é verdade, que é vídeo repositório, então o vídeo não teve problemas, igual a gente tem nos easy cases. A gente pode usar vídeo mesmo. E por enquanto, a gente vai só deixar o throw, daqui a pouco a gente volta aqui e implementa mais bonitinho. Beleza, a listagem, na verdade, relacionamentos a gente não precisa por enquanto. Não precisamos de relacionamentos, a gente só precisa do vídeo e de um repositório. Então aqui, em vez de genreRepository, vai ser vídeoRepository, né? vídeoRepository.newRepository.genreRepository. Aqui, a gente pode, o domenio.repository.

**[02:26]** Esse repositório é um alias, né? Vamos só voltar aqui, só pra gente ver. Repository, a gente acabou criando um alias aqui, a gente pode trabalhar igual. Colocar esse alias aqui também. Na verdade, vamos tirar tudo aqui que a gente não está usando. Colocar esse cara como um alias, beleza. Só que aqui, em vez de genre, vai ser o vídeo. vídeoRepository, que ainda não existe, mas está tudo bem, belezinha. Tranquilo até aí. Ah, wait, saveChanges, na verdade, a gente não precisa fazer o saveChanges aqui. Até então, né? A gente só realmente vai usar esses carinhos aqui. vídeoRepository.insert Aqui, só pra ele parar de reclamar, eu vou avisar que tem um key.

**[03:12]** vídeoRepository, aí depois a gente altera de volta, né? Aqui ele está reclamando porque tem que ser async, né? asyncTask asyncTask, aí a gente traz o threading, belezinha. Isso aqui. vídeoRepository.insert E aqui a gente manda o nosso exampleVideo. exampleVideo cancellationToken, ok. dbContext, saveChanges, a gente dá o saveChanges após. E vamos ver aqui, né? Aí a gente criou um novo dbContext pra fazer a acertação. Então, assert dbContext, ok. O true aqui é pra ele manter o estado, né? Não zerar o dbContext. dbGeneral, na verdade, aqui vai ser o nosso dbVideo.

**[03:58]** E vai ser um vídeo aqui, né? Vídeo. Só ver se eu consigo puxar lá, do Entity consigo. Do Entity, na verdade, né? DomainEntity, não do EntityFramework. Ok, assert dbContext aqui. E aí eu pego o vídeo. Vídeos que ainda não vai ter, mas ele vai retornar um vídeo ali. E aqui a gente pega o nosso exampleVideo.id Na verdade, eu poderia ter mudado o nome em todos os lugares, né? Agora que eu mudei sensei pelo Ctrl-R, eu vou ter que vir aqui e fazer isso aqui. Mas não dá nada. Na verdade, aqui também a gente pode... a gente vai ter que refazer boa parte disso aqui. Categorias, relacionamentos, aqui não precisamos fazer a nossa verificação.

**[04:48]** Vai ser, então, agora eu pego aqui esse dbGeneral aqui, na verdade, é dbVideo, né? dbVideo. Acabei colocando dbGeneral de volta aqui. Vai ser o nosso Contexto.videos.findAsync que eu poderia fazer um firstOrderFull aqui também, tanto daria certo. ExampleVideo, ok. E aí eu pego o id do exampleVideo. Ele vai me retornar o vídeo que está lá na dataBase. Então, o que eu preciso fazer? Eu preciso fazer a asserção com esse exampleVideo aqui. Então, dbVideo x NotBnull, ok. A primeira coisa é não ser nulo, né? Bom, a segunda coisa aqui, aí a gente começa já com os nossos... com os nossos... banner, cacheMemory, e a gente vai pegando tudo aqui.

**[05:35]** Mas vamos por partes. Na verdade, eu acho que eu vou lá no vídeo, vou pegar as propriedades dele, que vai ser melhor pra gente. Vamos lá no nosso domínio, então. Cadê o vídeo? Vídeo, vídeo, eu não enche. Nosso vídeo aqui. A gente tem bastante coisinha. Ok, tem, a gente tem mídia. Vistas de categorias, vistas de gêneros, vistas de cacheMemory. Por enquanto isso aqui, a gente vai criar aqui embaixo esse carinha aqui, só pra gente lembrar, pelo menos a princípio. Depois a gente já não vai precisar mais, a gente arranca ele daqui. Aqui, eu não encontro o cache, só pra comentar pra essa galera. E vamos lá, vou tirar esses caras daqui também.

**[06:21]** Na verdade, vai ser o público, né, que a gente vai conseguir fazer. Beleza, são esses carinhas aqui. E aqui, a gente pegou, então, a gente tem lá o nosso vídeo de exemplo, que a gente virou, a gente foi e salvou, mostrou que é o dbVideo, e a gente tem que testar, tem que bater tudo ali. Então, a primeira coisa que a gente vai testar vai ser o title. Então, vamos lá, vou até arrancar esse cara aqui. Vai ser dbVideo.title.should. E aí, vamos ver se o compiler vai dar aquele apoio. Tem que ser igual o nosso exampleVideo.title.

**[07:12]** Inclusive, até mesmo o id, né? dbVideo.id tem que bater com o nosso exampleVideo.id. E aí, também, continuamos. Depois vai ter o description, né, mesma coisa. dbVideo.description.should. E aí, a description tem que bater também com o nosso exampleVideo.description. E aí, para continuar, a gente tem que também ver o nosso yearLaunched, ok? Vamos lá, yearLaunched.

**[07:57]** E aqui também, yearLaunched. Opened, a gente vai ver agora o Opened. Opened, ok. Eu venho aqui. Opened também. Beleza. dbVideo também é o Published. Tem que bater. Should be Published. E aí, o exampleVideo. Published. Ok. Então, Opened, Published. A gente tem também o Duration, né? Vamos lá. dbVideo.duration.

**[08:44]** Tem que bater com o Duration. Beleza. CreatedAt, tem que bater também. Duration, vamos lá, CreatedAt. Should be. E aqui, a gente tem o ClosedTo. Se eu não me engano, vai ser o ClosedTo, né? Que ele pega a data. CreatedAt. E eu acho que ele recebe aqui uma precisão. E aí, a gente pode pôr timestamp.fromSeconds. E aqui, a gente põe um segundo.

**[09:32]** Só porque, às vezes, acontece de o banco de dados cortar, o banco de memória cortar um segundo ou aproximar diferente, e aí a data exata não bate. Então, a gente põe aqui aproximadamente um segundo só para ele relevar essas questões de aproximação. E já está tranquilo. Você bate ali com um segundo parecido, exato. O próximo carinha que a gente tem aqui é o Rating. Rating, que vai ser Rating aqui também. Rating aqui também. Depois a gente tem o Thumb. E aí, na verdade, o Rating aqui é o ShouldBe, né? E não tem esse cara.

**[10:20]** Aí a gente já começa a testar as imagens ali, né? A questão das Thumbs. Está certo aqui? ShouldNotBeNull, mas não é isso ainda. Vamos lá. Divido, divido, ponto. Thumb. Eu comparo o que é que eu já coloquei. Thumb, ponto. E aí no Thumb, a gente tem um path. E o que vai vir do banco, o que vai guardar no banco, o que vai vir do banco vai ser esse path. Então, Thumb.Path.ShouldBe esse carinha aqui. Na verdade, eu acho que como a gente... Por enquanto, a gente não vai cadastrar, né? Então... Enquanto, eu acho que não tem problema se a gente... É isso aqui.

**[11:08]** Ou, na verdade, por enquanto, a gente pode colocar que o Thumb shouldBeNull, porque a gente não vai passar nada no Thumb. ShouldBeNull. Opa, ShouldBeNull por enquanto. ShouldBeNull, beleza. Além do Thumb, também tem aqueles outros ali embaixo, que é o nosso ThumbHouse. Porque a gente não vai passar. Então, eles podem ser... Por enquanto, eles vão ser realmente... A gente não se importa de eles serem NULL. Banner também. Vamos ver aí. Então, a gente já mandou aqui. Thumb, ThumbHouse, Banner. Media e Trigger, mesma coisa. Que a gente ainda não vai passar. Media.

**[11:54]** E Trigger. E aí, aqui tem as categorias, né, etc. Essas carinhas aqui, a gente coloca tudo... Como Empty, por enquanto. ShouldBeEmpty. Tudo aqui sendo Empty, por enquanto. Próximo é o nosso Gems, Categories e CacheMembers. Categories e CacheMembers. Aí, a gente tem aqui também o Categories. Categories. E também o CacheMembers. CacheMembers. Todo mundo sendo vazio. Perfeito, por enquanto. É tudo o que a gente precisa. Ok. Só que aí, aqui, né, duas coisinhas, né.

**[12:39]** Esse carinha, Vídeo, que a gente realmente não tem lá no nosso contexto, né. Vídeo Depositório, a gente também não tem. Mas tem um outro carinha aqui, que é o nosso GetExampleVideo, que a gente já não colocou nada. Então, a gente vai ter que colocar esse cara, né, pra sartar. E aí, a gente vai pegar uma base lá que a gente fez o nosso teste Unitaga. Vamos vir aqui. Application. Common Domain. Opa. Apps Domain. Empty Video. E aí, no Vídeo, a gente tem aqui, né, o nosso VideoTestFixer. A gente pode vir aqui. VideoTestFixerBase. E aí, a gente pode pegar esse cara aqui, por enquanto. Que é o GetVideo, né. Example ali, só pra gente ter ele.

**[13:24]** Vamos voltar lá pro nosso VideoTestFixer. Isso. Esse carinha aqui mesmo. Apesar de que a gente colocou pra ele gerar, né. Vamos ver lá no teste. VideoRepositoryTest. Aqui. NewRepository. VideoRepository. O lado de aqui, né. GetAsAnExampleVideo. Esse cara. VideoRepositoryTestFixer. Ah, era pra botar aqui. Cadê? VideoRepositoryTestFixer. Ah, bom. Deve ter entrado em outro agora há pouco. Mas é esse cara aqui mesmo. E aqui a gente dá um... Um new.

**[14:11]** A gente já não precisa disso aqui. Ah, verdade, né. Tem todos esses GetValid aqui que a gente precisa. Que a gente volta lá então pra pegar. Todos esses carinhas aqui. GetValidVideo. Agora, desses que não tem, né. TitleDescriptionLaunchedRandomBoolean. GetValidDuration. Vamos ver aqui pra baixo. Deve estar aqui. Media. FileInput, etc. GetValid. GetValidImagePath. GetValidDuration. GetValidImagePath. A gente não precisa por enquanto. GetValidDuration. A gente precisa. GetValidLaunched. GetValidDescription. GetValidTitle. GetValidRandomRating. Tá até aqui.

**[14:59]** Vamos só ver ali se vai ajudar. VideoRepository. Ok. Ah, tá. Ok. Só esse GetRandomBoolean que ainda... tá um problema, né. Mas vamos voltar aqui. Vamos ver de onde ele vem. Aqui no BaseFixer. Acho que a gente tem um GetRandomBoolean que a gente pode passar pra lá. Mas por enquanto, só pra simplificar, a gente deixa ele aqui. A gente não vai precisar de ele em outros lugares por enquanto, né. Depois a gente ajeita ele num lugar legal. Mas por enquanto, ficando aqui tá tranquilo. Aqui a gente pode tirar esse cara. Ah, ok. Acho que aqui agora vai dar certo.

**[15:45]** Todos vão pegar certinho aqui e vai retornar lá pro nosso teste. Que é esse aqui, por exemplo, o vídeo. E aí a gente vai chamar o repositório, né. Vamos... salvar esse cara, né. Inserir. Depois a gente vai ver se ele está inserido de fato. E bom, é isso, né. Aqui, se eu tentar rodar, a gente já sabe que ele não vai rodar. Na verdade, não vai nem compilar, né. Porque ainda tem bastante coisinha aí pra gente criar. Mas a parte do teste, pelo menos esse teste básico inicial, tá feita. Aí na próxima aula a gente parte pra implementar de fato. Depois a gente bate nos relacionamentos, né. Em cada relacionamento. Belezinha? Muito obrigado por estar comigo mais nesta aula. E até a próxima. Abração. Valeu.

---

← [Criando a estrutura base para os testes do VideoRepository](../m17-videos-repository/f336-m17-a02-criando-a-estrutura-base-para-os-testes-do.md) · [Criando a estrutura base do VideoRepository](../m17-videos-repository/f336-m17-a04-criando-a-estrutura-base-do-videorepository.md) →
