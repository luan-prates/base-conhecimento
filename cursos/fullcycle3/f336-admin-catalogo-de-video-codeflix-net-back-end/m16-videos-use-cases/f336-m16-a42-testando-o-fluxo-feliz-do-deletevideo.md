---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 42
titulo: "Testando o fluxo feliz do DeleteVideo"
duracao: "09:08"
status: transcrita
conteudo_id: 9979
video_id: "c4e4f564-1dd3-405d-85ea-cf7ba0f36bf5"
temas: []
---

# Testando o fluxo feliz do DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Setup para os testes do use case DeleteVideo](../m16-videos-use-cases/f336-m16-a41-setup-para-os-testes-do-use-case-deletevideo.md) · [Implementando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a43-implementando-o-fluxo-feliz-do-deletevideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E nessa aula que a gente vai partir, então, pra tá criando o nosso primeiro teste do Elite Vídeo. Ok? Então vamos lá. Nosso primeiro teste aqui. Ainda tá reclamando aqui, poxa, não existe o Elite Vídeo lá. O Elite Network Search não foi usado. E é o que a gente vai usar agora, então. A gente vai primeiro... Bom, a primeira coisa que poderíamos pensar ali no fluxo, né? Pensando que a gente não vai se preocupar com o storage. A primeira coisa que poderíamos ter que fazer é verificar se aquilo que ele vai deletar de fato existe. Uma vez que exista, chama o delete, deleta. Uma vez deletado, chama o commit, comita a transação. Esses são os passos que a gente espera. Então, o que que a gente vai precisar mocar nesse fluxo, né? O delete não retorna nada, o commit não retorna nada. Porém, a verificação se aquilo que ele existe tem que retornar o item. Então, a gente vai mocar esse caso, o retorno do item.

**[00:47]** Outra questão aí também que a gente vai precisar tá mocando também. Bom, na verdade, por hora, não tem, né? A gente vai precisar só do input ali do fixture. Beleza, então. Então, vamos lá. A gente vai primeiro criar um vídeo aleatório aqui, que é o que a gente vai retornar. Var vídeo, né? VídeoExample vai ser igual a... Aí a gente pega a nossa fixture ali. Create... Acho que é get, né? Get valid video. Então, vai criar um vídeo ali, um vídeo válido. Ok. Então, perfeito. Uma vez que eu peguei aqui esse vídeo, eu vou criar o input também. Então, eu vou vir aqui e fazer o var input igual a...

**[01:33]** new... fixture... Opa, na verdade, new fixture não, né? fixture.getValidInput. Bom, esse cara não existe de fato ainda. getValidInput. E ele vai receber o vídeoExample.id. Novamente, a gente vai precisar do id, né? Esse cara vai ter só o id do vídeo que ele quer gravar. Então, .id. Perfeito. É isso que a gente vai receber. Vamos gerar esse método aqui. Generate getValidInput. Ok, vamos lá nele. Gerou aqui nosso primeiro método. A gente sabe que esse cara, ele vai precisar do useCase aqui. UseCase. Na verdade, ele nem vai precisar. Ele vai ser um EliteVideoInput.

**[02:21]** Que ainda não existe, mas vai existir em breve. Aí a gente vai receber um id, que pode ser nulo. E por depois? Vai ser nulo. E aí a gente cria aqui, então, um... Ah, nem precisa, mas vamos lá. Vamos aqui e depois a gente faz. return new. E aí aqui nesse new, a gente faz o id. No caso, quando tem um id, a gente gera um random. grid. new grid. E gera esse cara. Ok? E aqui eu posso colocar uma expression, né? Perfeito. Só vai criar aqui um DeleteVideoInput. Ok? Ah, bom. Perfeito aqui. A gente já vai criar ele, então. Vamos voltar lá no nosso... Cadinha aqui. A gente já pegou o input, né? Criou o input com esse cara. A gente vai precisar mocar ali o retorno do vídeo.

**[03:08]** Então, vamos colocar aqui o nosso... RepositoryMod.setup. E aí, uma vez que eu vou receber, né? Vou só colocar o x aqui. O x vai ser o get. Quando eu receber o get... E aí vamos lá. Vamos pro get aqui. Quando eu receber o get, com quais parâmetros? Primeiro, it.is. Vamos colocar o get aqui. is. E aí, esse cara, ele vai ter que ser... O id vai ter que ser um id... Igual ao nosso... VideoExample.id. Ok? Perfeito? Segundo parâmetro vai ser o CancellationToken.

**[03:53]** Então, it.is. E aí, eu não preciso me preocupar, né? Pode ser qualquer CancellationToken. CancellationToken. Aqui eu puxo o it. Beleza. Qualquer CancellationToken. Não precisa dar vírgula aqui, né? Perfeito, então. Quando for um get, né? E receber o id do vídeo... E qualquer CancellationToken... Eu vou... Dar um return async aqui. Return async. E, de fato, retornar o nosso VideoExample. VideoExample. Ok? Perfeito. Vai retornar esse cara. Show. Então, a gente amucou o get. Pensando ali, depois ele vai chamar o delete. A gente não precisa amucar. Depois ele vai chamar o commit. A gente não precisa amucar.

