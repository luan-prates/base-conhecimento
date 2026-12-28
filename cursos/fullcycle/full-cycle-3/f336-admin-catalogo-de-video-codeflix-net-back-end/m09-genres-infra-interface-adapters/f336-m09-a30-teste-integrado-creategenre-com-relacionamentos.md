---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 30
titulo: "Teste integrado CreateGenre com relacionamentos"
duracao: "19:40"
status: parcial
conteudo_id: 8601
video_id: "86af6da2-0c1f-400b-8a73-d6b4d093f519"
temas: []
---

# Teste integrado CreateGenre com relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado useCase CreateGenre](../m09-genres-infra-interface-adapters/f336-m09-a29-teste-integrado-usecase-creategenre.md) · [Teste integrado exception no CreateGenre quando CategoryId for invalido](../m09-genres-infra-interface-adapters/f336-m09-a31-teste-integrado-exception-no-creategenre-quando.md) →

## Transcrição

> A legenda da plataforma termina em 14:44 de 19:40. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula a gente vai dar prosseguimento ao nosso Create Genre, ao teste do Use Case. A gente testou se ele cria um gênero belezinha, ok, está criando o gênero certinho. E agora a gente vai testar o segundo caso de teste, vai ser se ele cria com um relacionamento ok, não é? Então aqui eu vou fazer esse Create Genre with Categories Relations, ok, beleza. Então, Create Genre Input continua sendo aquele input que eu pego lá. Porém agora eu vou também fazer o seguinte, eu vou gerar aqui algumas categorias.

**[00:46]** Eu vou precisar gerar algumas categorias pra estar caraçando elas primeiro, pra eu conseguir caraçar um relacionamento, beleza. Então eu vou gerar aqui uma lista, lista de categorias, category, beleza. Use System.Denote, aqui também eu preciso usar o Domain, será que também está com o Username.Space? Mas acho que a gente pode usar o Domain Entity que eu já tenho aqui, então Domain Entity, Domain Entity Category, beleza. Vai ser a nossa Fixture, vai ser a nossa Fixture. Ah, na verdade, olha eu já, esse aqui vai ser Categories, exemplo Categories, exemplo Categories, ok.

**[01:40]** E aqui tem a nossa Fixture, nossa Fixture.getCategoriesList, exemplo CategoriesList. Eu passo um número aqui, quantas categorias, vou pegar 5 categorias, ok. Vou quebrar pra ficar um pouco mais vertical aqui e beleza, vamos lá. Ok, vou então pegar 5 categorias de exemplo, eu vou adicionar esses caras ao nosso DBContext aí então. Eu vou criar aqui um CodeFlixCategoryDBContext, CodeFlixCategoryDBContext, que vai ser o nosso ArrangeDBContext. O ArrangeDBContext que eu farei, eu vou criar aqui, aqui eu não vou passar True, até porque eu não preciso, né. Aqui eu acho que eu passei True, é, aqui eu precisava sim, porque eu queria um outro DBContext aqui que vai ser o DBContext que eu vou usar no Act.

**[02:30]** Então aqui do Arrange, eu não vou passar True não, vou deixar assim. Esse carinha já vai criar, então nesse cara aqui, eu posso deixar True. Porque aí eu mantenho o estado, apesar que não tenho estado nenhum ainda, mas esse carinha aqui já criou algo ali, então esse aqui True, esse aqui True. Porque eu vou cadastrar as categorias agora também, né. Então eu venho aqui, ArrangeDBContext.categories.addRangeAsync, ok. E aí eu passo as minhas categorias, ExempleCategories, ExempleCategories, vou lá e cadastro esses caras, ok. Aí eu vou dar um Await, né, só para esperar esse cara executar para ir para os próximos. Ok, então, criando esse cara, eu já posso dar um Save aqui, né, um SaveChange.

**[03:19]** Então, Await, o nosso ArrangeDBContext, ArrangeDBContext.SaveChangeAsync, belezinha. Então eu vou dar um SaveChange, ok. Aí aqui eu crio o DBContext que eu vou usar no Act aqui, beleza. Ah, e belezinha, então vamos voltar aqui no nosso Input. O nosso Input ali de tempo, os itens, né, se eu vier aqui no Input, eu tenho o Categories.IDs. E aqui esse Categories.IDs eu vou fazer ele ser um novo, meu, ListaDeGuide, ok. Na verdade, não preciso fazer isso não, né, eu vou pegar aqui no meu ExempleCategories, ExempleCategories.

