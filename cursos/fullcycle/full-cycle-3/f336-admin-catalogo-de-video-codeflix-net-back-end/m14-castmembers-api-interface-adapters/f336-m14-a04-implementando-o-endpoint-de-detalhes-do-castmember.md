---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 4
titulo: "Implementando o endpoint de detalhes-do-CastMember"
duracao: "11:26"
status: transcrita
conteudo_id: 9036
video_id: "52db76f7-bace-42ce-b4e3-ff1e53237446"
temas: []
---

# Implementando o endpoint de detalhes-do-CastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Testando o endpoint de detalhes](../m14-castmembers-api-interface-adapters/f336-m14-a03-testando-o-endpoint-de-detalhes.md) · [Testando o NotFound do Get CastMembers](../m14-castmembers-api-interface-adapters/f336-m14-a05-testando-o-notfound-do-get-castmembers.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai partir, então, para implementar, conforme a gente fez ali na última aula, o teste do GET dos nossos CacheMembers, e agora a gente vai partir para implementar, então, o endpoint para a gente responder o GET do CacheMembers cartinho. Então, aqui a gente tem os Controllers, ok? Category dos Controllers e Generous Controllers. E a gente vai criar aqui o nosso CacheMembersController. Class, ok, CacheMembersController, ok. Igual a gente tem aqui no nosso Category, por exemplo, a gente tem aqui o Mediator, né? Mediator, a gente vai adicionar ele lá.

**[00:47]** A gente também tem aqui já na APIController, Route, e assim por diante. Na verdade, aqui ficou até um pouquinho preso, ficou junto demais, né? Então, a gente vai passar esses carinhas para lá, porque a gente precisa, esses carinhas aqui também. E na verdade, a gente já pode até pegar aqui o exemplo do nosso GET, que é esse cara aqui. Esse é o PUD, esse é o GET, ok. A gente já pega esse exemplo aqui também, ok? Então, vamos lá. Aqui no Controller, a gente já coloca aqui os nossos atributos, a APIController, a Route, isso aqui tudo vai certinho, dessa maneira mesmo. Aqui também a gente coloca o nosso Mediator e também já vamos inicializar ele. Primeiro eu vou só trazer o que está faltando aqui, né? E o nosso Mediator.

**[01:35]** Beleza, a gente vai inicializar ele aqui. Belezinha. E bom, estando aí com o Mediator, estando com os nossos atributos certinhos, né? A gente pode puxar aqui o exemplo que a gente pegou ali do nosso Category, né? Então, aqui realmente vai pegar pelo ID, vai produzir o ResponseType. E aqui a gente sabe que ele vai soltar um RepairResponse. E aqui só não é Category, né? Depois a gente tem que tirar aquele carinha lá de cima. Porque aqui na verdade é CastMemberModelOutput. CastMemberModelOutput. Ok, deixa eu só vir aqui para tirar se ficou algum... não, não ficou. Ok, vai ser status 200 mesmo, belezinha. Problema de Tails, né? Caso não encontrar, mas isso aqui a gente nem precisa colocar por enquanto.

**[02:23]** A gente vai ter um teste específico para isso. Ah, bom, getById, beleza, peguei um ID aqui. E vou soltar esse cara, né? Aqui eu peguei o ID. Então, new GetCastMemberInput. GetCastMemberInput. Então, SelectionToken, aqui eu deixo um SelectionToken. E dou Return aqui. Ah, engraçado, ele não está pegando o OK. Ah pá, na verdade é porque aqui está com erro, né? Esse cara aqui, na verdade, tem que ser um CastMember, não Category. Boa. Esse OK aqui, por que será que ele está reclamando? CreateMethodOK.

**[03:09]** Ah, na verdade eu tenho que herdar, é o ControllerBase. Deixa eu só confirmar. Tenho que herdar o nosso ControllerBase. Vamos lá. ControllerBase. Beleza, agora sim. Return. E bom, vamos ver se o nosso teste agora consegue pegar certinho. Vamos executar novamente, ele vai rodar o nosso teste end-to-end. Ele é integração, de certa forma, end-to-end. Mas esse aqui, como ele vai fim a fim, vai no banco, volta, a gente está colocando ele como end-to-end. Vamos lá, vamos ver se vai bater certinho. Opa. The home user expects the enum to be http or 200 OK, but found unprocessable entity 422.

