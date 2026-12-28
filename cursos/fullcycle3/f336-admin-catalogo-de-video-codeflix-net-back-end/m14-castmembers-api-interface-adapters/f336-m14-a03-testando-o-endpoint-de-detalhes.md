---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 3
titulo: "Testando o endpoint de detalhes"
duracao: "14:36"
status: transcrita
conteudo_id: 9035
video_id: "69d393b2-1367-4e45-944b-67a9991c47d0"
temas: []
---

# Testando o endpoint de detalhes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Estrutura inicial para os testes](../m14-castmembers-api-interface-adapters/f336-m14-a02-estrutura-inicial-para-os-testes.md) · [Implementando o endpoint de detalhes-do-CastMember](../m14-castmembers-api-interface-adapters/f336-m14-a04-implementando-o-endpoint-de-detalhes-do-castmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nessa aula aqui a gente vai partir então para o nosso primeiro teste, né? E esse teste vai ser o GetCachedMember, né? Vai ser, na verdade, a chamada de Get da API, né? No recurso CachedMember. Ok? Então vamos lá. Vamos vir aqui no CERN. Na verdade, no teste, né? End-to-end. A gente já criou aqui a API. Criamos aqui o CachedMember. Vamos criar o GetCachedMember, né? Add. GetCachedMember. Ok. E agora a gente tem aqui, né? A gente faz for use case. E a gente tem aqui o GetCategory, o GetGen. Então, o GetCachedMember. E a gente faz o GetCachedMemberAPITest. Ok. Class. GetCachedMemberAPITest.

**[00:48]** Porém, aqui a gente pode seguir, igual a gente fez ali no nosso teste de integração, né? Eu posso usar, já aqui, a nossa base, né? Eu não preciso criar um por cada teste. Na verdade, eu posso também, né? Isso aí varia de gosto, né? Então, eu comecei criando um por cada teste, pra mostrar aquela maneira. E eu posso criar um aqui, um apenas pra todos ali também, que é uma outra maneira de fazer. Ok? Então, vamos lá. E pra isso aqui, eu vou... Eu vou primeiro lá, no nosso carinha. CachedMemberBaseFixer. Aqui. Agora eu vou chamar de CachedMemberAPIBaseFixer. Fala mais sentido aqui pra gente. Deixa eu renomear aqui também.

**[01:34]** CachedMemberAPIBaseFixer. Beleza. E eu vou criar um outro cara também, né? Que vai ser a nossa PublicClass. Opa. PublicClass. CachedMemberAPIBaseFixer. Que vai herdar, né? Da nossa... CollectionFixer. Não vai ter nada aqui, né? MakePartial. Na verdade, esse carinha é Collection. FixerCollection. Por isso que ele tá falando pra eu fazer parcial. Ok? Então aqui tá a nossa CollectionFixer, né? Aqui em cima eu coloco que é uma...

**[02:21]** CollectionDefinition. NameOf. O nome da nossa fixer. Beleza. Bom, aqui então, certinho. Acredito que aqui tá ok. Vamos partir, então, pro nosso teste lá. Aqui no nosso teste, a gente coloca aqui, né? Collection. FixedCollection. NameOf. E aí o nome da nossa fixer. Aqui eu coloco private. ReadOnly. A nossa fixer. Que vai ser a nossa fixer. E aqui... Eu coloco já, né?

**[03:07]** O... Injeto ela aqui por... Pela injeção de dependência, né? Que vai criar lá de circuito automaticamente. E beleza. Então temos aí já o nosso... GetCastMemberTest. Aqui a gente tem o Fetch, né? Como sempre. Fetch. NameOf. E aqui... A gente vai criar um pra cada. Então aqui vai ser o Get mesmo. Ok? Public. Get. Na verdade ele vai ser a Syncron. Mas por enquanto a gente deixa aqui o Void. Ok? E aqui também a gente coloca, né? O nosso Trait. Que agora a gente já vem fazendo. Ah é, aqui ele tá reclamando porque é DisplayName. Igual, né? E aqui a gente coloca o Trait também. Trait.

