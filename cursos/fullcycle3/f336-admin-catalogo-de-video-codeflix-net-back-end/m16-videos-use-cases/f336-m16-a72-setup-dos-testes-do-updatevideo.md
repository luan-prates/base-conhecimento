---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 72
titulo: "Setup dos testes do UpdateVideo"
duracao: "04:28"
status: transcrita
conteudo_id: 10129
video_id: "cab5eb86-c2fb-426b-978a-27ce9b82459c"
temas: []
---

# Setup dos testes do UpdateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste do ListVideos sem relacionamentos](../m16-videos-use-cases/f336-m16-a71-teste-do-listvideos-sem-relacionamentos.md) · [Testando o caso feliz do UpdateVideo com as informações básicas](../m16-videos-use-cases/f336-m16-a73-testando-o-caso-feliz-do-updatevideo-com-as.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula aqui, a gente vai dar para o seguimento, né? Na última aula, a gente fechou, então, todos os testes e implementações da vistagem e a gente vai instalar o nosso update, né? A gente já não tem, a gente já tem o create, delete, getVideo, listVideos e upload. E agora, a gente vai criar também, né, o nosso updateVideos, ok? Então, vamos lá, criar um novo carinha aqui. UpdateVideos, né? E, bom, nesta aula aqui, vai ser aquele setup. Fazer ali a fixture, fazer ali a classe de testes, deixar tudo no jeito e na próxima aula, a gente parte para escrever os testes de fato. Beleza? Então, vamos lá. Para fazer o setup, primeira coisa aqui, a gente cria a nossa classe de testes.

**[00:45]** Vai ser updateVideosTestes. UpdateVideosTestes, ok? E aí, seguindo o que a gente já mencionou, né? listVideosTestes, listVideosTestesFixer, updateVideosTestes, updateVideosTestesFixer. Vamos lá, criar o TestFixer também. UpdateVideosTestesFixer. Certo, vou remover essa garagem daqui. Belezinha. Remover também essa galerinha daqui. Então, vamos lá. Primeiro na fixer, né? Que a gente vai usar ela ali no nosso updateVideosTestes.

**[01:31]** Então, vai ser public, né? UpdateVideosTestesFixer. A gente vê aqui que a gente tem um common. Vamos lá, cadê o nosso common de vídeo? Na verdade, vai estar aqui, né? Esse cara aqui é a nossa base. Então, a gente puxa dessa base. E, por enquanto, a gente não vai implementar nada, né? Vai ser o que vier dessa base mesmo. Esse cara vai ser a fixer. E, como sempre, a gente vai ter a fixer collection. Então, eu vou vir aqui. Vou criar um public class nosso updateVideosFixerCollection, ok? UpdateVideosTestesFixerCollection.

**[02:17]** E esse cara aqui, ele é da iFixerCollection. Na verdade, iCollectionFixer. E eu coloco ele aqui. Beleza. E aqui eu coloco a notation, né? Que é uma definition. Fixer, na verdade, collection definition. E coloco o nameof e o nosso carinha lá embaixo. O nome da nossa fixer mesmo. Perfeito. Então, é isso que eu preciso aqui, por enquanto. Vamos lá no nosso teste. Aqui na nossa classe de teste. Vai ser public. O cara que vai usar a collection, né? Aí eu passo a collection. E a collection vai ser nameof.

**[03:05]** A nossa fixer. Aqui eu já passo, então, private, readonly. A nossa fixer ali, ok, como fixer. Já cria um construtor. Ok, construtor public, beleza. Já recebe a fixer, cria ela aqui. E aí a gente já cria o nosso primeiro teste. Vai ser um public. Por enquanto a gente deixa void. E esse primeiro teste vai ser, realmente, vai ser o update. O caminho feliz. UpdateVideos. Vai ser o caminho feliz ali. E aí a gente trabalha dentro dele aqui. Ah, na verdade, a gente tem que fazer o trade também, né? O trade aqui. Primeiro a gente coloca application. Application. Depois o nosso updateVideo, né?

**[03:55]** UpdateVideo, traço, useCase. UseCase, que é o que a gente está testando. Belezinha, então, temos a nossa fixer chegando aqui, né? Eu faço public, porque é teste. UpdateVideo é teste, beleza. Daí a gente cria, traçando a fixer. Ok, o setup básico aí, né? É esse. E a partir da próxima aula, então, a gente parte para cima de realmente escrever ali o nosso teste. Cada um ali pensar bem e escrever. E depois ir implementando, beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Valeu, abração.

---

← [Teste do ListVideos sem relacionamentos](../m16-videos-use-cases/f336-m16-a71-teste-do-listvideos-sem-relacionamentos.md) · [Testando o caso feliz do UpdateVideo com as informações básicas](../m16-videos-use-cases/f336-m16-a73-testando-o-caso-feliz-do-updatevideo-com-as.md) →
