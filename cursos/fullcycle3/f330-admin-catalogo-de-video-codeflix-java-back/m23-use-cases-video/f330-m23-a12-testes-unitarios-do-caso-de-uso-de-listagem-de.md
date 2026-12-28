---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 12
titulo: "Testes unitários do caso de uso de listagem de vídeo"
duracao: "06:32"
status: transcrita
conteudo_id: 9475
video_id: "92bdb83e-032c-44df-8916-c93bd78d7e8c"
temas: []
---

# Testes unitários do caso de uso de listagem de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Cobrindo com demais cenários de teste o caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a11-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de listagem de vídeo](../m23-use-cases-video/f330-m23-a13-implementando-o-caso-de-uso-de-listagem-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula e na aula de hoje a gente vai fazer o TDD da listagem de vídeo, do caso de uso da listagem de vídeo. Então, bora lá, vamos expandir aqui, a gente tem o nosso crudezinho, falta aqui o último método que é o nosso caso de uso de listagem. Então, listVideoUseCaseTest e vamos trazer aqui o nosso caso de uso. Beleza, então private, default, list, eu só importei para facilitar e garantir que não tem nenhum nenhum tipo, listVideosUseCase.

**[00:52]** Beleza, private, video, videoGateway, então temos aqui o nosso videoGateway, mock, injectMocks, list.off, videoGateway, perfeito. Então, vamos lá, primeiro testezinho, public void given a valid query when calls listVideos should return videos, perfeito.

**[01:40]** Bom, given, when, then, perfeito. A gente vai utilizar os fixtures, então fixture.videos.systemdesign e vamos fazer o seguinte, como o título, a descrição, tudo é randômico, a gente pode renomear esse teste aqui, melhor, esse fixture, ou a gente pode deixar ele aí mesmo e copiá-lo pra cá, trazer um pra cá também. Por que?

**[02:29]** Porque ele já é randômico, então como ele já tem o título, a descrição randômica, não faz sentido a gente dar simplesmente um nome pra ele e deixar lá, então a gente pode usar esse cara aqui direto. Se fosse um específico, tipo um hardcoded system design, aí beleza, aí a gente até poderia, a gente até pode deixar aqui. Então, por exemplo, se a gente vier aqui nos títulos, um hardcoded system design aqui, a description pode ser uma qualquer mesmo, ano, sei lá, year, ponto off 2022, duration, esse cara é diferente, aí eu acho que até faria mais sentido, beleza, a gente sempre deixa como system design e a mesma coisa aqui, então private static final video system design igual a isso aqui, e aí video ponto if system design, agora sim, agora semanticamente faz mais sentido. Só que como a gente quer dois vídeos aleatórios, pra gente é indiferente, então a gente quer um aqui, um aqui, show de bola. Final var videos, beleza, então temos dois vídeos aqui aleatórios. Vamos lá, final var expected page igual a zero, esse aqui também a gente já tá cansado de saber, vamos até o list de genre e os IKs, vamos copiar esses caras aqui, porque

**[04:16]** não vai ter muito segredo, então vamos trazer eles pra cá. Terms e beleza, aqui ó, vídeos vai ser video list output videos video gateway, beleza. O search query, qual que é esse search query? Tá, não é esse search query que a gente vai usar, lembra que a gente criou um search query específico pro vídeo, porque ele pode ter mais propriedades, então a gente vai usar o video search query. Beleza, use case, output, video gateway aqui, find all, show de bola. Vamos lá no genre de novo e trazer os outros testes também, porque a gente com certeza vai fazer sentido e a gente vai precisar deles também. Então, cadê, vamos ver aqui, given event call, vamos só mudar aqui o nome, que agora é list video e não genre, vídeos, beleza. Então esse cara aqui é uma lista vazia, vídeos, vídeos, beleza, video gateway, find all, vai tá vazio, video search query, e aqui video gateway, beleza. O próximo given event query, when calls list video and throws exception, então

**[06:01]** video gateway vai lançar uma exception genérica, video search query, e aí aqui é um video gateway também, perfeito. Bom, os testes são isso, testes bastante simples e na próxima aula a gente vem com a implementação. Muito obrigado, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Cobrindo com demais cenários de teste o caso de uso de atualização de vídeo](../m23-use-cases-video/f330-m23-a11-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) · [Implementando o caso de uso de listagem de vídeo](../m23-use-cases-video/f330-m23-a13-implementando-o-caso-de-uso-de-listagem-de-video.md) →
