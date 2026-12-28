---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 16
titulo: "Testes de listagem vazia no search do GenreRepository"
duracao: "01:50"
status: transcrita
conteudo_id: 8485
video_id: "cae4223d-251e-4dda-ac6e-8df01b3ab912"
temas: []
---

# Testes de listagem vazia no search do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando o retorno do relacionamento no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a15-implementando-o-retorno-do-relacionamento-no.md) · [Teste da página no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a17-teste-da-pagina-no-search-do-genrerepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nessa aula a gente vai dar prosseguimento aos nossos testes, né? Eu falei que a gente ia partir pra questão do teste de paginação, porém tem um teste aqui que faltou também, que é legal a gente fazer, que é o teste de quando está vazio, né? Quando a história estiver vazia, eu quero que ele retorne vazio, eu não quero que ele dê except ou que retorne nada diferente de vazio. Então eu vou fazer esse teste só pra garantir. Então eu vou vir aqui, né? A história deve retornar vazio quando a persistência estiver vazia, ok? Bom, perfeito então.

**[00:46]** Então o que a gente faz aqui? Na verdade eu não falei nada, né? Não vou cadastrar nada na minha persistência e vou deixar ele rodar. Aqui ao final o que eu preciso é que o total seja zero, ok? E que os itens também tenham a contagem de zero, ok? Que não tenha itens ali. E aí eu nem preciso fazer o for it, né? Porque não vai ter itens, ok? Vamos ver se isso aqui já vai passar, se já vai estar certinho. E bom, passou então, né? Esse aí foi um teste bem rápido aí, né? Na verdade foi só o teste, porque a implementação já estava passando, mas é o que a gente deve garantir, né? Garantir que quando estiver vazio, retorna uma lista vazia, retorna o count correto, retorna o total correto, retorna itens de uma lista vazia.

**[01:33]** Só pra gente garantir que esse comportamento está sendo executado, beleza? Bom, essa aula aí foi só uma aula bem rápida, somente pra esse ponto, né? Que na verdade era pra ter feito ali junto com a listagem. E na próxima aula, sim, a gente parte aí pra paginação, beleza? Obrigadão, abraço e até a próxima aula, hein? Valeu!

---

← [Implementando o retorno do relacionamento no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a15-implementando-o-retorno-do-relacionamento-no.md) · [Teste da página no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a17-teste-da-pagina-no-search-do-genrerepository.md) →
