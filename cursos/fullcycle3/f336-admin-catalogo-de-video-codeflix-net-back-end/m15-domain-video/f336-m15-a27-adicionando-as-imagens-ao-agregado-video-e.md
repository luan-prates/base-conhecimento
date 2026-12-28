---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 27
titulo: "Adicionando as imagens ao agregado Video e implemenatndo o UpdateThumb"
duracao: "08:33"
status: transcrita
conteudo_id: 9518
video_id: "d5fb9f58-e4ff-4122-8ddf-69cb6e26deff"
temas: []
---

# Adicionando as imagens ao agregado Video e implemenatndo o UpdateThumb

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando a classe base para os Value Objects](../m15-domain-video/f336-m15-a26-implementando-a-classe-base-para-os-value-objects.md) · [Implementando UpdateThumbHalf e UpdateBanner](../m15-domain-video/f336-m15-a28-implementando-updatethumbhalf-e-updatebanner.md) →

## Transcrição

**[00:00]** Opa, está a aula pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, na nossa última aula ali, a gente fez a questão, na verdade, nas últimas aulas, né, a questão da imagem, do ValueObject, a gente fez a classe base de ValueObjects. E bom, a gente tem ali a nossa imagem, né, e conforme a gente falou, a gente vai ter Thumb, ThumbHouse, e também o nosso banner. Então, a gente tem essas três imagens que a gente precisa colocar ali na nossa raiz de agregação, né, entidade de raiz de agregação vídeo. Então, bora lá. A gente tem aqui o nosso vídeo, belezinha, e ele vai precisar de mais esses carinhas aí, né. Ah, até esse exception aqui, a gente acabou já tirando, né, deixa eu remover, pra ficar certinho. Na verdade, eu quero só remover esse cara.

**[00:45]** Boa, removido. Beleza, vamos lá então nos nossos testes, né, que a gente vai ter que adicionar agora esses carinhas que a gente falou. Vamos abrir aqui os testes, tudo bem. Vamos nos nossos testes de vídeo, vídeo, a gente pega esse cara, beleza. Vou remover aqui também os carinhas que a gente já não precisa mais. E vou lá na nossa fixture, que a gente vai criar aqui, né, um novo cara, que é um GetValidImagePath. Vamos lá. GetValidImagePath, ok. E aí esse cara a gente vai trazer ali no images, ponto. E aí a gente pode pegar, igual a gente havia feito mesmo, placeImageURL, ok.

**[01:35]** E aqui não precisa passar nada, só pra ele gerar uma URLzinha ali pra gente, belezinha. Ele vai gerar uma URL, a gente traz ela. Perfeito, GetValidImagePath, beleza. Vou vir aqui no nosso vídeo teste, então. E eu vou fazer um teste, né, só pra garantir ali que a gente vai ter, né, essa entidade que ela não vai ser inicializada ao criar o vídeo. Então vou vir aqui. Isso aqui é o que eu criei o vídeo e eu quero garantir também que eu tenha aqui vídeo, ponto, né. Vai ser a thumb primeiro, né. Thumb. E aí esse cara tem que ser shouldBeNull. Esse cara tem que ser nul, porque eu não passei nada pra ele ainda.

**[02:21]** A gente não vai iniciar no construtor, então eles vão ficar nuls. Tanto o thumb quanto o nosso thumbHouse. ThumbHouse, ok. ShouldBeNull. Beleza. E também teremos, né, o nosso banner. Então vídeo, ponto, banner, ponto. ShouldBeNull, beleza. Vai ser o banner aqui. Tá bom, belezinha, né. A gente não precisa nem falar que o teste não vai passar. Vamos lá no vídeo. Domain, vídeo. E nem vai rodar, né, porque tá quebrando. Vamos lá. E quebrou. Beleza. A gente vem aqui, né, porque ele fala que não existe. Não existe thumb, não existe thumbHouse e não existe banner.

**[03:08]** Beleza. Então, ok. Vamos lá no nosso vídeo, então. E agora vamos criar esses caras. Aqui. Vai ser um próprio G, é uma propriedade interna. Que vai ser do tipo image. E vai poder ser nul, né. E thumb. Então vai ser a primeira. Então a gente vai criar thumb, thumbHouse e nosso banner, ok. ThumbHouse e nosso banner aqui. Bora. Belezinha, então. Temos esses três caras. A gente já tem. E agora o nosso teste, né, é esperado que ele passe. Vamos vir aqui no nosso domaim, vídeo. Rodar. Esperado que a galerinha toda aqui esteja passando. Opa. Deu algum erro ainda.

