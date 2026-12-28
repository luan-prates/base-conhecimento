---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 16
titulo: "Primeiro teste do use case GetCategory"
duracao: "10:55"
status: transcrita
conteudo_id: 8305
video_id: "e8542b88-f6f0-43c1-a55f-0ae97280f6cd"
temas: []
---

# Primeiro teste do use case GetCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [UpdateGenre não muda as categorias quando é passado null](../m08-use-cases-genre/f336-m08-a15-updategenre-nao-muda-as-categorias-quando-e.md) · [Implementando o GetGentre](../m08-use-cases-genre/f336-m08-a17-implementando-o-getgentre.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, na última aula a gente fechou o nosso Update Genre, nosso Use Case de atualização de gêneros. E agora a gente vai partir para o próximo Use Case. E pensando aí, o próximo legal para a gente fazer é o Get, Get Genre. Então, vamos partir para ele. E vamos seguir o TDD e iniciar pelos testes. A gente já não tem teste para ele. Então, vamos criar, então, Genre. E aí a gente vai ter que criar a base para os nossos testes também. Então, vamos já por um aqui. É o Get Genre. Ok. E a gente vai fazer igual os demais. Vai ter um Get Genre e um Get... Na verdade, Get Genre Test e Get Genre Test Fixer. Ok.

**[00:50]** Bom, então vamos lá. Vamos lá. Get Genre Test. E o Get Genre Test Fixer. Opa, na verdade. Acabei colocando mesmo, né? Não daria certo. Get Genre Test Fixer. Get Genre Test Fixer. Ok. Nossa fixer aqui. A gente pode deixar esses carinhas aqui. Vai ser pública. Public. A gente vai herdar da nossa Genre. Use Cases. Base Fixer, né? Base Fixer.

**[01:36]** É isso mesmo. É isso mesmo. A gente vai herdar dela. E a gente vai criar a collection também desse cara, né? Vai ser uma Public. Class. Collection. Que vai implementar a nossa Collection Fixer. E bom, só. Não vai ter nada. Ok, o Next Unit é uma Collection Definition. Collection Definition. Name of. E a gente passa os carinhas aqui. Beleza. Vamos lá para o nosso teste, então. Get Genre Test. Mesma coisa aqui. Public. Tirar esses carinhas.

**[02:22]** Aqui a gente vai colocar a Collection que ele vai usar. Collection. E vai ser a Name of desse carinha. Next Unit. Belezinha. Aqui. E a gente vai ter um Private, né? Private Value Only. Da nossa Collection. Esse é o Fixer. Ok. E a gente vai criar o Constructor com esse cara. Constructor. Constructor com esse carinha. A gente pode colocar no modelo de expressão. Ok. Bom. Ao menos a base aí a gente já montou.

**[03:08]** A gente já tem. Belezinha, então. O que a gente pode partir aí, então? Vamos criar primeiro um Get. Onde esse Get nos retorna o item daquele ID específico. Então, vamos lá. Eu vou pegar aqui uma base no Update. Somente para a gente pegar isso aqui. Na verdade, eu vou pegar um carinha inteiro aqui. Eu vou pegar um lado final. Porque a gente já trabalha com com os IDs. Ok. Update General with Empty Category. Update General without Category IDs. Vou pegar esse cara aqui que ele já serve como base. E aí, a gente tem lista de IDs de categorias relacionadas para a gente verificar também o que está trazendo.

**[03:56]** Ok, então. Display Name vai ser o Get. Get. General. Get. General. Primeiramente, eu quero só ver se ele busca mesmo. Ok. Application. Aqui em vez de Update vai ser Get. General. Space. Ok. O Category Repository não vou precisar. Não vou fazer nada com ele. Meu General Repository eu vou precisar. Na verdade, eu vou pegar esse cara e colocar já lá. O User Case. Vamos pensar. O User Case precisa desse cara? Não, na verdade não. Eu usava ali no Update somente para validações. Meu User Case não vai precisar desse cara não. Então, o General Repository Mock esse cara eu vou precisar. E um JobWork Mock esse cara eu vou precisar também. Não tem muito para onde fugir.

**[04:48]** Bom. O General Repository Mock eu vou precisar vou precisar fazer um fazer aí um Mock dele, né. Para trazer o item, de fato. O Unit of Work eu não preciso fazer Mock mas eu vou precisar verificar se chamou depois. Então, eu vou precisar ver aqui também ele. Exemple Category Exist eu nem preciso desse cara. Eu posso passar aqui no meu direto aqui. Vou arrancar esse carinha daqui. Ok, então. Agora eu girei uma lista de categorias também, né. New Name e New Executive eu não preciso porque eu não vou atualizar. Vou fazer o Setup do Get aqui, né. Um Get com qualquer qualquer Guide e qualquer Cancellation Token é para me retornar esse Exemple General aqui.

