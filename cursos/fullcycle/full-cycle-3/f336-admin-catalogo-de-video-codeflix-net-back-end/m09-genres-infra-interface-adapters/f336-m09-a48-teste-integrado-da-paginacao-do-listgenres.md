---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 48
titulo: "Teste integrado da paginação do ListGenres"
duracao: "05:08"
status: transcrita
conteudo_id: 8672
video_id: "c1a4ddc8-6d43-427e-882b-05f3957fe5df"
temas: []
---

# Teste integrado da paginação do ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Refactoring dos testes unitários](../m09-genres-infra-interface-adapters/f336-m09-a47-refactoring-dos-testes-unitarios.md) · [Teste integrado da busca textual do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a49-teste-integrado-da-busca-textual-do-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, na última aula a gente terminou o nosso refactoring, né? Feito também o refactoring dos testes voluntários, referente ao ListGenerals trazer também para a gente as informações ali de nome e da categoria. E nessa aula aqui a gente vai partir para o próximo, então, o próximo caso de teste ali do nosso ListGenerals, que é a questão da paginação. Beleza? Bom, vamos só pegar aqui o integration, ListGenerals, ListCategories, ListGenerals. Está tudo bonitinho aqui, tudo passando, só rodar. Vamos lá, só para verificar, né? Tudo passando bonitinho. Aqui eu tenho o teste voluntário e o teste integração, vou rodar todos. Também tudo passando, vamos só confirmar aí. Enquanto isso a gente vai abrindo aqui.

**[00:45]** É, já passou, abriu os voluntários, também a integração. Belezinha, então, tudo passando bonitinho, beleza? Só voltar aqui no ListGenerals, ver esse cara aqui. A gente já fez também a checagem com os relacionamentos, né? Que, inclusive, é o carinha que a gente estava fazendo agora. Que a gente precisou fazer o refactor, né? Após fazer ele, agora a gente já consegue checar aqui também os nomes, né? Que ele traz, se os nomes estão batendo. Então, beleza. Agora, nessa aula, a gente vai partir para a questão do paginação, ou a questão da listagem com paginação, beleza? Então, vamos aqui fazer uma cópia desse cara. Vou trazer esse mesmo cara aqui. Ok. E aqui eu vou chamar, na verdade, ListGenerals Paginated.

**[01:32]** Paginated, beleza. ListGenerals Paginated, ListGenerals Paginated. E nesse cara, a gente vai pegar uma boa base no nosso teste que a gente fez, no teste do repositório mesmo. Vou ver aqui no infra, repositórios, ListGenerals Repositório, ListGenerals Repositório, TestFixer. Ok. Ou, na verdade, não só no TestFixer, como também no próprio teste, né? Se a gente vier aqui embaixo, vamos lá... Ah, aqui eu posso conseguir já puxar aqui a questão da paginação, né? Search Return Item, Search Order, Search Test, Search Return Paginated. Search Return Paginated. Ok, esses aqui são os itens que a gente vai trazer para testar. E esses aqui são os parâmetros. A gente vai fazer algo bem parecido lá no nosso teste.

**[02:19]** ListGenerals Test, beleza. A gente vai pegar e fazer algo bem parecido aqui, né? Aqui eu vou colocar os nossos itens aqui. Beleza, Inline, né? E bom, para ter Inline, então, esse cara agora vai ser um Theory. Theory, beleza. O nome continua sendo este. Belezinha, está reclamando aqui, né? Porque, poxa, não tem parâmetros, né? Eu estou passando parâmetros, mas cadê? Meu método não está recebendo. Então, vou colocar os parâmetros também. E os parâmetros saem iguais ao nosso teste ali, ao nosso teste do repositório, né? Eu tenho a quantidade que eu quero que ele gere de itens, né? A página que eu quero buscar, quantidade por página e quantos itens eu espero que ele tenha trazido, né? Então, ok, a quantidade que ele gera de itens, eu posso colocar aqui, ó. Exemplo de gêneros, ele vai gerar aqui.

**[03:05]** Beleza, né? Então, eu continuo aqui, ele vai gerar umas categorias também. Eu vou fazer um flow list nessas categorias, pegar um número random para fazer um relacionamento, beleza. Esse page vai lá no meu input. Aqui, se a gente ver, quer dizer, a hora que a gente chama o input, aqui o input. A gente só está, até aqui, o número da página, né? Que é exatamente esse cara, o número da página, ok? Esse aqui é o total por página. Então, o total por página é o per page. Então, vem aqui nesse carinha e bota o per page aqui. Beleza? Depois disso, eu tenho a quantidade de itens esperadas, né? Então, esse cara, na verdade, vai ser aqui, né? Eu espero que o... Na verdade, o itens aqui, should have count a quantidade esperada.

**[03:54]** Ok? E aqui também, eu espero que... É, na verdade, eu espero que a quantidade de itens bata, a quantidade esperada. E aí, para cada item, ele vai tentar verificar todos os dados se está batendo, né? E é isso. O nosso teste paginado é isso. E aqui eu tenho uma quantidade para gerar. Aí eu pego certa página, quantidade de números por página, e verifico se está batendo ali o nosso expected quantity, né? E aí é o que eu fiz aqui. Verifico a quantidade de itens que ele trouxe, se realmente está batendo com esse cara. E aí, aqui, eu entro em cada item e puxo o item ali da minha lista de exemplos. A ordem, por enquanto, tanto faz. Então, eu posso só bater e puxar e verificar se está batendo. Vamos rodar esse cara para ver se realmente está dando certinho.

**[04:40]** Vamos lá. E beleza. Foi aqui, né? Vendo a paginação ali, tentou bater a quantidade de itens, bateu, tudo certinho. Todos ali deram certo nos Asserts. Então, beleza. A questão do teste com paginação, a gente já fechou aí. Na próxima aula, a gente parte para os próximos testes, beleza? Muito obrigado por estar comigo em mais uma aula e até a próxima, hein? Abração. Valeu.

---

← [Refactoring dos testes unitários](../m09-genres-infra-interface-adapters/f336-m09-a47-refactoring-dos-testes-unitarios.md) · [Teste integrado da busca textual do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a49-teste-integrado-da-busca-textual-do-listgenres.md) →
