---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 8
titulo: "Implementando o delete do GenreRepository"
duracao: "04:14"
status: transcrita
conteudo_id: 8392
video_id: "1aae45ff-9fd0-4750-9376-0fe721747c43"
temas: []
---

# Implementando o delete do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste do delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a07-teste-do-delete-do-genrerepository.md) · [Teste do update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a09-teste-do-update-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E a aula que a gente vai dar para esse segmento é o nosso Delete Genre, o nosso Delete do Genre Repository. Ok? Bom, a gente fez o teste aqui, ele não está passando, porque está no exception of not implemented yet. Então, vamos lá para o nosso Delete. Esse carinha aqui é o Delete, beleza. Ele vai receber um Genre, que é o agregado, ok. E o cancellation token, belezinha. Então, o que eu vou fazer? Ele não retorna nada, né. Então, não vou precisar retornar nada aí. Mas, a gente vai precisar, primeiramente, pensando, excluir os relacionamentos, né. Primeiro a gente excluir os relacionamentos, porque se a gente excluir primeiro o gênero, né, ele não vai poder ser excluído, porque a gente tem relacionamentos com ele nas relações, né.

**[00:48]** Elas têm a foreign key, né. Vão ter constraints aí e não vai deixar a gente excluir. Então, primeiro a gente excluir os relacionamentos, depois a gente excluir o gênero de espaço. Ok? Então, bom, excluindo os relacionamentos primeiro, a gente tem aqui o nosso Generous Categories, né. E a gente tem o Remove Range. Esse carinha não tem o Async dele, né. Ele não é assíncrono, mas também não tem problema. E aqui a gente pode dar, fazer a mesma coisa aqui. E dentro aqui a gente passa um Where. Aqui, ok. .where E aqui eu falo, eu quero quais os meus relacionamentos. Os relacionamentos aonde o General ID for igual ao Aggregate ID.

**[01:37]** Aggregate ID. Beleza, aqui ele já vai fazer a exclusão, então, desses carinhas. E logo na sequência eu venho no Generous e dou Remove no General. Remove no General. Também não tem o Remove Async, né. Mas, também tranquilo, não tem importância. E aqui, o nosso Remove, ele inclusive eu consigo passar aqui já, né. O nosso, aqui a expressão de qual que a gente vai excluir. Vai ser aqui aonde o ID for igual ao nosso Aggregate.ID também. Aggregate.ID. Beleza. E aqui, vamos só ver aqui, nosso Remove Cannot Convert Lambda.

**[02:24]** Ah, ok, eu poderia passar direto o Aggregate aqui, né. Não é o Lambda não. Vamos lá, passando o Aggregate direto. Beleza. Como a gente não usou nenhum método aqui assíncrono, né. Mas, é legal a gente deixar assíncrono esses carinhas. Porque se a gente, por acaso, for mudar em algum momento aí. Mudar o nosso O&M, mudar a maneira como a gente vai no banco. Aí, pode ser que a gente passe a usar assíncrono, né. Que é melhor até, porque envolve I.O. Então, o que eu vou fazer aqui vai ser, vou retornar um Test Completed. Porque aí ele já simula como se tivesse executado assíncrono e completado o teste. Ok, eu já retorno um Test Completed aqui. E ok, então ele está removendo aqui. Dá um Remove Range nas relações.

**[03:09]** Remova as relações aonde o GeneraID for igual ao ID da minha agregação. E remove também o meu agregado. Ok, vamos ver então se vai passar o nosso teste aqui do Delete. Que beleza, hein. Passou. Vamos só rodar todos aqui, só para ver se está tudo passando certinho. Então, o que passou aqui significa que ele veio aqui, executou o nosso Delete. Vamos ali no teste. Ele executou aqui o nosso Delete. Verificou ali, realmente não tem mais DB Genera, né. O Genera que ele procurou na persistência depois já não existe mais. Também ele procurou aqui os ID de categorias relacionadas, também já não existem mais.

**[03:54]** Ou seja, conseguiu realmente excluir tanto o relacionamento quanto a nossa agregação. E estão todos os testes passando até aqui então. Beleza. Bom, nessa aula aqui foi isso, foi implementar o Delete aí. Na próxima aula a gente continua com a próxima operação do nosso Genera Repository. E vamos que vamos, beleza. Muito obrigado aí por estar comigo em mais uma aula e até a próxima, hein. Abraço, tchau, valeu.

---

← [Teste do delete do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a07-teste-do-delete-do-genrerepository.md) · [Teste do update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a09-teste-do-update-do-genrerepository.md) →
