---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 58
titulo: "Setup dos testes do use case ListVideos"
duracao: "05:23"
status: transcrita
conteudo_id: 10088
video_id: "f986a0b8-7998-4ec1-b9fd-ea4894117f6f"
temas: []
---

# Setup dos testes do use case ListVideos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o GetVideo com um video que possui todas as propriedades](../m16-videos-use-cases/f336-m16-a57-testando-o-getvideo-com-um-video-que-possui-todas.md) · [Teste do cenário feliz do ListVideos Part I](../m16-videos-use-cases/f336-m16-a59-teste-do-cenario-feliz-do-listvideos-part-i.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, na última aula a gente fez ali a questão do getVideo, a gente fechou, né, quando tem todas as propriedades, a gente fez também quando não tem todas as propriedades, a gente fez quando dá o erro. Então, getVideo a gente fechou por hora. Então, a gente vai partir agora lá para a distagem, né, que é o listVideos. Então, é esse cara que a gente vai fazer. Deixa eu só pegar aqui. Deixa eu melhorar tudo. Application. Esse é só um exemplo aqui, né, que a gente teve do nosso Category, por exemplo. ListCategories, né, e aí a mesma coisa, a gente vai seguir bem parecido. Então, nós fazemos setup nessa aula, setup dos nossos testes para o listVideos. Clica aqui, Application.

**[00:47]** Application, a gente já tem o vídeo aqui, né. CreateVideo, DeleteVideo, GetVideo, UploadMedias e o nosso listVideos. Nova partinha, listVideos, ok. Ok, listVideos, e aí, só pegar aqui o nome da nossa fixture base. A fixture base é a nossa VideoTestFixer. VideoTestFixerBase, beleza. Vamos voltar aqui. Vamos criar primeiro, né, vamos criar a fixture primeiro. Vai ser uma classe mesmo. Vai ser o listVideosFixer.

**[01:33]** É, sobrou um B aqui. Na verdade é listVideos, né, listVideosFixer. listVideosTestFixer, ok. listVideosTestFixer, vamos remover essa galerinha daqui. Vou dar um zoom, que eu acho que ficou um pouquinho pequeno. Vou dar um zoom aqui, tirar esse cara daqui. Perfeito, acho que agora está um pouco maior, um pouco mais legal. E bom, aqui esse cara eu posso colocar como sendo public. Public, esse cara aqui, ele vai herdar, na verdade, a gente vai usar esse cara, né, herdar desse cara mesmo. Está dando erro aqui, porque...

**[02:21]** Oh, verdade, não, acabei de copiar. Esse cara, na verdade, vai herdar. Bom, perfeito, então a nossa fixture está aí. A gente vai criar também a nossa fixtureCollection, então. Então, vai ser exatamente igual aqui. Vou pegar esse cara, fixtureCollection. E vai implementar o collectionFixer, né. CollectionFixer. E aí, com a nossa fixture aqui. Ok. Bom, perfeito até aqui, então. Nesse carinha, que vai herdando isso daqui, fechou. Esse aqui também, por enquanto, não tem nada. E aqui a gente avisa que é um fixtureCollection, através do nosso parâmetro aqui.

**[03:07]** Nosso atributo, na verdade, né. Então, vai ser a collectionDefinition. E aí, a gente pode dar o nameof da nossa fixture. Perfeito, está aqui, então. Vamos lá para o nosso listVideos aqui. Criar agora o teste, listVideosTest. listVideosTest. listVideosTest, ok. Vamos ver toda essa galerinha daqui. Esse cara tem que ser public também, porque ele vai ser a nossa teste, tem que ser public. A gente vai ter aqui um privateReadOnly, que vai ser a nossa fixture, né.

**[03:54]** listVideosTestFixer. Vai ser a underlineFixer aqui. Belezinha, até aqui. Bom, agora a gente pode, então, criar aqui um construtor para esse cara. Criar um construtor. Uma fixture, ok. A gente pode usar aqui uma expressionBody. Belezinha, e aí a gente vai ter um fact aqui. Fact. E o displayName vai ser o nome do próprio, né. Do nosso, né, própria intenção. Esse cara é muito feliz, quer listVideos. listVideos. Ok. Aqui a gente vai pôr o nosso trade também. Trade. E aqui a gente vai pôr a application, né.

**[04:39]** Parte da application. E a gente coloca aqui o nosso useCase, né. Que é o listVideos das useCase. Aí, boa. Na sequência, a gente vai fazer aí também, né. Só abre o método mesmo aqui. Vai ser um public, por enquanto void, listVideos. E, por ora, ele não faz nada. E é isso. Bom, por enquanto é isso aí. O nosso setup dos testes está pronto, né. Pra não ficar uma aula muito grande e separar por contexto certinho. Essa aula aqui vai ser o setup, apenas, dos nossos testes. Na próxima aula a gente já parte pra fazer o primeiro teste aí, beleza? Obrigadão por estar comigo mais uma aula e até a próxima. Valeu, abraços.

---

← [Testando o GetVideo com um video que possui todas as propriedades](../m16-videos-use-cases/f336-m16-a57-testando-o-getvideo-com-um-video-que-possui-todas.md) · [Teste do cenário feliz do ListVideos Part I](../m16-videos-use-cases/f336-m16-a59-teste-do-cenario-feliz-do-listvideos-part-i.md) →
