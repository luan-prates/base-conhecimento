---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 57
titulo: "Testando o GetVideo com um video que possui todas as propriedades"
duracao: "09:14"
status: transcrita
conteudo_id: 10087
video_id: "4cc420e4-f1ea-41ec-85d6-1f5c90e01b98"
temas: []
---

# Testando o GetVideo com um video que possui todas as propriedades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o NotFound no GetVideo](../m16-videos-use-cases/f336-m16-a56-testando-o-notfound-no-getvideo.md) · [Setup dos testes do use case ListVideos](../m16-videos-use-cases/f336-m16-a58-setup-dos-testes-do-use-case-listvideos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai criar aquele teste que a gente havia falado, que é quando tem tudo. Ele tem que mapear, se tiver todos os itens, tem que mapear todos os itens. Então vamos colocar aqui, vai ser um get, get with all properties. E aqui, vamos ver se a gente tem um get válido de vídeo, o que a gente tem? Get válido de vídeo, a gente passa alguma coisa para o vídeo, a gente passa algo aqui para ele.

**[00:52]** A gente passa um string, vamos ver o que ele tem lá. Get válido de vídeo, ok, aqui ele cria, ele conta todos. Get válido de image path, get válido de media. Ok, então a gente vai criar aqui um novo carinha, que vai ser um get válido de vídeo, with all properties. E esse cara já não vai ser mais uma expression, a gente vai usar um block body aqui mesmo. Que aí vai ser o seguinte, var vídeo igual, meu vídeo, meu vídeo.

**[01:40]** E lá no final a gente dá o return nesse cara, vídeo. Mas por enquanto a gente tem bastante coisinha para colocar aqui mesmo. Aqui, a gente já passou tudo que tinha, mas aí vamos colocar as imagens, então vídeo.updateBanner. Começar com o banner, e aí a gente pega aqui um get válido de image path para o banner. Mesma coisa que a gente vai fazer para as outras duas imagens, que é updateThumb e updateThumbHouse. Perfeito. Bom, aqui também a gente vai colocar o updateMedia, e aqui get válido de mediaPath, get válido de mediaPath.

**[02:34]** Esse aqui também, get válido de mediaPath. Opa, esse aqui é o, na verdade, o trailer, né? Trailer, beleza. Só ver aqui para baixo como que tá, a gente tem o get válido de duration, get válido de path, get válido de input. E aí a gente vai agora também colocar alguns relacionamentos aqui, relacionamentos com o category, com o genre e com o nosso, com os nossos cache members. Então vamos ver aqui o vídeo, na verdade, vou criar aqui um, vou fazer ele gerar randomicamente, né? Vamos aqui, primeiramente gerar um cara random aqui mesmo, var random igual a new random.

**[03:28]** Ok. E aí aqui eu vou então fazer o enumerable ponto. Aqui é o range, né? Range. Esse range aqui vai ser de um até, aí eu pego o nosso random ponto. Next, né? Eu passo aqui no next o start. Então vai ser o valor mínimo e o valor máximo, vai ser o valor mínimo, vai ter pelo menos dois itens e o valor máximo vai ter pelo menos dez itens. Na verdade, dez é muito, né? Tô falando de cinco, vai, pra também não ficar muito...

**[04:16]** Vai ser isso aqui, então ele vai gerar de um a cinco e aí eu vou dar um select nesse cara. E aqui pode ser o x mesmo, na verdade pode ser o escape só porque eu não vou usar esse cara. E aí pra cada vez que ele chegar aqui eu vou fazer o nosso vídeo ponto. Na verdade, add, vamos começar com o cache member, add cache member e aí give new video. Então ele vai gerar ali um vídeo aleatório pro cache member e adicionar. Vamos ver aqui o que ele deu.

**[05:01]** Ah, é que na verdade ele não... Então boa, só pra ele rodar aqui num for each e vai passar, né? Show. Bom, também poderia retornar aqui, fazer ele retornar, mas enfim, assim já dá certo. A gente dá um toList aqui e faz um for each só pra ele passar colocando alguns IDs andômicos, né? E aí também a gente pode fazer novamente aqui pra ele gerar, só que agora vai ser o add... E aqui vai ser o add... E aí, boa, a gente vai ter então um vídeo com todas as imagens e vídeos, né?

**[05:50]** A gente também vai ter um vídeo com relacionamentos aqui, com cache members, etc. Então boa, a gente vai ter uma entidade de vídeo bem completinha. E aí a gente precisa testar esses caras aqui agora. Ok? Então vamos lá. Bom, aqui a gente duplicou esse cara, tem o get e agora a gente fez um get with all properties. Nesse cara aqui eu vou fazer um get velho de vídeo, with all properties. Então agora ele vai trazer um vídeo completinho, né? Deixo aqui ele retornando o exemplo vídeo, né? E aí aqui a gente vai fazer o restante das validações, né? E aí o que eu preciso? Eu preciso que o output aqui, o Thumb, o output Thumb, seja igual ao nosso exemplo vídeo Thumb.path, né?

**[06:46]** E aí eu posso aqui, né, eu vou colocar uma exclamação porque eu acabei de criar ali e eu sei, tenho certeza que vai ter. Então Thumb, ThumbHouse e Banner. Então na Thumb, não precisava, né? ThumbHouse. Mesma coisa, ThumbHouse.path. E o Banner, vamos aqui, Banner. Mesma coisa, Banner.path, Banner.path. Perfeito. Próxima coisa aqui vai ser o Media. Então Media should be, tá na Media também. E aí Media.filePath. Esse carinha aqui vai ser o nosso Trailer. E aí aqui na frente, mesma coisa só com o Trailer.

**[07:36]** Trailer e filePath. Vamos ver se ThumbHouse, opa, ThumbHouse não, né? FilePath. Belezinha? Então, bom, as imagens a gente já verificou também. A mídia também. Agora tem os relacionamentos, né? Então, vamos lá. Output.categories.ids Should be equivalent. E aí eu gosto de usar be equivalent to. E aí eu passo aqui a lista, né? Do que o nosso carinha tem, o nosso vídeo. Então, exemploVideo.categories. Tem que ser equivalente a esses dois caras. Mesma coisa para o nosso CachedMembers.

**[08:23]** CachedMembers.ids. E mesma coisa também para os nossos Generals, né? Generals.ids. Beleza, eu venho aqui. CachedMembers e aqui Generals. E vamos ver se vai dar certo. Se ele vai mapear tudo certinho mesmo. Se vai passar. Vamos aqui no Get. Bom, agora a gente está testando todo o mapeamento daquele cara. E perfeito, perfeito. Bateu tudo certinho. Os IDs vieram certinho. Veio tudo certinho. Então, fechou. Era isso, né? Só para garantir. E para garantir que futuramente vai continuar esse comportamento. Não vai... Se alguém alterar, não vai quebrar esse comportamento que a gente espera.

**[09:08]** E é isso. Nessa aula é isso aí. Bom, muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Testando o NotFound no GetVideo](../m16-videos-use-cases/f336-m16-a56-testando-o-notfound-no-getvideo.md) · [Setup dos testes do use case ListVideos](../m16-videos-use-cases/f336-m16-a58-setup-dos-testes-do-use-case-listvideos.md) →
