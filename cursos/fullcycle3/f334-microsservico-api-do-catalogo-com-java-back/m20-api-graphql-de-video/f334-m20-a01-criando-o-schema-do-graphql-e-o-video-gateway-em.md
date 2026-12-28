---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de video"
aula: 1
titulo: "Criando o schema do graphql e o video gateway em memória"
duracao: "14:23"
status: transcrita
conteudo_id: 12665
video_id: "933a62c7-af29-4ee3-ab9d-4c2c53608f05"
temas: []
---

# Criando o schema do graphql e o video gateway em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de video](f334-m20-api-graphql-de-video.md)

← [Configurando os beans dos usecases de video parte 2](../m19-agregado-video/f334-m19-a15-configurando-os-beans-dos-usecases-de-video-parte.md) · [Testes integrados da query de video](../m20-api-graphql-de-video/f334-m20-a02-testes-integrados-da-query-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos bem-vindos a mais uma aula e hoje a gente está começando um módulo novo, então vamos gateway no Elasticsearch. Então, bora lá. Como que a gente vai começar aqui? Vamos começar mais simples. Antes da gente entrar direto no GraphQL, vamos fazer a implementação do Gateway para a gente já visualizar o contexto do Spring funcionando como deveria.

**[00:52]** Então, video in memory gateway. Deixa eu só ver se esse é o padrão que estou seguindo que eu já esqueci em memory é isso mesmo implement video gateway e vou trazer todos os métodos aqui show de bola beleza, eu vou colocar aqui com arroba component só pra começar a funcionar e vai a gente até porque pode implementar ele aqui não tem problema a gente já deixa ele bonitinho então as roupas ring para vídeo dever vamos inicializar aqui no construtor vamos deixar por enquanto toda vez que inicializa aqui ele inicializa com um novo cara aqui basicamente a gente vai devolver o vídeo e vamos inserir no banco de dados o vídeo.id para vídeo. Aqui é basicamente x.db.get e o findall por enquanto eu vou devolver um new pagination que recebe a query.page, a query per page, que mais que ele recebe, aí o total né, então indice.db.size, indice.db, e valorize, list. Beleza, então essa é a implementação básica aqui só pra funcionar direitinho.

**[03:01]** Eu vou rodar todos os testes aqui pra garantir que os testes estão passando, porque da última vez que a gente rodou todos os testes com o Spring embedado, eu estava tendo problemas de contexto justamente dependendo do teste, quando eu rodava todo o contexto do Spring por conta de não ter o gateway aí, agora a gente tem. vamos ver o que ele está falhando aqui, opa, get all by id, cannot be registered a bin with name or, ah ta, ele está conflitando os nomes, cadê? Configurations, use cases, delete cast member, use case.

**[03:50]** Ah, tá, é porque todos eles estão com o... realmente fali na get all, cast members, getAllCastMembersById useCase, beleza, vamos refatorar rename, rename, rename RENAME, RENAME, RENAME, ah não parei, não só quero do Cast Member e aqui também, vamos fazer isso para a categoria também getAllCategories byId, só vou mudar o da categoria e deixa eu mudar já o do gênero getAllGenres beleza, então tivemos que renomear aqui aqui já tá certo aqui agora tá certo aqui tá certo beleza então agora vai boa, agora foi bem bem que eu tinha achado estranho quando eu estava criando os nomes desiguais, só que daí eu não tinha me dado conta e segui desse jeito.

**[05:36]** Tem uma propriedade que você configura no Spring que você deixa ter colisão de nome e aí ele verifica por tipo, se eu não me engano. Mas não é interessante, melhor corrigir aqui o problema. Então os testes estão rodando aqui, já dá pra ver que não está falhando o contexto do Spring mais, então está passando. enquanto os testes estão sendo executados, vamos lá, vamos começar já com, agora sim, construir a API GraphQL. Vamos entrar dentro aqui de Resources, do submódulo do Graduate Infrastructure, e vamos criar um novo diretório aqui chamado Vídeos. E aí eu vou até copiar o do gênero aqui, vou trazer pra dentro, vou chamar de videos, vou renomear a query, o método de busca para videos, e a mutation saveVideo aqui.

**[06:37]** Aqui vai ser vídeo, a entidade vídeo, a entidade newVideo e o vídeo input. E aí, vídeo Result. Beleza. Então aqui a gente vai ter um newVideo e a gente vai devolver um vídeo, a gente vai devolver um video input. Vamos ver os testes. Os testes já praticamente passaram todos aqui. Beleza, só que o video não é tão simples assim. O video tem muita coisa. Então eu vou abrir o video aqui na minha aba lateral, split right. Para facilitar um pouco da gente pegar todos os parâmetros que o vídeo precisa ter.

**[07:26]** Aqui para a busca a gente pode buscar ele por uma string, que vai ser um texto. A gente vai ter a página, por página, sort, direction e aí a gente começa a ter mais coisas aqui que eu acho que é legal a gente colocar mais filtros para ensinar pra vocês como fazer filtros dinâmicos e complexos, tá bom? Então vamos lá, vai ter categories, vai ter cast members, sem o underline, e vai ter o genres. e vai ter o do jangras também vamos buscar por rating eu quero só os e o rating não vai ter valor default quero só os de menos de 16 anos para criança e também vou vamos ter aqui o year launched que é na verdade um inch então na prática mesmo vai poder buscar por search vai poder buscar por year launched, Rating, Cast Members, Categories e Gêneros. Show de bola!

**[08:49]** E aí na verdade a gente vai devolver aqui um vídeo resume, que a gente vai criar aqui. E aí vídeo resume. Por que isso? Porque para listar todos os vídeos A gente não precisa devolver todas as informações De um vídeo A listagem tem que ser mais efetiva Mas a gente vai devolver Só o que realmente o cliente Precisa ali E de uma forma mais Fácil de ser consumida já o no get por aí dia e sim que a gente pode devolver tudo né mas na verdade deixa eu ver que a diferença entre os dois mesmo não na verdade nem precisa desse vídeo resume. Vamos devolver sempre o vídeo todo.

**[09:48]** Beleza. Porque daí, como é uma API GraphQL, fica a critério do cliente escolher o que ele realmente precisa. E para listagem, para listar todos, ele pode escolher poucos atributos. Aí a gente não tem que ficar mexendo nisso. Beleza. Então vamos lá. Um vídeo. O que a gente vai poder retornar no vídeo o identificador o título na title a description do vídeo é vamos ter também earlaunched então calma ai deixa eu separar esses de baixo aqui. A gente vai ter o year launched, que ele é um inch e ele não tem obrigatoriedade, ele pode ser nulo.

**[10:36]** É rating, então eu vou trazer esse aqui pra baixo. Rating, o rating por sua vez sim, ele é obrigatório, aílished, que ele é obrigatório. E agora a gente tem as imagens, os recursos. Então, vídeo, que é uma string obrigatória.

**[11:53]** que é uma string obrigatória, trailer, banner, thumbnail, thumbnail-off, e agora a gente tem também só categories, porque ele é uma lista de categories a gente vai ter, vou até duplicar aqui, cast members, cast member e o cast member variants. E a gente vai ter também os gêneros, vou até duplicar, gêneras, então aqui é gênera depois disso a gente vai ter o creio de jet eo pedido de pet e também são obrigatórios beleza bastante coisa né que é basicamente tudo isso que a gente tem aqui é meu vídeo retornar o ID e para o vídeo Input a gente vai receber basicamente isso aqui.

**[12:49]** ID, Title, Description, Year Launched, Rating, Opened, Published, Vídeo, Trailer, Banner, Terminão, Categórias e Registro. A diferença só é que a gente não vai receber esses caras aqui. a diferença só é que a gente não vai receber esses caras aqui esses tipos complexos aqui a gente não recebe, a gente vai receber só os identificadores created edge e o updated edge e seguindo o mesmo padrão de obrigatoriedade, na verdade o vídeo o trailer, o banner, o thumb e o thumb half não são obrigatórios esses aqui a gente pode deixar como não obrigatórios também e fazer uma tratativa, verificar se é diferente de nulo e usar o vazio.

**[13:35]** Na verdade assim, até o publish não é obrigatório, o open a gente vai usar um valor default, falso, e o Rating, o Title e o Identificador, sim, são obrigatórios. As datas de criação e de atualização também não são obrigatórias, porque a gente pode colocar o Now, né? Na verdade, são só esses campos obrigatórios aí. Show de bola, gente! Assim, temos o nosso... Deixa eu ver se tem alguma coisa aqui apontando para gênero indevidamente... Não, beleza. Então temos aqui as nossas... a configuração GraphQL. E aí na próxima aula a gente vai implementar de fato como conectar essa camada do GraphQL, o protocolo do GraphQL com a nossa aplicação.

**[14:23]** Até breve.

---

← [Configurando os beans dos usecases de video parte 2](../m19-agregado-video/f334-m19-a15-configurando-os-beans-dos-usecases-de-video-parte.md) · [Testes integrados da query de video](../m20-api-graphql-de-video/f334-m20-a02-testes-integrados-da-query-de-video.md) →
