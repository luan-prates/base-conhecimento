---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 9
titulo: "Teste do Endpoint de Create"
duracao: "12:07"
status: transcrita
conteudo_id: 9164
video_id: "9f45a6ae-6559-452c-ba9b-412a3f3d3f80"
temas: []
---

# Teste do Endpoint de Create

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Testando o NotFound do Delete](../m14-castmembers-api-interface-adapters/f336-m14-a08-testando-o-notfound-do-delete.md) · [Implementando o endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a10-implementando-o-endpoint-de-create.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. Nesta aula a gente vai partir para o próximo endpoint, na verdade, não ia falar de use case, mas aqui cabe mais endpoint, porque a gente está fazendo o contrário. O próximo endpoint referente ao nosso cache member. E o próximo endpoint a gente pode partir para o create. Então eu venho aqui no solution. Ok, cadê os nossos testes? Desse carinha aqui. A gente pode criar um novo cara, que vai ser o create. EditCacheMember, GetCacheMember e agora vamos criar o CreateCacheMember. Add, no folder, ok. CreateCacheMember. CreateCacheMember, belezinha. Adicionar esse cara aqui. Uma nova classe.

**[00:46]** Vai ser a CreateCacheMember, na verdade. GetCacheMember API Test. Esse cara vai ser o public. A gente pode remover toda essa galerinha aqui, beleza. Beleza, a gente faz novamente aqui o collection, nameof, e aí o nameof vai ser daquela nossa CacheMember API Test Fixture, beleza. Importa esse cara, ok. Então a gente já vai ter aqui a CacheMember API Test Fixture. Beleza, então. Private, read-only. Esse cara, fixture.

**[01:41]** GetArf, que é o nosso construtor, já injetando. E beleza. Ok aqui. Acho que ele deu um zoom out aqui, né. Fica bom assim, dá um zoomzinho só pra garantir. Aqui no tamanho da tela aí fica ok, fica legal. E bom, perfeito, então. Vamos pro primeiro teste aqui, né. Primeiramente aqui vai ser também um fact, né. Então fact, e aí o displayName, nameof, e a gente sabe que a gente vai criar um create aqui, né. Primeiro vai ser um create. A gente vai criar normalzinho, né. Aqui também a gente tem um create. Aí se eu me lembro bem aqui, é end-to-end, barra API, e aqui é... Na verdade vamos ver, né.

**[02:37]** Não me lembro muito bem não. DeleteCacheMember aqui. End-to-end, barra API, CacheMembers, delete. Ok, quase acertei. End-to-end, barra API, CacheMembers, barra delete. Opa, esse aqui é o create. Ok. E aqui o método vai ser um public, a gente sabe que vai ser assim, né. Então, public async create. Na verdade vai retornar uma peça, né. public async test create, e aqui a gente adiciona esses testes. Ok. Beleza, né. A gente já adicionou aí o using ali, no threading, para o test. Beleza.

**[03:30]** E agora a gente vai fazer um teste de um create aqui, né. Então eu vou criar um CacheMember, né. var example igual a essa fixture ali, botar um get, exemplo CacheMember, belezinha. Ok. var example, beleza. Então, agora, uma vez que eu tenho esse cara, na verdade eu não preciso fazer nada no banco, né. Eu vou criar de fato, vou chamar o meu endpoint para criar. Então aqui, o retorno do nosso endpoint, eu vou até colocar... Não, eu vou colocar aqui, né. var, vai ser a response, e aqui o output, vai ser igual ao age, a nossa fixture, bom.

**[04:19]** API client, bom. E aí aqui a gente vai ter o nosso post, né, para fazer o create. Aqui o post, a gente sabe que vai ter um API response. Esse API response vai vir aqui no teste que a gente criou, né. Deixa eu só ver como que ele está aqui, como que a gente chamou ele. Models, teste API response. Vai ser aqui, teste API response. Ok, vamos trazer ele. Beleza, só que aí ele tem aqui dentro, né. O que ele vai, é um teste API response que me retorna, como eu estou no create, então vai ser um output, vai ser o nosso CacheMember.

**[05:06]** Out, na verdade, module output, CacheMember, module output, a gente vai ter que importar ele. Só ver aqui se eu vou ter que importar, está certo, isso aí eu vou ter que importar. Beleza. Só quebrar aqui para ficar um pouquinho mais legal de ver. E boa. E como ele é um create, né, aqui eu vou ter que passar duas coisinhas, né. Um object payload e a rota. A rota a gente sabe que vai ser lá no nosso CacheMembers. Então já vem aqui, CacheMembers, ok. Deixa eu ver se eu preciso pôr o barra aqui. Não me lembro se eu preciso pôr o barra. Vamos ver aqui, underline, não preciso pôr o barra não. Na verdade puse o barra só para separar do ID, mas eu preciso então. CacheMembers, ok. A rota vai ser essa, CacheMembers. E aí, o que eu quero passar aqui, né. Aqui está um object, mas a gente pode mandar o new createCacheMembersInput, que tem o nome e o type.

**[06:07]** Então eu pego o meu exemplo ali, exemplo.name e exemplo.type. São os dois carinhas que eu quero passar para estar criando, né. Beleza. Na verdade é aqui, deixa eu só quebrar para ficar mais fácil. E ok, aqui ficou legal então. Estou então mandando, chamando o endpoint para criar. Ok, uma vez que eu chamei o endpoint para criar, então o teste, eu verifico primeiro a resposta, né. A resposta tem que bater, tem que vir um created edge, tem que também, enfim, ter o response como 201, que é o created. Vamos lá. Então, response.statusCode.should be http.statusCode. Na verdade eu tenho que converter para esse cara, porque ele é o que vai retornar, né.

**[07:16]** Mas eu gosto de verificar com statusCode, porque ele tem mais especificidade aqui, né. Não é só o código, nem só o nome, ele dá o código e o nome. Então vai me retornar o 201, se não me engano. 201 created, isso. É o que eu espero, né, que venha de statusCode. Também posso começar aqui com shouldNotBeNull, só para poder depois ter certeza. ShouldNotBeNull, beleza, vou tirar todo esse parâmetro aqui que eu passei. Então uma vez que eu já testei se não é nulo, eu posso dar uma exclamação aqui, garantir que não vai ser nulo, né. Eu preciso, então, statusCode seja esse, belezinha. E agora eu já posso partir para o output. Então eu espero que o response.output.data.name, etc.

**[08:14]** Eu vou verificar somente id, não pode ser nulo, né. ShouldNotBeEmpty, na verdade, beleza. O nome do tipo tem que bater com o nome do tipo que eu trouxe. Na verdade, também, primeiro eu faço o output shouldNotBeNull, né. Aí eu verifico o data, né, id não pode ser vazio, o nome tem que estar aqui, vamos lá, é name na verdade, né, name e type. E aí tem que bater shouldBe, e aí eu posso usar o meu exemplo, né, tem que bater lá com o .name. E aqui eu posso já dar uma exclamação, né, garantir que esse cara não vai ser nulo. E nem com o output. Beleza.

**[09:17]** Bom, belezinha aqui, então, pelo menos dá a resposta, eu testei tudo, e agora eu preciso testar também, né, se está lá na minha persistência, né. Então eu vou ver aqui, fixture.persistence.getById, e aí eu passo o id que a resposta me retornou aqui, então. O nosso output, opa, output.leira.id, e esse cara, var, eu coloco aqui, cacheMemberInDatabase, né, dp, dá um aument aqui, aument, e aí eu busco pelo id, ok.

**[10:03]** E aí o que eu preciso verificar? Primeiramente, né, cacheMemberShouldNotBeNull, beleza, e se ele bate, né, com o que a gente tem lá no começo, cacheMemberShould.beEquivalentTo, e a gente passa o nosso exemplo. Ok. Na verdade eu não sei, né, acho que ele não vai ser equivalente ao exemplo, não, porque o id não vai bater, né, na verdade o que eu preciso verificar aqui mesmo vai ser cada item. Pronto. O name tem que bater com o nosso name, e o type bater com o type. Should be, na verdade, né.

**[10:49]** Pronto. Opa. Beleza. Vamos lá, vou pegar aqui, né, o nosso teste, vamos ver se esse teste aqui vai rodar. Aqui a gente tem o createCacheMember, né, create, vamos testar. Bom, em tese, né, o endpoint cacheMembers, acho que ele já existe, na verdade acho que ele nem, é pra dar que ele nem existe. Vamos ver. Beleza, quebrou, quebrou por quê?

**[11:43]** Bom, ele esperava um 201, e na verdade ele encontrou um 404, é, not found, não existe ainda esse endpoint, né, porque é o endpoint sem parâmetros aqui, e é o que a gente vai criar na próxima aula. Beleza, e aí na próxima aula a gente parte então pra implementar aí o endpoint, né, aqui no controller, do createCacheMember, belezinha? Bom, obrigado por estar comigo mais uma aula, e até a próxima. Abração, hein, valeu.

---

← [Testando o NotFound do Delete](../m14-castmembers-api-interface-adapters/f336-m14-a08-testando-o-notfound-do-delete.md) · [Implementando o endpoint de Create](../m14-castmembers-api-interface-adapters/f336-m14-a10-implementando-o-endpoint-de-create.md) →