**[03:55]** E aí o Trait aqui é o valor, né? O Trait. Vamos relembrar como que a gente vinha colocando o Trait nas outras, né? Eu venho aqui no Category. No Get. E vamos ver como tá o Trait desse carinha. End-to-end. API, né? Category. Endpoints. Ok. Então. End-to-end. API. Aqui, CacheMembers. CacheMembers, né? Atraço. CacheMembers. Get. Category. Vamos ver de novo lá. Ah. Endpoint.

**[04:41]** End-to-end. API. Aí vem CacheMembers. Get. Atraço. Endpoints. Ok, faltou só o Atraço. Endpoints. Atraço. Endpoints. Beleza. Ok, então. E vamos já colocar o Async. Test nesse cara. E aqui, então. No Get. O que a gente vai fazer? A gente vai inserir uma lista ali. Pequena lista de CacheMembers, né? Do banco. Logo na sequência, a gente vai escolher um deles. Vai fazer um Get. E vai verificar se retornou certinho, né? Aquele cara. Então, vamos lá. Var. Examples. Vai ser igual. Nossa fixture. Opa.

**[05:28]** Fixture. Ponto. Opa. Na verdade é Get. ExampleCacheMembersBit. Cheguei com 5 itens, né? Também não vamos criar tantos não. Ok. E aqui eu vou pegar um específico. Example vai ser o nosso Examples. Como eu peguei 5, vai ser o 2. Então. Examples. 2. Beleza. E eu vou inserir esses caras, né? Vou chamar aqui a nossa fixture. Ponto. Persistence. Acho que a gente tem que colocar a Persistence aqui também, né? Vamos dar novamente. Só ver aqui no nosso cómodo Category. Se é assim mesmo que a gente estava seguindo esse padrão.

**[06:14]** Fazer o Persistence. E aqui eu acho que ele tem o Persistence. Isso. E aí na inicialização a gente cria um Persistence. Beleza, então. Vou fazer igual aqui. Deixa eu pegar esse cara. Beleza. Aqui na nossa fixture, então. Aqui a gente vai ter, né? Public. CacheMember. Persistence. Ok. Vai ser a Persistence mesmo. Persistence. E logo aqui no construtor, então. Aí já. Criei esse cara.

**[07:02]** Igual a new. Na verdade Persistence, né? Igual a new. CacheMember. Persistence. E aqui dentro eu passo. Create. Deve ficar igual. E aqui dentro eu passo. Create. Deve context. É isso, então. E eu vou ter uma Persistence aqui. Para eu usar. Create. Deve context. E ele. Mantivo o estado? Não preciso. Não, não preciso. Beleza. Ok, então. Então aqui, na verdade agora eu consigo, né? Persistence. Insert List.

**[07:50]** E aí eu insiro esses caras, né? Os exemplos. Beleza. Esse carinha aqui, pelo jeito. Vou ter que dar uma await nele. Ok, então. A gente inseriu aqui no banco. Bom, fizemos aí a primeira parte, né? E agora, então. Eu vou. Chamar a minha API. Vamos lá. Output. Vai ser igual. Novamente a fixture. ApiClient. Ponto. Aí eu vou dar um get, né? Um get. Esse get aqui vai ser o API. Response. Esse API Response. API, API Model. Microsoft AspNet. Esse API Response, na verdade, tem que ser esse carinha aqui, né?

**[08:38]** Eu acho que eu tenho ele aqui. Base. Models. Test API Response. Ah, é somente pra lista que eu tenho. Então, pode ser o API Response mesmo. Eu vou trazer ele. Um API Response. E aqui dentro vai ser o Cache Member Output, né? Cache Member Model Output. Então, ok. Aí a gente precisa dar o get, né? E o get vai ser aonde? Vou só colocar aqui. O get vai ser no Cache Members. Cache Members. Barra. O ID daquele Cache Member que a gente pegou ali em cima, né? Example.ID. Ok? Então, aqui eu vou quebrar. API Client.

