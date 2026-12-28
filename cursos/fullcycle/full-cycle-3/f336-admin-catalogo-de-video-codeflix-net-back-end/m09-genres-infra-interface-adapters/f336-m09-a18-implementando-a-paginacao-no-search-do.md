---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 18
titulo: "Implementando a paginação no search do GenreRepository"
duracao: "04:47"
status: transcrita
conteudo_id: 8487
video_id: "41c37480-094d-4e69-8aeb-d3d81041714d"
temas: []
---

# Implementando a paginação no search do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste da página no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a17-teste-da-pagina-no-search-do-genrerepository.md) · [Teste da busca textual no search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a19-teste-da-busca-textual-no-search-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, nessa aula aqui, a gente vai partir então para implementar a nossa paginação, né? A gente escreveu o teste aqui dela, ok? Nessa aula, a gente vai partir para a implementação, então. Bom, já aqui, né? Todos os testes falharam, beleza, da paginação, os outros continuam passando. E vamos implementar, então, aqui a nossa paginação no Search, ok? Eu vou só trocar de lugar, né? Nosso Update aqui pra cima e o Search pra baixo, só pra ficar na ordem que a gente fez. E as operações básicas, né? Ficarem juntas e a operação de Search será a última, ok? Bom, beleza, então. Ah, ok. Vamos lá, o nosso Search tá aqui, né? E o Search, a gente vai... a paginação, a gente vai tratar nesse cara aqui, né?

**[00:48]** Primeiramente, nesse cara. O que eu preciso, então? Saber quantos itens eu tenho que pular, né? E como a gente fez lá no Category Repository, né? Pra eu saber quantos itens eu tenho que pular, vai ser var toSkip vai ser igual ao meu input.page, a página atual, menos 1, ok? Porque, por exemplo, se eu tô na página 1, eu não tenho pular nenhum, então eu vou ter que pular 0. Vezes o perPage, né? O input.perPage, quantos itens por página, ok? Esse é o número de itens que eu tenho que pular. Aqui embaixo também, eu vou fazer um var generousCarry.

**[01:33]** Esse generousCarry vai ser igual ao nosso generous.asCarryable, ok? Só pra pegar ele no modo Carryable. E aí, o que eu farei com ele, né? Aqui o nosso generous vai ser, na verdade... Na verdade, eu nem precisava ter tirado aqui como asCarryable, porque eu posso fazer aqui, né? Generous vai ser o generous.skip, pra pular o número. E aí eu tenho o toSkip aqui, quantos eu quero pular. E .take, e aí eu pego a quantidade por página. Então, take input.perPage. E chooseChasing, então aqui eu vou estar pulando, né?

**[02:21]** Se eu estiver na página 1, eu vou diminuir aqui, vai ficar 0, vezes... Total de 5 por página vai dar 0, então eu vou pular 0 e pegar 5. Se eu estiver na página 1, então a página 1 aqui menos 1... Perdão, né? A página 2. Página 2 menos 1 vai ficar 1, 1 vezes 5, então a página 2 vai pular 5. Que é exatamente o que eu quero, pular 5 e pegar os próximos 5. Então é isso aí. Vamos ver aqui se o nosso teste vai rodar, bonitinho. Vamos rodar. E bom, algo não deu certo, né? Vamos ver. Ah, tá. Deixa eu ver aqui, ele continua retornando o total. Array, generous, skip, take, toList. Vamos ver, teste explode.

**[03:06]** Search total should be 10, but found 5. Hum. Se ele encontrou 5, pelo menos é um sinal bom, porque era pra... Eu coloquei 10, né? Mas vamos ver os próximos aqui. Search result total should be 7, but found 2. Ah, verdade, verdade. O total também, né? O total aqui, na verdade eu acabei pegando o total do generous count. Agora o total vai mudar também, verdade. Então eu vou fazer aqui, var total igual a generous, todos, né? Generous, todos os generous, ponto count. Eu quero dar um count, agora é count async.

**[03:55]** Count async, ok. E aí que eu dou um await, await. O total também, né? O total eu quero que seja todos os itens que eu tenho na minha persistência, né? Então o total não vai ser o generous count, porque eu paginei. Então o generous count agora tá vindo bem menos. Só o total vai ser isso. Ok, vamos ver então. Rodar. E tá lá, agora sim bateu os totais certinhos. O relacionamento também já foi testado, já tá batendo certinho lá. A gente paginou ali, conforme a gente tiver paginado o categorio repositório também. Então, perfeito. Até aí a questão da paginação então fechada também, né? Nas próximas aulas a gente parte então para os próximos tipos de filtros que a gente vai ter na nossa busca.

**[04:41]** Beleza? Bom, muito obrigado por estar comigo em mais uma aula. E até a próxima, hein? Abração, valeu.

---

← [Teste da página no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a17-teste-da-pagina-no-search-do-genrerepository.md) · [Teste da busca textual no search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a19-teste-da-busca-textual-no-search-do.md) →
