---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 40
titulo: "Teste integrado ListGenres"
duracao: "16:18"
status: transcrita
conteudo_id: 8610
video_id: "2d9c4552-73c6-47d1-a216-2bb6c2839835"
temas: []
---

# Teste integrado ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado DeleteGenre verificando exclusão das relações](../m09-genres-infra-interface-adapters/f336-m09-a39-teste-integrado-deletegenre-verificando-exclusao.md) · [Teste integrado ListGenres quando não há gêneros cadastrados](../m09-genres-infra-interface-adapters/f336-m09-a41-teste-integrado-listgenres-quando-nao-ha-generos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento aí, né, e partir do nosso último use case aí referente às gêneras que falta testar. E esse nosso último use case é o ListGenerals. Ok? Então, vamos lá. Vamos criar aqui nos nossos testes, né, Integration, Application, UseCase, Gênera, e aí a gente vai criar o nosso ListGeneral aqui também. A gente vai fazer aquele setup que a gente sempre faz. Vamos lá. ListGenerals. Ok. É ListGenerals, né? Deixa eu só confirmar aqui na Application. UseCase, Gênera, ListGenerals. Beleza. ListGenerals, então, é desculpe, maluquice. E aqui a gente vai fazer o ListGeneralsTest, né, e o ListGeneralsTestFixer.

**[00:52]** Mas aqui vamos só ajeitar essa carinha, vai ser public. Deixa essa carinha aqui. Beleza. Certinho. Agora vamos criar, então, a nossa fixer. ListGeneralsTestFixer. Beleza. ListGeneralsTestFixer. Esse cara vai ser public. Public. Belezinha. Aqui eu vou arrancar esses caras. Beleza. Tamo bem. Vamos lá. Esse cara aqui ele vai herdar do nosso Gênera. UseCasesBaseFixer. Correto? Isso mesmo. Vamos lá. Ver se ele encontra. Encontrou. Belezinha. E esse cara aqui a gente vai criar a Collection também. Então vamos lá.

**[01:37]** Public class ListGeneralsTestFixerCollection. Collection. Que vai ser uma implementação daqui. CollectionFixer. CollectionFixer, né? Ok. Excellent. Aqui também falar com a CollectionDefinition. CollectionDefinition. Beleza. NameOf. E aí passa aqui o nome da nossa Collection. Belezinha. Ok. Até aqui tudo certinho. Belezinha. CollectionDefinition. NameOf. ListGeneralsTestFixer. Beleza. Vamos então partir lá pra nossa classe do teste. ListGeneralsTest.

**[02:22]** Só fechar esses outros carinhas aqui. Ok. Aqui no teste a gente só vai analisar qual que é a Collection. Collection. Ok. NameOf. E aí eu passo o nome da nossa Fixer. Cliquei na Collection. Importo o XUnit. Belezinha. Vou fazer aqui também um private. Private. RedOnly. E passo a nossa Fixer. Fixer. Belezinha. E vamos criar um constructor pra injetar essa Fixer aí pra gente. Vamos criar aqui. GenerateConstructor. Beleza. Bom. Então só fazer esse cara como expression. Belezinha. Expression.

**[03:08]** Bom. Certinho então até aqui. Ok. ListGeneralsTestFixer. Aqui também está uma outra... Na verdade, injetando a Fixer. E aqui a gente vai fazer o primeiro teste. Na verdade vai ser somente ListGenerals. ListGenerals que vai ser simplão. Vai ser somente pra listar de fato alguns gêneros. Public. Void por enquanto. Belezinha aqui. Então ListGenerals. E o que eu vou fazer aqui? Eu vou cadastrar uma... Uma sequência de gêneros aí. Então vamos lá. Vai ser uma lista de gêneros. Opa. List. Trazer o list. Opa. Acho que eu dei um rename em algum lugar errado.

**[03:54]** Aí. Vamos buscar a list. Na verdade eu vou ter que passar alguma coisa aqui. Como o gêneros vai falar que o gênero já está aqui. Vamos criar. Vamos já dar o using aqui. Using.Domain.Entity. Igual a... Cycle.CodeFlix.Catalog.Domain.Entity. Beleza. Então aqui. Using.Domain.Entity.General. Ok. Vamos ver agora o que falta. Se tem ginarcos. Acho que agora está ok. Vamos no gêneros. Na verdade. ExampleGenerals.

**[04:39]** De exemplo aqui para o nosso teste. E aí eu pego a fixture. E dou um GetExampleGenerals. GetExampleListGenerals. Beleza. Aqui vai trazer bastante gêneros. Eu vou colocar 10. Vai trazer 10 gêneros para a gente. E aí eu pego esse cara. ExampleGenerals. E vamos cadastrar esse cara no nosso banco. Vamos primeiro criar um banco também. Que vai ser o nosso... CodeFlix.Catalog.DbContext. Que vai ser o nosso ArrangeDbContext. Que a gente vai pegar do fixture. fixture.CreateDbContext. Beleza. Vai criar um DbContext. Vamos importar esse cara aqui. Está usando ele. Belezinha. Está um ArrangeDbContext.

