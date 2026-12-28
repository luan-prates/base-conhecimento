---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 16
titulo: "Primeiro teste do endpoint de listagem"
duracao: "14:09"
status: transcrita
conteudo_id: 9171
video_id: "a7cfb700-0245-4100-9ce0-23a305b2ea5e"
temas: []
---

# Primeiro teste do endpoint de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Testando o retorno de validação no endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a15-testando-o-retorno-de-validacao-no-endpoint-de.md) · [Implementando o endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a17-implementando-o-endpoint-de-listagem.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E agora a gente vai partir aí para o nosso endpoint de listagem, beleza? Então, vamos lá. Primeiramente, vamos fazer o teste, né? Vou vir aqui no nosso Tests, End-to-End, API, e a gente tem aqui os Cache Members, e já temos o Update, Get, Delete, Create. Vamos criar aqui o List Cache Members. OK. Add. List Cache Members, beleza. Criar também a nossa classe aí para avistar os Cache Members. List Cache Members API Test.

**[00:47]** OK. Novamente, esse cara vai ser public. Esses carinhas aqui de cima a gente pode remover tudo. OK. Esse cara aqui, ele vai ter a nossa fixture, né? Mas primeiro eu tenho que colocar aqui Collection. Collection. Name of. E aí eu coloco o nosso Cache Member. Cache Member API Base Fixture. Vamos ver se estou lembrando correto. Ou isso mesmo. Perfeito.

**[01:33]** Então, OK. Eu já sei que eu vou ter uma private, read-only. Vai ser a nossa fixture. Fixture. Então, aqui eu já coloco também o nosso construtor. Opa, não vai ser vazio, não. Vai ser um setorf, que já vai injetar esse carinha. Beleza. E aí a gente parte para o primeiro teste, que vai ser uma listagem normal ali. Vou criar três itens, colocar no banco, fazer a listagem e verificar se me retornou esses três itens, OK? Vamos lá, vai ser um fact. O display name vai ser o name of list mesmo. Beleza. Vamos criar aqui o nosso trade. Trade.

**[02:18]** Bom, aqui é o end-to-end. End-to-end. Aqui estava API, né? API. Beleza. E aí aqui a gente coloca Cache Members. Cache Members. Barra list. OK. E aí a gente vai ter esse cara que vai ser public. Async. Task. E aí a gente vai chamar ele de list. OK. Vai ser o nosso teste aí. Beleza. Trouxemos ele para cá. Bom, agora o próximo passo que a gente vai dar vai ser... A gente vai criar o nosso... Criar aí uma lista de itens andômicos, né?

**[03:05]** Então, var examples vai ser igual a suffixer.getExampleCacheMemberList. E aí eu vou pegar uns cinco. Vou pegar cinco aqui, tá legal. OK. E bom, aí também o que a gente vai fazer aqui? A gente vai inserir esses caras no banco, né? Então, vamos lá. DesignFixer.Persistence.InsertList. E aí eu mando bala nesse examples. Beleza. Vou dar um await aqui, né? Só pra esse cara dar um... Esperar. Await. Belezinha. OK. Bom, estando aqui assim, o próximo passo que a gente precisa, né?

**[03:53]** Vai ser a gente, de fato, executar, né? Agora que eu já inseri, eu vou de fato executar. Então, eu vou ver aqui o var. A gente vai ter a response. Response. E a output. Output. Vai ser igual a nossa... Vou dar o await, né? Que vai ser assincrono também. Pixel.AtiClient. E aí a gente dá um get ali também. Dá um get, né? E o que ele vai me retornar? Deixa eu só verificar se a gente tem a lista. A gente criou aqui também um cara próprio pra lista, né? Eu não me lembro certinho. Aqui no modules, a gente tem um testAPIResponseList. Ah, sim. O testAPIResponseList tá aqui. Beleza. Então, a gente vai precisar dele.

**[04:40]** Eu acho que então, né? Nos outros, a gente acabou criando direto um... testAPIResponse também. Mas de onde veio o testAPIResponse? Deixa eu só pegar aqui. testAPIResponse. testAPIResponseList. Ah, estão os dois no mesmo arquivo aqui, né? ResponseList. testAPIResponse. Não, boa, boa. Estão os dois no mesmo arquivo. Agora que eu entendi. Beleza. Então, a gente vai precisar de um testAPIResponseList aqui, né? testAPIResponseList. E vai ser uma lista do quê? Vai ser uma lista do nosso... GetMemberModuleOutput.

**[05:28]** Ok? Deixa eu só... fazer aqui, né? O get. Vou quebrar aqui, melhor. E aí, eu mandei o get pra esse cara. Deixa eu só trazer. E aí, no get, né? Eu passo aqui só a rota. É isso só que ele espera. Beleza. Vou passar a rota aqui, só pra... E a rota vai ser getMembers mesmo. getMembers. Perfeito. Bom, não vou passar nenhum parâmetro. Eu vou só mandar o getMembers e esperar aí que a listagem venha belezinha aí pra gente. Ok? Então, beleza. Aí, digamos aí que eu... Vou bater lá, já. E aí, vou verificar aqui o retorno, né? Então, eu verifico o response. Eu espero que ele seja, né?

**[06:13]** Que ele tenha o status code. Vai. statusCode.shouldBe 200. Eita, o que ele fez aqui? shouldBe http://statuscode statusCode statusCodes. 200, ok. Nossa, mas tá... difícil aqui de conseguir. Beleza. status200, ok. Preciso trazer esse cara. Ok. Também aqui eu vou dar só o response shouldNotBeNull, né?

