---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 2
titulo: "Setup para os testes end to end do Genre"
duracao: "09:32"
status: transcrita
conteudo_id: 8679
video_id: "ffc473da-3577-42f1-9853-4f228bd38356"
temas: []
---

# Setup para os testes end to end do Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Introdução ao capítulo](../m10-genres-api-interface-adapters/f336-m10-a01-introducao-ao-capitulo.md) · [Teste do endpoint de detalhes de um Genre](../m10-genres-api-interface-adapters/f336-m10-a03-teste-do-endpoint-de-detalhes-de-um-genre.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nesta aula o que a gente vai dar para o segmento é que a gente vai destartar os nossos testes end-to-end relacionados ao gênero, os endpoints relacionados ao gênero. A gente vai destartar com o get gênero, que na verdade é o endpoint de detalhamento, aquele endpoint de um get, passando o id de um gênero e me retorna os detalhes daquele gênero, o nome, enfim, citativo, enfim, os detalhes daquele gênero, beleza? Então é por esse endpoint que a gente vai estar destartando. Então vamos aqui no nosso teste, nossos testes end-to-end, a gente já tem o API aqui, Category, né? A gente vai criar um cara novo que vai ser o nosso Genre, Genre, ok? E a gente vai seguir a mesma estrutura aqui, a gente tem um common aqui, vamos lá, vamos criar esse common, pass, common, ok?

**[00:49]** E aqui no common do Category a gente tem um CategoryBaseFixed e um CategoryPersistence, ok? E esse CategoryPersistence, não sei se vocês se lembram, mas é uma classe que a gente criou para a gente fazer uma abstração, né? Para não ficar usando o Entity Framework direto ali, né? Foi apenas para demonstrar uma outra maneira de fazer e vamos seguir esse padrão. Então talvez lá nos nossos testes de integração vocês se tenham incomodado do Entity Framework direto ali nos testes e achem que talvez seria legal uma abstração, por isso que eu aqui, nesse end-to-end, eu trouxe essa maneira de fazer. São duas maneiras de fazer, as duas são válidas, se eu quisesse colocar aqui, se você quiser também colocar direto o Entity Framework nos testes, não tem importância, né? É uma maneira de fazer, enfim, das várias maneiras que tem. Vamos lá, então. Eu vou criar aqui, eu vou seguir o padrão como a gente iniciou. Vou criar primeiramente um GeneralBaseFixer, né?

**[01:38]** Vamos lá. Opa, não é fácil não, né? Vamos criar, na verdade, uma classe. Que vai ser a nossa GeneralBaseFixer. Opa. GeneralBaseFixer. Beleza, GeneralBaseFixer está aí. Ok. A gente deixa ela como public aqui, remove toda essa galera. E belezinha. Eu acho que a gente tem um BaseFixer aqui, né? BaseFixer. Fixer. Using. Beleza, BaseFixer, a gente tem mesmo.

**[02:23]** E ok. Vamos criar também a nossa GeneralPersistence, igual a gente fez a outra parte ali. Vamos criar uma nova classe, que vai ser a nossa GeneralPersistence. GeneralPersistence. Ok. Deixa esse cara como public também. Public. Ok, deixa essa galera aqui. Beleza. Bom, GeneralBaseFixer está aqui e o nosso GeneralPersistence também. Ok. Só pegar aqui do nosso GeneralBaseFixer, esse carinha aqui, a gente criou a Persistence, passando para ela um CreateDbContext, foi isso que a gente fez. Então, a gente vai fazer algo parecido, porém vamos ver aqui na Persistence como que a gente está fazendo ela, né?

**[03:11]** A gente tem um Context aí, que vai ser um Context privado, que a gente recebe por injeção, e a injeção aqui dele. A gente vai fazer exatamente a mesma coisa. E depois eu tenho vários métodos, inclusive eu tenho na verdade um SearchList e um GetBack. São os dois métodos que a gente vai ter também. Eu vou acabar trazendo só esse cara, a gente vai implementando conforme a gente for precisando. Então, eu vou pegar somente por enquanto aqui o setupzinho inicial que a gente precisa para esse cara, né? Aqui vai ser o nosso GeneralPersistence, vou fazer esse cara, vou só renomear aqui e dar o import desse cara. Beleza? Então, ok. Eu pego o Context e coloco o Context aqui, injeto o Context nesse cara. Do lado da nossa BaseFixer, se a gente lembra bem, a gente vai ter aqui um PublicPersistence, né?

