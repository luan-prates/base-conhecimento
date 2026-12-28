---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 11
titulo: "Teste do endpoint de create"
duracao: "12:35"
status: transcrita
conteudo_id: 8694
video_id: "bdd34f4a-4b8a-4354-ad39-39c2a389949c"
temas: []
---

# Teste do endpoint de create

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Teste do delete incluindo os relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a10-teste-do-delete-incluindo-os-relacionamentos.md) · [Implementando o endpoint create](../m10-genres-api-interface-adapters/f336-m10-a12-implementando-o-endpoint-create.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na sala que a gente vai dar prosseguimento, a gente já criou ali o nosso nosso Get, nosso Update, e agora a gente vai criar aí os testes End-to-End, referente ao nosso Create, o Create do New Genre, criação de um novo gênero. Aqui, a gente vê o nosso teste End-to-End, API, Genre, a gente tem o Delete, o Get, e a gente não tem a criação, então vamos lá criar um Create mesmo. Vou criar a pastinha, né? Vai ser o Create, Create Genre, na verdade, OK. Vamos seguir o mesmo padrão, a gente vai adicionar aqui uma classe, que vai ser a Create Genre API Test, OK, Create Genre API Test.

**[00:50]** OK, vai ser Public, Public, vamos tirar essa galerinha daqui, beleza. E vamos já criar também aqui o nosso Create Genre API Test Fixture, que é o padrãozinho aí que a gente sempre faz, Create Genre API Test Fixture, Create Genre API Test Fixture, beleza, pertinho. Esse cara também pode ser Public, as galerinhas aqui podem sair daqui, beleza. Esse cara aqui, como sempre, a gente vai herdar do nosso Genre Base Fixture, beleza. E a gente também vai criar a nossa Collection, vai ser um Public Class, Create Genre API Test Fixture Collection, Collection, OK, e vai herdar daqui Collection Fixture com o Generic desse cara, beleza.

**[01:59]** Vamos só trazer o XUnit, também avisa aqui que é uma Collection, né? Collection Definition, com o NameOf, NameOf, a nossa Create Genre API Test Fixture. OK, até aqui então, tudo bem? Então, Ctrl-C nesse cara e vamos lá no nosso Create Genre API Test, para terminar de fazer ele, né? Aqui eu já tenho as Collections, então eu já sei qual Collection que vai ser, então vem aqui, Collection, Collection, vou pegar a NameOf desse cara. OK, vamos trazer o XUnit pra cá, XUnit também, Create Genre API Test, né? Então a gente já, opa, já sabe aqui que vai ter um Private, Private Only, uma Fixture, Fixture, belezinha.

**[02:48]** E a gente cria o Constructor pra engenhar até esse cara. Cria a gente o Constructor e vamos engenhar até esse cara, beleza. Bom, até aqui então tudo OK, o Constructor vai engenhar até esse cara, eu posso até mudar aqui pra usar a Expression, né? E belezinha. Agora a gente segue então a criar o Factor aqui, displayName, displayName a gente já vai colocar. Daqui a pouquinho, né? Trait, Trait. Conforme a gente fez no último teste ali, o Trait é AND to AND, né? E aqui a gente coloca então Genre, Genre, barra. Create Genre, traço, AND points, AND points.

**[03:40]** OK. Nosso primeiro teste vai ser a criação tranquila ali de um Genre, né? Sem muita coisa ali, sem relacionamento, é somente a criação mesmo do testado que você está criando. Então vamos criar como um Create Genre mesmo. Public, a gente sabe que vai ter operações assíncronas, né? Então vamos colocar AsyncTask e vai ser um Create Genre mesmo. Create Genre. OK. Então a gente já pode colocar o nome aqui, nesse carinha, vai ser o Name of, Create Genre. OK. Aqui essa Task a gente traz aqui o Threading e aí o Create Genre. E aqui só para ele parar de reclamar, Return Task.CompletedTask.

**[04:25]** OK. Só para ele parar de ficar reclamando ali. OK. Vai reclamar também do Async, né? Enquanto a gente tira o Async então. Só para não reclamar. Daqui a pouco a gente volta. E, bom, aqui está tudo certo. Vamos só ver se o Trait aqui está certinho. AND to AND. Ah, AND to AND barra API, por isso que ela está abaixo. AND to AND barra API. Lá para cima na verdade, né? Agora está certo. AND to AND barra API. Genre. Create Genre. Endpoints. Beleza. E até aqui nenhum teste. Então vamos lá. Aqui eu vou acabar trazendo... Bom, na verdade a gente não precisa... A gente não precisa fazer muita coisa antes de inserir, né?

**[05:12]** Porque eu não preciso inserir nada, né? É a chamada ali que vai inserir. Então acho que eu nem preciso fazer nada no Arrange, né? Porque normalmente no Arrange, no Update ou no Get a gente tem que inserir ali e preparar o ambiente. Mas como eu não tenho nada e eu quero criar realmente então acho que não vamos precisar do Arrange não. A gente vai precisar somente da chamada. Eu vou pegar aqui o nosso Get Genre só para... para pegar a chamada como foi feita. Aqui o nosso Get Genre mesmo. Só pegar esse carinha aqui. Vamos voltar e vamos colocar ele aqui. Ok. Apaga esse cara. Então aqui eu já vou começar no Act, né? O Response e o Output. Agora sim ele está reclamando por causa da falta do Async aqui.

**[06:00]** Async. E... É isso então. Tem o Async ali, tudo certo então. API Response é isso mesmo que vai vir. API Response. Vai vir um Genre Model Output também, né? O Create ele retorna um Genre Model Output. Ok. Aqui no Genres eu não passo mais D. Eu só mando o Genres e ele vai cadastrar. E aqui o AgeFixed API vai ser um Post na verdade, né? Post. E o meu Post ele já tem aquilo que ele vai receber um Body. Como é que a gente colocou mesmo? Aqui um Object Payload, né? Esse Object Payload pode ser um New, né? Um New... Um New Create Genre Input.

**[06:46]** New Create Genre Input. Vamos só importar ele na nossa Application. Que vai ser exatamente igual. E aqui nesse carinha a gente tem algumas coisas para passar para ele, né? Vamos só quebrar aqui então. Vou chamar o Genre. Ok. Juntamente com o Genre eu vou mandar o nosso Create Genre Input. A primeira parte aqui é um Name. Então eu posso fazer um Fixture.GetValid.Name. Ok. Aqui. Segundo momento é o Executive, né? Eu posso fazer um Fixture.GetRandomBoolean. Opa. Não tem o RandomBoolean. Isso tem o GetRandomBoolean, realmente. Alguma coisa eu tinha digitado errado.

**[07:31]** Depende de não aparecer. E a instalação de categorias eu posso deixar Null. Então é isso que eu preciso. Agora esse cara aqui eu vou passar ele para o Arrange, né? Porque a gente vai precisar depois verificar no Assert. Então vai ser Var Input igual... API Input, né? API Input igual a esse carinha que a gente criou. E aí eu acabo passando ele aqui. Ok. Generous API Input. Beleza. É isso aqui então. Vai retornar um General Model. Response. Should. Should not be Null, né? Status Code. Tem que ser o CreatedAt. Vamos ver aqui.

**[08:17]** Using.NET. Created. Vamos ver se ele tem... Opa. Travo o Status Code aqui, né? Created, né? 201. Ok. Output should not be Null. Não tem que ser Null. Output. Output Data. ID. Aí o ID, eu só sei que ele não pode ser Null, né? Mas eu não sei que ID que foi criado. Should not be Null. Not be Null. Ah, é. Not be Empty, né? Porque o Guide não pode ser Null. Então, não pode ser Empty. O Data aqui também, né? Eu tenho que falar aqui o Output Data. Output.Data.

**[09:04]** Should not be Null também. Conto. Code. Not be Null. Ok. Não pode ser Null. Aí o Data ID. Não pode ser vazio, né? Tem que vir alguma coisa no ID. Mas eu só vou falar aqui. Eu sei que esse cara não vai ser Null. O Name tem que ser igual ao nosso API Input Name. API Input Name. E o valor tem que ser igual ao nosso API Input IsActive também. Data IsActive should be OK. E aqui também, eu preciso verificar o banco de dados, né? E para verificar o banco de dados, eu vou acabar precisando do Data ID aqui. E a gente até já tem, né? Lá na nossa Fixer.

**[09:49]** Eu vou vir aqui. Var. Generate from Database. Vai ser igual ao nosso Fixer. Ponto. Persistence. Ponto. Get by ID. E aqui eu faço o ID que justamente veio aqui do Output. Output Data ID. Beleza. Então, aqui o que eu faço? Generate from DB. Na verdade, eu tenho que dar um Await, né? Await aqui. E o Generate from DB. Ponto. Name. Ponto. Should. Be. E tem que ser o nome que a gente passou, né?

**[10:34]** Assim, o Name e também o nosso... O nosso... IsActive. Should be também o que a gente passou. O que a gente passou no API Input aqui. API Input Name. OK. API Input Name. Só fazendo novamente, né? Um pouco redundante, talvez, mas só para verificar se tudo do banco também está batendo. OK? E aqui também, como eu não passei nada, eu preciso com o Output. Ponto. Data. Ponto. Opa! Output Data.Categories. Should have count zero. Should have count zero, né? Should have count zero. Beleza. Generate from DB.Name.

**[11:21]** Aqui eu só vou, na verdade, também... Falar que ele é Should Not Be Null, né? Should. Not Be Null. Não deve ser nulo. Opa! Should Not Be Null. Beleza. E aqui eu falo que eu já testei se não é nulo, então não vai ser nulo. Aí eu testo o Name e testo o IsActive. OK? Então, bom. Esse aqui é o nosso teste, né? Do nosso... Do nosso Creative Era. Então, a gente está testando aqui, né? Se a resposta veio OK, se o status foi OK. Se os dados da resposta estão batendo com o que a gente mandou. E também verificando se no banco ele cadastrou bonitinho conforme a gente precisava. OK? Então, a gente pode vir aqui e fazer o teste. Bom, claro que não vai rodar ainda, né? A gente ainda não implementou. Aqui é pra ele esperar um 201 created.

**[12:08]** E vai retornar um 404 porque não vai encontrar a rota. Vamos só esperar pra ver se é isso mesmo. Sendo isso aí, a gente já pode partir... Na verdade, a gente encerra essa aula pra não ficar muito grande, né? E aí, na próxima aula, a gente implementa esse cara. Isso mesmo, ó. Esperava que fosse um 201. O que veio? 404. Então, deu erro aí. Na próxima aula, a gente parte pra... Pra implementar esse carinha. Pra realmente implementar o created. OK? Bom, muito obrigado por estar comigo mais uma aula. Até a próxima. E abração, hein? Valeu!

---

← [Teste do delete incluindo os relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a10-teste-do-delete-incluindo-os-relacionamentos.md) · [Implementando o endpoint create](../m10-genres-api-interface-adapters/f336-m10-a12-implementando-o-endpoint-create.md) →
