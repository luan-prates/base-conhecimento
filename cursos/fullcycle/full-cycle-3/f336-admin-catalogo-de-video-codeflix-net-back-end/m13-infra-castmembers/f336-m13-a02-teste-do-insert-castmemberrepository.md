---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 2
titulo: "Teste do Insert CastMemberRepository"
duracao: "13:14"
status: transcrita
conteudo_id: 8902
video_id: "88b38e56-7564-4d1c-a639-fdef8790b36c"
temas: []
---

# Teste do Insert CastMemberRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Introdução ao capítulo](../m13-infra-castmembers/f336-m13-a01-introducao-ao-capitulo.md) · [Implementando o Insert](../m13-infra-castmembers/f336-m13-a03-implementando-o-insert.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Sejam muito bem-vindos a mais uma aula. Nesta aula aqui a gente vai iniciar a parte prática do capítulo 12, a parte dos repositórios de Cache Members. Então, vamos lá! A gente começa pelo teste, como sempre, eu venho aqui nos testes. Agora a gente já vai partir para os testes de integração. Teste de integração, a gente tem o Infra Data Entity Framework aqui. A gente tem o Unit of Work, que são os repositórios, que são os caderns que a gente vai trabalhar. A gente já tem dois aqui na categoria Repository e General Repository. Então, eu vou criar aqui o Cache Member Repository. Na verdade, Cache Member, né? Não vou sangrar. Cache Member Repository. Este carinha aqui, a gente vai ter os nossos dois casos que a gente tem que criar. O Cache Member Repository Test. Cache Member Repository Test.

**[00:51]** E o nosso Cache Member Repository Test Fixture. Vamos pegar aqui, já que é o Fixture também. Vou vir aqui. Add. Nova classe. Cache Member Repository Test. Fixture. Ok. Tirar essa galerinha daqui. Nossa Fixture, né? A gente vai herdar da nossa Base Fixture. Base Fixture. Só ver se é esse mesmo. Base Fixture. Ok. E a gente também vai ter a nossa Collection, né? Então, eu venho aqui. Public Class Collection. Ok. Que vai herdar da Collection Fixture.

**[01:41]** Da nossa Fixture. Ok. Venho aqui. Vamos importar aqui o XUnit. Beleza. E esse carinha é uma Collection Definition. Collection Definition. Também a gente pode usar aqui como marcador. Name of. Do nosso Cache Member Repository. Beleza. Até aqui então. Tudo belezinha. Vamos partir aí para o nosso próximo. Nossa próxima implementação, que vai ser o nosso teste, de fato, né? Vem aqui no teste, então. Esse carinha aqui eu coloco ele como public. Removo esses carinhas aqui. Aqui, eu falo que ele vai utilizar, né? A nossa Collection. Então, eu venho aqui. Para a nossa Fixture, né?

**[02:26]** Collection. Name of. E aqui eu passo a nossa Fixture. Trago o XUnit para cá. Ok. Então, aqui eu já posso falar que ele vai ter um Private. Opa. Private. Read Only. Isso. Chamado Fixture mesmo. Beleza. Aqui eu já vou criar o construtor, né? Que ele vai receber aqui por injeção de dependência. Esse cara. Array de Constructor. Com esse carinha. Beleza. Posso passar para o construtor de Expression. Beleza. Até aqui. Então, bom. Só ver o que ele está reclamando aqui. Inconsistência. Accessibility. Ah, tá. Meu Cache Memory aqui deve estar interno. Public. Beleza. Então, agora ele deve parar de reclamar.

**[03:12]** Beleza. Então, vamos para o primeiro teste aqui, né? Primeiramente, a gente vai criar um Fetch. Ainda não temos nome para esse Fetch. Vamos criar também um Trace. Trace. Aqui no Trace, a gente coloca aqui, né? Esse cara é o Integration Test. Deixa eu só ver como que a gente colocou o nome nos demais aqui. Por exemplo, o Category. Integration. Infra. Data. Category. Impositores. Ah, vamos pegar isso aqui. Já de base. Vamos aqui para o nosso teste. Colocar esse carinha aqui. Então, beleza. Ok. Bom, o primeiro teste que a gente vai fazer vai ser o Insert. Ver se o Insert está funcionando, ok? Vamos aqui. Public.

**[03:57]** Vai ser assim. Async. Opa. Async. Test. Insert. Vou testar o Insert. Ok. Só trazer aqui o pacote de Threading. Threading Tasks. E beleza. Bom, para verificar se o Insert está funcionando, eu vou precisar inserir um Insert no repositório, e depois testar se ele inseriu de fato. Então, eu vou precisar criar primeiro um Cache Member de exemplo. Então, vamos lá. Vamos por Parts aqui. Vou só dar o display aqui. Display name dele vai ser igual. Name of do nosso Insert. Belezinha. Eu vou vir aqui no nosso... Lá no nosso teste unitário, vai ter alguns carinhas que a gente vai trazer para a nossa Fixer daqui também.

**[04:45]** Vem aqui no nosso... Application. Cache Member. E aí pode ser no próprio Create aqui. Não, na verdade vamos no List. O List tinha mais... List Cache Members. Então, eu vou pegar aqui. List Cache Members Test Fixer. Esse carinha aqui é um dos carinhas que a gente vai precisar. Para criar a nossa Fixer. Para criar a lista. Ok. Vamos voltar lá no nosso... Cache Member Fixer aqui. Cache Member Repositório Test Fixer. Então, eu vou criar esse carinha aqui. Cria a lista. Porém, vai dar erro provavelmente, porque ele não tem nada do restante. Então, eu vou... Voltar aqui no nosso Base Fixer.

