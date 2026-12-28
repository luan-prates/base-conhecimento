---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 9
titulo: "Testes unitários do caso de uso de get de castmember por id"
duracao: "07:06"
status: transcrita
conteudo_id: 9045
video_id: "76bfa9b6-c44a-4a62-9256-b34da700f9fc"
temas: []
---

# Testes unitários do caso de uso de get de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Implementando o caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a08-implementando-o-caso-de-uso-de-delete-de.md) · [Implementando o caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a10-implementando-o-caso-de-uso-de-get-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer os testes unitários do nosso novo caso de uso de GetCastMemberById. Então, bora lá. Vamos abrir aqui o navegador do nosso projeto. Aqui em CastMember vamos criar um pacote novo chamado Retrieve. E aqui a gente vai ter um pacote novo chamado Get. E aqui dentro a gente vai ter o GetCastMemberById UseCaseTest. Legal, então ele estende UseCaseTest. Deixa eu colapsar pra gente focar aqui no centro da tela.

**[00:46]** UseCaseTest implementa o mocks aqui. E aí a gente basicamente tem aqui Private, Default, Get. Deixa eu copiar isso tudo aqui mais fácil porque o nome é muito grande. UseCase, Private, CastMemberGateway. E aí esse aqui é o InjectMocks e esse aqui é o Mock. E aí como a gente já sabe que ele é um mock, a gente... opa... List. Vamos retornar aqui então o CastMemberMock. Bacana.

**[01:31]** Então vamos lá, né. Vamos começar aqui. Receitinha de bolo. public void t arroba test e aí given a valid id when calls GetCastMember should return it. Bacana. Então final var expectedName. Vamos criar aqui as nossas constantes locais.

**[02:17]** Então fixture.name. Vamos precisar também do expectedType. Que é dentro de CastMember.type. Bacana. Agora final var a member. Então a gente vai criar de fato o nosso CastMember com o expectedName e o expectedType aqui. Beleza. E vamos salvar o id. Então expectedId do nosso membro recém-criado. Bacana. Agora vamos usar o Mockito para mocar. Então o CastMember.findById Mockito.n then return optional of a member. Show de bola.

**[03:16]** Vamos importar estaticamente esses dois caras do Mockito aqui. Beleza. Opa. Acabei de ver que faltou o nosso querido given. E vamos já colocar aqui o em e o dem. Beleza. Então agora no em. A gente chamou o caso de uso. Então useCase.execute passando o expectedId.getValue Final var actualOutput. Então a gente tem aqui o resultado. Agora são os nossos queridos asserts. Então assertions.assertNotNull actualOutput assertions.assertEqualsExpectedId com o nosso querido id e aqui tem o .getValue expectedName actualOutput.name expectedType.type E aqui agora vem o aMember.getCreatedAt e getUpdatedAt para updatedAt. Bacana.

**[04:47]** Agora vem o Verify.castMemberGateway.findById.expectedId E este é o nosso método cenário feliz. Então deixa eu copiar esse cara para a gente começar a fazer o cenário feliz aqui. Então given a invalid id when call getCastMember and does not exist should return not found exception. Bacana. Então aqui ele vai ser indiferente porque ele não vai existir. Então eu vou criar um castmember.id.from123 O findById vai retornar empty. Aqui a gente vai ter que encapsular no assertions.assertTruth e aí not found exception.

**[06:02]** E aí beleza. actualOutput a gente vai verificar que ele não é nulo. E o getMessage vai ser igual ao finalVarExpectedErrorMessage E vamos declarar aqui que vai ser castmemberWithId123 was not found. E aí vai ser assertEqualsErrorMessage igual a actualOutput.getMessage e vamos verificar que foi chamado uma única vez.

**[06:51]** Então é isso aí. Vamos rodar nosso teste. Obviamente ele vai falhar afinal é o primeiro passo do TDD. Espero que vocês tenham gostado e vejo vocês na próxima aula.

---

← [Implementando o caso de uso de delete de castmember por id](../m17-use-cases-cast-members/f330-m17-a08-implementando-o-caso-de-uso-de-delete-de.md) · [Implementando o caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a10-implementando-o-caso-de-uso-de-get-de-castmember.md) →
