---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 3
titulo: "Iniciando os testes do Create Video"
duracao: "20:46"
status: transcrita
conteudo_id: 9761
video_id: "674f3fa3-2208-485e-abb9-e0436a46d9d9"
temas: []
---

# Iniciando os testes do Create Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Setup testes Create Video](../m16-videos-use-cases/f336-m16-a02-setup-testes-create-video.md) · [Criando o Input e o Output do CreateVideo com records](../m16-videos-use-cases/f336-m16-a04-criando-o-input-e-o-output-do-createvideo-com.md) →

## Transcrição

**[00:00]** Opa! Paz, pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Então, vamos lá para o seguimento, né? A gente já fez o setup dos testes da última aula. E bora, então, fazer o nosso primeiro teste. Como sempre, o primeiro teste vai ser o que eu tenho que executar e salvar ali, de fato, o nosso vídeo, né? Então, vamos criar aqui um novo teste. Vai ser um fact. Fact. Opa! É apenas fact mesmo. Deixa eu trazer lá do Axiom. Engraçado, Axiom isso aqui não pegou, né? Mas ok, é somente fact. A gente vai dar um displayName aqui para esse cara. Display... Opa! DisplayName. Engraçado, ele não está pegando, né?

**[00:46]** Vamos tentar criar, então, na verdade, o método primeiro, né? Public. Slide. E o primeiro vai ser... eu vou verificar se ele, de fato, está salvando, né? Criando ali o nosso vídeo, o useCase do CreateVideo que eu tenho que executar e salvar. Então, né? Create vai ser o mesmo nome do CreateVideo. Ok. Certo. Opa! Beleza. Então, esse é o método, o nosso método do primeiro teste. Vamos tentar colocar aqui agora o fact. Não sei porque deu aqueles... Fact, né? E aqui eu coloco o displayName. displayName.

**[01:32]** Vai ser igual o name of CreateVideo. CreateVideo. Ok. Então, pensando agora no que a gente vai precisar, né? Já de antemão aí, a gente consegue saber o que a gente vai precisar de um repositório. Mas daqui a pouco a gente vai criar ele, mas por enquanto a gente já coloca aqui, então, um var. Repositório. Repository. RepositoryMock. Ok. Vai ser igual a... E aí a gente cria aqui, né? Um newMock do nosso repositório. NewMock. Que vai ser vídeoRepository. Que não existe ainda e vai existir, né? A gente vai fazer isso daqui a pouco.

**[02:17]** Então, a gente já pode até fazer o import desse cara. RepositoryMock. Ok. Vai ser aqui o repositório. Bom, por enquanto a gente não vai trabalhar com storage aqui. Só pra gente fazer os testes gradualmente e belezinha. Então, a gente por enquanto vai só com um repositório mesmo. E aí aqui também, né? Eu vou precisar instanciar o nosso useCase. Então, var var useCase. Vai ser igual a new createVideoUseCase. Ok? CreateVideoUseCase. Perfeito. Só esse repositórioMock aqui, a gente já sabe mais ou menos que ele vai estar... Aqui eu acho que eu não preciso desse cara, né? Ele vai estar lá no nosso...

**[03:04]** .net. .net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net.net A gente vai precisar fazer um ASP, então vem aqui, chamo de useCases e vai lá. Na verdade useCase, né. O site, o catálogo, o domain, o repositório, na verdade aqui a gente vai para o application.

**[03:52]** Opa! Application.useCases e aí a gente vai ter aqui .video, né. Video. E esse cara vai estar na patinha, né. Então, porque igual a gente veio aqui no Category, ele é um ponto, a gente vai ter as patinhas dos useCases também, né. As end spaces dos useCases. Então vai ser video.createVideo. CreateVideo. Ok? Então, perfeito. Vamos ter esse cara também. Então nosso useCase de createVideo. E ele vai receber um repositório aqui, né. Como parâmetro do construtor para já se montar ali com o nosso repositório mock. Ok? Bom, dito isso, então, a gente já tem aqui o nosso useCase, nosso mock do repositório.

