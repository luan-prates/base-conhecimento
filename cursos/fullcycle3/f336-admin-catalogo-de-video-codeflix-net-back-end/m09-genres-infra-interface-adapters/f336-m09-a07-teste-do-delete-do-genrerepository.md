---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 7
titulo: "Teste do delete do GenreRepository"
duracao: "06:51"
status: transcrita
conteudo_id: 8391
video_id: "fc2e8be3-31df-476d-bfc2-a1b9f0ea5574"
temas: []
---

# Teste do delete do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando o NotFound do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a06-implementando-o-notfound-do-genrerepository.md) · [Implementando o delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a08-implementando-o-delete-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula a gente vai partir para o nosso delete, né? Do nosso Gemma Repositor. Ok? Então vamos lá, vamos puxar aqui embaixo. Na verdade aqui no teste, né? Começar pelo teste. Eu vou aproveitar até esse Not Found aqui que a gente usou aqui da última vez. Na verdade eu vou aproveitar esse carinha de cima. Esse carinha de cima aqui. Ok, vamos lá. Vai ser o delete. Coloca aqui o name of delete também. Ok, um dbContent, né? Gero exemplo-genre. Gero algumas categorias de exemplo.

**[00:46]** Adiciono ali as categorias, né? Os IDs das categorias ao meu genre. Ok? Então eu adiciono aqui as categorias, né? Adicionei o genre também. Também adicionei o relacionamento entre o genre e as categorias. Ok? E deu um Save Changes aqui. E criei um novo dbContent para o meu repositório, né? Até aí tudo bem, então. E aí eu chamo um delete. Aqui eu vou chamar o genre, porém, delete. E vou passar o nosso example-genre aqui. Exemple-genre. Ok, só ver aqui o delete, ele recebe um genre, de fato.

**[01:34]** E o cancellation token. Só entender aqui o que ele está reclamando. Ah, na verdade ele não retorna nada, né? Ele só deleta mesmo, sem retornar. Retorna só o task, né? Para dar o await. Ok, uma vez feito isso, o que eu quero fazer aqui ao final, então, vai ser checar se não existem aqueles carinhas de fato, né? O que eu vou fazer aqui, eu vou voltar aqui em cima. E eu vou pegar um asterisk db, igual a gente fez aqui em cima. Deixa eu voltar lá. Um asterisk dbContent para ele fazer o asterisk, né? Depois que eu dê o delete aqui, eu vou até, na verdade, pegar esse cara aqui.

**[02:22]** Fazer o seguinte. var repository dbContent vai ser igual a um novo cara. Ok, um novo dbContent mantendo os dados. Ok, e aqui eu passo esse cara. E aqui, logo após eu fazer o delete, eu passo esse cara e dou um save changes nele. Então, um await aqui. Ok, salvei aqui as alterações. Belezinha. E aí, logo na sequência, eu pego um asterisk dbContent, outro dbContent, só para não usar cache de um dos dois anteriores, né? Feito isso, no asterisk dbContent, eu vou fazer um find pelo meu genra, primariamente.

**[03:10]** Então, vai ser var genra var dbGenra vai ser igual ao nosso genra, asterisk dbContent.genra . Vou dar um find aqui mesmo, ou posso dar um result tracking. result tracking.firstOrderFull firstOrderFull e aqui eu passo o nosso x x.id, que é o id do nosso var aí, do que a gente está procurando, vai ser igual ao id do genra. Então, exemplo genra, né? exemploGenra.id Ok, então busquei e é para ele me retornar aqui nesse dbGenra.

**[04:02]** Só que aqui, eu espero então que esse dbGenra. should not be null, na verdade eu espero que ele seja nulo, eu espero que não exista mais, se não me retorne nada esse cara. Porque a freio já tem apagado, né? Outra coisa também, eu vou fazer aqui um var regulations list, na verdade categories.ids categories.ids.list igual a, e aí eu vou fazer também o meu asterisk dbContent, só que em vez de ser genra vai ser genra.categories genra.categories, e aqui vai ser o asnotracking também .er, e o er vai ser aonde o relacionamento, o genra.id do relacionamento for igual ao nosso exemploGenra.id exemploGenra.id. Ok, e aqui eu vou pegar somente eu vou pegar somente os ids mesmo, então vai ser 3.

**[05:14]** category.id e .toList beleza, até aqui, vou dar o await então aqui ele vai me retornar uma lista das categorias que estão relacionadas com esse genra no nosso banco de dados, na nossa persistência, quem tese após eu dar um delete é para não ter nenhum, então . should haveCount zero, né? após eu ter excluído é para não ter nada, e é isso aí então, deixa eu apagar tudo aqui, até aqui, belezinha vamos rodar só para ver se esse carinha está funcionando vou dar um delete aqui, vamos rodar esse cara vamos lá a integração é um pouquinho mais demorada, mas já está enfileirado aqui, rodando e deu ruim, né? O que ele falou aqui?

**[06:32]** é, deu exception, né? beleza, realmente, a gente implementou a interface com os notImplemented então, na próxima aula, a gente parte para implementar de fato o delete ali e ver tudo funcionando, beleza? E bom, muito obrigado por estar comigo em mais uma aula, e até a próxima, abração!

---

← [Implementando o NotFound do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a06-implementando-o-notfound-do-genrerepository.md) · [Implementando o delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a08-implementando-o-delete-do-genrerepository.md) →
