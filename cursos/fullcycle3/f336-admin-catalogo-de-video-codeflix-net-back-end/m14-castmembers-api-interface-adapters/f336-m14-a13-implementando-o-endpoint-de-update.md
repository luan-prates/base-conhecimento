---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 13
titulo: "Implementando o endpoint de Update"
duracao: "11:54"
status: transcrita
conteudo_id: 9168
video_id: "1eb9799b-5b7a-43bd-a06c-e30d634ec105"
temas: []
---

# Implementando o endpoint de Update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Escrevendo o teste do endpoint de update](../m14-castmembers-api-interface-adapters/f336-m14-a12-escrevendo-o-teste-do-endpoint-de-update.md) · [Testando o NotFound do Update](../m14-castmembers-api-interface-adapters/f336-m14-a14-testando-o-notfound-do-update.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Beleza? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. E agora a gente vai partir, então, para escrever o nosso update, escrever o nosso endpoint de update no controller. Vamos lá, src, api, nossos controllers. A gente vai vir aqui no nosso GemsController, opa, perdão, CacheMembersController. Gems já foi. Então, beleza, até aqui tudo certo. Agora a gente vai fazer um update. Vou colocar o apreço aqui entre o delete e o get. Ok? Ele vai ser, então, HTTP PUT. HTTP PUT. Eu passo ali uma rota diferenciada para ele também, como ID. Então eu coloco aqui, ID, dois pontos, GID. Beleza. E, bom, também aqui, na verdade, agora pensando, tem um pequeno ponto lá no teste que ficou um pouco divergente, que a gente já vai corrigir. Beleza? Mas, ok, aqui eu vou receber um GID, né?

**[01:01]** Aí nesse GID aqui eu posso falar no producesResponseType. Eu já sei que ele vai me retornar o tipo, né, typeof, que vai ser o nosso API Response. E aqui dentro do GeneXus vai ser o nosso CacheMember, CacheMember, ModelOutput. ModelOutput. Beleza? CacheMemberModelOutput. Belezinha? E aqui eu também falo que quando o GeneXus for certo, quando ele atualizar, ele vai me retornar um StatusCode 200. StatusCode.Status200OK. Status200OK. Beleza. Certinho. E agora, então, vamos para o nosso método aqui, né? Ele vai ser um, vamos colocar aqui ele como um public mesmo.

**[01:59]** public task, opa, public task e actionResult, e actionResult, né? E vai ser o Update, Update. Ok. Boa. Nesse caso a gente vai ter três parâmetros, né? Da URL vai vir um ID, então fromRoute vai vir um ID, que vai um GID, e ID, né? A gente tem também o fromBody, que vai vir um payload, né? fromBody, que vai vir um payload aqui. Na verdade, vamos chamar aqui de Update. Na verdade, a gente pode chamar, então, de realmente Input, API Input, API Input. Beleza.

**[02:51]** Ah, é. Na verdade, ele vai ser um Update, UpdateCastMemberInput. Na verdade, não vai ser, mas por enquanto a gente deixa aqui. Vai ser um UpdateCastMemberInput, ok? Vai ser o Input, Input. E aqui, a gente vai colocar aqui um, também, né? O nosso CancellationToken. CancellationToken, que vai ser um CancellationToken. Cancellation. Opa, deixa eu ver se ficou CancellationToken aqui. Não. CancellationToken. Beleza. Vou quebrar aqui, né? Só pra ficar fácil da gente dar uma olhada melhor. Beleza. Tudo certo aqui. Bom, agora, então, a gente parte aí pra implementar esse cara, né? Eu vou, aqui, eu vou acabar precisando criar um novo Input. Mas, por enquanto, eu vou fazer o seguinte.

**[03:42]** Só pra gente ver pro teste, pelo menos pro teste passado, do jeito que a gente fez ali, eu vou fazer aqui o MediatorSend e, na verdade, eu vou mandar o Input, já. Input, ok? E aqui, eu já vou pegar o Output, então. Var Output vai ser igual ao Output, aqui, no Send. Na verdade, é uma do CancellationToken também, né? CancellationToken. Beleza. E aqui, eu dou o Return. Ok. New API Response. Aqui, o nosso CastMemberModelOutput. E aqui, o nosso Output. Out, opa, Output. Beleza. Aqui, o Await tá dando ruim.

**[04:33]** O que ele tá falando? AwaitExpressConnected. Ah, é. Na verdade, eu não falei que esse cara era assíncrono. Agora, sim. Assíncrono. Belezinha. Então, vamos rolar esse teste pra ver se ele vai passar. Vou rodar aqui, primeiro, o teste do Update. E aí, a gente vai fazer um pequeno Reflection, tanto no teste, quanto aqui, que passou batido. Beleza? Acabei fazendo ali, passei batido nele. Vamos lá. Provavelmente, se tudo deu certinho, vai passar o teste. Hum, acho que não. Acho que não, porque eu não passei o UID. Acho que ele vai quebrar, falando que faltou eu passar o UID com um 400. Um 400, eu acho. Um 400 falando que o UID não foi... É, ou não, né? Ou passou, de fato. Ah, ok. Passou. Ele realmente atualizou lá no banco. Então, belezinha.

