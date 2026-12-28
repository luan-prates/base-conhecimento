---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 13
titulo: "Testando o update com os value objects a entidades da agregação"
duracao: "14:10"
status: transcrita
conteudo_id: 10302
video_id: "9d048ad2-28ca-42ff-be90-6f2d89ce6470"
temas: []
---

# Testando o update com os value objects a entidades da agregação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o update simples](../m17-videos-repository/f336-m17-a12-implementando-o-update-simples.md) · [Finalizando o teste do update com os value objects e entidades](../m17-videos-repository/f336-m17-a14-finalizando-o-teste-do-update-com-os-value.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula a gente implementou o nosso update simples e agora a gente vai fazer o teste aqui também, só que vai ser um teste que verificamos se as entidades e os variables também estão atualizando certinho, né? Update entities and variables objects, ok? Então, belezinha, esse carinha de cima aqui a gente precisa dar esse mesmo nome, né? E bora lá então. Vai ser exatamente igual a gente fez ali, porém agora eu já não preciso mais brigar muito aqui para esses caras, para os dados comuns, também não preciso brigar muito aqui para os dados comuns, até o rating. O que é que eu farei? Eu vou...

**[00:51]** Opa, na verdade, precisava só confirmar que ele não era nulo, né? Resolve esse rating, ok, aqui não é nulo. Então, agora eu só preciso confirmar ali a questão da Thumb, ThumbHouse, Banner, Media, Trailer, Generals. Opa, na verdade esses carinhas aqui eu já não preciso, né? Generals, Categories, CacheMembers. Esses aqui são as minhas entidades da agregação e os meus dados comuns que eu quero confirmar se eles estão ok também no meu banco de dados. Então, o que eu preciso fazer? Eu preciso atualizar aqui. Esse carinha aqui pode sair. E aí eu vou pegar aqui o meu... Na verdade eu vou ter que... Vou criar aqui, agora sim eu vou criar aqui a parada, né? Eu vou fazer aqui var new Thumb, var updatedThumb. Igual, e aí a nossa fixture.getValidFile.

**[01:59]** getValidMatchPath. Aí tem o ThumbHouse também, updatedThumbHouse. E por fim a gente tem o updatedBanner, né? Bom, seguindo aí a gente vai ter Media e Trailer. Então eu vou pegar aqui um updatedMedia, updatedTrailer. E aqui em vez de Image vai ser MediaPath. E aqui MediaPath. Beleza? E bom, como faremos agora então? Aqui no nosso Act a gente vai pegar o nosso ExemploVideo.

**[02:48]** ExemploVideo vai vir aqui e vai fazer o nosso update. E aí é o que a gente tem separado, né? UpdatedBanner e assim por diante. Não sei porque não está marcado para habilitar. Bom, deixa eu ver então. Então, updatedThumb e aí a gente pega a nossa Thumb. Vamos fazer também o ExemploVideo, updatedThumbHouse. E aí, updatedThumbHouse. A gente segue para o nosso updatedBanner, né? UpdatedBanner, updatedBanner. Beleza? Seguindo aí, a gente também vai fazer o nosso updatedMedia. Acho que eu tenho um updatedMedia aqui, né?

**[03:46]** A gente também tem o update, além do Media, updateTrailer. Na verdade aqui é updatedBanner, updatedTrailer e updatedMedia, né? Só que aí eu vou criar também o nosso updatedMediaEncoded. Porque aqui eu farei o seguinte. Aqui eu vou ter o updateAsEncoded, né? UpdateAsEncoded. E aí nesse updateAsEncoded eu recebo o caminho da Media encodada, que é esse cara aqui. E beleza, após fazer isso tudo, vou lá e atualizo o meu ExemploVideo.

**[04:37]** E eu espero que ele é atualizado, que o Thumb dele agora tem que ser, should be, e aí vai ser o updatedThumb, updatedThumb. O ThumbHouse eu espero que seja updatedThumbHouse, updatedThumbHouse. O Banner eu espero que seja updatedBanner, updatedBanner. Belezinha. A Mídia eu espero que seja, should be, updatedMedia. Porém, na verdade, não a Mídia em específico, né? A Mídia, ponto, e aí vai ter o path dela. EncodePath e FilePath. FilePath vai ser o updatedMedia, né? Aí a gente vai ter também, primeiramente, né? A gente vai testar se ela é nu.

**[05:37]** Should. É, na verdade, todos a gente vai ter que testar se ela é nu, né? Então, eu vou deixar para testar todos os times, como é depois. Então, o FilePath dela tem que bater com o updatedMedia e o encodedFilePath tem que bater com o nosso updatedMedia, updatedMediaEncoded, ok? E também o MediaStatus, né? Tem que bater com o MediaStatus.Completed, ok. E o Trailer, should be, opa, Trailer, ponto. Tchã, tchã, tchã, tchã, nosso Trailer, só o FilePath, né? Que a gente atualizou ali, tem que ser o nosso updatedTrailerPath, updatedTrailer, ok?