**[07:00]** Primeiro. Porque assim a gente já tem certeza que ele não vai ser nulo. response.shouldNotBeNull Ok. E aqui eu posso dar a informação, então. O status tem que ser o 200, né? E aí, eu verifico aqui também o nosso mera. Que agora a gente já tem o mera. Só que vai estar no output. Então, vamos lá. output.mera shouldNotBeNull should.notBeNull Beleza. Também output.data shouldNotBeNull should.notBeNull Beleza.

**[07:58]** E também o output, né? O output shouldNotBeNull também. shouldNotBeNull Então eu posso dar uma informação aqui também. Ok. Então mera. Agora a gente vai ter dados no mera e no data. Agora. Vamos primeiro verificar o mera, né? Então aqui. output.mera.currentPage shouldBeNull Beleza. Também. Ah, aqui a gente pode falar que o mera já foi verificado, né? Então pode dar a informação aqui. Também output. Vamos ver se o próprio copilot já vai ser espertinho. Bom, não foi muito, não. output.mera.pageSize Quase. Ah, na verdade vai ser per page, né?

**[08:45]** perPage shouldBe Ah, aí vai ser o default, né? Eu não passei nada, então o perPage vai acabar sendo default. Na verdade eu vou acabar não colocando o perPage aqui no teste, né? Vou colocar na verdade só o total nesse teste aqui em específico, né? Porque aí o perPage fica sendo default e não precisa me preocupar muito com ele, né? Então vai ser total. Total, na verdade, né? shouldBe eu direi 5, então tem que me retornar com o total que tem ali a 5, né? E aí se eu for no output.data é o array. Então aqui eu ponho shouldHaveSize should.haveSize, haveCount, na verdade, né? Que é o meu total ali da lista também, né?

**[09:31]** Na verdade até melhor do que eu colocar esse 5 aqui eu vou colocar o examples.length ok? .count, na verdade, né? examples.count e examples.count aqui também. Bom, ok. Aí também eu preciso passar item a item, né? Então eu venho aqui. Output .data .preach E aí pra cada item que veio que é o OutputItem aí eu entro aqui no no método pra fazer a assertão dele. E bom, a assertão desse cara vai ser eu pego esse OutputItem e procuro lá no meu examples, né?

**[10:25]** Venho aqui no examples .find x.id igual, igual meu OutputItem.id OutputItem.id Ok. Esse cara tem que bater, então eu vou colocar a example. Opa! O exampleItem vai ser o meu examples procurando esse cara. E aí eu venho aqui e dou um exampleItem should not be null, ele tem que encontrar, né? Então should not be null. Uma vez que ele encontrou, eu verifico o item a item, se o OutputItem Output Item, ponto.

**[11:15]** Vamos ver se o compilator vai ser espertinho. Aqui eu já tenho, né? Então eu já posso ir direto no id. id, ponto. should be OutputItem, na verdade ele só vacilou aqui, né? ExempleItem.id, né? E ok. O exampleItem eu já posto com uma exclamação pra ter certeza que ele não vai ser null. E ok. Aí eu posso verificar o restante. OutputItem ponto. Name Vamos ver. Should be exampleItem.name, eu não preciso mais de exclamação. Beleza. Type também, né? Então OutputItem ponto. Type Vamos ver se o compiler vai preencher pra gente.

**[12:01]** Ah, mas vamos lá então. Should be exampleItem.type. Beleza, eu vou passar também validando todos os carinhas aqui. Ok? O data eu fiz aqui o data should not be null, então não entendi porque ele está reclamando aqui. The reference of possibly null reference Ah, eu não falei do data, eu falei só do meta. Na verdade aqui eu vou falar do data. Bom, vou falar daqui. Se eu dei o data should not be null aqui em cima, se eu fizer isso aqui, eu não precisaria disso aqui. Ele continua falando que pode ser null. Engraçado que tanto o output quanto o data eu já sei que não vai ser null.

**[12:47]** Beleza. Vou fazer aqui também. Então, ok? Bom, aí eu acho que é aqui. Esse é o nosso teste, a gente bateu, bateu na listagem. É pra listagem trazer esses carinhas aqui pra gente. Não passaria um parâmetro na listagem, então em tese é pra ela não passar nada. Eu acho que aqui também eu tenho o pairParameter, se eu passo um objeto, se eu quiser, mas por enquanto vai ser sem nada. Vamos ver aí se esse teste está rolando. Claro que ele não vai passar, acho até que ele vai reclamar ali que esse método não é permitido ainda, né? Que é o get na rota sem nada, na rota sem um id aqui. A gente já tem o get, mas na rota com um id, mas vamos ver. Beleza.

**[13:47]** Rodando e deu bem. Vamos ver o que ele deu. Esperava retornar um 200, mas encontrou o método natural, é de 405. Então, beleza. Isso mesmo. Bom, nessa aula aí a gente fez o teste, era a listagem. Na próxima aula a gente parte pra implementar o começo do endpoint de listagem, beleza? Muito obrigado por assistir mais uma aula e até a próxima. Abração. Valeu!

---

← [Testando o retorno de validação no endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a15-testando-o-retorno-de-validacao-no-endpoint-de.md) · [Implementando o endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a17-implementando-o-endpoint-de-listagem.md) →