**[04:00]** Eu posso até colocar como Prop, Prop, opa, Prop, que vai ser o GeneralPersistence, GeneralPersistence, que eu chamei de Persistence, Persistence, e no nosso construtor a gente cria um cara desse. Nosso GeneralBaseFixer, a gente cria esse carinha, na verdade eu chamo Base, que será? Base, e também crio o Persistence, né? O Persistence vai ser igual a new GeneralPersistence, ok, e aqui eu dou um CreateDbContext, CreateDbContext.

**[04:47]** Perfeito, ok, eu vou criar uma nova GeneralPersistence com o DbContext aqui. Belezinha? Então, bom, o plano desse setup inicial aqui está ok. Vamos lá fazer o setup já do nosso teste, né? Que vai ser o Get, conforme eu falei, vai ser o nosso GetGeneral, vamos lá, Add, GetGeneral aqui, e a gente vai seguir. Da mesma forma que a gente seguiu nos outros também, né? A gente sempre tem uma fixture e um carinha. A diferença é que a gente colocou o sufixo API, então ficou GetGeneral, API, Test. GetCategory, API, Test. Ok, então vamos lá. Vamos lá, Add, Class. Colocar esse carinha. GetGeneral, API, Test aqui.

**[05:37]** Belezinha? Ok, a gente pode colocar esse carinha com o public. O teste aqui vai ser teste mesmo. Belezinha? E agora a gente vai ter o nosso também, GetGeneral, API, Test, Fixture. Vou até copiar o nome aqui para ficar mais fácil. Vamos lá, Add, New Class. GetGeneral, API, Test, Fixture. Ok. Então aqui, né? Public esse cara. Vou remover esses carinhas daqui. Belezinha? GetGeneral, Base, Fixture. Ok. GetGeneral, Base, Fixture, né?

**[06:23]** Ele acaba que eu acho que ele está retornado por causa do construtor. Vamos gerar o construtor aqui. Add, Debugger, Display. Stretch, Database. Bom, vamos gerar o construtor só para ver se ele para de retornar. Esse cara vai executar o Base. Beleza. E abre e fecha. Public. Opa. Bom, vamos tirar aqui esse Base então. Ah, na verdade, é porque esse cara aqui eu acredito que eu deveria ter colocado ele public também. Vamos ver aqui. Vamos voltar aqui. Esse cara aqui executa o Base. Ah, isso. É, tinha que ser public, né? Ok, agora ele é public, ele já executa o Base lá.

**[07:09]** E já estarta o nosso, pelo menos o nosso Persistence. E até aqui eu acho que está ok. Vamos partir ali para o nosso teste mesmo então. Aqui o GetGeneral API Test. A gente vai fazer nele, né? A gente vai criar aqui um private. Ah, na verdade, aqui ainda falta a gente colocar aquelas questões. Vamos lá. A gente falta fazer aqui o Collection. Vou puxar esse cara. E vou criar o Public Class. Public Class. Esse cara aqui, Collection. Collection. E vai herdado o nosso Collection Fixture. Collection Fixture. E aqui dentro a gente coloca esse cara. Vamos lá.

**[07:58]** Trazer do XUnit. Collection Fixture, na verdade. E a gente sobe e fecha. E aqui eu coloco que é um Collection Definition. Collection Definition. Ok. Name of. Mais esse cara. Belezinha. Então, ok. Minha Collection está aí. Minha Fixture está aí. A gente só precisa colocar lá no nosso GetGeneral. Beleza. Então vem aqui. Avisa aqui a Collection que ele vai usar. Colocar. Collection. E o Name of. Esse carinha. Beleza. Vamos trazer aqui o XUnit. Aqui eu vou ter um Private. Nossa Collection. Nossa Fixture, na verdade.

**[08:44]** Nossa Fixture. E eu já quero um Constructor aqui. Colocando ela. Generate Constructor. Beleza. Eu posso fazer sem o Body. Posso fazer assim. E belezinha. Então, pelo menos o Setup inicial para o nosso teste está ok. A gente já tem aqui a nossa API Test Fixture. Já temos a estrutura de pastinha. E agora é escrever o teste de fato. Beleza. Mas para essa aula não se estender muito acho que escrever o teste vai ser um pouquinho demorado ali. Então a gente escreve o teste na próxima aula. Beleza. Nessa aula a gente preparou a base. Na próxima aula a gente parte para escrever o nosso primeiro teste. Que é o GetGemR. O endpoint de atalhamento. Beleza. Bom, até a próxima aula então. Obrigadão.

**[09:30]** Abraço. Valeu.

---

← [Introdução ao capítulo](../m10-genres-api-interface-adapters/f336-m10-a01-introducao-ao-capitulo.md) · [Teste do endpoint de detalhes de um Genre](../m10-genres-api-interface-adapters/f336-m10-a03-teste-do-endpoint-de-detalhes-de-um-genre.md) →