**[04:04]** Vamos ver o que que aconteceu. Na verdade é um unprocessable entity, então provavelmente foi algo que eu mandei no teste. Vamos puxar o teste aqui novamente. Vamos ver se eu mandei aqui certinho. Fiz aqui um GET. Cache Member, Example ID. Ele teve que ter dado unprocessable entity. Será que esse ID que eu passei aqui é um ID que está OK? Vamos fazer o teste. Eu vou colocar um exemplo ID aqui. Vamos fazer um teste. Ele teve que ter dado unprocessable entity. Será que esse ID que eu passei aqui é um ID que está OK? Vamos fazer o teste. Eu vou colocar tanto aqui. Na verdade aqui vai acabar não chegando, imagino eu, mas vamos colocar aqui também.

**[04:49]** E vamos rodar esse teste novamente, porém debugando, só pra gente ver o que que está chegando ali. Vamos lá, debug. Vamos ver. Chegou aqui, beleza. Vamos ver se vai dar tudo certinho. Beleza, chegou aqui. Esse cara aqui, Exemple ID, ele é um GIVE VALUE.

**[05:35]** Vamos ver. É pra ser, né? Esse exemplo aqui. Vou fazer ele passá-lo. Ah não, mas aqui ele já vai dar o EXCEPTION. Já dá pra ele estar me mostrando o que que tem aqui nesse ID. Cadê o nosso CodeStack? Imediate Window aqui, né? Vou só colocar. Exemple, opa. Exemple.id É, é um GID.

**[06:23]** OK. Talvez eu precise dar um toString aqui pra ele. Vamos por um toString. Mas acho que ele já parou automático o toString, então não era pra ser necessário. Cached Members, OK. Cached Members é o nome do nosso controller mesmo. From Route, um GID e um Cancellation Token. Mas ele é um Cancellation Token é porque ele é assíncrono, OK. Beleza, vamos ver se esse toString aqui vai fazer alguma diferença. E aqui também está reclamando. Ah... Typed on String Cached Members. Não, esse está correto. Vamos rodar o teste novamente pra ver mais uma vez.

**[07:24]** Vamos lá, ele demora um pouquinho pra rodar. Mas aí a gente já faz o check. Muito provavelmente, acho que ainda vai dar o erro, né. O toString ali provavelmente ele já estava fazendo. Mas vamos confirmar. Rodou, deu erro novamente, né. Era esperado que viesse um 200. Expected to be... But found HTTP status false. Vamos novamente debugar esse cara. Debug. E aí a gente entra aqui pra ver se ele realmente vai chegar lá no controller. Ou se antes de chegar no controller, algo está barrando ele. Vamos ver. É, de fato ele chegou aqui. Vamos ver se ele pegou. Pegou o giro. Vamos ver agora então o que aconteceu aqui.

**[09:01]** A nossa exception. Foi. Error constructing handler for request of type mediator request handler. Ah, verdade, a gente não deve ter colocado aqui. Ah, mas vamos ver se a gente teve aqui. Error constructing handler for request of type mediator request handler. Use cases. Cast member. Get cast member. Get cast member input. Application use cases. Cast member column. Cast member module output. Register your handle with the container. See the example.

**[09:47]** Acho que aqui faltou registrar esse cara pra gente conseguir executar ele. Vamos só ver aqui. Aqui o nosso API modules. Na verdade configurations. Use case configurations. Acho que a gente acabou não registrando aqui os carinhas. Add mediator. Ok, o add mediator vai trazer todo mundo pra cá. Add repositories. Talvez a gente não tenha o repositório que a gente precisava ter. Vamos lá. E category. Acho que é isso mesmo. Encontrou. É o nosso I. Cast member repository. Que vai ser o cast member repository? Cast member repository. Ok.

**[10:33]** Vamos tentar novamente. Vamos ver. Acho que ele não estava conseguindo formar as dependências daquele objeto. Agora sim. A gente acabou não registrando. Eu acabei não registrando. E não conseguiu formar as dependências. Agora a gente registrou aqui. Já conseguiu formar todas as dependências do nosso use case. Trouxe bonitinho. Na próxima aula a gente parte só pra fazer um teste. Pra verificar. Passar uma ID que não existe. Que me retorna um 404 mesmo.

**[11:19]** E aí a gente fecha o guest também. Obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Testando o endpoint de detalhes](../m14-castmembers-api-interface-adapters/f336-m14-a03-testando-o-endpoint-de-detalhes.md) · [Testando o NotFound do Get CastMembers](../m14-castmembers-api-interface-adapters/f336-m14-a05-testando-o-notfound-do-get-castmembers.md) →