**[05:22]** Engraçado, né? Ele simplesmente ignorou aqui o meu... O que precisava do ID, o UID, né? Mas, boa. Perfeito. Então, ele deu certinho. Só que eu acabei mandando aqui, no Input, o ID também. Se a gente voltar lá no nosso Update Cache Member, o ID que eu estou atualizando está aqui, né? E, na verdade, aqui não era para ter o ID, não. O ID deveria vir na rota. Ah, tá. Acabou aqui por isso que ele não deu erro. Porque está na rota também. Eu acabei passando na rota aqui também. Mas, então, na verdade, em vez de ser o Update Cache Member Input, vai ser o Update Cache Member Input API. Input API. E esse cara, ele não recebe o ID. Ele só recebe esse cara aqui. Beleza? E, bom, esse cara não existe. Então, teste quebrando, né?

**[06:07]** E aí a gente vai criar ele. E onde a gente vai criar ele? Para o nosso API, lembra que a gente tem os modules aqui? API Modules. Então, aí a gente tem o Update Category, API Input. Na verdade, API Input, né? Então, vamos mudar aqui. API Input. Beleza. Vou criar um Cache Member aqui também. Tchê, tchê, tchê. Add. Class. Ok. Nosso carinha aqui, ele vai ter o Name e o Type, né? Então, Drop. Primeiro vai ser o Name. Segundo, opa. Ah, na verdade, ele é String, né? String.

**[07:04]** Name. Ok. E o próximo é o Type. E aí, realmente, vai ser um Cache Member Type. Cache Member Type. Opa, na verdade, só Type aqui, né? Type. Belezinha. E eu crio um construtor para esse cara. No teu aí, o construtor vai ser com um control ponto, né? Lá no nome da classe.

**[07:50]** Mas aqui, como eu estou com o ReSharper, né? Aí eu preciso dar um Setorp aqui. Ele criou o construtor para mim. Setorp. Às vezes é Setorp, às vezes é Setorps. Ah, é verdade. Setorp é para privado, Setorp é para público. Ok. Então, String Name e o Type. Ok. É o que eu vou receber e é o que eu vou passar. Então, beleza. Certo. Já está aqui. Então, agora eu vou voltar lá para o meu User Case, para o meu Controller. Aqui, Cache Member Controllers. E aqui, na verdade, eu não vou receber um Update Cache Member Input. Eu vou receber um Update Cache Member API Input, que é o input da API. E uma vez que eu recebo o API Input, aqui eu vou ter que fazer um New. Opa, na verdade, aqui embaixo, né?

**[08:40]** New. E aí, esse cara, sim, eu vou receber o ID. Ah, ele não sabe aqui, né? Na verdade, New Update. Update Cache Member Input. Vou quebrar aqui, então, agora, para ficar um pouco melhor para a gente ver. Vamos lá. E aqui, a gente vai receber o quê? Vai receber o ID, e o ID veio da rota. Então, o ID é aquele ID que a gente tem ali, né? O Name é o input, ah, é isso da API. Na verdade, eu entendi o que ele não está colocando aqui, já. Vamos ver. Input.Name.Input.Type. Beleza.

**[09:34]** A gente só vem aqui, dá um CTRL R, para a gente mudar esse cara para o API Input. API Input. Beleza, API Input, né? API Input, ok. Cancelei esse, como o Tolkien está reclamando, porque faltou uma vírgula aqui. Beleza, agora pegou. Então, agora, sim, ele vai mandar aqui o Update Cache Member Input, ok? E vai receber o Update Cache Member API Input. Vamos ver aqui no nosso, ok. O nosso teste aqui também. Nosso teste está mandando o API Input, né? Vamos só confirmar.

**[10:22]** Update aqui embaixo. Ah, na verdade, estou no Get aqui, viajando. Vamos aqui no Update. API Input. Boa, vamos importar ele. Ok, acho que agora está tudo certo. Vamos ver se vai rodar bonitinho aí o nosso teste. Vamos lá. Vamos ver. E está aí.

**[11:10]** Belezinha, então. O Update rolando, né? O Update já voltou aqui, perfeito. Ok. Então, a gente já criou também o módulo da API, né? Porque, poxa, o que entra na API, no payload, não tem o ID. O ID vem na rota, então a gente não tem como usar. O que a gente usa no use case, né? Aquele Update Cache Member Input. Beleza. Bom. Agora, vamos ver aqui no nosso. Aquele Update Cache Member Input. Beleza. Bom. Em tese agora, então. O nosso teste está feito, né? O nosso Update está rolando aí. A gente já implementou ele também. Nas próximas aulas, a gente vai só ver os Corner Cases do Update e depois partir para a visitagem. Beleza. Bom, muito obrigado por estar comigo mais nesta aula. E até a próxima. Abração. Valeu.

---

← [Escrevendo o teste do endpoint de update](../m14-castmembers-api-interface-adapters/f336-m14-a12-escrevendo-o-teste-do-endpoint-de-update.md) · [Testando o NotFound do Update](../m14-castmembers-api-interface-adapters/f336-m14-a14-testando-o-notfound-do-update.md) →
