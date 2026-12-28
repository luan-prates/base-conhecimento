---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 22
titulo: "Teste da busca ordenada do Search do Genre Repository"
duracao: "09:10"
status: transcrita
conteudo_id: 8510
video_id: "7dfb77a5-acf5-44bf-85d5-fb38fecb86c7"
temas: []
---

# Teste da busca ordenada do Search do Genre Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Corrigindo idioma do fluent validation](../m09-genres-infra-interface-adapters/f336-m09-a21-corrigindo-idioma-do-fluent-validation.md) · [Implementando a busca ordenada do Search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a23-implementando-a-busca-ordenada-do-search-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E agora a gente vai, então, fazer ali o nosso teste, né, da questão do search, do general repository, o search com ordenação, ok? Então vamos lá, vamos abrir aqui os nossos testes. Integration, Entity Framework, Repositories, General. Ok, a gente já tem bastante testes aqui, né? A gente fez bastante, toda uma bateria de testes. Ficou faltando apenas cobrir essa parte da ordenação, né? Aqui a gente cobriu a parte da busca textual, tá show de bola. E agora a parte da ordenação. Essa parte da ordenação aqui, a gente vai partir com uma base, lá, do que a gente já tem no nosso category repository.

**[00:45]** Vou pegar aqui, category repository. Também foi o último que a gente fez, a busca com ordenação, foi esse carinha aqui. Eu vou pegar uma base bem legal nele aqui. Vamos lá, então. Aqui no nosso general. Ok, vou só pegar esses carinhas aqui. Vou atualizar aqui embaixo. Tá certinho. Ok, search hardware. Search hardware, ok. E vamos lá no nosso general, só pra gente ver o que a gente pode ordenar aqui nele. Vem aqui no general. Ok. Aí a gente tem o name, executive, created at, as categorias. Mas se a gente for pensar, o que a gente pode ordenar?

**[01:30]** São dois pontos apenas, né? O name e o executive. Bom, created at, é, created at também. Então, são três caras aí que a gente pode estar ordenando. Ordenar o executive, puxa. Vem primeiro os que forem true, depois os que forem false, ou o inverso. Name ordena de ordem alfabética, né? E created at por ordem temporal aí, né? Primeiro os mais recentes, ou o inverso. Enfim, então vai ser name, executive e created at. Vamos voltar nesse cara aqui. Então, name, ok. É, id, created at e o executive. Bom, mas acredito que a gente vai seguir aqui, igual a gente fez com a categoria também. A gente acabou não ordenando pelo executive também. Na tela não vai ter, pelo que eu me lembro da tela ali. Então, a gente também não vai ordenar pelo executive não.

**[02:17]** Vamos ordenar igual a gente fez aqui. Name, id e created at, ok? Vamos lá. Aqui eu recebo o order by e o order. O order by é palcanto e o order at é ascendente ou descendente. Ok? Bom, perfeito. Aqui o que eu fiz, eu vou até agora pegar essa parte aqui. É, na verdade eu nem preciso. Eu vou seguir com o que a gente tem aqui mesmo. CodeFlixCatalogDBContext, que vai pegar um DBContext, beleza. ExampleCategoriesList, aqui na verdade vai ser um ExampleGeneralsList. E aí eu vou gerar aqui um fixture. GetExampleGeneralsList, na verdade.

**[03:07]** Com 10 itens mesmo, tá tranquilo. DBContext, ok. EdgeRange, vamos adicionar esse cara, né? Nossa lista de exemplos. Ok, adicionei. Deu um SaveChanges. Então, eu vou pegar aqui o nosso repositório, né? Vou chamar aqui o repositório, que na verdade vai ser o nosso GemmaRepository. GemmaRepository. Ok. SearchOrder, né? Se a ordem tiver como ask, então vai ser ascendente. Do contrário, vai ser descendente. Ok. SearchInput, deixa aqui 1, 20, nada. OrderBy e SearchOrder, tá tranquilo. O que eu vou trabalhar vai ser esses caras, então. Não precisa me preocupar muito com os outros. Os outros a gente já testou ali pra cima.

**[03:53]** Ok. Repositório, vou pegar esse repositório aqui. Dá um Search. Passando SearchInput, ConciliationToken. Belezinha até aqui. Certinho. Então vai retornar o ExpectedOrderAtLeast. Perdão, né? Na verdade, o retorno do nosso Search vai estar aqui, né? Esse cara aqui é, na verdade, a nossa FixedOrderNameMemory pra gente conseguir comparar depois. Ok. Então aqui é a nossa FixedOrderNameMemory. Eu acho que a gente não tem. É um clone. GenresListOrder. Ok. E aqui é, na verdade, o ExempleGenresList. ExempleGenresList. Ok. Então esse carinha também a gente vai pegar uma boa base aqui no nosso CategoryRepositoryTestFixer.

