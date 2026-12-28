---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 25
titulo: "Teste integrado do use case GetGenre quando há o item"
duracao: "10:58"
status: transcrita
conteudo_id: 8513
video_id: "421d1185-4c9c-4df2-a8aa-062c31a67f15"
temas: []
---

# Teste integrado do use case GetGenre quando há o item

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Setup do teste do use case GetGenre](../m09-genres-infra-interface-adapters/f336-m09-a24-setup-do-teste-do-use-case-getgenre.md) · [Teste integrado UseCase GetGenre quando não há items](../m09-genres-infra-interface-adapters/f336-m09-a26-teste-integrado-usecase-getgenre-quando-nao-ha.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas. E bora lá então fazer o nosso teste do Get-Generate, ok? Então, bom, vou fechar esses carinhas aqui que a gente criou. Vou abrir aqui o nosso Get-Generate teste. E vamos criar o nosso primeiro teste, ok? Deixa eu só pegar como que eu fiz aqui os nomes do Category. Create Category. Vamos pegar o Get-Category, Get-Test. Deixa eu só pegar o FactRetreat pra gente fazer igual. FactRetreat, displayName, nameOf, Get-Generate, né? Vamos lá, public void Get-Generate. Get-Generate, ok.

**[00:46]** É, a gente já sabe aí que ele vai ser assíntomo, né? Async, e vai retornar um test. Beleza, acho que o teste a gente tem que importar. Belezinha, Get-Generate. Então, vamos aqui, Get-Generate. Ok, integration, application, Get-Generate, useCase. Get-Generate, useCase. Beleza? Bom, seguindo aqui então o Get-Generate, o que a gente precisa fazer primeiro? Primeiro a gente vai gerar uma lista de gêneros, né? Pra cadastrar o banco de dados aí do nosso teste, né? Então, primeiramente eu vou precisar de uma lista de gêneros. var gêneros vai ser igual a gêneros.list, gêneros.exampleList, correto.

**[01:33]** ExampleList vai ser igual a nossa fixture.getGenerateExampleList. Ok, Get-GenerateExampleList, né? Eu não tenho ainda, minha fixture não tem nada. O que eu farei, porque, bom, tanto gerar um gênero quanto gerar uma lista é algo que não é específico do Get-Generate, é algo que é específico aí dos... Na verdade, é geral para todos os testes ali dos useCase. Então, eu vou pegar uma base lá, do que a gente fez aqui na infra, na nossa repository, gênero repository, aqui na nossa fixture da infra, porque ele já tem bastante coisa legal. Get-VariedGeneralName, Get-RandomBoolean, Get-ExampleGeneral e Get-ExampleListGeneral.

**[02:20]** Esses carinhas aqui a gente leva para a nossa fixture daqui. Ah, mentira, na verdade, conforme eu falei, para a nossa fixture, que é genérica para todos os useCases de gênero. Ok, aqui a gente vai ter que importar algumas coisinhas. A gente vai ter que trazer esse cara, mas vamos importar o reset. Ok, aqui também, aqui também. Ok, o DomainEntity a gente vai colocar aqui agora. UsingDomainEntity, vai ser igual ao nosso Cycle, FoodFlix, Catalogue. Aqui a gente parte o DomainEntity.

**[03:10]** E belezinha, DomainEntity. Ok, então agora a gente já tem aqui o nosso Get-ExampleListGeneral, que eu acho que eu coloquei outro nome. Get-GeneralExampleList, vamos trocar o nome que já estava. Get-ExampleListGeneral, beleza, Get-ExampleListGeneral. Ok, agora tem uma lista de gêneros aqui. O que eu farei? Eu vou pegar um específico, var. Na verdade eu vou colocar 10 aqui, só para eu ter certeza. E eu vou colocar aqui o expectedGeneral, vai ser igual ao quinto dessa lista. Vou pegar o quinto aqui. Como eu sei que vai ter 10, então eu pego o quinto.

**[03:56]** E vamos cadastrar esses caras. Para cadastrar esses carinhas, a gente vai ter que trazer o dbContext. var dbContext, eu vou chamar esse aqui de ArrangeDbContext, que vai ser igual a nossa fixture.createDbContext. Isso a gente já tem ali. CreateDbContext, porque veio da nossa BaseFixture. Ok, dbArrangeContext, ponto. Aqui eu vou dar um Add, na verdade eu vou trazer aqui os nossos gêneros. gêneros, ponto. AddRangeAsync, e aqui eu passo a nossa lista, que vai ser gêneros.exampleList. Ok, gêneros.exampleList. Aqui a gente dá um Await. Belezinha até aqui.

**[04:41]** E já na sequência a gente dá um dbArrangeContext.saveChanges. SaveChangesAsync. Belezinha. Vamos dar um Await aqui. Certo? Perfeito até aqui. Agora a gente já cadastrou esse carinha. Vamos criar o nosso useCase. var useCase vai ser igual a um novo getGemera useCase. Vamos só ver aqui. Na verdade é getGemera, não tem um useCase aqui não, não tem um suffix. E a gente puxa aqui, getGemera que vem lá da application, useCase, gênero, getGemera. Isso mesmo. Então a gente, vamos ver aqui o que ele precisa para a gente estar criando.

**[05:28]** Ele trouxe? Acho que ele trouxe, só ver o que ele está dando de erro. getGemera é a namespace. Ah, verdade, vamos colocar aqui também. using useCase igual é que eu pego e coloco aqui. useCase.getGemera Ok, agora sim. E aqui eu preciso de um. De um? De um GemeraRepository. Tendo isso, vamos já criar aqui então um var GemeraRepository E para criar esse GemeraRepository eu vou fazer aqui Ah, na verdade, já criando esse repositório eu poderia eu poderia já passar ali para a nossa nossa fixture, mas por enquanto vamos deixar aqui.

**[06:19]** Vai ter um new GemeraRepository Esse aqui a gente traz lá dos nossos repositórios ali, né, da infra. Belezinha, e ele espera receber um DBContext E aqui a gente vai criar um novo DBContext fixer. Só para não ter cache e nada assim. Porém aqui a gente passa true para manter o estado. Manter aqui. A gente teve o DBArrangeContext que foi para a gente cadastrar e aqui a gente criou um novo DBContext só para evitar qualquer tipo de cache, qualquer coisa assim, né. Nosso useCase aí então ele precisava do repositório, agora a gente tem um repositório. Venho aqui e passo o repositório para ele. Ok. E eu também vou precisar de um input, né. var input igual a que vai ser o nosso useCase.getGemeraInput E esse cara, ele recebe um id de um Gemera que o id do Gemera vai ser o nosso xTagGemera xTagGemera.id Ok.

**[07:26]** Ah, ele só está dando um erro aqui. O que ele está falando? Não invoca o Member. getGemeraInput cannot be used like a method. Ah, é verdade, né. New. Esqueci desse ponto. Dessa pequena parte, né. Importantíssima. Ok. Então, input, né. Gerei o input, gerei o useCase. Então agora eu vou para o act, né. O meu act vai ser var output vai ser igual ao meu useCase useCase.handle E esse handle vai ser o meu input primeiro. Meu input, vírgula um CancelationToken, né. CancelationToken.none Vou só importar esse CancelationToken aqui.

**[08:17]** Ok. Ah, e esse handle também, ele é assíncrono, né. Então eu vou dar um await aqui para eu não puxar, na verdade, a task. E ok, agora então ele executou e eu entro na parte onde eu vou dar o meu onde eu vou dar o meu assert, né. As minhas asserts são isso. Então vamos lá. Opa, só preciso descer aqui. Output. Então, eu quero que o output ele seja, não seja nulo, né. Should not be null. Should. Deixa eu só. Should not be null. Não deve ser nulo. Ok. E também o output. O id.

**[09:02]** Deve ser o id que eu passei. Should be. O id que eu passei. Na verdade, eu já pego o expected general. E aí a gente já consegue comparar direto com ele. Expected general id. E aí por diante. A gente vai. O name também. Name. Tem que bater com o name. Também o id aqui. Na verdade, o nosso. Fazer o que mais que a gente tem aqui. O isActive. Tem que bater com o isActive também. Que eu salvei. IsActive. Tem que bater com o isActive. Ok. É o id, o name e o createdAt. CreatedAt. Tem que bater também com o createdAt que eu criei. Opa. CreatedAt daquele cara.

**[09:48]** Ok. E é isso então. Tudo aqui tem que estar batendo. Para a gente ver que está tudo certinho. E em tese está tudo certo. Vamos ver. Vamos rodar esse teste aqui. Para ver se realmente ele vai passar. Integration. Esse carinha aqui é o carinha novo. E vamos rodar aí o nosso getGeneral para ver. E está lá. De fato passou. Ele realmente já executou. Aqui a gente não precisa implementar na verdade. Eu acabei falando na última aula que a gente ia implementar também. Mas na verdade a gente já implementou. A gente só vai colocar o teste de integração para ver se realmente está tudo rodando. Porque agora a gente está testando a integração do nosso use case com o GemaRepository realmente. E ver se está tudo rodando ali redondo. Ok. E bom.

**[10:33]** O get pelo menos a gente já verificou. Realmente a gente cadastrou dez carinhas. Pegou um carinha específico. E ele realmente deu certinho. Trouxe bonitinho. Na próxima aula a gente parte para os próximos testes referentes ainda ao Gema. A gente tem que testar o relacionamento. A gente tem que testar também a questão de quando não encontrar. E vai ser os próximos testes que a gente vai testar aí. Beleza? Muito obrigado por estar comigo e até a próxima aula. Valeu. Abração.

---

← [Setup do teste do use case GetGenre](../m09-genres-infra-interface-adapters/f336-m09-a24-setup-do-teste-do-use-case-getgenre.md) · [Teste integrado UseCase GetGenre quando não há items](../m09-genres-infra-interface-adapters/f336-m09-a26-teste-integrado-usecase-getgenre-quando-nao-ha.md) →
