---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de castmember"
aula: 2
titulo: "Testes integrados do endpoint de criação de castmember"
duracao: "11:50"
status: transcrita
conteudo_id: 9244
video_id: "4879c698-ef39-40ac-8d94-d11caefd9825"
temas: []
---

# Testes integrados do endpoint de criação de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de castmember](f330-m20-api-de-castmember.md)

← [Criando controller de castmember](../m20-api-de-castmember/f330-m20-a01-criando-controller-de-castmember.md) · [Implementando o endpoint de criação de castmember e corrigindo as sealed classes](../m20-api-de-castmember/f330-m20-a03-implementando-o-endpoint-de-criacao-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, como vocês já sabem, vamos começar fazendo os TDDs, o teste integrado do nosso método de criar um Cast Member, e aí depois a gente vai começar a implementar a partir do TDD. Então, bora lá. Eu vou vir aqui para o Cast Member API Test direto, porque é aqui que a brincadeira vai começar no TDD. Então, receitinha de bolo, né? Vamos criar um teste novo aqui, arroba test do Jupyter, legal. Então, vamos lá. Given a valid command, when calls createCastMember should return its identifier.

**[00:58]** Bacana. Então, given, when, then. Given, receitinha de bolo, expectedName fixture.name, expectedType fixture.CastMember.type finalVar, finalVar expected.id igual a CastMember.id.from, e aí aqui um id genérico qualquer. Bacana. Vamos lá. FinalVar a command receit igual new createCastMemberRequest. Então, aqui a gente vai enviar uma request, que vai ser feito o bind lá na nossa controller, que depois vai ser convertida para o comando que o use case entende. expectedName, expectedType.

**[02:14]** Bacana. E por último, a gente precisa mocar o comportamento do nosso createCastMemberUseCase, porque ele é um mockbin, ele é um cara dummy. Então, vamos falar que quando createCastMemberUseCase tiver o método execute com qualquer parâmetro, then return expectedId aqui, e ele retorna, deixa eu só me lembrar aqui, o que que o nosso create, ele retorna um output. Então, output.from, e aí vamos colocar aqui direto o expectedId e vamos criar uma sobrecarga aqui pra ele, que é recebendo o id direto, unid, unid.getVal, e aí esse cara aqui a gente até pode chamar o from aqui, passando apenas o id. Bacana. E aí vamos mover esse cara pra cima aqui.

**[03:22]** Beleza. Então, ele já tá retornando aqui bonito e bacana. Agora a gente vai precisar, então, simular a request no end. Então, mockmvcrequestbuilders.post, deixa eu fazer um import estático aqui, barra castmembers, content-type, media-type, application-json e content, mapper.writeValueAsString, e aí a gente vai colocar aqui, cadê, expect a command, na verdade. Vamos converter essa request pra uma string e colocar aqui no conteúdo da requisição. Beleza, é isso aí. Finalvar a request. Beleza. Agora vamos performar a request, executar a request, gzmvc.performArequest, e a gente pode printar aqui o que está resultHandlers.print.

**[04:40]** Então, vamos printar e vamos colocar esse cara aqui pra uma resposta. Finalvar a response. Beleza. Esses caras aqui estão reclamando porque eles lançam exceptions, então vamos colocar aqui o nosso metrôs exception. E aí aqui no demo a gente vai trabalhar em cima da resposta. Então, vamos colocar aqui response, só pra ficar tudo na mesma linha aqui as assertions. Então, response, and expect status, então tem que trazer mock, mvc, resultMatchers aqui embaixo, status, já deixa até importar estaticamente esse cara, isCreated, and expected header string location, que seja castMembers, barra, mais expectedId.getValue, and expectedHeader.stringContentType, mediaType.application.jsonValue. E por último, a gente vai verificar aqui com o jsonPath, que retornou um id, e esse id é, vamos usar aqui o hamcrest, que é a ferramenta de verificar.

**[06:25]** Cadê? Deixa eu trazer aqui, vamos ver se tem mock, mvc, builders, resultMatchers. Opa. Bom, vamos trazer o matchers do real, agora sim, equals to, e aí vai ser o expectedId.getValue. Deixa eu também importar estaticamente o equals to aqui. Excelente, então já fizemos aqui os assertions com base na resposta da request que a gente acabou de simular.

**[07:10]** E aí por último a gente pode usar o verify também, que o nosso createCastMember foi chamado uma única vez, o execute, com os argumentos, actualCommand, e aí a gente pode verificar aqui o comando que foi passado pra ele. Então, objects, esperamos que seja, objects.equals, o expectedName do actualCommand.name, e esperamos que seja igual aqui o expectedType do tipo do comando, e basicamente é isso. Bom, vamos já criar um outro cenáriozinho aqui, infeliz, e aí a gente dá procedência na nossa implementação.

**[08:06]** Então, qual o cenáriozinho infeliz? Vamos simular um cenário de erro. Então, given an invalid name, when calls createCastMember, should return notification. Legal. Então, vamos fazer algo parecido com o que a gente tem aqui, então aqui é o comandinho, a request, a response. Vamos lá. Aqui o nome vai ser um nome inválido, então, null. Ok, expectedId, não tem expectedId aqui, porque o nosso em vai retornar dentro, ou, newNotificationException, notifications.create com um newError aqui.

**[09:12]** Ah tá, o erro vamos colocar aqui para um erro, então, errorMessage, que vai ser nameShouldNotBeNull. Bacana, e a gente vai usar esse cara aqui dentro. Ah tá, notifications.reception.if, notifications, beleza, ele recebe o erro direto. E o erro também, erro, acho que importou a classe errada, erro, newError, beleza.

**[09:58]** Agora sim, então, quando vier um create aqui, ele vai lançar uma notification exception com este erro aqui. Ok, então estamos chamando o nosso post, estamos performando esse client printando, e aqui ele vai mudar, não vai ser essa verificação que a gente vai fazer, a gente vai fazer uma verificação de IsUnprocessableEntity, porque justamente é um cenário infeliz, e a gente pode verificar aqui, então, outros caras. O location, ele vai ser newValley, content-type, application-json, ok, e aí aqui, faltou um parênteses, aí aqui a gente vai ter, então, erros, que vamos mudar, então, resSize1, e vamos verificar que o erro 0.message é igual to expectedErrorMessage.

**[11:16]** Bacana, e aí o comando a gente vai deixar aqui verificando, sendo chamado com esses mesmos parâmetros que a gente espera. Excelente, faltou aqui, então, o throwsException, e aí a gente já pode executar esse nosso testezinho, sabendo que ele vai quebrar, porque a implementação não está feita, porque ainda é apenas o tdd. Perfeito, então, para a aula de hoje é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando controller de castmember](../m20-api-de-castmember/f330-m20-a01-criando-controller-de-castmember.md) · [Implementando o endpoint de criação de castmember e corrigindo as sealed classes](../m20-api-de-castmember/f330-m20-a03-implementando-o-endpoint-de-criacao-de-castmember.md) →