**[05:24]** E agora a gente cadastra essa galera toda aqui. Para a nossa persistência. E a gente passa aqui os nossos ExampleGenerals. ExampleGenerals. Ok. Aqui também vai ser asynchronous. Então vou dar um Await. E aí eu já coloco aqui um AsyncTest. AsyncTest. Ok. Beleza. Então AddRangeAsync. Ok. Já vai adicionar ali os meus genros. E aí eu dou um Await também para salvar esse cara. SaveChangesAsync. Beleza. Ok. Então agora...

**[06:09]** Bom, na persistência eu já tenho meus gêneros. Os meus gêneros de exemplo. E vamos lá então... Colocar aí o UseCase e o Input. Então primeiramente o UseCase. Vai ser o nosso ListGenerals. UseCase igual a new ListGenerals. Opa! ListGenerals. Acho que eu não preciso disso aqui não. Na verdade eu acho que ele está pegando o teste. O teste, na verdade, não. Vamos só ver aqui. ListGenerals. Ah, é que aqui ele fala, né? É uma namespace. Ok. Então vamos lá também fazer isso aqui com o nosso UseCase. Vamos lá.

**[06:55]** UseCase. Beleza. O site, a tag, aqui vai ser Application. Application.usecases.general.listgenerals. Ok. Então UseCase agora. Já está lendo a namespace correta. E beleza. ListGenerals. Aqui agora a gente vai precisar então de alguns carinhas, né? Um repositório apenas. GeneralRepository. Ah, serve somente o GeneralRepository. Está tranquilo. Vou criar aqui, né? New. GeneralRepository. E aí, para criar o nosso GeneralRepository, eu vou precisar de um DbContext, né? Mas como eu já tenho um DbContext aqui na UGXT, eu posso criar um novo DbContext.

**[07:41]** Como eu vou ter só um cara que vai usar ele para o nosso Act ali, para a ação do teste, então eu posso já vir direto a esse cara e dar um True para ele manter o estado, né? Então beleza. Ele vai criar aqui e vai usar esse cara ainda. Ok. Então aqui eu já tenho o nosso... Já cadastrei, já criei o UseCase, né? Vou criar agora o nosso input do UseCase, que vai ser UseCase. Nosso sublistGeneralsInput, que eu vou chamar de input. Vai ser igual a New. New. UseCase.GeneralInput. Beleza. E aqui a gente vai passar bastante coisinhas, mas na verdade a gente vai acabar deixando... Eu vou passar aqui o que era a página 1, né?

**[08:26]** E vai 20 por página. Já que eu tenho 10, é para ele trazer tudo já na primeira página ali. Beleza, então. Então, ok. Agora eu vou colocar aqui o meu output, né? Que vai ser um... Na verdade, o nosso output lá do Gema é uma lista de outputs, correto? Na verdade, vamos só confirmar aqui o list. Ah, tem um ListGeneralOutput, verdade. E é um paginate do ListOutput. Então, aqui vai ser na verdade um ListGeneralOutput. E aqui a gente importa ele. ListGeneralOutput. Beleza. Eu vou chamar de output, que vai ser igual ao nosso, né? Vamos lá. Wait. UseCase.Handle.

**[09:14]** Esse Handle vai receber o input que eu criei ali. Input. E um CancellationToken. CancellationToken.9 Só para não ter CancellationToken. Ok. Beleza. Vou passar assim, só para ficar um pouco mais vertical aí. Ficar mais fácil de vocês acompanharem. Beleza. Esse aqui é o Random, né? Na verdade, é Handle, né? Random. Random é para gerar Random. Esse aqui é o Handle aí. Então, eu vou precisar aqui verificar o Output. O Output não pode ser Null, né? Output should not be Null. Importar essa carinha. Esse é o nosso French Assertions.

**[10:01]** French Assertions. Not be Null. Ok. Output. Items. Should. HaveCount, né? HaveCount. Should. HaveCount. E aí, tem que ter o mesmo tanto aqui que eu tinha, né? ExampleGenerals.Count. Ok. Também, vamos verificar o restante. O nosso Output. Output.Page, né? CurrentPage.Page. Should be Null, né? Should. Be. Na verdade, vou colocar igual Input, né? Input.Page.

**[10:46]** Tem que bater. E aí, também o PerPage. Tem que bater aqui, né? PerPage. Igual Input.PerPage. PerPage. Também. Tem que bater. Ok. Os Items, né? A contagem bateu. E não somente a contagem bater, como também passar nos itens e verificar se os itens são aqueles mesmos, né? Então, vamos lá. O nosso Output.Items. Então, vamos lá no ForEach aqui. ForEach. Esse carinha é o ToRegion, né? Vou dar um ToList aqui, só pra gente conseguir fazer o... ToList. Opa, history não. ToList. Será que não vai ter o ToList? É, vou ter que usar o link pra dar o ToList, né? Mas, bom, só pra gente testar.

