---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 30
titulo: "Teste do List com paginação"
duracao: "05:31"
status: transcrita
conteudo_id: 9030
video_id: "2b6f37f0-cd11-4a49-a88a-046846e81de6"
temas: []
---

# Teste do List com paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do List Vazio](../m13-infra-castmembers/f336-m13-a29-teste-do-list-vazio.md) · [Teste do List com busca textual](../m13-infra-castmembers/f336-m13-a31-teste-do-list-com-busca-textual.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula a gente vai dar prosseguimento aí, né, com os nossos testes aí do Least Cached Members. A gente fez na última aula, né, o Least Cached Member do Brasil. Apenas um pequeno errinho aqui, né. Esse carinha aqui ficou com Preserve Data True, na verdade é falso. Deixa eu só confirmar se esse aqui também está com falso. Ah, Cached Member, ok, DbContext, aí, está com falso. Na verdade eu nem preciso passar, né, se eu não passar ele já pega falso. Ok, é o que eu fiz aqui. Porque se você rodasse os dois testes juntos, acabaria dando erro, porque o primeiro gravaria itens, né, ali na memória, nossa, persistência. O segundo iria testar pra ver se voltava ao vazio e iria ter itens cadastrados, porque eu dei o True, né, e o True persiste, né, mantém a persistência do que estava antes.

**[00:50]** Agora sim, o Empty e o Simple Least. E a gente vai fazer aqui, né, um teste também com esses carinhas, que vai ser o teste do nosso, da nossa paginação, né, e aí a gente vai até recorrer aí um pouco do que a gente fez lá no nosso teste de integração do Jera, né, do Jera Repository, perdão, Jera não, Cached Member Repository. Vamos lá então nos nossos Integrations. Repository, ok. Aqui no Repository a gente tem o nosso Cached Member, Cached Member Repository, Test Fixer, não precisa ainda, vamos vir pra esse cara aqui. Beleza.

**[01:35]** Esse cara aqui está reclamando, Desmeta de View Automático de Call. Ok, até aqui, beleza. Vamos pular lá direto pro nosso Search with Pagination. Esse cara aqui. E aí a gente vai acabar, né, pegando aqui também os Online Datas. Também os nossos, os nossos parâmetros aqui. E aqui a gente também vai copiar um pouco desse cara aqui, mas a gente vai adaptar lá pro nosso List Cached Members, ok? Então aqui a gente vai ter um Text, né, Text, Display Name, Name of, Pagination, né, pode ser List with Pagination, não só Pagination mesmo, é a paginação que a gente vai testar, ok?

**[02:21]** Beleza, vamos criar aqui também como sempre um Trace desse cara. O Trace, vamos ver se ele acertou, Integration barra Application, List Cached Members, User Case. Opa, o compiler está atendendo aí, legal. Então, ok, Public Async, né, Public Async Task. E aí, Pagination, que é o que eu vou testar agora. Ok, ele está ligado aqui porque esse Pagination, The Async Modifier can only use methods that have a body. Ok, a gente vai ter um body aqui agora. Deixa eu só pegar esse cara aqui, por enquanto. Beleza.

**[03:08]** E aqui a gente pegou, né, pegou, ah, na verdade esse cara vai ser um Terry. Pagination, e aí eu posso mandar aqui, né, os parâmetros, então, os InlineDatas. Vou pegar aqui, InlineDatas, são esses caras. E aqui os parâmetros também, né, eu já mando aqui aqueles parâmetros que a gente trouxe. São esses. E ok. Até aqui. Vamos ver, então. InlineDatas, ok. E ok. Até aqui. Vamos ver, então. InlineData, 10, né, ok. Aqui a Pagination que a gente já está usando de exemplo, já, de sempre. Aqui a quantidade para gerar, Pagination, Providence, Expected, Quantity Items, né.

**[03:53]** Vamos lá. Quantity Generate, a gente coloca aqui no lugar desse carinha, para gerar aquele tanto ali. O Page, o que a gente faz? O nosso Page é lá no Input. No Input, o Page, eu venho aqui e falo Page. E aqui também eu falo Per Page. Per Page, ok. E o Expected Quantity Items. Expected Quantity Items. Eu vou colocar aqui no Items, Should Have Count, né. Expected Quantity Items aqui. O Total, o Total não muda. O Total sempre vai bater com o Quantity Generate. Então tem que bater sempre com o Quantity Generate. E aqui o Items. O Page, o Per Page, mantém.

**[04:38]** O Items passa verificando. Mas é isso, o que eu quero testar mesmo é a quantidade de itens que ele trouxe, né. E o Total que ele trouxe, se está batendo. Vamos ver. Em tese, né, já é para estar funcionando o nosso teste. Já é para estar passando. Deixa eu só puxar ele aqui. Esse cara aqui, né. Ele vai testar todas as paginações que a gente criou. Vamos ver se realmente vai passar. Vamos lá. E belezinha. Realmente a paginação está funcionando então. A paginação já está ok. Beleza. E bom, para não ficar muito difícil nessa aula.

**[05:23]** Na próxima aula a gente parte então ali para testar também a busca textual, ok. Então até a próxima aula. Obrigado por estar comigo e até a próxima. Valeu.

---

← [Teste do List Vazio](../m13-infra-castmembers/f336-m13-a29-teste-do-list-vazio.md) · [Teste do List com busca textual](../m13-infra-castmembers/f336-m13-a31-teste-do-list-com-busca-textual.md) →
