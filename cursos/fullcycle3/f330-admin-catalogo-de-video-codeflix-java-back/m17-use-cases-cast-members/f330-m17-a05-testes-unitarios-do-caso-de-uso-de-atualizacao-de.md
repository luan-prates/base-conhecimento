---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 5
titulo: "Testes unitários do caso de uso de atualização de castmember"
duracao: "11:22"
status: transcrita
conteudo_id: 9041
video_id: "f317247f-d618-4a44-80dc-757467ab8afe"
temas: []
---

# Testes unitários do caso de uso de atualização de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Cobrindo com demais cenários de teste o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar os testes. Vamos começar com os testes unitários, o TDD do nosso caso de uso de atualizar um gênero. Então, bora lá. A gente tem aqui o nosso create do main, mas a gente não vai trabalhar no main agora, a gente vai trabalhar aqui nos testes. Eu vou criar um pacote novo dentro de castmember, e não de create, chamado update. Esse cara, vamos lá, vamos criar. Então, update castmember usecase-test. Show de bola. Ele estende de usecase-test, ele implementa o getmox, e aí a gente vai então private update castmember usecase, e o nome da variável vai ser usecase, e ele vai ter o injectmox. A gente já sabe que precisamos aqui do castmember-gateway, e ele é um mock. Bacana. Vamos retorná-lo aqui então, então a gente retorna o nosso castmember, e a gente começa para os nossos testes.

**[01:23]** Deixa eu colapsar aqui, para a gente focar no centro da tela. Então, public void t, e ele é um teste. Vamos lá. Quem vai ser o primeiro teste? Como sempre, aquele cenarizinho feliz. Então, given a valid command, when calls update castmember, should return its identifier. Bacana. Então, given, when, then, final var expectedName.

**[02:14]** A gente já conhece agora, então vamos utilizar o fixtureName, final var expectedType, vamos utilizar aqui. Então, em vez de usar o fixture, como a gente está testando a atualização, eu vou ainda usar um castmember fixo aqui. Então, eu vou forçar o diretor. Por quê? Porque aqui, quando a gente for criar o castmember que será atualizado, esse cara a gente vai colocar um nome e um tipo oposto ao que a gente vai enviar para garantir que todas as propriedades foram atualizadas com sucesso. Então, amember. Legal. Agora, então a gente expectedId, com base no amember.getId. E, por último, vamos gerar o comando. Então, final var a command igual a update castmember command.with. E aí, vamos passar as propriedades que o comando precisa. Então, primeiro de tudo, expectedId.getValue vai vir como string, depois expectedName e o expectedType. Beleza. Já estamos aqui com o comandinho. E agora, por último, when, precisamos fazer o mock do findById, afinal é um update, então a gente

**[04:00]** encontra, atualiza e salva, e do próprio update. Então, mockito when castmemberGateway.findById e a gente vai usar o N aqui. ReturnedOptionalOfAmember. Ou seja, ele vai encontrar com E, por último, vamos fazer o update, ele vai usar o .thenAnswerReturnsFirstArg. Aí, show de bola. Agora, a gente pode vir aqui para o nosso caso de uso. Então, actualOutput igual a useCase.executeACommand E aí, vamos vir aqui, então, para os nossos assertions. Assertion notNum, actualOutput, assertEquals, expectedId.getValue, actualOutput.id e o assertion final, que é com o verify. Então, primeiro, verificar que ele foi chamado apenas uma vez, o findById e o expectedId. Agora, a gente vai verificar o update, que é onde a gente vai verificar as propriedades. Então, arguedat, aUpdatedMember, quebrar aqui uma linha, e object.equalsExpectedId.aUpdatedMember.getId

**[05:53]** e o expectedName, então, o getName é o mesmo, expectedType, então, o getType tem que ser o mesmo que o objeto. O aMember.getCreatedAt tem que ser o mesmo deste. E o aMember.getUpdatedAt é o mesmo que o aMember.getUpdatedAt, ou seja, a data de atualização tem que ter mudado, e a do membro tem que ter ficado para trás. Beleza, então, esse é o cenário feliz, vamos aproveitar e já fazer o cenário infeliz também, para já fazer o 3D completo. Então, deixa eu copiar esse cara aqui, e fazer aqui para baixo. Given a invalidName, when calls UpdatedCastMember should throws notificationException. Beleza, então, esse aqui vai estar correto, agora o name, a gente vai colocar aqui um NULL, o CastMember OK, esses caras aqui OK, OK, OK, FindBadge OK, esse mock de Update não precisa mais, porque ele não vai nem chegar a chamar o Update. Aqui, a gente precisa usar o

**[07:39]** assertions.assertThrows, então, notificationException.class e a execução aqui, esse cara é, na verdade, um ActualException, e a gente precisa aqui, então, declarar aquelas outras duas propriedades. Deixa copiar aqui do Create, só para facilitar. Beleza, então, vamos colocar aqui. Esses caras serão de suma importância, porque a gente vai usar aqui embaixo. Então, object equals errorCount, então, ActualException.getErrors.size e errorMessage.getErrors.get0.message e o FindBadge vai ter executado uma única vez e o Update com qualquer valor é times zero, ou seja, ele não vai ter sido invocado nenhuma vez. Beleza, agora, vamos copiar esse cara aqui e vamos fazer a mesma coisa, mas para o type inválido. Então, InvalidType, o nome vai ser um nome randômico do nosso fixture.name, mas o type vai ser nulo e a mensagem de erro vai ser typeShouldNotBeNull. Agora, a gente vai fazer um

**[09:23]** último teste, que é o seguinte, é o teste onde a gente está tentando atualizar um CastMember que nem sequer existe, ou seja, ou está passando um ID inválido, ou está passando realmente um ID inexistente. Então, basicamente, a gente tem aqui no banco, no banco em memória, no banco mockado, temos o Vendizel, o ExpectedID, eu vou criar um qualquer aqui, então, CastMember123, ele não vai existir. Aqui, o ExpectedType, ele vai ser indiferente, eu vou criar uma instância aqui do mesmo jeito. O ExpectedErrorCount e o ExpectedErrorMessage, nem vamos precisar declarar. O FindById, aqui está a sacada, a gente vai retornar Empty e aqui ele vai ser um NotFoundException, beleza.

**[10:19]** Então, esse cara vai ter isso, a gente, opa, ExpectedErrorMessage, faltou declarar aqui em cima, mas o ErrorMessage vai ter. FindByExpectedErrorMessage e o ErrorMessage é CastMemberWithID123 WasNotFound, que é esse ID aqui em cima que a gente colocou. Então, a mensagem no actual.getMessage e aí o FindById eq vai ter e a atualização, de fato, vai ser zerada. Então, rodando aqui com a nossa classe, que ela obviamente vai quebrar porque a gente ainda não criou, inclusive aqui, defaultUpdateCastMemberUserCase.

**[11:13]** Então, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Cobrindo com demais cenários de teste o caso de uso de criação de castmember](../m17-use-cases-cast-members/f330-m17-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) →