**[03:54]** Image dos nós contém a definition for should. Ah tá. Beleza. E o banner não achou, né. Vamos voltar lá no vídeo e ver o que rolou aqui no banner. Ah, beleza. Bora. Beleza. Agora sim, tá tudo certinho. Vamos voltar aqui, domaim, vídeo. E botar esse cara pra rodar. Run. Que boa. Passou. Passou, né. Ou seja, então ele realmente, né, construiu ali, belezinha, e deixou nu esses carinhas aqui.

**[04:44]** Ok. E a gente vai ter, né, métodos pra acertar esses caras. Vai ter um método pra cada, na verdade. Vai ter um updateThumb, updateThumbHouse, updateBanner. A gente vai fazer isso separado. Então vamos lá. Lá embaixo. A gente já vai criar os nossos metodozinhos de update. Mas eu preciso de um cara aqui que, eu acho que pode ser até o próprio instantiate aqui. Então vamos aproveitar ele, né. Mas instantiate eu trago pra toda essa galera, eu não precisaria disso. Bom, esse aqui. Zero de vídeo. NotificationHandle. Beleza. Vamos fazer algo parecido com esse cara. Já serve de base pra iniciar. Vamos colocar aqui, então, updateThumb, né. Vai ser a primeira coisa que a gente vai fazer. UpdateThumb.

**[05:30]** Ok. Que é pra atualizar a Thumb ali. Então esse cara vai ser updateThumb. Belezinha. Vou pegar um verde vídeo. Ok. Vou também gerar var. Verde. ImagePath. Vai ser igual, né. Nossa fixture. GetVergeImagePath. Beleza. GetVergeImagePath. Pegamos aqui, então. NotificationHandle. Não precisamos dele agora. Esse aqui também não precisamos. Não precisamos. Ok. O que eu vou fazer aqui vai ser verde vídeo. Verde vídeo. Ponto. E aí eu vou mandar um updateThumb. Update. Thumb. Passando verdePath. E após isso, o que eu quero verificar é.

**[06:16]** Verde. Verde vídeo. Ponto Thumb. ShouldBe. Na verdade, não, né. ShouldBeNotNull, né. ShouldBe. Tem um NotNull aqui. ShouldNotBeNull, né. ShouldNotBeNull. Ah, quer dizer. ShouldNotBeNull. Beleza. Após eu dar o updateThumb, ele não pode ser mais nulo. E. Verde vídeo. Thumb. Ponto. E aí tem um Path aqui, né. Ponto Path. Ponto. ShouldBe. VergeImagePath. Aí tem que bater o VergeImagePath. Ele está reclamando aqui. Que esse cara pode ser nulo. Mas aqui eu posso dar certeza que não vai ser nulo. Porque eu acabei de verificar aqui em cima, né. Então, belezinha. É isso que eu precisava, né.

**[07:01]** Verifiquei se agora a Thumb foi atualizada. E verifiquei se o Path está batendo com o Path que eu passei. Ok. Então, vamos verificar se isso aqui está certo. Vou. É, na verdade, né. Não vai nem rodar. Porque não tem updateThumb. Mas, vamos só. Confirmar aqui, né. Para mostrar que está no red. Cadê. UpdateThumb. Vamos tentar rodar. E vai quebrar. Ok. Quebrou. Então, a gente vai lá e atualiza esse cara. UpdateThumb. Também aqui no vídeo. Na verdade, atualiza esse cara não, né. Cria esse cara, né. Que a gente já nem tem. Então, eu vou criar aqui. Vai ser public mesmo. Public. Void. UpdateThumb. E o que esse cara vai fazer.

**[07:46]** Ele vai receber um Path, né. Que vai ser um String. Path. Que vai, então, fazer exatamente isso aqui. A Thumb, né. Vai ser uma new Thumb. Uma new image. Com Path. Ok. Exatamente isso. Vamos ver aqui o nosso teste, então. UpdateThumb agora é para estar funcionando. É para estar rodando. Vamos lá. E, belezinha. Passando, então. Tudo passando. Bom, na próxima aula, então, a gente faz a mesma coisa. Agora para ThumbHouse e para o nosso banner. Beleza? Muito obrigado por estar comigo em mais dessa aula. E até a próxima, hein. Abração. Valeu.

---

← [Implementando a classe base para os Value Objects](../m15-domain-video/f336-m15-a26-implementando-a-classe-base-para-os-value-objects.md) · [Implementando UpdateThumbHalf e UpdateBanner](../m15-domain-video/f336-m15-a28-implementando-updatethumbhalf-e-updatebanner.md) →
