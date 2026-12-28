---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 75
titulo: "Atualizando testes da entidade Video com o update do Rating"
duracao: "10:57"
status: transcrita
conteudo_id: 10132
video_id: "b2a6a676-389a-4d5a-bf92-67c4bec1bfb5"
temas: []
---

# Atualizando testes da entidade Video com o update do Rating

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando a primeira versão do UpdateVideo](../m16-videos-use-cases/f336-m16-a74-implementando-a-primeira-versao-do-updatevideo.md) · [Testando o NotFound no UpdateVideo](../m16-videos-use-cases/f336-m16-a76-testando-o-notfound-no-updatevideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, na última aula a gente fez ali o nosso teste. Eles passaram todos os testes sanitários ali. Mas, olha só que interessante. Aqui, né, até está, quando a gente chegou aqui, está passando tudo. Se eu vier aqui e rodar novamente. Vamos lá. E quebrou. Quebrou onde? Quebrou lá no nosso update vídeo. Aí a gente vem aqui. Poxa, novamente quebrou. Porque ele está falando que ele não executou nenhuma vez, né. E acabou acontecendo uma coincidência, tanto no final da última aula, quanto a hora que eu vou ler o teste aqui a primeira vez. Que é, a gente não está atualizando o rating. Então, quando eu coloquei ali o rating, acabou que naquele momento veio zero, que era o default.

**[00:47]** E aí bateu com o rating que realmente eu queria que fosse. Mas aqui ele está intermitente. Às vezes passa, às vezes não passa. Porque eu não estou realmente atualizando o rating. Se a gente vier aqui no application, só para ficar mais claro para vocês. Acabou faltando ali atualizar o rating. A gente fez tudo ali com o rating, mas faltou atualizar ele. Por exemplo, aqui no nosso update vídeo. Update vídeo teste, né. Aqui eu estou validando se o rating está batendo. Se o rating está batendo com o rating que eu passei para atualizar, porque eu queria atualizar o rating. E aí aqui, no meu input, eu realmente criei um rating aqui. GetRandomRating, belezinha. Se eu for lá no meu use case, lá que aconteceu o problema. Eu não estou passando o rating lá. Acabou que eu até fui lá na própria entidade, alterei.

**[01:34]** Mas eu acabei não reparando que aqui eu não estava passando. Olha só, alterei de vídeo, alterei de vídeos. Se eu vier aqui, o rating não está sendo passado aqui. Eu até vim aqui, adicionei ele para alterar, mas ele não está sendo passado aqui. Então, acabou que não mudou nada lá. Então, vou vir aqui, passar o input, ponto, rating. E agora sim, nosso teste vai parar com essa intermitência. Vamos voltar aqui. Vai parar com a intermitência e vai passar de fato. Vou executar todo mundo aqui novamente. E tudo passando, belezinha. Porque agora eu coloquei o rating certinho. Vamos até rolar mais uma vez, só para ver que não é algo intermitente.

**[02:22]** É algo que está bem sólido agora. Perfeito, tudo passando. E nessa aula aqui, a gente já corrigiu esse pequeno detalhezinho da outra aula. Faltou o rating aqui, agora já está 100%, show de bola. E a gente acabou o teste. A gente tem que vir aqui nos nossos testes do domínio também. Vamos lá no nosso domínio. Aqui a gente tem entidade, extensions, vídeo. Então, a gente tem que vir aqui no nosso teste do domínio também. Aqui a gente tem entidade, extensions, vídeo. Vamos vir aqui no nosso vídeo-teste.

**[03:09]** E aqui no nosso vídeo-teste, a gente tem alguns carinhas. A gente tem o web, etiquete-membro, etc. Os removes dos relacionamentos, o instantiate aqui. E a gente tem o update. Update, update as encoded. E o restante dos updates que a gente tem. Mas esse update aqui em específico é o carinha que a gente não está passando rating. Ok, esse aqui está ok. Eu vou só criar um novo teste. Que é o update with rating. Então, update with rating. E esse cara, ele vai testar exatamente o update com o rating ali sendo passado também. Vamos colocar aqui. A gente vai ter um var expected new rating.

**[03:55]** Var expected new rating. Expected new. Vai ser o nosso fixer. Ponto. Get value duration. A gente não tem um get value duration. Get value duration, description, media, video, video, year. A gente não tem. Vamos ver como é que a gente fez no instantiate. Vamos lá. Instantiate. Rating. Ah, get random rating.

**[04:40]** Ok. Get random rating. Ok. E aqui agora eu passo ele. Expected rating. E aqui ao final eu espero que seja ele quem é alterado. Rating should be expected rating. Expected rating. Ok. Bom, vamos rodar de cara. Vamos ver. Run. Desenhar. Tchá, tchá, tchá, tchá.

**[05:34]** Vamos ver se ele quer. Pelo menos o passado não foi muito legal. Eu vou por aqui mesmo. Ah, vídeo. Validator test. Cadê o vídeo test? Vídeo, vídeo, vídeo. Tchá, tchá, tchá. Get videos. List videos. List categories. Delete videos. Aqui ele está nos nossos use cases. Vai ser somente um vídeo. Na verdade é vídeo esse cara ou é media ou é vídeo. Então vai ser um vídeo. Vamos só pegar o vídeo aqui. Tchá, tchá, tchá. Image, genre. Vídeo. Aqui. Vídeo test. Beleza. Aqui então a gente tem o nosso...

**[06:21]** É, tudo passando aqui. Se a gente vier rodar vamos confirmar que está tudo ok. Tudo passando. Aí a gente tem aqui o nosso update. Update with video. Ah, apesar de que ele não apareceu. Será que eu não... Update. Beleza. Vamos só pegar ele aqui. Update. Update by. Update media. Update as encoded. Update with rating. É, está update with rating mesmo. Só que ele ficou para baixo. Update with rating. Aqui. Beleza. Passou. Certinho. E aí só para garantir também a gente criou um update without rating.

**[07:07]** Vai acabar repetindo de cima. Mas esse cara a gente vai... Vai acabar testando apenas se ele não alterou o... Update without rating. Without rating. Doesn't... Change the rating. Não é para mudar o rating se eu não tiver alterando o rating. Aí eu deixo esses carinhas todos aqui. Eu já... Eu posso até fazer assim. Posso facilitar aqui escrever um pouco menos. Como esse cara eu não vou alterar o rating. Ele pode... A gente pode colocar tudo aqui dentro. Description também. Aí também o nosso get random boolean. Também o nosso get random boolean aqui.

**[07:57]** Novamente. Nosso get valid duration. Mas aqui o get valid duration é aqui, né? Vou só confirmar o que aqui. O expected rating não vai ter. Só confirmar até onde está certo aqui. A gente tem aqui o... O title. Ok. Depois vem o description. Ok. Depois do description vem o year launched. Esse aqui já está pegando um boolean. Other line fixture. Get valid year launched. Ok. E aqui eu acho que o último é o duration mesmo, né? Duration aí o rating não precisa.

**[08:43]** Então podemos tirar todos esses carinhas aqui. Exceto o vídeo, né? Então eu criei um vídeo aqui. Eu vou fazer aqui var expectedRating igual a vídeo.rating Pegar o rating do vídeo antes de a gente fazer o update. Fiz o update. Então espero que o vídeo.rating permaneça aquele expectedRating lá de cima. Rating permaneça o expectedRating aqui. Beleza. E vamos rolar esse carinha pra ver se realmente é isso que está acontecendo. Esse carinha aqui. Opa.

**[09:30]** Update. UpdateRating aqui. Mas o de cima aqui é? É. Acho que eu acabei. O que eu falei? Eu acabei alterando o próprio método ali. Dei um Ctrl C nesse cara. Vou voltar o método pra onde ele estava. Que é o updateRating. Aí, beleza. UpdateRating. Ok. E aqui eu vou dar um Ctrl V no nosso cara. UpdateWithoutRating. Perfeito. Vamos ver aqui. Beleza. Os dois estão aqui. Vamos rodar os dois e ver.

**[10:16]** O WithoutRating é só pra gente garantir que se eu não passar o rating ele não vai mudar no update. E o UpdateWithRating é pra garantir que se eu passar o rating ele vai acabar mudando ali no update. Vamos ver. Belezinha. Os dois passando. Tudo passando, então. É o que a gente precisava. E tudo certo. Então, vamos voltar lá pro nosso use case do update vídeo. Foi só pra gente voltar aqui na nossa entidade. Raiz de agregação aí pra alterar. Já fazer os testes dela ficar condizente com a alteração que a gente fez lá no código. E agora a gente volta pro use case. Beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Implementando a primeira versão do UpdateVideo](../m16-videos-use-cases/f336-m16-a74-implementando-a-primeira-versao-do-updatevideo.md) · [Testando o NotFound no UpdateVideo](../m16-videos-use-cases/f336-m16-a76-testando-o-notfound-no-updatevideo.md) →
