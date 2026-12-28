---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 27
titulo: "Testando o retorno dos relacionamentos"
duracao: "12:21"
status: transcrita
conteudo_id: 8817
video_id: "275806ef-2aee-40ac-a000-db9a07dd0963"
temas: []
---

# Testando o retorno dos relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Testando a Ordenação do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a26-testando-a-ordenacao-do-listgenres.md) · [Introdução ao capítulo Entidade CastMember](../m11-dominio-castmembers/f336-m11-a01-introducao-ao-capitulo-entidade-castmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nesta aula a gente vai dar para o segmento e testar os relacionamentos. Mas para isso a gente vai criar um novo teste aqui. Vai ser baseado nesse nosso primeiro teste, mas a gente vai criar um segundo só para focar nos relacionamentos, nesse cara aqui. Criamos esse cara, ok. Então ele vai ser o nosso ListWithRelations. ListWithRelations, ok. Vou ali no Get, no nosso teste que a gente fez o Get, para pegar uma base com relacionamentos. Vamos ver. Este aqui, né, gerei categorias. Expecto de adicionar as categorias em um cara específico, mas na verdade eu quero adicionar em vários caras específicos.

**[00:49]** Vamos ver se a gente tem algum aqui que tem vários. Eu vou, na verdade, então pegar uma base lá no nosso teste. Ah, na verdade eu quero o teste de integração. Deixa eu ver aqui o nosso teste de end-to-end mesmo. API, Genre, Get Genre. Get Genre, API, Test, ok. Vamos ver um aqui que eu trago categorias também. Exemplo, Categories. Isso aí, eu passo e coloco categorias em todos os gêneros. Depois de Genre, Categories, eu crio os itens e insiro. Então, isso é o que eu preciso. Todos esses carinhas aqui. Vamos lá no nosso List Genres, API, Test aqui. Ok.

**[01:34]** Vou trazer novamente aqui. Deixa separado para você poder ver. Ok. Então, o exemplo Genres que eu tinha aqui. Ok. Já gerei ali em cima. Inclusive, gerei bem mais. Exemplo Genres. Aí eu vou gerar 10. Na verdade, eu vou gerar 15, né. Vou pegar o Target. Na verdade, aqui eu não preciso de Target, né. Eu não vou bater em nenhum específico. Então, para cada Genre, eu vou relacionar as categorias que eu gerei aqui também. Ok. E aqui, Genres, Categories, né. É o módulo lá da nossa infra. Eu vou trazer para cá para a gente estar criando ele. Criando vários dele para estar inserindo. Então, vou inserir aqui Categories, Persistence e Insert Genre, Categories, né.

**[02:21]** Que é o relacionamento. Ok. E aqui eu vou criar o meu Input. Então, não preciso de mais nada aqui. Meu Input vai apenas para pegar a paginação, né. Eu não preciso. Eu posso pegar até 10 aqui no caso. Vou deixar o Count para pegar todos. Ok. Então, beleza. API Client. Ok. Vou bater lá dando um Get. Certinho. Bom, até aqui, então, em tese, tudo vai funcionar ok, né. Eu não estou testando o relacionamento ainda, mas eu vou vir aqui então. Só rodar para a gente ver que está tudo funcionando ok. Até então. Vem aqui, antes que o end. Ah, o nosso teste não apareceu ainda. Vamos ver aqui se ele vai aparecer. Tem que dar um Rebuild aqui então para ver se ele aparece.

**[03:09]** Vamos vir aqui no nosso teste e dar um Rebuild. Ok. Tchá, tchá, Rebuildando. Confirmar aqui se eu realmente dei um nome diferente para esse cara. List. Está no meu List. Está ok. List Refrigeration, List Refrigeration. Bom, era para aparecer Generous, List Generous. Era para ele aparecer aqui sim.

**[04:01]** Bom, deixa eu só ver o que está rolando então. Vou dar um Run All, que aí ele vai. Ele vai Rebuildar e vai reler os testes. Então, acho que é só um pouquinho de lentidão no Visual Studio. Mas já, já. Já certinho. Vamos lá. Está rodando aí. List Generous aqui. Ah, na verdade ele apareceu sim. Apareceu aqui dentro. Eu que estava... Achei que ele ia flaggear aqui por fora. Mas vou. Vamos só esperar ele terminar de rodar. Bom, na verdade ele precisa, né? Está aqui, ele vai rodar esse carinha e a gente já vai verificar se está passando ou não.

**[04:47]** Na verdade ele acabou pegando dois, né? O Empty when there are no items. E o nosso List Generous mesmo. Vamos só confirmar se está passando, tudo bonitinho. Ok. Que bom que já roda tudo, porque a gente já garante que está tudo ok, tudo rodando. Beleza, 13 já passaram, 15. Bom, é, vai demorar um pouquinho, mas já já a gente volta então. Enquanto o teste vai rodando ali, a gente já sabe aqui que a gente vai precisar checar também as categorias de cada item, né? Aqui vai passar em cada item, Created At, aqui a gente deu um Trim. E aí para cada item a gente vai pegar as categorias daquele cara.

**[05:34]** E aí eu realmente preciso bater com, por exemplo, a item aqui. E também pegar a categoria e verificar se o nome dela está batendo no Square Enix. Então, a primeira coisa que eu vou fazer vai ser o Square Categories Related, na verdade, Related Categories Ids, né? Os Ids das categorias relacionadas. Que eu vou pegar o nome do item. Categories .Select Para eu pegar os Ids das categorias. Porque a gente lembra que o nosso Categories ele vem com um com um Id e com um nome. Porque a gente vai precisar desse carinha no nosso front-end ali.