**[04:40]** A gente vai chamar a execução do useCase. Vai ser useCase.handle. Handle. E esse cara vai ser asynchronous, então ele já vem aqui. Esse é o que interessa. Já vamos precisar colocar o await e também trazer aqui o System Threading. Ok. Então aqui deve ser um await. E aí vai ser a resposta. var output vai ser igual, né, ao nosso useCase.handle. E esse handle vai receber um createVideo.input. Então, var input vai ser igual a new createVideo. Input. E aqui para o createVideo.input a gente já consegue pensar em algumas coisas que ele vai precisar, né.

**[05:29]** A gente consegue até já ir lá no nosso vídeo para a gente deslumbrar o que a gente precisa passar para ele. Vamos lá no nosso domain. Opa, na verdade é o nosso source. Domain. É este. E aqui no vídeo a gente pode pegar até do próprio vídeo aqui, né. O que a gente recebe nesse carinha. O construtor, que é o carinha que a gente vai precisar ali a priori. Então nesse carinha a gente recebeu alguns itens que a gente coloca aqui só para a gente ir vendo. Ok. Bom, primeiramente o título, né. Então o título, eu posso buscar nossa fixture.getValidTitle.

**[06:15]** GetValidTitle, beleza. Uma description. Então vai ser a mesma coisa, fixture.getValidDescription. Fixture.getValidDescription. GetValidDescription, ok. Também vamos ter aqui o ângulo de lançamento, né. Então fixture.getValidDescription. Launch year, a gente tem aqui. Year launched, ok. Opened, né. Então vamos usar. Fixture.getRandomBooling. E aqui também. Fixture. Bom, na verdade esse cara era o publisher, né. Então ele é um booleano também. Ele vai aparecer aqui em cima, getRandomBooling.

**[07:04]** Duration. Fixture.getValidDuration. E aqui também o rating, né. Fixture.getValidRating. GetValidRating. A gente não tem o getValidRating. O rating é um... Ah, ele é um rating, né. Então na verdade a gente pega o... Fixture.getRandomRating. Perfeito.

**[07:50]** Ok, nosso input aí vai ser isso, né. Aqui tá dando erro, porque... Bom, createInput a gente não criou ainda, de fato. Vai ser o createVideoInput. Ah, na verdade a gente usou o Vegas, né. Eu acabei não trazendo ele pra cá. Deixa eu só copiar aqui pra colocar. Esse aqui vai ter o Alice. Esse aqui também tem o Alice, né. E o handle aqui na verdade é o próximo bloco, né. Que é o bloco do Act. Ok? Então bom, por enquanto aqui o que eu quero verificar vai ser realmente... Se ele vai estar salvando, né. Ele não vai estar de fato salvando, porque aqui a gente vai estar... Colocando um mock, mas eu vou... Estar verificando ao menos, né. Se está chegando no mock tudo o que eu queria que chegasse ali. Beleza? Então perfeito aqui, né. Ah, bom. E aí a verificação que eu vou fazer ao final também é do output.

**[08:36]** E também, né, da chamada do nosso repositório mock. Certo? Então vamos lá. Aqui. Ah, e um outro... Carinha que a gente vai ter também é o UnitOfWork, né. A gente precisa do UnitOfWork. OfR. UnitOfWorkMock. Igual, né. Esse a gente já pode colocar aqui no mock. E UnitOfWork. Ah, e aqui também, né, é uma interface. É o contrato que a gente vai ter por hora. Então, ok. E aí o repositório vai receber os dois. O UnitOfWork e o nosso repositório mock. Na verdade .obj, né. .obj e .obj. .obj.

**[09:22]** Perfeito. Então, vou só quebrar aqui pra ficar um pouquinho mais legal. Tentar dar um zoom um pouquinho maior. Beleza. Então, beleza. Aqui, bom, já criamos os nossos mocks. Criamos aqui o use case, né, instanciamos ele. E na sequência também a gente criou o nosso input. Tudo belezinha aqui. E aí a gente vai chamar o handle com o nosso input. Handle com o input. E também, lembrando, né, a gente sempre passa aqui um... um token ali, né, um cancellation token. Então, vai ser o cance... cancellation token. Vou só fazer o cancellation token. .9.