**[05:33]** E esse carinha ele já gera certinho para a gente. O Cache Member, o Guard Name e tudo. Então, ok. Eu já posso fechar esse cara. E aqui... Eu posso... Fixer Cache Member Use Case Base Fixer. Não, esse cara não. Esse cara aqui então. E ok. Em tese agora eu tenho que trazer a domain aqui. Vamos lá então, trazer ela. Domain Opacity. Domain Entity igual, né. Aqui eu... Volto a Domain. .Entity. Beleza.

**[06:20]** Só colocar aqui nesses carinhas, né. Cache Member Type. Ah, o Cache Member Type também precisa. Eu posso já trazer direto. Mas pelo menos o nosso Cache Member aqui vai precisar. Domain Entity. Não, foi isso que eu coloquei. Domain Entity. Foi engraçado eu não ter pegado. Mas eu acho que talvez seja... System Link. Também... Aqui a gente precisa trazer o... Collection Generic, né. O Random aqui também. Então, bom. Belezinha aqui. Já tenho tudo que eu preciso. Vamos partir aí para a gente implementar esse cara. Então... Só vou colocar aqui, né. Ok. Então aqui primeiro eu vou precisar, né. Do nosso repositório mesmo, né.

**[07:06]** Então... VAR. Na verdade eu vou precisar do... Vamos começar por partes. Vamos primeiro criar um item de exemplo, né. VAR CacheMemberExample. Que é o carinha que eu vou inserir. Então esse Cache Member Example vai ser o fixture.getExampleCacheMember. Beleza. Criou um Cache Member de exemplo. Aí, bom. Vou precisar então do nosso contexto aí. VAR. Context. E aqui vai ser o nosso Arrange. Arrange. Context. Vai ser igual. Aí eu venho. fixture. Create. DB Context.

**[07:51]** Ok. Vou criar o DB Context aqui. Bom, belezinha. DB Context criado. Eu vou... Na verdade o DB Context pode ser o que eu vou atuar em cima dele, né. Não precisa nem mesmo ser esse cara aqui. Mas bom, vamos lá. Também eu vou criar um Unit of Work, né. Porque o meu repositório insere, mas ele não dá o save na transação. Então eu vou criar aqui um Unit of Work também. Na verdade eu não preciso do Unit of Work, né. O meu contexto já vai servir como Unit of Work. Ele já vai comitar a transação ao final. Então, beleza. O que eu vou precisar fazer aqui agora... Vai ser de fato o meu repositório, né. Então eu vou vir aqui lá. Na verdade esse cara nem vai ser o Arrange. Esse cara vai ser o Context mesmo. Context. Ok.

**[08:36]** E aqui eu vou dar um var repository. Igual a new. Cache. Opa. CacheMemberRepository. E esse CacheMemberRepository vai receber o Context por indicação de independência. Ok. E aí o que eu vou testar vai ser o repositório.insert no CacheMember. Ok. E aqui no insert eu tenho que passar para o meu CancellationToken. Então eu vou passar o CancellationToken.9. Deixa eu só fazer aqui. Não veio.

**[09:27]** Parabéns. CancellationToken.9. Ok. E logo na sequência aqui eu vou dar um context. Context. SaveChanges. Beleza. E aqui eu vou criar um contexto só para fazer o check dessa informação, né. Então eu vou criar um var assertionContext igual. Eu vou pegar a nossa fixture e criar um novo contexto. Fixture. CreateNewContext. Porém passar no true para persistir o estado. Então true. Ok. Então aqui eu vou verificar se o nosso assertionContext. Ah.

**[10:13]** HasNoTracking. Na verdade eu acho que o primeiro aqui deu ponto. Vamos pegar o nosso. Vai ser o CacheMembers mesmo. CacheMembers. Que a gente ainda não tem aqui. CacheMembers. HasNoTracking. FirstOrDefault. E aqui a gente passa o ID daquele carinha, né. X.ID. Tem que bater com o nosso ID desse cara.

**[11:01]** Aqui. CacheMembers.ID. Beleza. Vou só quebrar aqui. FirstOrDefault. Então aqui eu vou pegar o nosso CacheMember. var CacheMemberFromDB. Vai ser esse cara. Então vem aqui. CacheMemberFromDB. E dou as assertions nele. Batendo com o que a gente inseriu ali. CacheMemberFromDB. PrimeiroName. Should.

**[11:51]** Be. E aí eu faço a assertão com esse carinha que a gente tem aqui em cima. CacheMemberExample. CacheMemberExample.Name. O Type também. Type. E aqui o Type também. E bom, essas assertões aí já são suficientes para a gente ver que inseriu certinho, que trouxe certinho. Ok. Então beleza. A gente vai ter que criar o CacheMembers aqui. CacheMembersRepository também a gente vai estar criando. E acho que no nosso teste do Insert é isso. Então, beleza. A gente fecha aqui. Ah, somente pegar aqui o repositório, porque eu vou precisar trazer de onde o repositório vai vir. Na verdade eu vou vir aqui.

**[12:37]** .Cycle.CodeFlix.Catalgo. .Infra. .Data. .EntityFramework. .Repositories. E aqui a gente... É, ele já vai estar implementado aqui dentro, né? Então vai ter esse carinha que vai vir o nosso CacheMembersRepository. E aí vai ter esse CacheMembers aqui também. Enfim, por enquanto acredito aqui que o nosso teste está ok. Vamos então partir para a implementação na próxima aula. E aí a gente volta e verifica se o teste está passando, beleza? Bom, muito obrigado por estar comigo nesta aula. E até a próxima. Abração. Valeu!

---

← [Introdução ao capítulo](../m13-infra-castmembers/f336-m13-a01-introducao-ao-capitulo.md) · [Implementando o Insert](../m13-infra-castmembers/f336-m13-a03-implementando-o-insert.md) →