**[04:05]** Vou dar um Select nesse cara mesmo, Select, ok. Aqui eu vou ter um Category, Category. E eu vou retornar o Category.IDs, só o ID dela que eu preciso. Vou dar um ToList aqui, ToList só para... Ok, então as categorias relacionadas vão ser todas, eu vou dar um... Vou mandar todas, né, eu tenho Categories.IDs aqui, todas as categorias que a gente tem. E aí, o Input aqui vai ter as categorias, então vai fazer com que ele cadastre também, além de cadastrar o nosso próprio Genre, ele vai cadastrar o relacionamento, né. E aí vai ter a tabela de relacionamento, é, a tabela de relacionamento que eu vou precisar verificar se realmente cadastrou esses carinhas.

**[04:53]** Então vamos lá na tabela de relacionamento. Beleza, aqui eu estou passando um ID, então em tese ele vai cadastrar, né, beleza. E aqui vamos testar os relacionamentos aqui também. Na verdade, primeira coisa, o Output Categories agora, ele precisa retornar igual o meu ID no Input. Cadê, cadê o Input? Aqui, esse cara, né, precisa retornar ao mesmo tanto que tem nesse carinha aqui. Esse carinha aqui, então vamos lá. Categories.IDs.Count, beleza, vai ter que retornar ao mesmo tanto. Certo, então, e pra cada Category também eu vou passar varrendo vendo se os números batem, né.

**[05:39]** Na verdade eu acho que eu posso fazer até aqui, Output Categories.Should.BeEquivalent.BeEquivalentTo. E eu acho que eu consigo passar esse cara aqui e ele vai bater. E ele vai conseguir ver se os itens ali dentro são os mesmos, ok. Eu dou um Should.BeEquivalent.BeEquivalentTo e o nosso Input Categories.IDs. Todas as categorias que eu passei, então ele tem que ter retornado as mesmas, ok. Ok, então, aqui no GenreFromDB, nosso GenreFromDB ele ainda não tem as categorias aqui, né. Eu vou precisar pegar os relacionamentos mesmo FromDB. Então o que eu farei vai ser isso aqui.

**[06:24]** O relacionamento a gente chamou de GenreCategory, né, Category Genre. Category Genre. Vamos ver aqui. Não, é só pegar o nome certinho, como que a gente chama eles. Aqui na parte de Infra, Models, GenresCategories. Isso, vamos voltar aqui. GenresCategories, que vai ser, na verdade vai ser uma lista, né. List, GenresCategories. Models, beleza. Aqui vai ser Relations, que vai ser igual a o que?

**[07:10]** Ao nosso AsterDB Context, então. Vou dar uma olhada nisso aqui. AsterDB Context, opa, apareceu ali. AsterDB Context, ponto. Aqui eu vou dar um AsNoTracking, né, só pra ele já perder qualquer tipo de vínculo, né, de cache, etc. Ali do Antiframework. Apesar de AsNoTracking. Deixa eu ver se ele já tem esse cara. Ainda não. As... Ah, tá. É que também eu preciso aqui passar o nosso carinha, né, que é o Genres. Na verdade, esse cara aqui é o nosso GenresCategories. Então, beleza, GenresCategories.

**[07:56]** AsNoTracking, ponto. Vou pegar aqui. Antiframe, beleza. Ponto. Where. Aonde que vai ser? Aonde o nosso item, né? .x.generalID. Bater com o Output ID aqui, né, porque eu ainda não tinha o General ID. Eu sei que o ID é esse que bateu, né. Chegou até aqui é porque é esse ID que está correto. Beleza. E aqui eu boto um ToList. Async. Então, beleza. AsNoTracking. Where. ToList.Async. Beleza, vai pegar todos os nossos relacionamentos, né.

