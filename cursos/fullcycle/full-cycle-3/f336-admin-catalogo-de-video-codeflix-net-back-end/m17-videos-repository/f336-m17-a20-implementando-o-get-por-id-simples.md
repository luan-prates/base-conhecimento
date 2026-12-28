---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 20
titulo: "Implementando o Get por Id simples"
duracao: "08:23"
status: transcrita
conteudo_id: 10357
video_id: "ffcbfbae-8b56-4d12-a4e7-e0efa09b94c4"
temas: []
---

# Implementando o Get por Id simples

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Ajuste na configuração de mapeamento](../m17-videos-repository/f336-m17-a19-ajuste-na-configuracao-de-mapeamento.md) · [Implementando o throw de Exception ao não encontrar o video](../m17-videos-repository/f336-m17-a21-implementando-o-throw-de-exception-ao-nao.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Então agora a gente vai partir para o nosso GET, né? Vamos fazer o GET básico primeiro e aí depois a gente faz o GET com os relacionamentos e com os valueables, ok? Na verdade, com os relacionamentos, com os valueables e com as nossas entidades do agregado. Por enquanto a gente vai fazer um GET bem simples, ok? Vamos voltar lá então no nosso vídeo repositório de testes. Aqui, a gente vai criar um novo cara. Opa! Esse aqui está vermelhinho, na verdade era para ele já estar passando em tudo. É engraçado, né? Ele só não atualizou. Vou rodar de novo. Ah! Ficou verdinho já. Então beleza, está passando. Vamos lá, vamos fazer o nosso GET aqui embaixo, ok? Esse carinha aqui, esse aqui é o básico, né? Vou pegar igual o DELETE aqui.

**[00:47]** Na verdade, igual o DELETE não vai ficar legal, né? Vou pegar do INSERT. Na verdade, vamos começar igual o DELETE e depois a gente vai melhorando. Esse aqui vai ser o nosso GET mesmo, por enquanto só GET, o GET simples. Aqui a gente pode pegar o ID, né? Beleza, o ID dentro do vídeo. A gente vai lá e vai salvar esse cara. Ok, salvei. Bom, salvei esse cara, né? Vou criar o xdbcontext. Recuperar o save de vídeo? Na verdade não, porque agora a gente vai testar o GET, né? Então, ok. Coloquei aqui no meu repositório o meu xdbcontext.

**[01:32]** E aí o que eu quero? Dar um GET, né? Com aquele ID ali em cima. E aqui, CLAR VIDEO igual, né? E aí, embaixo eu preciso testar se esse vídeo está batendo, né? Com esse cara aqui. Então, pensando aqui, é melhor a gente voltar esse cara, né? Porém... A gente volta esse cara pra cá. Esse carinha a gente pode tirar daqui. E aqui a gente pode usar o examplevideo.az. examplevideo.az Aqui também, examplevideo.az No final, na verdade, eu não vou precisar pegar esse vídeo mais.

**[02:24]** Deixa eu só remover aqui. Assert xdbcontext... Por enquanto, também não. Também não vou precisar do xdbcontext pra fazer a assertão. Porque a gente vai fazer o GET, né? Então, não precisa. Ok. Adicionei esse cara, belezinha. Então, aqui, o que eu falei, né? Eu peguei o vídeo, eu vou colocar aqui... VideoFromRepository Ah, na verdade, é só vídeo mesmo, né? Ele já vai... Ele já vai pegar. Agora eu preciso verificar, né? Verificar se esse vídeo está batendo com o que a gente criou aqui, né? Se ele trouxe certinho. Então, vamos voltar aqui. Vamos lá nos nossos carinhas que a gente fez. Esse aqui é bom. Vamos só fazer o seguinte.

**[03:11]** Voltar aqui embaixo. Colocar esse cara aqui. E esse dbvideo aqui, a gente vai renomear pro vídeo mesmo. Beleza. Então, a gente pode arrancar esse cara daqui. E esse vídeo, na verdade, vai ficar aqui no repositório. Então, vídeo não é pra ser nu. ThumbHawk should not be nu. Na verdade, a gente já não cadastrou, né? Então, should be nu. Ah... VideoThumb should be nu também, a gente não cadastrou. Banner should be nu também, a gente não cadastrou. Media should be nu também, a gente não cadastrou. Trailer, mesma coisa. Bom, se vocês quiserem que ele seja nu, não precisa nem testar esses outros, né?

**[03:57]** Então, ok. Trailer, Media, Banner, ok. A gente não cadastrou, tem que estar tudo nu. Exceto esse cara, que ele não é pra ser nu, né? Na verdade, ainda faltam as outras assertões, que eu acho que a gente vai ter que pegar aqui. Deixa eu só ver... Acho que é esses carinhas aqui. Esse DBVideo aqui. A gente muda todos pra aquela... Pra aquele cara lá. Então, eu venho aqui, coloco aqui. E aí, na verdade, ao invés de DBVideo... Ah, na verdade, aqui eu deveria ter feito isso. E, na verdade, a gente não precisa mais de SaveChanges, né? Ficaria só assim. E aqui a gente coloca os vídeos. Vídeo. Ok. Vídeo. Ok. E belezinha.

**[04:49]** Bom, em tese, é isso aí, né? Vamos só ver aqui. A gente criou um vídeo. Na verdade, a gente pegou um vídeo de exemplo lá, né? Na nossa fixture. Aí, a gente inseriu aqui no DBContext. Salvou. A gente criou o nosso XDBContext. Porém, como a gente vai usar ele somente ali... Eu posso até fazer assim. Pra diminuir um pouquinho aqui. Posso até fazer o seguinte. Isso. Peguei ele. Bati lá no meu repositório. Deu o Get. Tirou esse aqui. E... Saí verificando, né? Todos aqui estão batendo. Vamos ver se esse carinha vai passar. Vamos rodar todos, né? Pra verificar se não deu ruim em nenhum outro. ...

**[05:36]** E foi. Só que o Get deu ruim, né? O que ele está falando? Not implemented, etc. Ah, verdade, né? A gente nem implementou. A gente só distribuiu o teste. Então, agora vamos lá implementar. A gente vai lá no nosso DBRepository. Por um minuto, eu achei que já ia ficar verdinho. Mas, na verdade, temos que implementar. Sem implementar, não tem como. Então, vou vir aqui nesse cara. E, na verdade, aqui... É um cara que a gente pode até já mandar aqui. A própria Lambda, né? Que vai ser o seguinte. Vai ser o nosso Videos. Videos. .first E, aí, aqui... É, na verdade, o que a gente está fazendo, né? A gente já está lançando o exception direto aqui. Então, o que a gente fará?

**[06:22]** Vai ser o seguinte. Aqui a gente vai ser var. Video. Igual a Videos.first.for.the.full. Aonde? Tá certo. VideoId. Igual a Id. E, aí, a gente tem o... NotFoundException. Que a gente tem o throwIfNull. E, aí, a gente passa o vídeo. Eu acho que o nome da entidade, né? ExceptionMessage. Deixa eu só confirmar como que a gente estava lançando essa exception lá no outro. Vamos ver aqui no Gemma. Lá no Get. Ok. Aqui a gente usou as noTracking, mas nesse nosso caso a gente não vai usar.

**[07:08]** Por causa daquele caso que a gente passou, né? Ele precisa trackear e esse agregado é muito complexo. Então, a gente precisa trackear para ele entender certinho como lidar. Aí, a gente vai só lançar esse cara igual aqui. Vamos voltar. E, aqui, vai ser, na verdade, o nosso vídeo, né? Vídeo. Id. NotFound. E, aí, passando daqui, a gente dá um return. Vídeo. Ah, esse carinha aqui também é FirstOrderToAgent. E, aqui, provavelmente ele está reclamando porque pode ser nu, né? Só que como a gente fez aqui o throwIfNull é porque o visual não consegue entender. A gente vem aqui e já fala. Opa, aqui eu tenho certeza que não vai ser nu, né? E, belezinha.

**[07:54]** Bom, agora, então, o Get está implementado. Vamos ver se esse carinha vai funcionar. E, aí, depois a gente parte para implementar com os relacionamentos e, depois, também com as entidades, né? No caso, com as entidades não precisa fazer muita coisa. Mas, perfeito. Passou, então, o nosso Get simples. Está ok. O nosso teste do Get simples está ok. E, na próxima aula, a gente parte, então, para fazer o Get com os relacionamentos. Belezinha? Obrigadão por estar comigo mais uma aula e até a próxima. Valeu!

---

← [Ajuste na configuração de mapeamento](../m17-videos-repository/f336-m17-a19-ajuste-na-configuracao-de-mapeamento.md) · [Implementando o throw de Exception ao não encontrar o video](../m17-videos-repository/f336-m17-a21-implementando-o-throw-de-exception-ao-nao.md) →