**[06:20]** O nosso desenho aí do caso de uso. O nosso front-end vai precisar desse cara pra estar na tela. Ok? Então aqui eu vou pegar somente o Id. Então, x.id E aí eu dou um ToList. Mas eu vou apenas quebrar aqui pra ficar mais fácil. E aqui então, dou um ToList. Ok. Então aqui eu peguei o que retornou. Related Categories Ids ou Outputs, né? Related, Outputs, Categories Ids. Na verdade... É, na verdade aqui dá pra saber, né? Eu ia por Output A e tem Related mas ia ficar muito grande. Mas aqui dá pra saber que é referente a esse item. Então o que eu venho aqui, eu pego esse cara. .Should .Be .Equivalent to .Should Be .Equivalent to Ah, na verdade o Output Should Be já vai ter, né?

**[07:17]** Equivalent .Should Be Equivalent to Ok. Tem que ser equivalente a quem? Equivalente ao nosso ExampleItem.CategoriesIds ExampleItem. Na verdade .Categories, né? Que são os Ids. .Categories Que já são os Ids. Ok? Então aqui pelo menos eu já tô batendo os Ids e vendo se os Ids estão batendo. Vamos ver aqui se tudo passou. E perfeito, tudo passou bonitinho igual a gente esperava que passasse mesmo. Então, bom, ok. Eu já bati ali, deu tudo certo mesmo. E agora então eu vou apenas passar na categoria verificando se a categoria tá ok. Então o que eu farei? Na verdade nem o Related, né? Eu vou no Output Item mesmo.

**[08:03]** Output Item .Categories .ForEach Na verdade aqui esse Categories Ele é um read-only list, né? Então acho que eu não vou conseguir dar um ForEach nele, mas eu acho que eu vou dar um ToList Só pra facilitar. E aí eu dou um ForEach ForEach Pra cada categoria que tiver aqui dentro, né? Esse carinha eu vou chamar de Output Category Output Related Category Related Category Eu vou fazer o seguinte, pra cada carinha desse. Vou vir aqui então e vou procurar a categoria referente a esse cara, né?

**[08:53]** var exampleCategory vai ser igual as nossas categorias que a gente tem aqui em cima as exampleCategories .Find E aqui eu passo a nossa busca, né? Que eu quero uma que o ID bata seja igual a esse carinha que eu peguei aqui agora Output Related Category .ID Ok Passo isso aqui Beleza Bom, agora de posse a primeira coisa que eu faço exemploCategory .Should .NotBeNull Eu não quero que seja nulo esse cara, eu quero que ele tenha encontrado alguém Então, uma vez que ele encontrou alguém Bom, eu não preciso verificar o ID porque eu peguei pelo ID, então eu sei que o ID vai bater Mas eu preciso verificar Na verdade não o exemplo, né?

**[09:51]** O nosso Output Related Category Eu preciso verificar se o nome está batendo .Name .Should .Be E tem que ser o nosso exemploCategory.Name exemploCategory.Name Ok Bom, aqui ele está reclamando só porque esse cara pode ser nulo, mas eu já testei o nulo aqui em cima. Então, perfeito O que eu fiz? Eu verifiquei se os IDs estão batendo, mas eu fiz em cada categoria pra verificar se o nome que está trazendo está certinho Vamos rodar esse cara pra ver se vai passar novamente Então, aqui é o ListRelations Vamos rodar novamente e ver se vai se vai passar certinho Se ele realmente está listando com o nome certinho e tudo certinho, igual o que a gente gerou ali em cima dos ID imposto Vamos ver Ok, começando a rodar E perfeito, rodou Passando. Então, ok, a gente testou os relacionamentos e aqui a gente chega por fim, então no nosso UltimatePoint, a gente já fez aqui o created do Genre, deletar um gênero pegar um gênero específico listar os gêneros e atualizar o gênero Então, a gente fez todas as operações que a gente precisava com o gênero Então, a gente chega ao fim desse capítulo e também ao fim de todos os processos as features que o nosso gênero vai ter relacionadas ao gênero as features relacionadas ao gênero, que é criar, cadastrar, criar relacionamento e assim por diante, tudo belezinha Se eventualmente no futuro, nas próximas

**[11:31]** features que a gente for fazer, a gente esbarrar com alguma feature a gente volta aqui e implementa, mas de maneira geral, do gênero a gente fechou as features que a gente precisava implementar Beleza! Então, na próxima hora a gente a parte ali para o novo capítulo e a gente foca na entidade de raiz de agregação CastMember que são os membros do elenco dos filmes. E, foi muito bom espero que vocês tenham curtido esse capítulo Na verdade, na parte de teste aqui, a gente acabou que não não teve tanto aprendizado, teve mais uma fixação a gente acabou repassando todos os testes que a gente fez ali antes e também aqui eu já aproveitei para, teve bastante control cena, porque a gente já passou já viu e reviu ali alguns desses testes, então a gente acabou só pegando ali as bases e trazendo aqui e encaixando Mas bom, espero que vocês tenham gostado e até a próxima aula até o próximo capítulo, beleza?

**[12:19]** Abração e até lá!

---

← [Testando a Ordenação do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a26-testando-a-ordenacao-do-listgenres.md) · [Introdução ao capítulo Entidade CastMember](../m11-dominio-castmembers/f336-m11-a01-introducao-ao-capitulo-entidade-castmember.md) →
