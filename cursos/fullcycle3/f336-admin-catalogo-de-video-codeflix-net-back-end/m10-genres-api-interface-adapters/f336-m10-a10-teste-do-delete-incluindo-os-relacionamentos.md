---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 10
titulo: "Teste do delete incluindo os relacionamentos"
duracao: "06:04"
status: transcrita
conteudo_id: 8693
video_id: "40d093ce-24b9-46de-a4e5-e3fb99d5de7a"
temas: []
---

# Teste do delete incluindo os relacionamentos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Erro ao não encontrar item a ser deletado](../m10-genres-api-interface-adapters/f336-m10-a09-erro-ao-nao-encontrar-item-a-ser-deletado.md) · [Teste do endpoint de create](../m10-genres-api-interface-adapters/f336-m10-a11-teste-do-endpoint-de-create.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos a mais uma aula. Nesta aula a gente vai dar prosseguimento aos testes do nosso endpoint do delete. E bom, a gente fez o delete, o we're not found, também deu um erro aqui. A gente vai copiar esse cara aqui, porque agora a gente vai testar o delete também com os relacionamentos. Ok? Então eu vou fazer um novo teste. Bom, eu poderia fazer um teste só já testando relacionamento? Poderia. Porém, se eu fizer um teste só, às vezes eu não vou saber o que foi o problema no relacionamento ou o que foi o problema no delete. Tendo os dois testes, se o primeiro teste passou e o segundo deu erro, eu sei que é um problema nos relacionamentos. Então é melhor, eu gosto de ter esses dois testes assim, um pouquinho separados, para eu conseguir ver certinho o problema, fazer o troubleshooting mais preciso, referente a qual teste quebrou.

**[00:47]** Ok? Então aqui eu vou pôr delete general, with relations, ok? Beleza, então esse cara aqui, a gente vai acabar fazendo igual ali no get, a gente fez para fazer o get do... quando tinha relacionamento, né? Vamos aqui no get de with relations, ok? A gente vai copiar essa parte aqui, que a gente vai trabalhar exatamente igual até aqui. Vamos cadastrar um cara aí com vários relacionamentos e tudo mais. Beleza? Então eu venho nesse cara aqui, que é o nosso... opa, na verdade é aqui, the journey, né? With relations, e aqui eu também preciso copiar esse with relations, né? A gente já vai fazer isso, vou passar aqui toda essa parte do nosso arrange, eu vou colocar aqui. Vou só mudar aqui esse cara para delete general with relations, esse carinha eu mudei.

**[01:36]** Isto vem lá para cá no 404. Belezinha? Ah, esse general aqui, categories, contains, acho que é porque eu preciso do link, né? Vamos lá, link, beleza. Ok. Boa, então vamos aqui para esse outro também, importar, belezinha, importados ambos. Então o que é que eu faço aqui, né? Eu vou passar aquele mesmo caso que a gente fez nos outros testes, né? Eu vou fazer um randômico e passar inserindo relacionamentos com todos e depois salvo na nossa persistência os relacionamentos de todos, ok? E aqui eu mando um delete lá para um general específico e ao final eu vou verificar se ele não existe mais. Ok, ele não existe mais, é o que a gente já espera, é o que a gente já testou e deu certo. Porém, além dele não existir, eu também vou fazer um outro carinha, que vai ser esse carinha aqui.

**[02:26]** Vai ser um list, esse list vai ter o general categories, que é o módulo que a gente tem, né? E esse aqui vai ser o relations, né? Relations, e aqui no meu fixer persistence eu já tenho um getById e eu vou pôr um getRelations, eu vou até colocar aqui, na verdade um getGeneralsCategoriesRelationsById, ByGeneralId, e aí eu passo o general e ele vai me retornar uma lista das relações.

**[03:14]** E eu preciso que essa lista de relações seja vazia, então vai ser relations.should.haveCounts, haveCounts, zero, tem que estar vazio, então tem que estar com o count ali, o total que ele tem, zero. Esse carinha aqui não existe, mas eu posso dar aqui o botão direito, generate, e vamos gerar ele então. Agora ele passa a existir, vamos lá nele, nós vamos implementar o get, mais um cara aqui, o que ele vai fazer? Na verdade a gente pode até fazer igual o de cima aqui. Ele vai, vou dar um await, e aí eu vou chamar o nosso context, nosso context vai ter os general categories, general categories, aonde a gente vai lá no nosso, na verdade eu já vou dar um addNoTracking, addNoTracking aqui, ok, e vou dar o where, este where aqui acho que vou precisar fazer o link, ok, o where então vai ser aonde? Vou dar aqui o relation, relation, relation.generalId vai bater com o id que eu passei aqui.

**[04:28]** Ok, até aqui então tudo certo, onde vai bater com o id, e aí eu ponho aqui um treeChasing. Ok, ele vai retornar essa lista de maneira assíncrona, e é isso que eu preciso, aqui eu vou bater passando o id de um gênero, ele vai me retornar todos os general categories, que é a nossa modelagem da tabela pivot, que é a tabela pivot mesmo, a representação dela aqui, lembrando que esse carinha é uma modelagem que está lá na infra, então na infra eu posso ter a tabela pivot e etc, a infra sabe os detalhes ali de implementação, enfim, e com esse carinha eu consigo aí trazer a listagem dos relacionamentos, e aí eu verifico ali atrás se tem esses relacionamentos ou não, e como eu dei um delete, o ideal é que não tenha, e o esperado é que não tenha, então vamos rodar para ver se realmente não vai ter, vamos lá, vamos ver se o headCount vai realmente bater com zero, se bater é porque já está deletando, e aí a gente deixa esse teste como um teste de regressão e também um teste end-to-end para garantir que está tudo certinho, vamos ver, e passou, enfim, estou se passando então, o que a gente fez aqui então? O delete quando encontra está deletando ok, o delete quando não encontra está dando um erro de 404 ok, e o delete quando tem relacionamento está deletando e deletando as relações também tudo certinho, beleza? Bom, nessa aula foi isso, era realmente para a gente matar o delete com os relacionamentos, agora também está show de bola, e aí eu acho que a parte também do delete a gente fechou, na próxima aula a gente parte para o update, ok?

**[05:59]** Bom, muito obrigado por estar comigo mais uma aula, até a próxima e abraço, valeu!

---

← [Erro ao não encontrar item a ser deletado](../m10-genres-api-interface-adapters/f336-m10-a09-erro-ao-nao-encontrar-item-a-ser-deletado.md) · [Teste do endpoint de create](../m10-genres-api-interface-adapters/f336-m10-a11-teste-do-endpoint-de-create.md) →