**[08:41]** Aonde o General ID é igual ao ID que retornou aqui. Então, beleza. Os relacionamentos desse cara. E aí, o que eu faço? Eu quero confirmar que os relacionamentos Relations.FieldHeadCount tem que bater com a mesma contagem aqui. Vou passar o número de relacionamentos que eu tinha aqui em cima. Beleza. Opa. .Count. O que eu passei no Input tem que bater o que estava no banco com o que eu passei no Input. E também tem que bater os itens, né. Então, eu acho que se eu quiser aqui Relations.Select. Relation, aqui. Cada Relation eu pego o Relation.GeneralID.

**[09:29]** Não, né. Tem que pegar o ID. O ID da categoria de cada um. Vou dar um ToList aqui. ToList. Então, eu posso usar aqui o nosso Should.BeEquivalentTo. ShouldBeEquivalentTo. E aí eu passo novamente o nosso carinha aqui. O InputCategories. Porque aqui eu estou pegando somente os nossos itens. As categorias de IDs. Vamos lá. Na verdade, isso aqui acabou ficando meio sem. Deixa eu fazer isso aqui. Esse cara aqui vai ser uma lista de Gids. List. Gid, né.

**[10:14]** Category.IDs. Related. From.BB, né. Bom, os IDs de categorias relacionadas do banco de dados. E aí eu verifico, então, os IDs de categorias relacionadas do banco de dados tem que ser equivalente ao InputCategories.IDs que foi o que eu passei. Vamos ver se isso aqui vai dar certo. Opa, aqui ficou o mesmo, né. Vamos só mudar. E vamos rodar esse carinha.

**[10:59]** Passou um, quebrou o outro. Vamos ver aqui. NotImplementedException. The method operation is not implemented. Qual carinha? GetIDsListedByIDs. Category.Repository. GetIDsListedByIDs. Ah, sim. Nosso use case acabou usando um carinha e a gente não pegou isso porque a gente não tinha chegado no nosso teste integrado. Porque o nosso use case aqui, ele usou um cara chamado GetListedByIDs. Que esse cara, a intenção dele, seria retornar os IDs. Eu passo uma lista de IDs e ele me retorna aqueles mesmos IDs. Ele me retorna uma lista de IDs também.

**[11:45]** E essa lista de IDs é pra eu fazer a comparação. Por exemplo, se veio no use case 10 IDs de categoria, eu passo esses 10 IDs de categorias pra esse método e ele me retorna os IDs de categorias que ele encontrou. Ou seja, tem que bater com 10. Se não bater com 10 é porque alguns ele não encontrou. Então, é isso que a gente vai fazer aqui. Vamos lá. Experimentar esse cara. Vai ser até um pouco tranquilo. O que a gente precisa aqui vai ser uma lista dos IDs. Então, vamos lá. Aqui a gente tem os nossos categorias. .asnotracking Beleza. .where Onde o ID Na verdade, IDs .where Category IDs.contains Contains o Category.ID Então, pronto.

**[12:44]** Já vai trazer as categorias que vão bater o ID e estão nessa lista. Mas aqui eu preciso somente do ID. Então, aqui o que eu vou fazer Vou quebrar aqui. Select Category E eu quero apenas o Category.ID Category.ID Beleza. E aqui, então, eu dou um toList. toList.asrideOnly E aqui tem um await, né? Na verdade, await e um toListAsync toListAsync Ok.

**[13:30]** E aqui tem o toListAsync Mas alguma coisa aqui ainda está errada. Até que não. Beleza. toListAsync. Eu não tenho o asrideOnly? as Eu não tenho. É, de qualquer forma, ele consegue fazer o cast, né? Mas vamos lá. .where, ok. Vou pegar pelos IDs. Select Category Category.ID toListAsync.as Ah, até que esse aqui eu preciso fazer isso, né? Mas não vai ficar muito bonito, não. asrideOnly Mas também, como ele já está fazendo o cast aqui, ele já foi esperto antes de fazer o cast para o rideOnly, mesmo andando somente o toList, está tranquilo, então.

**[14:22]** Vamos ver agora se vai passar. Vamos rodar. E passou no primeiro, no segundo, mais algum problema aí. .

---

← [Teste integrado useCase CreateGenre](../m09-genres-infra-interface-adapters/f336-m09-a29-teste-integrado-usecase-creategenre.md) · [Teste integrado exception no CreateGenre quando CategoryId for invalido](../m09-genres-infra-interface-adapters/f336-m09-a31-teste-integrado-exception-no-creategenre-quando.md) →
