---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 7
titulo: "Testes unitários do caso de uso de delete de castmember por id"
duracao: "06:32"
status: transcrita
conteudo_id: 9043
video_id: "bca77d47-a6cb-4360-842d-25ffc4194119"
temas: []
---

# Testes unitários do caso de uso de delete de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Implementando o caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) · [Implementando o caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a08-implementando-o-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, vamos fazer o teste unitário do caso de uso de deletar um castmember por id. Então, bora lá fazer este TDD. Eu vou colapsar o mem aqui pra gente focar aqui na parte de teste. Vou criar um package novo chamado delete. Aqui no delete ele vai ter uma nova classe chamada DeleteCastMemberUseCaseTest. Ele estende de UseCaseTest. A gente já sabe que precisa implementar um mock aqui. E agora a gente vai trazer o DefaultDeleteUseCaseTest.

**[00:56]** E aí ele é o nosso querido UseCase. Opa, o teste não tem. DefaultDeleteCastMemberUseCase. InjectMocks. E a gente vai ter o mock que é o nosso CastMemberGateway mockado aqui. E como ele é um mock, então a gente vai retornar aqui o nosso CastMemberGate pra ser limpado depois de cada teste. Bacana. Deixa eu só ver o negócio. Então, vamos começar aqui com os nossos cenários.

**[01:42]** public void t arroba test. Qual é o cenário? Como sempre, o primeiro é o cenário feliz. Então, given a valid id, when calls deleteCastMember should delete it. Bacana. Deixa eu colapsar pra gente focar aqui no centro da tela. Então, temos o membro, temos o identificador e esse cara na verdade é o expected id.

**[02:45]** Beleza. Vamos utilizar o do mockito aqui. .do nothing when CastMember.deleted.any mockito.any. Beleza. StartSkinPort. Esse cara, esse do nothing aqui, na real, eu já comentei com vocês em uma outra aula, mas na verdade é que esse do nothing nem precisaria ter. Porque ele já é um mock. Quando é um mock, ele já é um objeto burro que não faz nada. A gente só tá reforçando aqui que ele não fará absolutamente nada. Beleza. Então, assertions.assertDoesNotStroke.useCase.execute passando o expected id.getValue.

**[03:43]** E aí, por último, verifyCastMember.deleteAqExpectedId. Bacana. Então, esse é o cenário infeliz. Vamos aproveitar e já fazer os cenários infelizes. Então, given an invalid id, whenCalledDeleteCastMember should be OK. Então, o que acontece? Se a gente enviar um id aleatório que na realidade não existir no banco, basicamente não vai ter problema algum.

**[04:28]** Então, esse cara nem vai ser executado. A gente espera que ele não retorne nenhum tipo de erro. E na verdade é isso mesmo. Então, ele vai passar pra lá, esse cara não vai retornar nenhum tipo de erro e esse cara vai verificar que foi chamado apenas uma única vez. É um teste meio desnecessário, nem precisaria ter esse teste. Agora vamos pro teste onde tem um cenário infeliz. A exceção vai ser propagada, que não haverá nenhum tratamento.

**[05:31]** Então, vamos fazer aqui o cenário completo, só pra simular que não é nenhum erro forçado. Então, remember.getId. E aqui, ao invés de ser o doNothing, vai ser o doTrollNewIllegalStateExceptionGatewayError. E é aqui que a gente espera o Trolls, dessa classe aqui. E a gente vai esperar que seja TimesOneDeletedComExpectedId. Ou seja, chamou uma única vez também. Beleza, então deixa eu ver se não tem nenhum nome de método errado igual da última vez.

**[06:16]** Tá tudo correto, e obviamente o teste vai quebrar porque a gente não tem nenhuma implementação ainda. Espero que vocês tenham gostado, vejo vocês na próxima aula onde vamos de fato implementar o caso de uso. Até lá!

---

← [Implementando o caso de uso de atualização de castmember](../m17-use-cases-cast-members/f330-m17-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) · [Implementando o caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a08-implementando-o-caso-de-uso-de-delete-de.md) →