**[10:08]** Beleza. E aí o nosso assert vai ser, primeiramente, verificar se o repositório de fato foi chamado. Então, repository mock. .verify. E aqui a gente vai verificar. Vamos verificar se o repositório foi chamado com o insert, né, o search. E aí esse insert é pra ele ter um... pra ele receber dois parâmetros. Um dos parâmetros é o, de fato, o vídeo, né, e o outro parâmetro é o cancellation token, né. Então, vamos aqui, .hit.isanyvideo.

**[10:56]** E também, hit.isanyvideo. Vamos trazer o vídeo. Ah, é que o vídeo também, né, tá pegando com o nome da namespace vídeo. Então, a gente vai ter que criar aqui também o nosso domain. Domain.entities vai ser igual a domain.entities. Eu pego esse cara aqui, então, e verifico, né, se ele é um domain.video. Então, aqui a gente vai verificar o insert com qualquer domain.video.

**[11:41]** E, na verdade, não vai ser qualquer, né, a gente já vai fazer uma validação um pouco melhor ali. E o hit.isanycomumcancellationtoken. Opa! Pegado aqui, né, que já é mais garantido. Cancellation token. Bom, belezinha. Só deixar aqui. Então, aqui, a gente vai dar um verify aqui, né, com o nosso insert. Nosso insert, se ele recebeu um vídeo, e se ele recebeu também um cancellation token. Ok, beleza, é isso mesmo. Só que esse vídeo, ele não precisa ser o isany, né, pode ser o is. E aí, aqui, a gente vai passar, né, o vídeo. E o que que o vídeo, né, tem que bater, né, o que que a gente espera que venha aqui no vídeo, né. E aí, aqui, a gente pode só retornar mesmo a validação de todos os campos.

**[12:30]** Então, o que a gente vai fazer? Vou pegar esse cara aqui, fazer o seguinte, fazer isso aqui. E aqui a gente vai fazer a validação, né, então, x pontos. Ah, ele não vai trazer do vídeo, deixa eu ver aqui o vídeo. Ah, é, na verdade, é, é o vídeo ponto, né. Vídeo ponto title. Eu espero, né, ser igual ao que veio aqui, nosso input. Input ponto title. Ok. E, e assim por diante.

**[13:16]** Só pra gente verificar que realmente o vídeo aqui, ele tá certinho com o que a gente colocou ali, né. Published, vai bater com published. Published. Aí, também, eu preciso confirmar se... Trailer, na verdade, a gente não passou. Banner, a gente não passou, né, as imagens, verdade, as imagens a gente não colocou. Ok, então, vamos só seguir aqui. Cache members também não. A description ali, a gente já colocou. Não, na verdade, description ainda não. Então, input description também. Ok. Ah, duration, tem que bater aqui com a duration. Duration. Ah, bom. Também, né, o rating.

**[14:03]** Rating. Tem que bater com o rating que veio. Rating que veio ali, né. Vamos ver aqui também se... Nosso published já foi, duration já foi, rating já foi. Categories a gente ainda não tá tratando. ID. O ID a gente precisa verificar também se ele é diferente do empty, né. Diferente do nosso grid empty. Grid empty. Ok. Title aqui a gente já citou. Vamos ver. Published a gente já colocou ali em cima, né. Rating também. Title também. Trailer, update, etc, etc.

**[14:50]** Year as. Então, boa. Acho que é isso, então. Vamos só confirmar. Title, description, year launched. Year launched eu acho que não tá aqui, né. Vamos colocar. Year launched. E eu vou chamar igual aqui no nosso input. Year launched. Ok. Depois de year launched a gente vai ter o random boolean que é o nosso... Deixa eu só confirmar. É, na verdade aqui não vai aparecer. Mas deixa eu ver lá no vídeo. Opened, né. Published. Published eu já legitei, mas opened eu não me lembro. Então acho que a gente não tem ainda. Vamos colocar o opened aqui. Year launched. E... Opened.

