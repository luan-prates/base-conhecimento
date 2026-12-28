---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 21
titulo: "Criando o enum Rating"
duracao: "11:36"
status: transcrita
conteudo_id: 9512
video_id: "8dd5cb18-bb91-4a03-828d-aa30279a1d88"
temas: []
---

# Criando o enum Rating

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Testes do Validate apos o Update do Video](../m15-domain-video/f336-m15-a20-testes-do-validate-apos-o-update-do-video.md) · [Criando método de conversão de string para Rating](../m15-domain-video/f336-m15-a22-criando-metodo-de-conversao-de-string-para-rating.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais um aula. Nessa aula a gente vai partir então, né, continuar aqui com as propriedades da nossa entidade, né, e raiz de agregação vídeo, ok? Bom, a gente já tem aqui bastante, né, título, descrição, ano de lançamento, se já foi, né, se já saiu nos cinemas ou não, se já está publicado na plataforma, a duração, né, quando foi criado e tem o ID também, né, que ele fica aqui no agregate, na verdade ele fica no Entity, né, que a gente extende no agregate e extende aqui no vídeo, ok? E, bom, outra coisa que a gente vai ter também vai ser o rating, né, rating é o rating de idade que é permitido, né, que aquele filme seja exibido. Então, vamos aqui voltar aqui no nosso, na criação do vídeo mesmo, aqui no instantiate, e agora a gente vai partir então, que a gente vai ter também um rating, ok?

**[00:50]** Então, como que vai ser esse rating? Ah, eu vou criar aqui, né, claro que a gente não tem, mas aí vai ser expected rating, e vai ser o rating mesmo, né, aqui eu vou criar um rating, rating.er, er é o especialmente recomendado, na verdade, né, é português até, brasileiro, né, esse rating aqui. Como a gente está fazendo a plataforma, digamos, pensando no Brasil, então, vamos trazer, né, o rating brasileiro, se a gente fosse usar uma plataforma internacional a gente ia ter que trabalhar um pouco melhor isso, né, ter vários tipos de rating, ok? Ou ter um rating só que se traduz para os outros tipos, né, ok? E aqui, então, eu venho aqui e coloco esse cara. O rating também vai ser algo que vai ser passado na criação do vídeo, ok?

**[01:48]** Deixa eu só pegar aqui, os ratings que a gente tem, né, a gente tem vários padrões em vários países, que eu acho que não vai ter todos, deixa eu ver se eu consigo voltar aqui. Wikipédia, Movie Ratings. Deixa eu ver se é aqui. Isso. A gente tem vários padrões, né, Motion Picture Content Rating System, e cada país tem o seu, Austrália, tal, tal, tal. Aí tem o Brasil aqui, que tem o L10, 12, 14, 16, 18, e o, não tem, né, não se aplica aqui, mas aí a gente não, na verdade, esses outros aqui a gente não tem. Então, tudo a gente tem um rating para eles, né, se for livre é o L, se for acima de 10 anos é o 10, acima de 12 anos é o 12, acima de 14 é o 14, 16 e 18, ok?

**[02:44]** E aqui embaixo a gente pode ver que aqui ele vai falar um pouco mais do padrão Brasil, vamos ver, Bahamas, Austrália, Barbados, eu acho que é o Brasil. Isso. A gente tem esses aqui, né, que tipo 10 é não recomendado para menores de 10, aí tem o 12, 14, 18, né, 13. O L é o livre e o ER é especialmente recomendado para crianças, né, então a gente tem esses tipos de rating aqui no Brasil, ok? A gente vai fazer bem baseado aí no Brasil. Então, é isso aqui, né, vamos voltar lá no nosso código, ok? Então, por isso o ER. Se a gente tiver, a gente tem o ER, a gente tem o L, aí a gente tem o 12, na verdade o 10, 12, 14, 16 e 18, ok? Então, é isso que a gente vai fazer aqui nessa aula, né, que esse teste aqui já vai estar quebrando. Se eu vier aqui no teste Explorer, né, vamos lá nesse caso, no Instant Shade, ele não vai nem rodar, vai quebrar, ok?

**[03:38]** Então, bom, vamos lá então resolver esse teste aqui, né, e para isso eu tenho que criar o nosso Rating primeiro e colocar o Rating lá no vídeo. Vamos vir aqui, né, na nossa solução mesmo, o Source também, aí aqui eu tenho o Enum, eu já tenho o Enum Cash Member Type aqui, então vamos criar um Enum Rating também, Add, vou para o Classical, aí a gente muda para o Enum ali dentro, ok? Vamos lá, eu venho aqui e Rating, beleza, Internal, Enum, na verdade a gente não precisa nem ser Internal, né, pode ser Public mesmo. Public, né, porque eu vou acabar levando ele lá para a nossa Application também. Ok, o Enum, o Rating, e aí a gente coloca os carinhos que a gente vai ter, né, a gente vai ter o ER livre.

**[04:27]** Aí teremos o final de 10 anos, não recomendado para abaixo de 10 anos, 12, teremos também o 14. Ah, na verdade aqui, né, aqui precisa ser Rating Underline 10, Rating Underline 12, ok? Rating Underline 12, aqui também, Rating Underline 14, Rating Underline 16 e Rating Underline 18, é o que a gente tem no Brasil, ok? O que a gente está reclamando, dos NotMatchedEnumNumbers, vamos ver se é aplicado esse Underline, é, a gente pode deixar sem o Underline também. Aí eu vou ter o Rating 10, Rating 12, Rating 14, Rating 16, Rating 18, são todos esses que eu tenho.

**[05:20]** Na verdade, isso é um Rating, né, eu posso colocar Rating, Rating é o topo, mas eu posso colocar Rating aqui porque é o tipo de Rating que eu tenho, é o Rating 10, Rating 12, Rating 18 e assim por diante. Então, isso é o que a gente vai ter, ok? Vamos lá no nosso vídeo e vamos então adicionar esse cara. Agora a gente vai ter também o próprio G, vai ser do tipo Rating e vai ser o Rating mesmo, ok? Então, belezinha, eu vou vir aqui e adicionar aqui que eu também vou receber um Rating, Rating, né, que vai ser aqui, Rating e aí eu coloco lá no meu Rating. Vamos lá, Rating, vai ser o inverso, na verdade, né, Rating e agora Rating.

**[06:13]** Ok, então, em tese, né, se eu volto aqui no meu teste que já não estava passando, Instantiate, ele, na verdade, vai quebrar porque agora são outros testes que eu preciso dar uma alterada também, né? Se a gente for aqui, por exemplo, olha aqui, a nossa ficha está reclamando, né? Poxa, aqui eu estava criando o GetRandomVideo, mas cadê o Rating? Não tem. Então, o que eu farei aqui? Eu vou fazer GetRandomRating, ok? E aí a gente não tem esse cara, vamos lá criar. GetRandomRating, GetRandomRating, né? E beleza. E como que a gente vai criar esse cara aqui, então? A gente vai pegar var, é, exatamente isso aqui.

**[07:00]** Values, vai ser o enum GetValues, ok? Porque aí quando eu dou o enum GetValues, aqui eu pego todos os valores de um em um, né? Acho que eu poderia fazer assim também, talvez fique até melhor. Deixa eu ver se eu consigo. Isso. Eu vou pegar os Values do Rating, ok? E aí eu gero um randômico ali e trago ele de acordo com o tamanho, que é exatamente isso aqui mesmo. E aí eu trago o Rating, ok? Aqui você só vê o que ele está reclamando. The Value Unboxing a Possible Nu Value. Na verdade, vai acabar que não vai ser um Nu Value. Porque esse cara pode retornar Nu, né? Mas eu sempre vou ter que pegar um valor certinho. Values, GetValues, Index. É, na verdade eu poderia fazer, né?

**[07:51]** Isso aqui, eu tenho certeza que ele vai pegar algo, né? Ou dar uma exception. E aqui no Values, eu já não tenho, porque ele vai ser um Value de Rating, então acho que eu nem preciso levar esse cara aqui. Ok. Aqui só para ficar mais explícito. Enum Values. Poderia, talvez. É, mas assim ficou legal. Assim está bem legal. Ele está reclamando aqui, GetRandomRatingCanBeMadeSet. É, de fato poderia. Esse cara pode ser public também. Mas necessariamente não precisamos, né? Podemos deixar assim. Ah, e agora acho que eu quebrei alguma coisa, porque tudo aqui para baixo ele está quebrando.

**[08:42]** Beleza. Então aqui agora eu tenho o GetRandomRating aqui para mim. Aqui ele já gera um Rating random. Se eu ir lá nos testes aqui, eu posso até, aqui eu poderia importar, mas aqui na verdade eu posso fazer a fixer.getRandomRating. Só pegar um Rating qualquer. E boa. E ainda temos outros testes aqui que vão estar quebrando, né? Então vamos lá também. fixer.getRandomRating. Aparentemente o restante eu uso o vídeo gerado, então já está ok. Lá no nosso teste também do Validator, acho que vai ter alguns carinhas aqui com erro, né? fixer.getRandomRating. Ok. Aqui também. fixer.getRandomRating.

**[09:45]** E aqui também. fixer.getRandomRating. Beleza. Tudo aqui, belezinha. Agora vamos rodar os nossos testes e vai estar passando tudo certinho. Vou rodar todos os testes, tanto do nosso vídeo quanto do nosso Validator e vamos ver. Beleza. Tudo passou realmente como a gente esperava, como a gente queria. Tudo certinho. E agora a gente adicionou o Rating aí no nosso vídeo, né?

**[10:33]** Que é algo que a gente vai precisar daqui a pouco ali, na hora que a gente for fazer os Use Cases, né? Porque a gente vai receber o Rating também no construtor, ok? E bom, uma coisa é que os nossos Use Cases, eles não vão receber o Rating. Talvez elas recebam o Rating, mas muito provável que pra gente trafegar isso, vamos precisar usar String pra gente trafegar os Ratings, pra gente ler os Ratings. Então a gente vai criar no Rating aqui uma maneira de traduzir esses Ratings aqui pra String e traduzir de volta. Ok? A gente vai fazer isso então na próxima aula, né? Vai criar como se fosse um conversor de Rating pra converter pra Rating e pra converter de volta pra String, de String pra Rating, de Rating pra String. Vai ser uma extension, na verdade, que a gente vai fazer, mas na próxima aula a gente parte pra isso, então a gente faz essa extension e já faz os testes deles também. Beleza?

**[11:31]** Bom, brigadão por estar comigo mais uma aula e até a próxima. Abraço. Valeu!

---

← [Testes do Validate apos o Update do Video](../m15-domain-video/f336-m15-a20-testes-do-validate-apos-o-update-do-video.md) · [Criando método de conversão de string para Rating](../m15-domain-video/f336-m15-a22-criando-metodo-de-conversao-de-string-para-rating.md) →
