---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 5
titulo: "Testes unitários do caso de uso de delete de vídeo por id"
duracao: "05:09"
status: transcrita
conteudo_id: 9468
video_id: "ae84c64a-ee01-4de2-a72a-142c55f720a0"
temas: []
---

# Testes unitários do caso de uso de delete de vídeo por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Cobrindo com demais cenários de teste o caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de delete de vídeo por id](../m23-use-cases-video/f330-m23-a06-implementando-o-caso-de-uso-de-delete-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer um caso de uso mais simples, mais tranquilo, né, pra dar uma acalmada no coração dessas últimas aulas aí que foram bem maçantes, né, com bastante conteúdo. Então vamos fazer o de delete de vídeo por ed, né, o nosso caso de uso. Então, bora lá. Aqui no vídeo a gente já tem um packagezinho, então vamos criar o teste pra ela. DeleteVideoUseCaseTest. Perfeito, então, extends UseCaseTest, vamos implementar com o mock aqui, né, então vamos trazer PrivateDefaultDeleteVideoUseCase.

**[00:54]** UseCase aqui, a gente sabe que vai precisar do InjectMox. A gente sabe que a gente vai precisar do VideoGateway, né, então vamos colocá-lo como mock aqui. E list.offVideoGateway. Perfeito. Bom, vamos lá. Não tem muito segredo, né, a gente vai precisar do cenário infeliz, então given a valid id, when calls delete video, should delete test. Então, given, when, given.

**[01:41]** FinalVarExpectedId. Como a entidade de vídeo é muito grande, a gente vai só mockar mesmo o identificador dele aqui. A gente não vai criar igual fizemos com os outros, né, a gente criou um agregado de gênero semanticamente. Vamos ser mais prático aqui mesmo, então só o vídeo já é suficiente. O importante é a gente usar o mock aqui, do nothing, static import, when video.deleteById. E aqui com m, beleza?

**[02:26]** When gis.useCase.execute, passando o expectedId.getValue. E a gente, vamos fazer o seguinte, né, então assertions.assert, assert does not throw anything, beleza. E no then, a gente vai basicamente verificar que o videoGatory foi chamado uma única vez para o deleteById e que é expectedId. Show de bola. Agora vamos para o cenáriozinho infeliz. Public void given an invalid id when calls deleteVideo should be ok.

**[03:23]** Test. E é basicamente a mesma coisa aqui, só que vamos utilizar um from um do estreio aqui, um vídeo qualquer que não existe. Assert does not throw e a gente vai esperar que ele seja chamado também. Por último caso, vamos copiar esse carinha aqui e vamos fazer aquele teste que recebe uma exception aleatória. Given a valid id, when calls deleteVideo in gateway throws exception should receive exception.

**[04:13]** Então aqui é um do throw new InternalException.with e aí um new RuntimeException mesmo. Error on deleteVideo. Assert throws InternalException.class e o deleteVideo foi chamado a única vez com esse identificador e a gente tá ok com isso. Vamos rodar o teste, ele vai quebrar porque a gente ainda não tem implementação e a implementação vamos fazer na próxima aula.

**[05:04]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Cobrindo com demais cenários de teste o caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a04-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de delete de vídeo por id](../m23-use-cases-video/f330-m23-a06-implementando-o-caso-de-uso-de-delete-de-video.md) →
