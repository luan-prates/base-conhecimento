---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 15
titulo: "Teste do endpoint de update"
duracao: "10:45"
status: transcrita
conteudo_id: 8698
video_id: "352bbe2c-226b-4738-acf9-b91d6e30ca1f"
temas: []
---

# Teste do endpoint de update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Teste da resposta de erro quando tentar relacionar com categoria inexistente](../m10-genres-api-interface-adapters/f336-m10-a14-teste-da-resposta-de-erro-quando-tentar.md) · [Implementando o endpoint de update](../m10-genres-api-interface-adapters/f336-m10-a16-implementando-o-endpoint-de-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na aula que a gente vai dar prosseguimento aí, né? E partir para o nosso Update Genre, né? O nosso Endpoint de Update. Ok? Então, bora lá. Bora primeiro criar a estrutura base ali do teste, né? Vamos abrir aqui a Solution. Ok. Os testes, né? Test-End to End. A gente pega aqui a API. Genre. A gente já tem aqui nosso Create, nosso Delete, nosso Get. E agora a gente vai ter também o nosso Update. O folder aqui. Update Genre. Ok? Nesse Update Genre, vamos adicionar um carinha que vai ser o Update Genre API Test. Update Genre API Test. Ok?

**[00:47]** Esse cara vai ser Public. Opa! E agora também a gente vai adicionar aí o Update Genre API Test Fixture. Update Genre API Test Fixture. Ok. Update Genre API Test Fixture. Tá aqui. Vamos remover esse carinha que a gente não usa. Esse carinha vai ser Public. Novamente, ele vai herdar do nosso Genre Ability Fixture. Genre Ability Fixture. Ok. Aqui teremos também uma Public, né? Update Genre API Test Fixture Collection.

**[01:34]** Esse carinha aqui, a gente vai adicionar uma E-Collection Fixture. Ok. E aqui, a gente vai colocar a nossa fixture. Só ver. Opa! Na verdade, eu tenho que atualizar. É o Update Class, né? Colocar aqui. Ok. Aqui a gente traz o XUnit, então. Espera ele pegar. Ok. XUnit aqui. Trazer. Belezinha. E aqui eu coloco que é uma Fixture Definition, né? Na verdade, Collection Definition. Collection Definition. Ok. Name of. E aqui eu passo o nome da fixture. Belezinha até aqui. Tudo certo. Vamos voltar no nosso Update API Test. Aqui, então, eu vou colocar aqui a Collection, né?

**[02:25]** Collection, que vai ser... Name of. Esse cara. Belezinha. XUnit aqui. Então, aqui vai ter um Private Region Only. Update Genre API Fixture, né? Fixture. Vou trazer esse cara do nosso... Opa! Na verdade, o construtor, né? Pra injetar esse cara. Belezinha o construtor aqui. Vou passar ele pra Expression. Quebrar a linha. E ok. Tá aí o nosso cara. Vamos, então, aqui criar o primeiro teste, né? DisplayName. Ah! Na verdade, ele já tá aqui com... Não sei por que eu não tô trazendo esse Collection aqui do XUnit. Ah! Na verdade, né? DisplayName não. Eu tô adiando aqui a set, né?

**[03:12]** Aqui, sim, é DisplayName. DisplayName, por enquanto, a gente não coloca. Vamos colocar aqui um Thread também, né? Thread. Thread que a gente pode colocar vai ser o mesmo, né? Vai ser o End-to-End. End-to-End aqui, barra API. Barra API. Aqui a gente coloca Genre, barra... Esse carinha vai ser o Update, né? Update Genre. Traço. Endpoint. Endpoint. Ok. E esse carinha, a gente coloca aqui, então, Public. Public. A gente já sabe que vai ter um Task, né? A gente pode colocar aqui já, AsyncTask. Colocar esse cara.

**[03:57]** E, por enquanto, o primeiro, né? O primeiro teste que a gente vai fazer vai ser um UpdateNormal. Então, Update Genre. Só um Updatezinho básico ali pra gente ver o que tá rolando certinho. Ok. Então, vamos lá. O que a gente vai fazer aqui, né? Primeiro, pra gente fazer o Update, a gente precisa que esteja cadastrado esse cara, né? Então, pra estar cadastrado, a gente pode pegar um pouco de base lá no nosso... No nosso Get, que aí a gente começa a ir cadastrando, né? Um Genre ali. Então, eu vou lá no nosso Get. Vamos... Aqui no Get Genre. Get Genre API Test. Vamos pegar aqui o exemplo desse cara. Ok. Vamos ver se já apareceu aqui também. End-to-end, Genre, Update Genre. Beleza, tá bonitinho aqui. Aqui só não tá aparecendo... Ah, é verdade, né?

**[04:44]** Que a gente não colocou o Display Name ainda. Então, vamos lá. A gente pode começar pegando esse cara de adentro. Eu coloco aqui o Update Genre. Coloco Update Genre aqui. Name of. Update Genre. Ok. Lixo, né? Domain Entity, Genre. A gente precisa também do Domain Entity. Eu vou pegar, vou aproveitar e pegar aqui também. Esse cara, Domain Entity, aqui. Domain Entity. Vamos voltar lá. Get Genre API Test. A gente já coloca ele aqui também. Beleza. Certinho. Aqui é um List, então. Vamos trazer esse List. Ok. Genres, né? Vai criar vários Genres. Aí eu vou pegar o Target. Vai ser ali o índice 5, né? Que vai ser o sexto item. No índice baseado em 0.