**[11:31]** O ToList. E aí, já vamos com o ForEach. E aqui nesse ForEach, a gente vai receber um Output, né? Esse item aqui, ele na verdade é o GeneralModelOutput. Então, vamos receber aqui o ModelOutput. Vai ser o Item, né? Vou chamar de Item. Output.Item, na verdade. Output.Item. E aí, esse Output.Item vai passar aqui. E pra cada Output.Item, eu preciso verificar o quê? Eu preciso fazer o... Preciso, na verdade, buscar esse item, né? Aqui no nosso... No nosso exemplo-general, né? Então, vou fazer aqui. Exemplo-general. Fine. E aí, eu tento pegar o...

**[12:18]** O mesmo IT aqui. .IT. Ok, na verdade... X.ID e bloco ID, né? Beleza. Na verdade, aqui... Na verdade, em vez disso, eu vou... Exemplo, né? Exemplo. Exemplo ID, né? X vai ficar meio difícil de entender. Ok? Então, aqui eu vou colocar o meu item, né? Que vai ser um General mesmo. General. Na verdade, vai ter que ser... Domain. EntityGeneral. E aí, o Exemplo. Vai ser igual a esse carinha. É, não esqueci o que eles chamam do Exemplo. Vai ser legal, né? Então, aqui eu vou por ExemploItem. ExemploItem.

**[13:04]** Beleza, aqui está a versão aqui. Find, né? Pode ser Nullable. Então, eu vou deixar esse cara também ser Nullable. Beleza, aqui eu vou dar o Find. Será que eu vou dar o Find inteiro aqui na linha de baixo? Belezinha. Então, eu primeiro verifico se o nosso ExemploItem... Opa! Exemplo... Item. Should... Not be Null. Ok, então deve ser Null, né? Segundo momento, eu vou verificar também... Uma vez que o meu ExemploItem não é Null... Aí eu verifico o meu OutputItem. Aí eu começo a verificar todos eles, né? Então, OutputItem. Ponto.

**[13:49]** Só para ver se é o mesmo, né? Name should be igual a... ExemploItem, na verdade. Exemplo... Item. Belezinha. E aqui ele fala que pode ser Null, né? Mas aqui eu dei um Show Not be Null. Então, eu posso confirmar aqui que ele não vai estar sendo Null. Beleza. Vamos verificar somente o Name e o IsActive aqui. Para também não ficar muito... IsActive. Opa! IsActive. Aqui, eu não preciso testar o ID, porque aqui eu já busquei pelo ID. Então, o ID deles vai ser igual. Só preciso verificar, né? Nome está batendo, IsActive está batendo também, Contagem está batendo. Então, é isso. Aqui, se ele passou, né?

**[14:34]** Se deu tudo certo até aqui, a contagem bateu. E se os itens estão respeitando aqui o Name e o IsActive certinho, é porque deu certo a distagem, né? Vamos rodar esse cara. Vamos lá, ProcurarDistagem. Ah, é. Na verdade, eu preciso colocar aqui, né? Coloquei novamente. Effect. Ok. O DisplayName.Effect vai ser o NameOf. E o nosso ListGenerous. Belezinha. E também tem aqui o Trace. Trace vai ser... Integration barra Application. Application. E aqui no próximo vai ser o... O favor vai ser o nome do UseCase, que é o ListGenerous, né?

**[15:21]** TraceUseCase. UseCase. Belezinha, então. Ok. Agora a gente já vai conseguir achar esse cara aqui. Está aqui. Vamos lá e ver se esse ListGenerous vai funcionar bonitinho. Vamos lá. E está aí. Belezinha. Funcionando. Bonitinho. Rodando. ListGenerous já. Redondo aí. Beleza. E bom, isso aí então. Na próxima aula a gente parte para os próximos testes. O primeiro teste é somente para ver se está listando bonitinho, se está certinho. E está. Ok. Nas próximas aulas a gente parte para os testes com os parâmetros, outros testes também dos cenários. Que, poxa, quando não tiver nada e assim por diante, né?

**[16:07]** Paginação também, busca pessoal. Então, é isso aí. Nas próximas aulas a gente parte para esses carinhas. Muito obrigado por estar comigo mais uma aula. Beleza? Abração e até a próxima. Valeu.

---

← [Teste integrado DeleteGenre verificando exclusão das relações](../m09-genres-infra-interface-adapters/f336-m09-a39-teste-integrado-deletegenre-verificando-exclusao.md) · [Teste integrado ListGenres quando não há gêneros cadastrados](../m09-genres-infra-interface-adapters/f336-m09-a41-teste-integrado-listgenres-quando-nao-ha-generos.md) →
