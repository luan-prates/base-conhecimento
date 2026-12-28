---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 14
titulo: "Teste com paginação"
duracao: "05:02"
status: transcrita
conteudo_id: 8961
video_id: "8e7cfd08-04bb-40f7-ab97-261ca53849ae"
temas: []
---

# Teste com paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste de listagem vazia](../m13-infra-castmembers/f336-m13-a13-teste-de-listagem-vazia.md) · [Implementando a paginação](../m13-infra-castmembers/f336-m13-a15-implementando-a-paginacao.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, nessa aula aqui, bom, começando aqui, só ajeitar aqui que eu coloquei apt, né? Na verdade é empty. Então, coloquei esse cara, colar aqui também. E agora a gente vai iniciar, né, também a questão da listagem compaginação. Eu vou vir aqui, colar esse cara, né? E aqui vai ser search with pagination, né, search with pagination, search with pagination. E esse cara aqui, a gente vai pegar uma base lá no nosso, nos nossos repositórios de categoria, por exemplo, né? A gente já fez ali algumas buscas compaginação, search, update.

**[00:48]** Ah, acho que eu peguei o repositório, né? Não peguei o teste. Deixar eu errar aqui embaixo. Na verdade, repositórios, categoria, repositório, categoria, repositório, teste. Isso, agora eu peguei o teste. Então, aqui, search order, search empty when persistence is empty, search with pagination total, search with return paginated. Esse cara aqui. Pra gente copiar esse carinha aqui, que ele já traz pra gente, né, os valores aí, a quantidade pra gerar, a página, o per página, a quantidade de itens esperados ali embaixo, ok? Então, vou dar um CTRL sem esse cara. E, bom, a gente não precisa sempre ficar testando aqui, né, o retorno que está batendo, mas é legal, a gente vai manter.

**[01:38]** Mas é que também eu poderia não testar, testar só uma vez o retorno e depois não testar os outros, né? Mas, de qualquer forma, também, né, vai acabar aqui, pelo menos, na ordenada que eu vou acabar precisando testar. Mas, bom, bora lá, então. Cache member repository test. Esse carinha aqui, né, eu criei aqui, pagination. Então, eu disse que esse cara vai acabar tendo que ser um theory, né, onde eu vou ter aqui alguns inlines, inline data, né, esses caras aqui, inline data, beleza. E aqui eu vou receber, né, alguns parâmetros aí, que vão ser esses carinhas aqui. Ok, então, search with pagination, ok. E aqui eu falo que esse cara, na verdade, ele vai ser um theory. Theory, agora, beleza.

**[02:24]** E aqui tem aqui um comando que eu não usei, né, mas a quantidade para gerar. A quantidade para ser gerada eu coloco aqui, que vai ser a quantidade que eu vou gerar. A página eu coloco aqui no meu input, né, no meu input aqui, page, eu coloco. A quantidade por página eu vou passar no meu input também, aqui no meu input, quantidade por página. E a quantidade de itens, né, que eu espero receber aqui. Então, vai ser, eu espero que o itens should have count aqui. E também o total, é, o total sempre vai bater com a quantidade gerada, né, com the range to generate aqui. O total sempre vai bater com a quantidade gerada. O per page também tem que bater com o per page. Per page, opa. Per page, e aqui tem que bater com o page.

**[03:12]** Ok. Só mudar o nome desse carinha aqui, né, quantity, categories, né, não é mais categories, né, somente quantity. Aí, o Ctrl-R-E, que vai aparecer nessa tela, como eu estou com o ReSharper aqui, acaba aparecendo na tela do ReSharper, mas pra você vai aparecer no próprio Visual Studio, ou se você estiver com o ReSharper, vai aparecer nessa tela também. Quantity to generate apenas, ok? Beleza. E em tese, que é pra ele paginar, igual a gente espera aqui. Então, eu venho aqui, executo esse teste, né, tem um search returns empty aqui, que eu acho que a gente havia testado, mas, bom, bora testar novamente só pra garantir. Beleza, né. E o nosso teste agora, ah, na verdade é porque eu mudei o nome, né, por isso que ele apareceu de novo. Mas vamos testar agora a questão da paginação, se está acontecendo conforme a gente espera, né.

**[04:01]** Opa, deu vários errinhos, né. Expected search result items to contain 5 items but found 10. Mas ele encontrou 10, né, era esperado que ele tivesse 5. Bom, vamos ver aí o que que houve, né. Então, onde foi esse erro aqui, esse problema? Vamos dar dois cliques. Ok, a quantidade a ser gerada é 10, né, ok. E aqui eu esperava que ele retornasse 5, expected count items, eu esperava que ele retornasse 5, né. Eu direi 10, é porque o per page está com 5, então eu esperava que viesse 5 itens, né. Então, o per page realmente pegou aqui certinho o per page. É, na verdade, olha eu viajando aqui, né. Realmente, realmente, ele está dando erro aqui, porque todos estão retornando o mesmo tanto, né, porque eu não implementei paginação nenhuma ainda.

**[04:50]** Então, de fato, né, ele vai dar erro. Na próxima aula a gente parte para implementar essa paginação aí lá no repositório, beleza? Bom, muito obrigado por estar comigo na aula e até a próxima, hein. Abração, valeu.

---

← [Teste de listagem vazia](../m13-infra-castmembers/f336-m13-a13-teste-de-listagem-vazia.md) · [Implementando a paginação](../m13-infra-castmembers/f336-m13-a15-implementando-a-paginacao.md) →
