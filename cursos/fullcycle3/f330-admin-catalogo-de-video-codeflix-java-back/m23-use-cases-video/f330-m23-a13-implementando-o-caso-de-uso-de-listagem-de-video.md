---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 13
titulo: "Implementando o caso de uso de listagem de vídeo"
duracao: "05:01"
status: transcrita
conteudo_id: 9476
video_id: "30b3c225-50b5-4be5-9fe1-cf14324470a0"
temas: []
---

# Implementando o caso de uso de listagem de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Testes unitários do caso de uso de listagem de vídeo](../m23-use-cases-video/f330-m23-a12-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Boas-vindas ao módulo de infrastructure de video](../m24-infrastructure-de-video/f330-m24-a01-boas-vindas-ao-modulo-de-infrastructure-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer a implementação do caso de uso de listar vídeo. Perfeito, então vamos lá, vamos vir aqui, update, retrieve list, vamos fazer aqui a listagem videoListOutput, vamos começar criando o nosso output, vai ser um record StringId, StringTitle, Description e aí Instant.createdAt, Instant.updatedAt.

**[00:46]** Como normalmente as listagens mostram poucas informações, é isso que a gente precisa. Então, bora lá, public static videoListOutput from final videoAvideo, return new videoListOutput. A gente basicamente vai precisar do a video.getId.getValue, a video.getTitle, a video.getDescription, createdAt, updatedAt.

**[01:34]** Perfeito. Agora, listVideosUseCase, vai ser uma classe abstrata que estende de UseCase que recebe videoSearchQuery e retorna pagination de videoListOutput. Perfeito. E aí, a implementação, default videoListUseCase, que estende de UseCase, implementa aqui, o autoconfigure vai ajudar a gente.

**[02:20]** E sabemos que vamos precisar do nosso videoGateway, bacana, finalObjects.requiresNull. E aqui é bastante simples, videoGateway.findAllAQuery. E aí, map videoListOutput.from. Perfeito. Vamos para o nosso listVideoUseCaseTest, vamos ver se está tudo passando bonitinho como esperado.

**[03:06]** Show de bola, então está passando bonitinho como esperado. Eu quero deixar uma lição de casa para vocês, que é o seguinte. O videoListOutput aqui está bastante simples. Mas imagina que esse endpoint é para preencher uma tabela com uma listagem de vídeo, ou então uma tabela com várias sessões. Imagina um Netflix, então tem as sessões com séries e todos os gêneros, então ação, drama, vai aparecer eles lá. Talvez seja interessante, é que nesse caso a gente está falando do administrador de catálogo, então o catálogo em si vai ser uma outra listagem. Então esquece que eu falei do Netflix.

**[03:52]** Imagina no administrador de catálogo que a gente vai ter uma listagem com todos os vídeos. Nessa listagem seria interessante ver o título, a descrição, acho que até pode ter, truncada. O importante também seria ver os gêneros, mas imagina que serão bullets com os nomes, então os gênero ação, aventura, romance, as categorias e os membros. Tudo bullets com a label. Então eu queria deixar a lição de casa para vocês, incluir aqui nesse output os sets, ou como lista mesmo, uma coleção com as categorias, só que categorias com o nome, o nome das categorias, o nome dos gêneros e dos cast members.

**[04:46]** É importante, eu queria ver como é que vocês farão isso, combinado? E depois eu vou gravar uma aula fazendo isso também. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de listagem de vídeo](../m23-use-cases-video/f330-m23-a12-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Boas-vindas ao módulo de infrastructure de video](../m24-infrastructure-de-video/f330-m24-a01-boas-vindas-ao-modulo-de-infrastructure-de-video.md) →
