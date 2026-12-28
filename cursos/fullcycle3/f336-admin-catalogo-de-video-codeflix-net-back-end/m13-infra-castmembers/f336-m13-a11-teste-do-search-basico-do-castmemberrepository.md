---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 11
titulo: "Teste do search básico do CastMemberRepository"
duracao: "08:02"
status: transcrita
conteudo_id: 8958
video_id: "bfc2e52f-0b6e-4341-9e76-ccdee1273f2d"
temas: []
---

# Teste do search básico do CastMemberRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Implementando o Update](../m13-infra-castmembers/f336-m13-a10-implementando-o-update.md) · [Implementando o Search básico do CastMemberRepository](../m13-infra-castmembers/f336-m13-a12-implementando-o-search-basico-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai partir para as questões de distalhe, a gente vai usar o Cache Firmware Repository para distalhe e busca. Então, eu vou criar aqui um novo método aqui. Na verdade, esse método eu vou criar até a parte aqui, eu não vou me basear no que já existia, não. Vou criar aqui um Fetch, na verdade, deixa eu tirar esse carinha daqui por enquanto. Vou criar aqui também o Trait. Opa, parece que ele já soube ali, belezinha, exatamente isso mesmo que a gente precisa. É o infra ponto dele mesmo, perfeito. E aqui, ele até trouxe um GetAll aí, o nosso grande Copilot aí, mas, na verdade, eu vou arrancar tudo isso aqui, porque não está muito certo, não.

**[00:46]** E aqui vai ter, na verdade, um List. Vai ser um simples mesmo, um List. Na verdade, vai ser Search, vai ser o primeiro Search, bem simples, não. Search. E aqui, Search, ok? E bom, então aí o que a gente vai fazer? A gente vai criar uma lista e, bom, vou até tirar esse carinha aqui para não desaparecer a gente, porque ele está sugerindo algumas questões aí. A gente vai criar uma lista e vai dar um Search, e vai verificar se o QReturn é realmente a lista que a gente criou, aqueles itens que a gente criou. Então, vamos lá. Primeiramente, eu vou criar a lista, né, var exampleList, que vai ser igual a nossa fixture aqui, fixture GetCastMembersList, e aí eu vou criar com 10 itens mesmo.

**[01:38]** Segundo ponto aqui, não preciso pegar um item, porque agora eu vou fazer uma listagem, né, eu quero que traga a listagem inteira. Então, eu vou salvar esses carinhas do nosso repositório. Então, eu vou criar aqui o nosso, na verdade, um dbContext, var dbContext, que vai ser, na verdade, o Arrange, Arrange dbContext, que vai ser igual a nosso fixture CreateDbContext, ok. Bom, feito isso, a gente vai adicionar a nossa lista aqui, a nossa exemploList mesmo, AddItem nesse caso, beleza. E bom, agora então, a gente realmente vai dar o SaveChange aqui, que salvou ali as nossas alterações, então pronto, a gente tem uma lista ali. E agora eu vou precisar de um repositório, var CastMembersRepository, que vai ser igual a um novo, né, Repository, CastMembers, e aqui eu posso criar direto aqui um dbContext, porque ele só vai ser usado no repositório para leitura mesmo, então tá tranquilo, ok.

**[02:41]** Então, agora eu vou fazer aqui, né, o SearchResult, ele até conseguiu completar bonitinho aqui, né. Nosso SearchResult vai ser igual, né, ao nosso CastMembersRepository, e eu mando um Search. Só que aí para eu mandar um Search aqui, eu preciso de um SearchInput, né, NewSearchInput aqui, opa, NewSearchInput, só ver se aqui tá certo, isso eu acho que tem que só importar. E o SearchInput eu não lembro se é obrigatório eu passar os parênteses dele, mas o segundo aqui vai ser um CancellationToken, então CancellationToken.none. Vamos só ver aqui o SearchInput, é, realmente eu preciso passar a página, né, a quantidade por página, todos os itens obrigatórios, então ok, né.