**[04:38]** A gente só precisa garantir que ele chama todos esses caras, né? Então, perfeito aqui. A range está ok. Então, agora o useCase não é mais o deleteVideo, né? UseCase handle. E aí, eu vou receber o input. E um CancellationToken. Então, eu posso usar o CancellationToken.none. E aí, as nossas assertions aqui vai ser o seguinte. A verdade é que aqui eu não vou ter retorno, né? Esse cara é um cara que não precisa de retorno. A única assertão que eu vou precisar fazer é se ele chamou os métodos que eu espero que ele tenha chamado, né? E, no primeiro momento aqui, eu espero que ele tenha chamado catch, né? Então, eu já vou fazer o nosso RepositoryMock.verifyAll. Pra verificar se ele chamou aquilo que eu fiz no setup. Então, pronto. Ele já vai verificar.

**[05:23]** Outra coisa é verificar se ele chamou o delete. Então, RepositoryMock. Aí vai ser um VerifyNormal. Nesse VerifyNormal, eu vou colocar aqui o delete que eu espero. Delete. Espero que ele passe qualquer CancellationToken. Então, eu já vou colocar aqui catch. Na verdade, vamos fazer igual a gente fez ali. Vou colocar aqui. Catch.isN. Já poderia verificar se é o CancellationToken.none. Mas isso não vai fazer diferença pra gente, então. Qualquer CancellationToken que vier. CancellationToken. Opa. CancellationToken. Qualquer CancellationToken que vier. Aqui, eu preciso que ele passe o ID do item. Então, catch.is. Esse é um ID.

**[06:10]** Minto, né? Na verdade, ele vai passar, de fato, o vídeo aqui. Então, catch.is. Vídeo. Requesta que eu vou precisar do domain antes. Domain. Antes, né? Ele vai ver um vídeo aqui. Ah, o vídeo já existe. A gente já pode vir aqui e colocar ele aqui também. Tchá, tchá, tchá. Domain. Antes. E aí, a gente só muda aqui, que ao invés do case, ao invés da application. Na verdade, a gente vai pegar o domain. Domain. Antes. Vídeo. Domain. Antes, né? E, bom. Domain. Antes.

**[06:55]** Vídeo. Ok. É porque eu preciso passar aqui, né? Então, aqui o vídeo que vai me passar, eu preciso que ele seja vídeo.id. Na verdade, igual ao vídeo.example.id. Vídeo. Example.id. Então, isso aqui já me basta. Tem que passar com o mesmo vídeo, com a mesma ID, né? Perfeito. Vamos lá, então. E aí, eu vou verificar se ele chamou esse delete. E eu só preciso verificar se ele chamou isso, né? Times.example.one. Ah, times once, né? Times once. Uma vez. Ele tem que ter chamado apenas uma vez esse cara, né?

**[07:44]** Perfeito. E, bom. Na sequência, chama o repositório, né? Deu o get, deu o delete. Então, ele precisa chamar também o nosso conjunto.offwork.mock.verify. E aí, a mesma coisa, a gente vai verificar se ele chamou o commit, né? E aí, o commit, ele vai receber um it.isany qualquer cancellation token. Qualquer cancellation token aqui tá tranquilo. Bom, perfeito. A princípio, né? Nosso primeiro teste é isso que a gente precisa testar. Vou verificar se ele chamou o get, vou verificar se ele chamou o delete depois. E deleitou, de fato, aquele ID que o get returnou. E depois verifico se ele chamou o commit. Que é o que ele precisa fazer. Então, vem aqui no nosso teste explorer.

**[08:30]** E vamos salvar esse cara. Na verdade, não vai rodar, né? Falta bastante input e bastante coisa que não tem. Beleza. Deu o erro ali. Se a gente ver aqui, né? Tá reclamando que não existe delete vídeo, etc. Que é algo que a gente esperava. Então, na próxima aula, a gente parte pra, de fato, implementar esse carinha. Esse carinha aqui que é o primeiro. Sem nos preocupar com histórias de por hora. A gente vai focar em implementar o carinha que faz isso aqui, né? Que delete ali pra gente o vídeo da nossa persistência. Do nosso repositório, né? Da nossa, a gente acha, gaveta de agregados ali. Ok? Então, muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Setup para os testes do use case DeleteVideo](../m16-videos-use-cases/f336-m16-a41-setup-para-os-testes-do-use-case-deletevideo.md) · [Implementando o fluxo feliz do DeleteVideo](../m16-videos-use-cases/f336-m16-a43-implementando-o-fluxo-feliz-do-deletevideo.md) →
