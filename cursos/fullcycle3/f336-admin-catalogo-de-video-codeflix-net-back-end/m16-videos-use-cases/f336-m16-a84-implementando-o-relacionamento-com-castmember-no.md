---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 84
titulo: "Implementando o relacionamento com CastMember no UpdateVideo"
duracao: "08:34"
status: transcrita
conteudo_id: 10155
video_id: "f2f4d256-29e3-4920-96b6-0978d56a3b6d"
temas: []
---

# Implementando o relacionamento com CastMember no UpdateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o caso de id de categoria inválido](../m16-videos-use-cases/f336-m16-a83-testando-o-caso-de-id-de-categoria-invalido.md) · [Testando o caso do id de castmember inválido](../m16-videos-use-cases/f336-m16-a85-testando-o-caso-do-id-de-castmember-invalido.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar prosseguimento, né, pro nosso último relacionamento aí, fazer o teste e depois fazer a representação no update, que vai ser o relacionamento com o cache members. Mas, nessa aula aqui, a gente vai fazer o teste, né, vai focar no teste ali do relacionamento, ok? Eu vou lá no nosso teste do relacionamento com categorias, que a gente fez agora há pouco. Ah, throw in, throw in... with category IDs, ok. Vou pegar esse cara aqui como base, né, update videos with general IDs, e update videos with category IDs. Então, vou pegar esse cara como base, dar um ctrl-c, dar um ctrl-v nele, e vamos lá então, update videos with... agora vai ser cache member, cache member IDs, beleza.

**[00:52]** Ok, vamos lá, né, a gente vai gerar aqui um exemplo vídeo, exemplo IDs, vou gerar cinco, belezinha, né. Vai no input aqui, a gente vai passar cache members IDs, cache members IDs, cache members IDs, ok. E aqui também, a gente já vai preparar para receber o cache members IDs. Cache members, cache member IDs, né, cache member IDs, que a gente testou. E aqui a gente já passa ele também, que vai ser uma lista de IDs. Aqui a gente passa ele também, beleza.

**[01:40]** A gente volta aqui nesse cara, então, cache members IDs, e aí passa ele no exemplo IDs, ok. Setup do repositório segue o mesmo. Category aqui já não é category não, é o setup do nosso cache members repositório, que a gente não tem, mas a gente vai colocar ali agora. Vamos lá, criar esse repositório aqui. O vídeo já é uma categoria, e agora o cache member. Cache member repository, cache member repository, ok. E aí aqui a gente faz a mesma coisa. Cache member repository, cache member repository, beleza.

**[02:30]** Aqui embaixo a gente vai já criar esse repositório. Cache member repository, vai ser igual a new. Nosso use case aqui, agora ali vai receber a categoria e cache member repository.objects também. Perfeito, vamos voltar lá no nosso teste. No update vídeo o cache member IDs. Beleza, então nosso repositório, a gente fez o setup, ok. A gente verificou se está realmente escrevendo a quantidade de senha que passou. A gente vai chamar lá o handle. Aqui a gente já pode até mudar esse cara, atravar. Porque agora a gente já sabe o que ele vai ser.

**[03:15]** E ok, uma vez que executou, a gente vai esperar que aqui na verdade sejam cache members. Aqui também a gente espera que sejam cache members. Belezinha. Aqui embaixo a gente espera que esse cara aqui também seja cache members. Bom, então ok, vamos ver aqui se ele vai passar. Na verdade não vai nem rodar. Porque está quebrando, conforme quebrou da outra vez. Bom, como essa aula ficou até relativamente bem rapidinha, a gente segue então e já fecha também toda a implementação desse cara.

**[04:02]** É o update cache members, então vamos lá. Não rodou por quê? Porque o update vídeo aqui não recebe um cache member. Vamos mudar isso agora. E agora ele vai ter um cache member também. E cache member repository vai ser o cache member. Cache member repository. Ok, e aí aqui a gente vai receber esse cara também. E cache member repository vai ser o cache member repository. Belezinha. E aqui também a gente vai trazer esse cara. Vamos ver se ele vai ser espertinho. Foi espertinho. Boa. Então perfeito, um dos problemas a gente resolveu. O outro problema é o nosso input que não recebe.

**[04:49]** Mais uma lista de guides ali. E a gente vai mudar isso agora. Vou vir aqui. Duplicar esse carinha. E esse cara vai receber também. Cache members. Ids. Ok. Então agora é para não ter mais erro. É para a gente rodar o teste. É para ele rodar, porém não passar ainda. Vamos lá. E aí, não passou? Aqui ele vai estar falando o que esperava. Que o cache members... Na verdade, que as categorias retornadas batessem. Na verdade, categorias não. É, na verdade, que os cache members batessem. Mas eu deixei categoria ali, acabei vacilando no nome.

**[05:35]** Mas que os cache members batessem. Mas eu deixei categoria ali, acabei vacilando no nome. Mas que os cache members batessem. Mas eu deixei categoria ali, acabei vacilando no nome. Mas que os cache members batessem. E aí, na input, ok.

**[06:45]** Constellation token, ok. E aí, persistence, aqui em vez de categorizar o nosso cache member. A gente vai buscar os IDs dos cache members. E aqui novamente, input cache members. Platform, aqui também, cache members IDs, ok. Persistence ID, até aqui tudo bate. E aí, aqui eu pego o ID. É, em tese é isso. Vamos ver aqui em cima. Validate members, ok. E aí, aqui a gente cria mais um para o cache members.

**[07:33]** Vai ser o cache members. O input cache members, beleza. Validate cache members, ok. Remove all cache members. Ok, e aqui, cache members IDs, o lixo. E aí, a gente dá um add cache member. Add cache member. Bom, em tese é isso. Vamos ver aqui se vai rodar, se vai passar, se vai executar bonitinho. E vamos ver. E beleza, passando. Então, bom, fechou. Nessa aula aí a gente já implementou, né, já fez o teste e implementou também aquele relacionamento com o cache member. Na próxima aula a gente só faz aquele teste ali para verificar também a questão do ID inválido.

**[08:21]** Fechando aquele teste, a gente fecha a parte de relacionamento aí do nosso update também, beleza. Muito obrigado pessoal por estar comigo mais uma aula e até a próxima. Valeu, abração.

---

← [Testando o caso de id de categoria inválido](../m16-videos-use-cases/f336-m16-a83-testando-o-caso-de-id-de-categoria-invalido.md) · [Testando o caso do id de castmember inválido](../m16-videos-use-cases/f336-m16-a85-testando-o-caso-do-id-de-castmember-invalido.md) →