**[09:23]** Eu vou dar um get aqui. E vou colocar a rota aqui também, só pra ficar um pouco mais fácil da gente ver tudo junto. Beleza. Fixer. API Client. Eu mandei o get. Agora eu vou quebrar aqui, né? Pra fazer mais sentido. Eu mandei o get ali. API Response. Que vai retornar um Cache Member Model Output. Beleza. Esse aqui. E bom, espero então que esse Output não seja nulo. Vamos aqui. Esse carinha, se eu não me engano, ele vai retornar um dupla, né? Task. Vai ser o Response e o Output. Vamos lá. Response e Output. E aqui. Vamos ver aqui. Ah é.

**[10:10]** Output, né? Ok. Belezinha. Tá, agora eu preciso do Response. Response. Should. Na verdade o Response, né? Status Code. Should. Be. Primeiramente eu espero receber um 200, né? Mas aí aqui, só pra ficar legal. Tem o HTTP. Status Code. Ponto. A gente traz esse carinha. Na verdade. Vamos só ver se tá certo isso aqui. HTTP. Status Code.

**[10:58]** Isso. É o 200 Ok. Na verdade, aqui até vai ter só sem o código, né? Mas pra ficar melhor, vamos ver o que a gente usou ali no nosso. Nosso Category. Na verdade aqui, né? Category API Test. É o que a gente verificou. Status Code. HTTP. Status Code. Status Code. Ah, tá. Eu precisei fazer um Parser, né? Mas é o Status Code que eu uso. Só que eu tenho que fazer um Parse pro HTTP. Status Code. É isso mesmo. Porque aqui é mais fácil ler, né? Status 200 Ok. E aqui tem o número e o nome, né? Se a gente for só um HTTP. Status Code aqui, fica somente com um deles. Somente com o nome. Sem o número. E é bem melhor, né? Pelo menos, eu acredito que fica bem mais legível pros testes, né?

**[11:44]** A gente fazer os dois. Então, realmente, eu vou precisar fazer um Cache aqui. Mas esse cara aqui é o Status Code. Também aqui. Status Code. 200 Ok. Status 200 Ok. Beleza, eu espero que venha um 200 Ok pra mim, né? Conforme eu solicitei um... Um carinha. Ah, aqui eu também... Response.choose Should not be null. Not be null. Ok. Bom, e agora, então, olhando pro Output, né? Output should not be null também.

**[12:32]** Output.choose Should not be null. Ok. Outra coisa que também eu espero que não seja null é o Output. Aqui eu posso até dar uma exclamação. Output.data should not be null. Aqui também eu dou uma exclamação. E agora eu verifico o Data. Output.data Eu verifico só se o item, né? Tá batendo. Id, should be E aí eu tenho o exemplo.id exemplo.id Bom, aqui eu posso verificar, né? Pelo nome também. Name, na verdade, né?

**[13:19]** Pelo name. exemplo.name Ah, e... Não é status, né? É o type. Type. E aqui também eu verifico o type. E acho que tá ok aqui. A gente já verificou bastante coisas, né? Vamos tentar rodar esse carinha, só pra ver o que vai acontecer. A gente já sabe, né? Muito provavelmente ele vai dar um erro 404, né? Não conhece essa rota ainda. A gente não implementou, então realmente o esperado é um 404. Vamos só confirmar. Vamos ver.

**[14:10]** E tá aí, realmente ele deu um erro aqui, né? Esperava 200. Porém, o que chegou foi um 404. Ok? Bom, então é isso, né? Nessa aula aqui a gente fez o teste aí, né? O nosso teste básico aí do nosso GET. Na próxima aula a gente parte pra implementar, né? Fazer ali o nosso endpoint. Beleza? Bom, muito obrigado por ficar comigo mais uma aula e até a próxima. Abração. Valeu!

---

← [Estrutura inicial para os testes](../m14-castmembers-api-interface-adapters/f336-m14-a02-estrutura-inicial-para-os-testes.md) · [Implementando o endpoint de detalhes-do-CastMember](../m14-castmembers-api-interface-adapters/f336-m14-a04-implementando-o-endpoint-de-detalhes-do-castmember.md) →