**[05:29]** Esse carinha aqui também eu vou dar Import. Genre, Model, Output. Vamos importar também. O Update, ele também traz essa mesma resposta. A diferença é que aqui não vai ser um Get. Vai ser um Put. Aqui. O que ele está reclamando? Porque o Put também vai precisar de um Payload. Por isso que ele está reclamando. Vai ser o Payload do nosso objeto. Do nosso Update ali. Vamos lá. E aqui também eu vou fazer um Var Input. Var Input. Nosso Input vai ser um nil. Vamos só pegar ali conforme a gente fez no Category. Se a gente ver, o Update não vai dar para a gente usar o objeto. O Input e Update da Application. Porque o Input e Update da Application, ele já tem o ID lá.

**[06:14]** E o nosso Update da API, o modelo da API, não tem o ID. Porque o ID vem na rota. Então a gente vai fazer igual a gente fez aqui no nosso Update da Category. Update, Category, API Input. Então a gente vai fazer um carinha exatamente como esse. Update, Genre, API Input. Vamos lá então. Nil. Update. Genre. API. Input. Esse carinha vai receber o nome e o Exactive. Então vai ser... O Name a gente vai criar aqui. Pegar da Fixture. Fixture.getValue de GenreName. Ok. E um Fixture. Fixture.getRandomBoolean. Beleza, esses dois caras que a gente precisa.

**[07:01]** Vou só quebrar aqui para ficar um pouquinho mais vertical. Ok. Então a gente vai ter o Update, Genre, API Input. Ok. Que vai ser o nosso Input. Então aqui o que eu vou passar de payload vai ser o nosso Input. Vai ser o nosso Input. Aqui eu já posso até também trazer ele para cá. O nosso Update, Genre, API Input. Ele vai fazer parte, conforme aqui, vai ser o nosso API. API Models. Genre. E aí... É, vai estar no Genre. Não precisa de mais. Então vamos só trazer aqui. Domain. Em vez de Domain vai estar na API. API. E aqui vai ter API Models. E a gente vai ter um Genre lá também.

**[07:46]** Ok. Então ok. Aqui uma vez que eu tenho o meu Input que vai atualizar. Vou passar ele aqui no payload. Ele vai bater... Bater no Genres aqui com o Target ID Input. E aí eu preciso verificar. Chose. Not BNU. Status Code. Como foi o Update vai me retornar 200 mesmo. Isso aí está tudo certinho. Retornar 200 com um objeto. E aí esse Data ID tem que bater com Target ID. Ok. O Name vai ter que bater, na verdade, com o meu novo cara. O Input Name. E o Executive tem que bater com Input Executive. E eu preciso também fazer igual a gente fez lá no nosso... Foi no Daily que a gente bateu lá para ver.

**[08:33]** Mas no Create também. Eu preciso bater para ver se o objeto... Se o objeto no banco atualizou também. Então eu vou fazer igual eu fiz aqui no Create. Vou pegar aqui esse cara. E tem uma parte aqui que eu testei o objeto do banco. Que é esse. Genre From Database. Então eu vou também executar aqui o Genre From Database. Aqui eu vou pegar o Genre From Database. E tem que bater. O Input aqui tem que... Tanto o Name quanto o Executive tem que bater. Conquistar o Input. O Input ainda nem existe. Nem existe o tipo dele. Então por isso que ainda estamos obtendo alguns erros aqui. Esse carinha aqui já era... Cannot infer type implicit type at the construction variable response. Mas a response a gente já era para saber o que ela vai retornar.

**[09:18]** Por que está reclamando assim será? Por que ele sabe que... Vamos só ver aqui o push que ele traz. Traz um task. Que tem HTTP response e API response. É, já tem ambos. Ele deve estar dando ruim. Porque esse Input aqui ele nem sabe bem o que é. Então ele deve estar dando erro por causa disso. Ele nem sabe bem o que vai estar aqui. Então está dando alguns erros aí. Mas bom. No mais o nosso teste está ok. A gente depois testa o Output. Testa o Response Code. Verifica no banco se está tudo certinho. Acho que é isso então. Vamos aqui só tentar rodar o teste. Que bom, claramente não vai rodar. Porque tem bastante problemas aqui de compilação. Só para ver quais são.

**[10:04]** O Genre does not exist in the namespace. Opa, é Genre. Ok, a gente ainda vai criar. Vamos ver o outro problema que deu aqui. The namespace appeared Genre. API Input could not be found. Beleza, a gente vai criar também. Cache inferred type. Implicit type. Discrunched response. Esses carinhas aqui são porque eu usei o Genre que a gente ainda não tem. Então ok. Pelo menos o teste era isso. O teste aqui para o nosso Update. Na próxima aula a gente parte para implementar esse carinha que está faltando aqui. O Update Genre API Input. E também a gente implementa já o endpoint de Update. O que vai ser aqui depois. Ok. Então, perfeito. Até a próxima aula. Muito obrigado por estar comigo em mais uma aula. E até lá. Valeu.

---

← [Teste da resposta de erro quando tentar relacionar com categoria inexistente](../m10-genres-api-interface-adapters/f336-m10-a14-teste-da-resposta-de-erro-quando-tentar.md) · [Implementando o endpoint de update](../m10-genres-api-interface-adapters/f336-m10-a16-implementando-o-endpoint-de-update.md) →
