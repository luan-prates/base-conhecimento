---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 13
titulo: "Implementando o Search básico do GenreRepository"
duracao: "03:14"
status: transcrita
conteudo_id: 8482
video_id: "d079a01d-384f-43c3-b168-63f2c9dcc55b"
temas: []
---

# Implementando o Search básico do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Primeiro teste de Search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a12-primeiro-teste-de-search-do-genrerepository.md) · [Testando o relacionamento retornado pelo search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a14-testando-o-relacionamento-retornado-pelo-search.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar prosseguimento, né? E implementar de fato o nosso ListGenerator aí, né? O nosso Search, na verdade, né? Aqui no nosso aplicativo Search, né? E a gente, por enquanto, o teste que a gente está fazendo é se retorna o total OK e os itens OK. Então, a gente não precisa implementar muito além disso. Aí, nos próximos testes, a gente vai fazendo cada etapa e aí vai implementando de maneira melhor, né? Vai melhorando ali o filtro, fazendo filtro, fazendo outra coisa e assim por diante. Beleza? Então, vamos lá. Vamos pegar aqui o General Repository. Beleza. Eu vou até aqui no nosso Search. O nosso Search, por enquanto, não retorna nada, né? A gente vai precisar retornar, então. Ele vai retornar um Search Output, OK?

**[00:45]** Então, eu vou vir aqui. Primeiramente, eu vou pegar os itens, né? Por enquanto, a gente não está usando o filtro, não está testando o filtro, não está testando a paginação. Então, a gente pode já ir direto no estágio, né? Então, a gente vai retornar um novo Output, né? Return new Search Output. OK. Search Output. E aqui eu coloco, né? Search Output de General. OK. Até aqui. Vamos só ver se eu preciso adicionar alguma coisa. Não preciso, né? Somente mesmo por causa que eu não passei. O Red Page, na verdade, a página até aqui vai ser a mesma que está no Input. Input.Page. OK? Porque a gente também nem utilizou ali, né?

**[01:33]** Na hora que a gente utilizar, a gente faz aqui de uma maneira melhor. Aqui o Input também. Input.PerPage, né? Então, vai continuar seguindo o mesmo do Input. No Total, a gente vai pegar o Generals. Generals.Count. Vou pegar o Total. E também a gente vai ter o nosso Items, né? E os Items aqui serão os Generals que a gente acabou de trazer. Serão os agregados, né? Os agregados e entidades, né? As entidades e raiz de agregações. OK? Estou dando um erro aqui, porque eu estou falando que eu acho que eu preciso de Convert to Type. Este carinha aqui. Types.Output.Entity.General.To.Domain.Entity.General.

**[02:19]** Domain.Entity.General. É um Search.Output.To.Test. Ah, entendi, né? Claro, a gente precisa. Aqui, na verdade, To.List.Async. To.List.Async. Este cara vai ser Asynchronous. E aqui a gente tem um Output. Output. OK. Então, agora resolveu. Vai retornar bonitão. Vamos ver se vai realmente retornar e passar. Vamos rodar. Vamos ver. E está lá, passando. Então, o nosso primeiro teste que era super simples, né? Somente pegar a listagem, fazer o total e colocar os Items aqui. Está aí. Está OK. Está passando. Beleza? Na próxima aula, então, a gente parte para verificar se este retorno também está trazendo as relações. Na verdade, a gente vai partir para fazer com que este retorno traga as relações para a gente também.

**[03:07]** Beleza? Bom, muito obrigado por estar comigo mais nesta aula. Espero que vocês tenham gostado. E até a próxima aula, hein? Abração. Valeu!

---

← [Primeiro teste de Search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a12-primeiro-teste-de-search-do-genrerepository.md) · [Testando o relacionamento retornado pelo search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a14-testando-o-relacionamento-retornado-pelo-search.md) →