**[04:41]** Vai ser o nosso clone. Cadê o clone? Esse cara, né? CloneCategoryListOrder. Eu vou dar um Ctrl-C nele mesmo. Vamos voltar aqui no nosso GenreRepositoryTestFixer também. E vamos colocar o clone aqui também. E até aqui. Ok. Clone. Vai ser o nosso CloneGenresListOrder, né? Que ele vai fazer um clone daquela listagem que a gente passar pra ele, só que ordenado pelo que a gente passar. Genre. CloneGenresListOrder. Ok. Então tem uma lista de genres. Genre. E aqui vai ser GenreList. Perfeito. StringOrderBy e um SearchOrder aqui que vai ser o order. Beleza.

**[05:26]** Vem aqui. ListClone, né? Eu vou gerar uma nova lista pra estar clonando. Então eu vou pegar esse cara, GenreList. Essa é a minha nova lista. Ok. E aqui eu vou partir para a... Opa. Tem que ser o GenreList. Pra ordenação em memória, né? OrderedMemorable. Vou pegar o OrderBy, dar um Tilt Blur nele, né? Só pra gente não ter problemas aí com maiúsculos e minúsculos. E o Order. Dá um switch. Então. Se o OrderBy for Name e o SearchOrder for Asks, então a gente vai fazer um... Nesse ListClone a gente vai dar um OrderBy, né? Pelo nome. E então pelo ID. Só pra gente fazer aquela questão que a gente fez, né? Já segurar um segundo nível de ordem, né? Se for Name e Asks, a gente faz a mesma coisa.

**[06:12]** E então pelo ID também. Se for pelo próprio ID, a gente já ordena pelo ID. Ordena o descendente pelo ID. E se for o CreatedAsks, a gente faz a mesma coisa. E se for o Tfue, a gente ordena pelo nome e pelo ID. Ok? Então aqui é o final. Eu dou um ToList. Na verdade aqui também deveria ser um Genre. Ok. Coloquei ele aqui. E belezinha. Então aqui também a gente já consegue trabalhar com esse cara. CloneGenreListOrder. Ok. Então aqui vai estar a lista ordenada. E bom. A gente já verifica, né? O Output não pode ser NULL. Os Itens não podem ser NULL. CurrentPage tem que bater com o Input. PerPage também.

**[06:57]** Total tem que bater com o Total da nossa lista, que tinha 10, né? Então é para bater. Porque realmente a gente passou 20 ali, então... Vamos lá. A nossa lista aqui tem que bater com o Count dela. Os Itens, né? Agora testando direto no Total de Itens que trouxe. Também tem que bater, né? E aqui eu vou fazer um ForEach. Para cada um eu vou passar validando. E a diferença do nosso Genre para o Category, né? Aqui a gente não precisa trazer as relações, que a gente já testou bastante em outros testes. Aqui a gente vai testar realmente a ordem, né? E a diferença aí do nosso Genre para o Category, se a gente for testar propriedade a propriedade, é o Description que a gente tirou aqui. Ok? Então, beleza. Vai testar o Name, o ID, o IsActive, o CreatedAs. E acho que é isso, então. Vamos rodar aqui o teste para ver.

**[07:42]** É para o teste não dar erro, mas também é para não passar. É para ele dar um programa de teste mesmo, mas é para compilar. Vamos lá. Integration Tests. Aqui a gente tem o nosso... Na verdade, aqui eu ordenei de outra maneira, que eu estava testando. Mas eu vou voltar a ordenar aqui por primeiro, na verdade, Trait. Depois de ordenar por Trait, o próximo passo que eu quero... Ah, na verdade... Minto, né? É Projeto e depois Trait. Ok, agora eu falo o quê? Projeto e depois Trait. Isso. Então, na verdade, eu quero aqui o nosso Integration, Integration, Categoria Repositória, Gênero Repositória. Isso. Isso aqui. E é isso, carinha.

**[08:27]** Aqui está o nosso teste. Vamos rodar ele. Ver se a ordenação vai dar certo. E ok. Um aqui até passou, né? O restante tudo deu ruim. Esperava que o nome fosse tal, esperava que o nome fosse tal. Realmente, é o que a gente esperava, porque a gente ainda não implementou a ordenação ali por nome ou ordenação por Create.js. A gente ainda não implementou essa ordenação, né? Mas, nessa aula, a gente vai focar em criar o teste, ok? Na próxima aula, a gente parte então para implementar, de fato, essa ordenação lá no nosso repositório. Beleza? Então, na próxima aula, a gente finaliza aí implementando ele no repositório e vai finalizar totalmente o repositório. Beleza? Obrigadão por estar comigo e até a próxima aula, hein? Valeu!

---

← [Corrigindo idioma do fluent validation](../m09-genres-infra-interface-adapters/f336-m09-a21-corrigindo-idioma-do-fluent-validation.md) · [Implementando a busca ordenada do Search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a23-implementando-a-busca-ordenada-do-search-no.md) →