**[15:38]** Opened, ok. Bom, certinho. Então aqui também a gente coloca opened. Perfeito, então. A gente vai verificar se o nosso repositório foi chamado dessa maneira, que é o que precisava ser chamado de fato, né. A gente também vai verificar se o nosso unit of work foi chamado também. Então, unit of work. Unit. Of work. Unit of work. Opa, na verdade unit of work mock, né. Verify se ele foi chamado. Verify. E aí, x. X pontos. Se ele foi chamado em qual? No commit, né. Commit. E aí esse commit ele vai trazer um cancellation token.

**[16:25]** Mas a gente pode receber qualquer cancellation token. Então vamos colocar it is n qualquer cancellation token, ok. Isso aqui ele vai verificar se chamou esse cara também. E aí por fim a gente vai pegar o nosso output, né. E verificar se o output está trazendo ali o que ele tem que trazer. Então, output. Principalmente não tem nada no output, né. Então a gente vai fazer a mesma coisa que a gente fez até aqui, né. No vídeo. Só que aí a gente consegue, eu acho, fazer um pouquinho melhor até. Vou colocar assim porque aí a gente vai fazer um bocadão. Então, o que eu quero verificar aqui. Na verdade seria o input, né. Então o que eu quero verificar. Bom, o title tem que bater. Vamos primeiro pegar aqui e fazer o nosso output.id. Esse cara, né. Should.

**[17:13]** Be. Not empty. É esse, né. Should be not empty. Ok, que ele não pode ser vazio, né. É should not be empty ou should be not empty. Agora eu fiquei na dúvida. Deixa eu gerar um vídeo aqui só para. var i. Igual a vídeo. E até para já trazer também a lib, né. i. Should. Be. Should be not. Should be not empty. Na verdade é should not be empty, né. Então beleza. Should not be empty.

**[17:59]** Should. Not be. Empty. Ok. E vamos colocar também a data, né. Aqui. Lá no nosso vídeo a gente tem o created date. Created at. Que a gente vai ter a mesma coisa aqui também no nosso teste. Então vai ser o output.createdAt. Should be not empty também. Tem que vir preenchido, né. E aí a gente puxa aqui o output, né. Então eu posso puxar até esse cara. Output.title. Should. Be. Input title. Ok. Output. Novamente. Já vou colocar.

**[18:44]** Colocar em todos aqui. E aqui. Aqui. Beleza. Então o nosso output.published. Novamente também. Should. Be. Nosso input.published. Ok. Nosso output.description a mesma coisa. Should. Be. Input.description. Duration. Mesma coisa. Should. Be. Input.duration. Mesma. Rating. Ponto. Should. Be.

**[19:30]** Input.rating. Ok. Aqui no. Output.id. Tampouco. Output.id. Tampouco. Output.id. Tampouco. Should. Ah, esse é o que a gente já testou ali, né? Então, your own should. Mesma coisa. Ponto. Should. Opa. Should. Be. Esse carinha aqui. E também o open é a mesma coisa, né? Ponto. Should. Be. Open. Perfeito.

**[20:15]** Então são esses carinhas aqui. Vamos tirar esses caras aqui. Beleza. Estão aqui. A gente acabou instanciando a galera que a gente precisa. Depois a gente criou o nosso handle. Criou o nosso user case, na verdade. Chamou o handle e verificou aqui. Tanto se o repository foi chamado. Se o nosso unit of work foi chamado. E também se o nosso output está certinho conforme a gente esperava. Beleza? Bom, o teste do nosso user case de create video é esse. E na próxima aula a gente parte para implementar de fato ele. Beleza? Obrigado por estar comigo mais uma aula. E até a próxima. Valeu. Abração.

---

← [Setup testes Create Video](../m16-videos-use-cases/f336-m16-a02-setup-testes-create-video.md) · [Criando o Input e o Output do CreateVideo com records](../m16-videos-use-cases/f336-m16-a04-criando-o-input-e-o-output-do-createvideo-com.md) →