**[06:35]** Beleza? Então, agora aqui, vamos começar aqui no Thumb, dbvideo should not be nu, ok? dbvideo.thumb should not be nu. E aí, também, dbvideo.thumbhouse should not be nu. Também, dbvideo.media should not be nu, ok? E Trailer, também, ok? E o nosso banner. E o nosso banner, né? Ok, então esses caras todos não podem ser nu, né? Thumb, ThumbHouse, Media, Trailer, beleza. Já vemos que não são nu, aí a gente parte pra testar.

**[07:24]** O Thumb tem que bater, ThumbHouse tem que bater, Banner tem que bater, Media, aqui eu posso falar que eu já testei ali em cima, tem que bater, Trailer, já testei ali em cima, tem que bater. Belezinha? Então, é, em tese, acho que esse é o nosso teste. Vamos ver se ele vai passar bonitinho? Vamos lá, pegar essa galerinha toda aqui e vamos rodar. Passou, passou e quebrou esse cara. Vamos ver? Ok, tá falando que eu tentei deletar. É uma entidade que ainda não existe na persistência. Então, vamos verificar o que rolou aqui.

**[08:28]** Exemplo vídeo, a gente deu adjacent e deu sentence. Em tese, é pra ele estar lá. O dbContextAct, a gente tá com true, então em tese ele vai manter o estado. O dbContext aqui também tá com true, então em tese ele vai manter o estado. Exemplo vídeo ID, ok. Vamos ver o que rolou então. Vamos mandar bala nesse cara. Só vou confirmar aqui. Foi o vídeo repositório com o dbContextAct, com o novo dbContext que eu criei. Será que, é, mas aqui eu passei true, então era pra ele manter o estado.

**[09:24]** Bom, aqui eu dei o update, então ele esperou esse cara realmente salvar. Adicionei esse cara. E aí eu segui aqui com o exemplo vídeo, então eu dei o update no exemplo vídeo. Vamos ver aí o que esse cara vai falar. E vou dar um run. Ah, frisão, né. Na verdade eu deveria ter dado o debug. Debug, lá no vídeo repositório a gente vai mandar um debug também. Beleza, chegou aqui, né. Vamos lá. DbContextAct, beleza. Adicionei esse cara e adicionei ele na memória, né. E aí o nosso é o exemplo vídeo, vamos ver o ID dele.

**[10:27]** E aí, vamos lá. Planner nulo, nulo, nulo. Ok. ID dele é id5, começa com id5. Ok, a gente segue então aqui. Criamos ali o repositório, né. Na hora que chamou o update, estava ele, update tudo aqui, ok. E aí chamamos o exemplo vídeo também. Aqui vamos ver qual o ID que temos. Id5. É, em tese é o mesmo ID, puxou ele no vídeos e deu o update.

**[11:13]** Então agora, save changes async. Então a gente vai aqui que ele deu o erro, né. Somente se ele tentou inserir esses outros, né, ele deu o erro. Mas vamos ver, esse dbContextArrange aqui. É, acho que esse dbContextAct, né. Acho que até o anterior ali também, muito provavelmente, esse cara aqui eu estou usando o dbContextArrange mesmo.

**[12:17]** Porque aqui é o dbContextAct que eu deveria estar usando. Esse anterior aqui deu certo, dbContextArrange. Não, não, não, dbContextAct. Vamos rolar novamente. Esse daqui deu certo, né. Na verdade eu acho que porque a entidade continuou sendo traqueada lá no de cima. Na hora que deu o save changes, ele pegou que eu alterei aqui e salvou, né. Só que aí é ruim porque, enfim, ele acaba usando um certo cache ali. Vamos executar novamente e ver. Vamos rolar tudo. E aqui ainda deu. Attempt to update or delete an entity that does not exist in this star.

**[13:10]** Esse cara aqui. dbContextAct. É, realmente ele pegou o Act dessa vez. Na verdade o repositório está usando o Act lá dentro. Ele deu o update aqui, mas é engraçado que é como se ele não estivesse compartilhando a mesma memória, né. Porque aqui ele adicionou nesse cara. Aonde que eu estou criando esse dbContext aqui? Aqui, né. dbContextAct. Create dbContext. Esse tool aqui é o PreserveData. Então é pra ele usar o mesmo banco de memória que ele já usou ali no outro, né. Mas boa. Bom, na próxima, na verdade, vou quebrar essa aula aqui. Na próxima aula eu trago aí a solução e a gente já resolve esse ponto e já parte pro próximo, pro nosso próximo update, que é o update com os relacionamentos. Belezinha?

**[14:07]** Obrigadão por estar comigo em mais uma aula e até a próxima. Abração. Valeu.

---

← [Implementando o update simples](../m17-videos-repository/f336-m17-a12-implementando-o-update-simples.md) · [Finalizando o teste do update com os value objects e entidades](../m17-videos-repository/f336-m17-a14-finalizando-o-teste-do-update-com-os-value.md) →
