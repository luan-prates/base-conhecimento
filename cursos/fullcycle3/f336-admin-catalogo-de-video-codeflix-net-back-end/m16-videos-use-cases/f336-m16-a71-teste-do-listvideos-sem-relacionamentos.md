---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 71
titulo: "Teste do ListVideos sem relacionamentos"
duracao: "08:19"
status: transcrita
conteudo_id: 10128
video_id: "6354dcbf-e077-4f1a-a113-4652a1ea8d0a"
temas: []
---

# Teste do ListVideos sem relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementar retorno do nome dos gêneros no ListVideos](../m16-videos-use-cases/f336-m16-a70-implementar-retorno-do-nome-dos-generos-no.md) · [Setup dos testes do UpdateVideo](../m16-videos-use-cases/f336-m16-a72-setup-dos-testes-do-updatevideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E, bom, nessa aula aqui a gente vai fazer a nossa última, na verdade, nosso último teste aí, né, do nosso user case de listagem de vídeos. Que é o teste que, se eu não passar, né, se o vídeo ali que eu trouxe, na verdade, a listagem de vídeos que eu trouxer não tiver nenhuma relação com nenhuma categoria ou nenhum gênero, eu não preciso executar nada, né, nos repositórios de categoria ou de gênero, né, porque eu vou verificar ali que não tem nenhuma ID de relação, nem preciso chamar. Vou fazer esse teste apenas para garantir, né, que não vai acabar ficando vazio ou qualquer coisa do gênero. Então, aqui, a gente tem o withRelations, né, e aí eu vou fazer um segundo teste que vai ser o seguinte. Esse teste aqui vai ser o listVideos withoutRelations, withoutRelations.

**[00:53]** WithoutRelations doesn't call other repositories. Não chama outros repositórios, né, não usa, não chama. Ok, belezinha. Então, agora aqui, a gente vai novamente criar, né, create, exampleVideosList, só que vamos ter esse carinha aqui, vai ser somente vídeos, exampleVideos, só que aí a gente já não cria exampleVideosList withoutRelations, ok? Vamos lá, então, nele.

**[01:40]** Vou dar aqui para um S12, né? Na verdade, a gente não tem ele, então vou dar aqui um GenerateMethod. Ok, vamos lá nele. Não existe ainda, né, beleza. A gente tem aqui o nosso createExampleVideosList withRelations, e temos o nosso createExampleVideosList, mas aqui ele acaba criando um com relations também, né. Então, esse withoutRelations a gente vai fazer só o seguinte. Ele vai ser um carinha público, que a gente vai chamar de fora. Ele vai retornar uma lista de vídeos, né. DomainEntity.videos, beleza. CreateExampleVideosList withoutRelations, ok, até aqui.

**[02:29]** Esse cara, eu vou usar o range ali, né, o range na verdade. Range. Pode, deixa eu só confirmar aqui como é mesmo que a gente fez o outro. Esse cara aqui, na verdade vai ser exatamente igual. Enumerable.range, né. Enumerable.range, ok, um, random, charNext. Ok, vou gerar aqui de 2 a 10 itens, né. Selecionar, aí tem o getValue de vídeo. A gente tem o getValue de vídeo, e esse getValue de vídeo ele não traz os relacionamentos, né. Se a gente vir aqui, ele só traz ali as informações básicas que a gente precisa mesmo, né. E dou um toList nele, belezinha. Esse cara aqui. E esse carinha, como ele é um carinha público, eu vou passar ele até cima, né.

**[03:16]** A gente está aqui todo mundo privado, privado. Ele vem público, público. Então, eu vou passar ele para cá. Belezinha. Aqui a gente quer uma linha só. Também. CreateExampleVideosListWithoutRelations. Perfeito, é isso que eu preciso. Então, show. Agora a gente volta lá no nosso teste. Nosso ListVideosTeste. Esse cara aqui. Então aqui, CreateExampleVideosListWithoutRelations. Beleza, vai criar sem relacionamentos. Então, não precisa mais desses caras aqui. Nosso input. Ok, tudo certinho. CategoryRepositor não precisa mais. Fazer o setup dele. VideoRepositor. SetupMock, beleza, para trazer ali o nosso nosso cara.

**[04:02]** E aí aqui eu vou chamar o ExampleVideos. Aqui também. ExampleVideos. Ok. Page. InputPage, PerPage, Total. Vai ser o ExampleVideos também. ExampleVideos. ExampleVideos também. Mas aqui, ok. Até verifico que é a página. Belezinha. Melhor que ele traz o ExampleVideos.

**[04:48]** Verifico o ID e o Title. Mas já é o suficiente para a gente. Porque a gente já está testando tudo ali nos outros. Na verdade aqui, beleza. O que eu quero? Aqui no OutputCategories. Eu quero só confirmar pontos. Should. HaveCount. Como não tem relacionamento, tem que ter zero aqui. Mesma coisa para o Genre. E mesma coisa para o CacheMember. Tchá, tchá, tchá. Genres. E CacheMembers. CacheMembers. E aí eu quero garantir também que o nosso VideoRepository, beleza.

**[05:36]** Nosso CategoryRepository. Quero garantir que ele não foi chamado. Então, Verify. O que eu vou verificar aqui nesse caso? Vou verificar se o nosso Find. Na verdade o nosso Get. ListByIDs. GetListByIDs. Com qualquer item. It.isAny. Qualquer. Com qualquer lista de List. Lista de Guides ali. E qualquer CancellationToken. Qualquer CancellationToken. Só quebrar aqui certinho.

**[06:22]** Verify. Descala. Beleza. Qualquer CancellationToken. Quero garantir que ele não foi chamado. Então, Times.Never. Beleza. Aqui deu certinho. E aí fazer a mesma coisa nesse último carinha aqui. Que é a mesma coisa. A gente vai só verificar se ele nunca foi chamado. Aqui. GeneralRepository.Verify. A gente verifica se ele nunca foi chamado com esse GetListByIDs. Se nunca foi chamado.

**[07:08]** Bom, CategoryRepository. GeneralRepository. Enfim, é isso que a gente precisa verificar. A gente tem aqui. O... A gente criou ali a nossa listagem. Executou. E, internamente, é pra ele não trazer nenhum item aqui e não executar nenhum desses caras. Vamos ver se é isso mesmo que está acontecendo. Vamos aqui no nosso teste. Vai ter um novo teste ali. E vamos rodar todos aqui. E boa. Isso aí. Certinho. Realmente. ListReturnsEmpty aqui. And that is no video. Está retornado. List sem relacionamento com os outros repositórios não está usando.

**[07:56]** Com relacionamento está chamando bonitinho. E o ListVideosDefault ali que a gente colocou também está belezinha. Então, fechou. Tudo certinho aqui. Acho que aí a gente fecha o nosso ListVideos então. E o nosso último use case da parte ali da agregação de vídeos é o nosso update que é o que a gente vai começar na próxima aula ali. Beleza? Muito obrigado por deixar comigo mais uma aula e até a próxima. Abração. Valeu.

---

← [Implementar retorno do nome dos gêneros no ListVideos](../m16-videos-use-cases/f336-m16-a70-implementar-retorno-do-nome-dos-generos-no.md) · [Setup dos testes do UpdateVideo](../m16-videos-use-cases/f336-m16-a72-setup-dos-testes-do-updatevideo.md) →
