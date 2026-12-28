---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 17
titulo: "Teste da página no search do GenreRepository"
duracao: "03:58"
status: transcrita
conteudo_id: 8486
video_id: "1014c208-cf6b-4d54-bdb6-22138c3cb21b"
temas: []
---

# Teste da página no search do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Testes de listagem vazia no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a16-testes-de-listagem-vazia-no-search-do.md) · [Implementando a paginação no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a18-implementando-a-paginacao-no-search-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na tala a gente vai dar para o segmento, o nosso general repository, a questão do search, né? E a gente vai partir, então, para o search paginado, para fazer a paginação de vídeos agora, ok? Vou pegar esse mesmo carinha que a gente já tinha, vou duplicar ele, ok? Até aqui ele estava como search return relations, né? Bom, aí a gente já vai testar os relations também da paginação, isso é bem legal. E a gente vai fazer o search returns paginated, ok? E esse search returns paginated, ele na verdade vai ser um theory, ok? E bom, sendo theory eu vou receber alguns carinhas aqui, né?

**[00:45]** Porém, eu vou pegar uma base aqui no nosso categório repository, por quê? Porque no categório repository eu já tenho esse teste aqui, e eu já tenho ali o inline, né? Os dados inlines ali, já calculados de uma maneira legal, para a gente, quando der um tempo, já ir pegando de lá. Vou vir aqui no nosso categório repository test, é lá na paginação, né? Search returns visited, search returns paginated. Ok, eu vou precisar, então, desses carinhas aqui. Esses carinhas aqui, e esses carinhas aqui. Beleza, vamos voltar lá para o nosso teste, que é o general repository, ok? Então bom, opa, na verdade é o general repository test, né?

**[01:31]** Então aqui, eu vou colocar aqui os parâmetros, que eu copiei ali, ok? Serão estes, e o nosso inline data será esse inline data aqui. Ok, dá uma quantidade, né? Quantidade em vez de categorias, vai ser quantidade, vai ser quantity to generate, né? Vai ser quantos itens eu vou gerar. Quantity to generate, page per page, e quando eu passo page por page, quantos itens eu espero que tenha vindo, né? Então bom, quantidade de itens a gerar, eu vou colocar aqui no get example list genres, que são quantos genres eu vou gerar, né? O page e o per page vão entrar lá no meu search input, né?

**[02:20]** Então o page vai ser aqui, page, e per page, per page. E a quantidade que eu espero que retorne, isso daqui vai ser o itens count, né? Eu venho aqui no itens, search itens, show the head count. Tem que bater com a quantidade que eu espero que retorne. E o total tem que bater, isso realmente, o total tem que bater com a quantidade, né? Exemple genres list count, isso mesmo, o total que eu tenho, enquanto o itens aqui vai retornar somente o tanto ali que veio, né? Perfeito. Bom, vamos ver aí, vamos tentar rodar esse teste e ver se vai dar certo. Vamos colocar aqui, vamos rodar. Bom, realmente não passou, né? Está reclamando aqui que, poxa, eu esperava que viesse 5 e veio 10.

**[03:09]** Esse outro, eu esperava que viesse 5 e veio 10. Esperava que viesse 7, né? Na verdade, esperava que viessem 2 e veio 7. E assim por diante. Enfim, realmente porque a gente não está paginando, a gente está retornando tudo que foi cadastrado, Então, nessa aula aqui, na verdade na próxima aula, nessa aula a gente faz o exemplo, faz o teste, na verdade, aí eu vou seguir essa dinâmica, né? Fazer o teste, depois fazer uma aula pra implementação, o teste, uma aula pra implementação, ok? E aqui então a gente fez o teste aí da paginação. Na próxima aula a gente parte aí pra implementar a paginação. Também vai ser coisa rápida, né? Mas se outras aulas não ficarem muito longas. E, bora lá. Muito obrigado por estar comigo mais uma aula e até a próxima, hein? Abração. Valeu.

---

← [Testes de listagem vazia no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a16-testes-de-listagem-vazia-no-search-do.md) · [Implementando a paginação no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a18-implementando-a-paginacao-no-search-do.md) →
