---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases video media"
aula: 5
titulo: "Implementando o caso de uso de upload media by type"
duracao: "10:16"
status: transcrita
conteudo_id: 10043
video_id: "37c0e981-bcfa-491b-ab5e-39b0d3a8ecf7"
temas: []
---

# Implementando o caso de uso de upload media by type

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases video media](f330-m26-use-cases-video-media.md)

← [Testes unitários do caso de uso de upload media by type](../m26-use-cases-video-media/f330-m26-a04-testes-unitarios-do-caso-de-uso-de-upload-media.md) · [Testes unitários do caso de uso de update media status](../m26-use-cases-video-media/f330-m26-a06-testes-unitarios-do-caso-de-uso-de-update-media.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai implementar o nosso upload media use case, que até então a gente fez só o teste unitário, o tdd dele, e agora tá na hora da gente codificá-lo. Então vamos fechar por hora esse teste, vamos abrir aqui o main, vídeo, mídia, e aí vamos gerar aqui um novo pacote, que é o upload, e aí aqui a gente vai criar então um javaclass, vamos começar pelo comando, então upload-media-command, ele é um record class, e aí ele recebe um string vídeo-id, e recebe um vídeo-resource, beleza, depois disso, vamos criar aqui uma nova classe, que também é uma classe de tipo record, que é o upload-media-output, e aí ela vai devolver então aqui um vídeo-id, e um vídeo-media-type, e aí aqui inclusive a gente pode criar já um método, um setor e um métodozinho estático, que cria a partir de um vídeo, então a video-id do vídeo-media-type, que foi o tipo recém-criado, return new upload-media-command,

**[01:52]** e aí é basicamente vídeo.get id.get value e a type aqui, você pode unificar para uma linha só, beleza, tendo o comando e tendo o output, podemos partir para o nosso querido upload-media-use-case, esse nosso use-case, ele estende de use-case, ele recebe um upload-media-command e devolve um upload-media-output, ele é do tipo abstrato, vamos copiar esse nome aqui, e vamos então aqui gerar uma nova classe, que agora sim é default-upload-media-use-case, e estende aqui do media-use-case, e aí a gente tem então aqui o nosso final-a-command aqui, perfeito, bom vamos lá, vamos começar com as dependências, então a gente sabe que a gente vai precisar do video-gateway, e a gente sabe que vamos precisar também do media-resource-gateway, vamos gerar o construtor aqui com os dois parâmetros, final, e aí aqui, object.requiresNoneNull, beleza, agora vamos para a implementação, então

**[03:46]** vamos fazer um destructuring aqui, pegar o video-id e gerar final var unid, gerar um video-id com base nesse cara, e também vamos pegar o a-command.video-resource e gerar um final var a-resource aqui, beleza, depois disso vamos buscar o nosso video através do gateway, então passar o unid para ele, ele é um optional, então or else throw, e aí vamos instanciar o NotFoundException aqui, que vai receber o identificador, vamos criar aqui então, e aí ele vai retornar um NotFoundException.if video.class e um video.class e um id, beleza, tá, isso aqui a gente não precisa, né, obviamente, agora sim a gente tem um final var a-video aqui, beleza, então fizemos o básico, que é ir até o banco e buscar o nosso video, agora a gente tem que operar em cima do video, que é atualizar a sua propriedade com base no tipo do resource, né, então bora lá, vamos usar aqui uma

**[05:36]** instrução da linguagem, uma construção da linguagem que eu, pra ser sincero, uso muito pouco, mas nas novas versões do Java ele tá ficando cada vez mais forte, né, então vai ser muito mais comum a gente começar a ver mais ele, e é o nosso querido switch statement, né, então vamos usar aqui o type para fazer um switch statement para setarmos o nosso querido, a propriedade correta, né, então quando for, por exemplo, case video, vai ser video.setvideo, e aí é diz, mídia.storevideo, passando id, e passando a resource.aresource, vamos trazer 5 aqui, aí a gente vai mudar, então quando for trailer, settrailer, quando for banner, setbanner, e é storeimage, e aí, opa, vamos duplicar agora, quando for thumbnail, setthumbnail, quando for thumbnail.raw, setthumbnail.raw, e aí dessa forma a gente consegue atualizar todas as propriedades com base no enumerado que veio. Bacana, né?

**[07:19]** Bacana. E aí a gente vai retornar por último, uploadMediaOutput, videoGate.update, e aresource.type. Simples assim. Agora vamos voltar lá na nossa classe de teste, vamos ver se ela ainda está quebrando, tá, a gente não criou esse metodozinho? Ah, não criamos, então vamos criar o factory método dela, finalString videoId, final, opa, videoResource, aresource, return new upload comment, passando videoId, e aresource.id aqui. Perfeito, agora sim. Vamos rolar então aqui todos os testes do nosso caso de uso, e, opa, já quebrou aqui, né? Vamos ver o que aconteceu então. WantedButNotInvoked, thumbnail, com o resource, expectedId, expected

**[09:00]** videoResource aqui, com o expected type. Vamos identificar o porquê. Ah tá, acho que já sei, o thumbnail, obviamente, ele é um storeImage. A gente acabou copiando e colando e passou despercebida, esse cara aqui é image, e esse cara aqui é storeImage. Beleza, então thumbnail corrigido. Thumbnail off é a mesma coisa. Image, storeImage, e aqui é image. E aí no banner a mesma coisa, storeImage, storeImage, e aqui é image. De boa, vamos rodar de novo os testes, pra ver se a maioria se corrigiu, e perfeito, todos corrigiram. Nós estávamos com um problema nesses aí, que de fato, estávamos com um problema. Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de upload media by type](../m26-use-cases-video-media/f330-m26-a04-testes-unitarios-do-caso-de-uso-de-upload-media.md) · [Testes unitários do caso de uso de update media status](../m26-use-cases-video-media/f330-m26-a06-testes-unitarios-do-caso-de-uso-de-update-media.md) →