**[05:46]** Return this Exemple General. E aí meu User Case aqui eu vou até trazer os User Cases de certinho mas vai ser o Get General. UserCase.GetGeneral Deixa eu já fazer esse Adress aqui. Using UserCase vai ser FullCycle.CodeFlix .Category . Nosso Application, né. UserCase .General .Get General Não existe ainda, beleza, mas vai existir. Então a gente vai adicionar ele. Vai ser ele que a gente vai usar. UserCase.GetGeneral Então, General.RepositoryMock .Object, ok.

**[06:36]** Esse é o que a gente vai pegar. .Object também. Na verdade, muito, né. Eu não preciso do .Object porque eu não vou alterar estado. Eu só estou buscando, então não preciso do .Object e nem do nosso Category. Eu só preciso do meu General mesmo. Ok, então posso passar aqui. É, não ficou muito legal, não. Mas eu posso fazer assim, ok. Ok, o input eu só preciso do ID. Então o input vai ser um .GetGeneralInput E esse input, ele vai ter somente o ID. Vamos lá. Ok. Vai ter somente o ID mesmo. Vai ser o ID da nossa Example ExampleGeneral, ok.

**[07:26]** Bom, perfeito, então. A GeneralModelOutput que é o retorno que ele vai dar. Ok. .UserCase.Random pra ele de fato buscar esse carinha. E aí eu espero que o meu output ele realmente não esteja nulo. Aqui ele sabe, né, que eu marquei, então. Ele sabe que tipo que vai ser. Então eu quero que o meu ID seja igual ao ExampleGeneralID. Quero que o meu name seja igual ao ExampleGeneralName. .name Quero também que o meu Executive seja igual, né. ExampleGeneral. Executive Meu createdAt também seja igual ao createdAt.

**[08:12]** Categories should have count exatamente igual ao meu ExempleGeneral. .count Na verdade .categories Categories.count Tem que bater. E pra cada Categories que eu tenho ali no ExempleGeneral, eu dou um forEach. Ah é, o redOnly não vai ter, né. Esse carinha, ele é um redOnly. Aí o redOnly já não vai ter. Mas eu posso fazer, então, um forEach aqui mesmo. forEach var expectedID nesse carinha.

**[09:02]** Eu faço aqui. Vamos ver se aqui está certo. .name var .printList .printContext Opa, forEach, né. forEach, então, aí agora foi. forEach, expectedID, no ExempleCategories, eu faço um Category, né, should contain, né. O nosso Output tem que conter todos os IDs, ok. No final eu verifico se ele chamou Update, mas na verdade aqui eu vou verificar se ele chamou Get. Se ele chamou Get, com um Grid qualquer aqui.

**[09:50]** Grid. E na verdade, é, eu posso testar se o Grid realmente bateu, né, com is igual, igual, né, se bateu com o ID que eu passei e qualquer Cancellation token. Inclusive aqui, né, eu posso, ah, está batendo também, então está perfeito, ok. Uma vez que ele tem que chamar, e onde for que ele não vai chamar. É isso, tem que verificar se ele trouxe certinho aí o nosso Genre. Ok, então vamos dar esse teste pra ver se está rodando, na verdade eu acho que nem vai, nem vai buildar, né. Nem mesmo buildou. Perfeito, era isso mesmo, nem mesmo buildar, já era já era o que eu esperava. Ah, e na próxima, eu acho que aqui já dá pra encher, parar pra também tomar uma licença, na próxima aula a gente parte para a implementação, ok.

**[10:38]** Nessa aula a gente fez o teste aí do nosso GetGenre, né, nosso primeiro teste aí do useCase de GetGenre. E na próxima a gente faz de fato a implementação ali para trazer esse carinha e o teste passar. Beleza? Bom, muito obrigado por estar comigo em mais uma aula e até a próxima, hein. Abração, valeu!

---

← [UpdateGenre não muda as categorias quando é passado null](../m08-use-cases-genre/f336-m08-a15-updategenre-nao-muda-as-categorias-quando-e.md) · [Implementando o GetGentre](../m08-use-cases-genre/f336-m08-a17-implementando-o-getgentre.md) →
