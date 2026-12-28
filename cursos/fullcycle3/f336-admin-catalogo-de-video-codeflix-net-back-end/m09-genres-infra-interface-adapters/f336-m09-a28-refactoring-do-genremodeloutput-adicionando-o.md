---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 28
titulo: "Refactoring do GenreModelOutput adicionando o Name da Category tamém"
duracao: "12:08"
status: transcrita
conteudo_id: 8599
video_id: "842572ed-f022-4c5e-8129-5a53a358732f"
temas: []
---

# Refactoring do GenreModelOutput adicionando o Name da Category tamém

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado do UseCase GetGenre testando as relações](../m09-genres-infra-interface-adapters/f336-m09-a27-teste-integrado-do-usecase-getgenre-testando-as.md) · [Teste integrado useCase CreateGenre](../m09-genres-infra-interface-adapters/f336-m09-a29-teste-integrado-usecase-creategenre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Beleza? E bom, nessa aula aqui então, a gente vai fazer aquele reférito que eu havia comentado na última aula, que é a gente não vai ter aqui, né, uma lista de Guides, e sim, vamos ter objetos onde a gente vai ter o ID e o Name do Genre, ok? Esse aqui é o nosso Genre Model Output. Então, vamos até aproveitar, né, o nosso teste do Genre que a gente fez aqui, e a gente vai falar aqui, poxa, ele não vai ter mais isso aqui, né? Na verdade, eu vou dar um tourist aqui mesmo, vou fazer um for it, mas agora esse objeto aqui vai ser o Relation Model, e esse Relation Model, ele vai ter, na verdade, um ID. Então, é esse Relation Model ID que vai ter que bater. Relation Model ID vai ter que bater aqui, né? E, na verdade, eu vou acabar fazendo um outro carinha, né? Aqui ainda no nosso Get, com o relacionamento, opa, isso aqui, aí ok, esse Relation Model aqui vai ter que conter, né, esse carinha, né? Na verdade, nosso Expected Genre, Categories, vai ter que conter o nosso Relation Model, e o nosso segundo item aqui vai ser que o nosso Relation Model, Relation Model, opa, Relation Model, pega ele aqui, né, mais fácil, não sei porque eu escrevi errado ali, nosso Relation Model ponto name, tem que ser nu, ponto choose binu, ok? E, bom, agora vai quebrar, realmente, né, o name não tem name, ah, aqui, Relation Model ponto ID também, Relation Model ponto ID, ok? ID aqui também não tem, ok, então tá quebrando aí, realmente,

**[01:44]** era o esperado, né? Se eu tentar rodar de novo, não vai nem buildar, então não vai nem rodar, e beleza, são os dois carinhas ali. Então, vamos alterar lá o nosso Output Model, né, Genre Model Output, na verdade, pra que ele tenha esses caras. Então, aqui eu vou criar, vou criar aqui no mesmo arquivo, ou poderia, talvez, criar num outro arquivo também, né, pra organizar um pouquinho, mas vai ser muito, vai ser muito, aí, né, coplado aí esse cara, né, porque vai ser um carinha que eu vou usar somente aí, então eu vou usar aqui embaixo mesmo, vou criar esse cara, Public Class, vai ter o nosso Genre Model Output Category, Category, Category, e esse cara aqui, ele vai ter o seguinte, né, ele vai ter o nosso ID, que vai ser um Grid, e vai ter o nosso Name, também vai ser uma String aqui, String, Name, beleza.

**[02:41]** Vamos fazer aí também o nosso Constructor, né, Geral Constructor, Geral Constructor com os dois, e beleza. Aqui a gente deixou os nossos carinhas todos com GetTest, mas não tem importância, é um DTO mesmo, vamos só passar esse carinha pra baixo, passar esse cara aqui pra baixo, e ok, então, vai ter um ID, vai ter um Name, a gente tem aqui já o nosso Constructor, e ok. A gente pode até, talvez, né, diminuir aqui o nosso Constructor, fazendo aquele carinha aqui, aqui a gente tem o ID e o Name, e aqui a gente tem o ID e o Name, beleza. Ficou um pouquinho menor, mas fácil de ver.

**[03:26]** Beleza, então, a gente tem o nosso Genre Model Output Category, e agora a gente vai ter o nosso Genre Model Output Category aqui também. Então, esse carinha vai ser uma lista de Genre Model Output Category, ok, e aqui pode ser uma Category mesmo. Aqui ele está reclamando, por quê? Porque o que vem aqui é uma lista de Guide, né, não é esse cara. Então, o que a gente vai fazer? Em vez de vir uma lista de Guide aqui, a gente vai, de fato, receber uma lista dos objetos, e isso vai quebrar muitas coisinhas ali no nosso código, ok? Mas, ok, vou receber essa lista, e essa lista vou mandar pra cá, e assim por diante. Ok, até aqui. Belezinha. Então, é isso mesmo. Aqui no nosso Genre Categories, esse cara aqui que ele estava esperando.

**[04:18]** Canal Convert List to System Guide. Por que esse cara é um System Guide? Ah, tá, o Genre aqui, né. New Genre Categories. Beleza. Nesse cara aqui, a gente vai pegar esse Categories, fazer um For Each, fazer um Select, na verdade, né. Um Select aqui, e a gente vai dar um New. Esse é o nosso novo objeto. Esse carinha aqui, a gente já vai dar um Name Null pra ele. Ah, na verdade, é preciso, né. Posso usar aqui mesmo. Aqui, na verdade, eu posso até já fazer, então, o Name acabar sendo Null. E aqui, acabar já marcando como Nullable. Beleza. Então, o Name aqui pode ser Null, porque ele está reclamando. Canal Convert Null List é ótimo, Nullable.

**[05:03]** Reference Type, String Name. Mas, na verdade, pode ser Nullable, a String, ok. Aqui é Nullable também, então, perfeito. Então, aqui eu não vou passar, vou passar somente o ID que eu tenho, né. E aqui, na verdade, Select, aqui vai ser o Category ID. E aí, eu vou retornar esse carinha aqui, ID. Opa, Category ID, Category ID. E acho que é isso. Vamos só pegar esse cara aqui. O que eu esperava receber nesse cara é o nosso Red Only List, né. Então, eu vou dar um aqui. True, tem um Red Only? Não. Então, True List. .asRedOnly Vamos ver se isso aqui dá certo só.

**[05:49]** Ok, isso aí, então. O que eu falei vai ser pegar o Category, né. Pegar aqui os IDs, eu tenho uma lista de IDs, vou transformar no nosso objeto. Aí, eu vou deixar Null, o Name. E vou dar um True List e asRedOnly para respeitar ali e ficar um Red Only. Beleza, então, é isso aqui. Só que agora, vamos tentar rodar. Agora vai quebrar bastante coisinhas aqui. Na verdade, até nos outros testes. Nós vamos focar nesse aqui por enquanto. E vamos ver, provavelmente não vai nem rodar porque... É, na verdade, rodou sim. Rodou e passou. Verdade. Verdade, porque... O nosso retorno dos Use Cases, né. Eu estou passando Gema aqui para dentro. Então, já está isoladinho aqui. Eu não vou ter problema nos meus Use Cases, né. Somente no... Naquele Use Case que eu quero realmente...

**[06:36]** Que eu quero realmente colocar aqui o... O nome também, né. Lá no nosso List. A gente vai ter que fazer um pouquinho diferente desse carinha. Mas, até lá, esse carinha está resolvendo. Os testes continuam passando. Vamos rodar todos aqui, só para garantir que está tudo... Tudo continua funcionando aí com essa... Com esse Refractoring, né. Opa, já parece que algo... Não continua funcionando, né. Cannot convert System Gidget to... Vamos lá. É claro, né. Os nossos testes unitários aí. Então, vamos lá. Aqui eu tenho o Categories Ids. Beleza. E aqui eu tenho o Categories Should Contains. E aí... Esse carinha aqui, na verdade... Vamos ver se o Contains recebe um... Também recebe aí...

**[07:22]** Um nome para a gente... Não, acho que não, né. Categories Ids. Para cada Categories Id que eu passei. Categories. .Should Should Have Should have... Bom, então... Peguei a listagem, os Ids. E agora esse carinha aqui, ele tem Name e Id. Categories Should Contains. Será que eu consigo passar?

**[08:08]** Should Contains. Vamos ver se ele dá uma... Se ele deixa eu... Fazer algo aqui. Deixa eu ver. Eita. Ah, é verdade. Não preciso de nada. Vou dar um false aqui. Só para ver se ele aceita isso. Ah, ele aceita uma expressão. Bom, tem que conter, né. Vou colocar aqui, então, o nosso Relation, né. E aqui... Relation.id É id mesmo, né. Relation.id Igual ao id que eu estou procurando. Igual esse id aqui. Beleza, né. Isso aqui é só para verificar se o meu... Se o id que estava no input que eu passei para esse cara, né. Lá no nosso Creator. Vai bater, né, com o id que veio ali na relação.

**[08:57]** Ok, então esse carinha aqui. Ok. Vamos ali para o próximo. Esse carinha aqui vai ser... Exatamente igual. Então, o que eu vou fazer aqui, eu tenho uma expector de id. Eu vou colocar aqui, Relation. E o que eu tenho que achar é o Relation.id Que seja igual ao nosso expector de id. Vamos ver o próximo também. TestContainer, R resist. Esse carinha aqui também. Contains, vai ser a mesma coisa, né. Vou chamar de Relation, aquele modelo que a gente criou. Vai ser Relation.id Batendo com o expector de id. Já está acabando, então ok.

**[09:43]** Aqui é a mesma coisa, eu tenho o expector de id, então vamos lá. Relation.id Beleza. Vamos lá. Falta uns dois. Somente esse aqui. Então vou chamar também de Relation. Relation.id Igual, igual. Opa, fiz alguma besteira aqui. Ok, isso aí acho que está batendo já. Vamos para o nosso último carinha. O nosso último carinha é esse aqui. Então expector de id. Na verdade, que ele contenha um objeto de relação que o id desse cara bata com o nosso carinha aqui. Beleza, vamos lá.

**[10:31]** Vamos rodar esses testes e ver se está tudo passando. Tchã, tchã, tchã. Vamos lá. 268 testes. Se todos passarem eu vou estar bem seguro aí. Regressão ok. Nesse respector que a gente fez sem quebrar nada que já estava funcionando. Vamos lá. Rodando. 28 testes. 33, 39. Uma galerinha aqui já passou. Bom, todos né. Finishes, 366 testes. Ah, engraçado, 366. É porque eu acho que ele não conta os nossos theories lá que a gente fez.

**[11:18]** Também os nossos data generators. Mas boa. Então passou todos os testes aí. Belezinha. A gente realmente não teve tantos efeitos colaterais quanto eu pensei a princípio. E é isso. Então agora o nosso nosso General Model Output agora, ele tem uma lista somente de leitura aqui de General Model Output Category que é uma abstraçãozinha no category onde vai ter o nome e o ID. Ok? E aí na listagem a gente vai fazer algo legal ali pra trazer esse cara pra cá também. Beleza? Bom, então era isso dessa aula. Esse respector que a gente fez já está ok. Era melhor fazer agora do que deixar pra fazer lá no use case do list. Porque senão a gente ia ter que voltar fazendo. Mas eu acho que o use case do list vai ser o último aí o último use case que a gente vai atacar. Mas era isso. Beleza? Espero que você tenha gostado.

**[12:04]** Muito obrigado por estar comigo e até a próxima aula. Abração. Valeu!

---

← [Teste integrado do UseCase GetGenre testando as relações](../m09-genres-infra-interface-adapters/f336-m09-a27-teste-integrado-do-usecase-getgenre-testando-as.md) · [Teste integrado useCase CreateGenre](../m09-genres-infra-interface-adapters/f336-m09-a29-teste-integrado-usecase-creategenre.md) →