**[03:29]** A página vai ser a primeira página, na sequência a quantidade por página, se eu gerei com 10, eu vou colocar 20, só para gerar um pouco a mais aí, né. Ah, eu não quero buscar por nenhum item, né, também não quero falar a ordem, se é ascendente ou decrescente, e o nosso terceiro aqui é o, deixa eu só ver lá no SearchInput, que é o último, terceiro, não, na verdade o último, é o SearchOrder, então eu vou colocar um SearchOrder qualquer aqui, SearchOrder.s, né, mas por enquanto a gente nem precisa buscar muito bem, verificar certinho esses itens aqui. Bom, beleza, então, estou aqui, eu tenho aqui o nosso SearchInput, CancellationToken, fiz o search, aí vai entrar no SearchResult, e aí eu preciso verificar, né, esse SearchResult, não pode ser nulo, né, também o nosso SearchResult, ele tem que ter 10 itens, que é exatamente o que eu coloquei aqui, né, eu criei um CacheMembers com 10 itens, né, nosso SearchResult, opa, nosso SearchResult, ponto.

**[04:42]** O Rampage, Rampage, tem que ser a página 1, que eu solicitei a página 1, total per page tem que ser 20, que eu solicitei 20, né, na verdade o total tem que ser 10, e o total por página, que é o nosso per page, per page, tem que ser 20, que eu solicitei 20. Ok, então, isso aqui batendo até aqui, né, vai estar tudo certo, eu preciso apenas, né, passar nos itens que ele me retornou para ver se são aqueles itens mesmo que estão, né, que eu gravei, que eu acabei gravando ali. Então, vamos lá, eu vou fazer aqui um, na verdade primeiro eu vou verificar se os itens bateram, né, esse aqui, itens, should have count, está certo, e o total aqui, esses dois carinhas aqui, são o mesmo número, mas tem que realmente testar eles.

**[05:35]** E agora, então, eu vou passar em cada item, então, SearchResult, ponto, itens, itens, ponto, eu não tenho um for each aqui, né, vou ter que dar um to list primeiro, to list, aí ponto, for each, opa, for each, ok, e aí para cada item que eu passar, né, que vai ser o nosso SearchResultItem, na verdade eu posso chamar de ResultItem, ResultItem, eu preciso, né, verificar se ele bate realmente com o item que eu tinha lá. Então, o que eu vou fazer primeiro, eu vou pegar o item de exemplo, né, vai ser igual aos nossos itens aqui que a gente tem, o exemplo list, ponto find, onde o ID bate com o ResultID, né, beleza, vou pegar esse item, uma vez que eu conheci, eu tenho que verificar se ele não é nulo, beleza, verificando, tendo certeza que ele não é nulo, aí eu vou testar, na verdade, o nosso ResultItem, eu pego o ResultItem, ponto, tem que bater, deixa eu só pegar aqui, eu tenho que fazer o name, por exemplo, né, tem que ser choose equal, né, exemplo.name, também o type tem que bater, type should be, né, exemplo.type.

**[07:08]** E bom, esses dois itens aqui já, bom, se bater o ID e bater esses dois carinhas, a gente já sabe que está tudo certo, né, é que eu posso falar aqui a certeza, né, que esse cara não é nulo, e belezinha, então aí, só ficar o último, o nosso primeiro teste de listagem, né, eu venho aqui no Explorer, venho aqui e rodo esse cara, bom, ele vai dar erro de not found, oh, perdão, not found, né, vai dar erro de not implemented exception, né, e é isso que a gente espera mesmo, vamos ver. E belezinha, conforme a gente esperava, né, not implemented exception, claro, não entrou ainda a listagem. Então, na próxima aula, a gente parte ali, né, pra implementação dessa listagem, a listagem, depois a gente vai partindo pra questão de paginação, questão de busca pessoal, questão de ordenação, e a gente vai item a item, né, progredindo aí pra fechar a busca, beleza?

**[07:57]** Bom, muito obrigado por estar comigo nessa aula e até a próxima, hein, abração, valeu!

---

← [Implementando o Update](../m13-infra-castmembers/f336-m13-a10-implementando-o-update.md) · [Implementando o Search básico do CastMemberRepository](../m13-infra-castmembers/f336-m13-a12-implementando-o-search-basico-do.md) →
