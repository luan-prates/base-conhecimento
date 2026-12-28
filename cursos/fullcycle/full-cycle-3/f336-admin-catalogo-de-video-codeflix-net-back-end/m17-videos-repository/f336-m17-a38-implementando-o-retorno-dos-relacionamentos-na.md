---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 38
titulo: "Implementando o retorno dos relacionamentos na busca"
duracao: "10:55"
status: transcrita
conteudo_id: 10401
video_id: "a1ee7d2f-ec9f-435a-bf1e-5395c1285b21"
temas: []
---

# Implementando o retorno dos relacionamentos na busca

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando o retorno dos relacionamentos no search do VideoRepository](../m17-videos-repository/f336-m17-a37-testando-o-retorno-dos-relacionamentos-no-search.md) · [Encerramento do capítulo](../m17-videos-repository/f336-m17-a39-encerramento-do-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula a gente vai dar prosseguimento, a gente vai fechar ali a parte dos relacionamentos. Na verdade a gente fez um teste na última aula e nessa aula a gente vai partir pra fechar a implementação pra a busca trazer os relacionamentos também de cada item. Vamos lá no nosso teste e ver como que a gente fez. Tá aqui no nosso... Opa! Na verdade é aqui na nossa infra. Repositories e Video Repository Tests. Beleza, vamos lá. Foi o último cara que a gente fez aqui. Search Return Empty, Search Return All Relations. Beleza, a gente definiu todas as relações e aí ao final a gente testa, né? Ver se ele trouxe todos os gêneros, todos os categories, todos os cache members. Ah, e apenas uma coisa também, né?

**[00:45]** Esse cara aqui a gente acabou não trazendo a questão do vídeo, né? O próprio vídeo. Ah não, a gente testou sim. Media File Path, Media Encoded Path, a gente testou todos esses carinhas. Então, beleza. Só o relacionamento que falta e bora lá implementar esse cara então. Bom, vamos abrir aqui o nosso repositório, né? Tá aqui na parte da infra. A gente tem aqui os repositórios e a gente tem aqui o nosso vídeo repositório. Beleza. Aqui no vídeo repositório. Essa é a nossa busca, né? E aí a gente tem que adicionar aqueles carinhas. E como que a gente faz? A gente vai pegar aqui, exatamente como a gente fez lá no nosso general. É o general, né? Que tem o relacionamento com o categoria.

**[01:31]** E o que a gente fez? A gente passou nas tabelas de relacionamento buscando, né? Esses caras. Aqui a gente pode ver. Generals IDs. Opa, não, na verdade... Tá aqui mesmo. Vamos ver onde eu pego. Generals IDs, Generals Select, ok. Pego os IDs e aí eu pego os relacionamentos pelos IDs. Ah, é isso mesmo. E aí eu dou um contente aqui e pego eles pelos IDs. E aí depois eu faço um for each, né? Colocando os relacionamentos no item, né? A gente acaba precisando fazer isso porque a gente deixou bem desacoplado, né? Sem que o Entity Framework faça bastante coisa pra gente. Então a gente acaba tendo que fazer esse pouquinho aí. Mas é um pequeno preço, né? E um grande benefício que é o desacoplamento, né? Tanto do framework quanto do próprio código desses carinhas, beleza?

**[02:20]** E bom, bora lá então. Esse cara a gente pode colocar na sequência mesmo, né? Eu conseguir pegar o count, conseguir pegar o items. E aí depois eu faço esse cara, né? Então aqui a gente pegou os Generals IDs. Mas na verdade a gente quer aqui os IDs dos vídeos, né? Então vamos lá. Vídeos, IDs. E aqui na verdade vai ser a nossa tabela. Na verdade tabela não, né? Vai ser os nossos items que a gente acabou de retornar ali. Items.select. E aqui vai ser vídeo. Vai ser vídeo. Vídeo. Aí eu pego somente o ID, dou um toList. E aqui eu vou ter a lista dos IDs. Uma vez que eu posso ter a lista dos IDs, eu vou buscar os relacionamentos count. Eu venho aqui, né? E pego a minha primeira tabela. E vamos pegar a primeira categoria. Então vai ser Videos, Categories. Ok.

**[03:05]** Work, Relation. Vídeos, IDs. Contain, Relation. E aí a gente muda esse cara pra Vídeo ID. Beleza. E aqui eu vou pegar a Categories, Relations. Categories, Relations. Beleza. Peguei a Categories, Relations. E ali embaixo, né? A gente acabou pegando um group, né? Então, Relations by... E aí a gente traz aqui o... Na verdade é isso, né? Vai ser por Vídeo ID. Então, ok. Comecei a nomear esse cara. Relations with Categories. Categories. By Vídeo ID. Beleza.

**[03:51]** A gente vai bater lá nos Categories, Relations. Categories, Relations. E fazer um group by aqui, né? Pelo nosso Vídeo ID. Então, já vou colocar. Vou fazer um group by pelo Vídeo ID. Bom, aqui eu posso também, né? Acabar levando esse carinha com um método também, né? Catch Categories, Relations. Alguma coisa assim, né? Ou mesmo, eu já poderia até passar os nossos vídeos pra lá e preencher, né? Live preenche com os relacionamentos. Mas, por enquanto, vamos deixar aqui. Todo mundo junto. E aí, Relations with Categories. Então, pra cada Relations with Categories, né? Eu vou pegar o Relations group, que está agrupado pelo ID. Vem aqui no var. Pego o vídeo, na verdade, né? Vídeo. E aí, esses genres aqui, na verdade, agora também é vídeo.

**[04:40]** Na verdade, itens, né? Items. Beleza. Eu dou um find e pego o nosso vídeo. Que o ID bata com o Relation group key, né? Porque a gente já agrupou pelo Vídeo ID. Então, a gente vai procurar o cara que bata aqui com o key. Ok? If video is new, né? Bom, se o vídeo não tem vídeo ali, acabou que a gente deu um return aqui. É, realmente, né? Se não tem vídeo, algo está estranho, mas a gente deu um return e continuou pro próximo. Cabe ao contrário, né? Relation group to list. E pra cada um, a gente vai lá e adiciona aquela categoria. Que aqui, a gente está falando de categoria. Então, é isso mesmo. A gente vai lá e adiciona aquela categoria. E aqui, tudo certo. Então, esse aqui é o carinha das categorias. Vamos ver como ficaria se a gente passasse esse cara.

**[05:25]** Apesar que o vídeo já existia, eu vou aproveitar. Então, deixa o vídeo já existir. E aqui, se eu passasse esse cara para um método, como que ele ficaria? E aí, seria... Add categories to videos. Vamos ver lá como é que ficou. Essa é a monitor de vídeos. Os IDs dos vídeos. Engraçado, né? Não precisava dos IDs dos vídeos. É, mas só pra gente não precisar ficar processando toda vez. É legal assim, então. E bom, aí a gente já, estando de posse dos vídeos, dos vídeos IDs, a gente vai lá e preenche aqui os nossos vídeos, né?

**[06:15]** Vamos ver se ele vai... É, ele vai acabar preenchendo, porque ele vai pegar a referência. Então, ele vai conseguir preencher. Enfim, vai preencher. Vamos fazer esse mesmo cara, então. Só que agora, Add genres to video IDs. Add genres to videos. Add genres to videos, ok. Aí aqui, agora a gente vai mudar esse cara todo. Vai ser genres relations, então. Genres relations. Aí aqui, a gente também vai usar o underline. Vídeo genres. Belezinha. Our relation with these IDs contains video ID, perfeito. Relation with genres. Relation with... Genres by video, beleza.

**[07:04]** Relation with genres by video. Vou pegar o genres relations, dar um groupby pelo vídeo, beleza. Relations with genres by video ID. Aqui é o agrupado. Vou fazer um for each nele. Vou pegar o vídeo daquele item e aqui eu dou add genre. Add genre e aqui vai ser o genre ID. Perfeito. E beleza, aí eu vou ter o add genres também. E bora lá fazer o nosso add cast member, né. Então agora a gente vai ter o add cast members to videos. E aí aqui, a gente vai ter então cast members, cast members relations. Aqui a gente vai pegar o cast members, né. Videos, cast members, ok.

**[07:51]** Our relation with these IDs contains these IDs, perfeito, até aqui. Seguindo aqui, relations with genres by video ID. Na verdade é cast members. Relations with cast members by video ID. With cast members by video ID, beleza. Cast members relations, a gente dá um agrupamento, faz o agrupamento, né. Relations with cast members by video ID, for each, ok. Fazemos for each aqui. Vai jogar aqui no vídeo, retorna no relation group to list, for each relation, vídeo, add, e agora add cast member. E aí a gente adiciona aqui o nosso cast member ID. Opa, cast member ID.

**[08:37]** E em tese, é isso aí. Vamos só adicionar esses carinhas aqui também. Vamos ver se o Copilot consegue entender pra gente. Na verdade ele não conseguiu, mas a gente vai lá então. Então o add categories, aí agora vai ser o add genres e o nosso add cast members. Add cast members. É, ficou um pouquinho mais legível aqui, né. Esse aqui adiciona os relacionamentos, ok. Esse carinha aqui de cima acaba aqui, executa de fato a query. Esse carinha aqui adiciona as cláusulas que a gente precisa, né. Esse aqui é o da paginação. E boa. Bora lá. Bora ver se o nosso teste vai passar agora então. Tchan, tchan, tchan. É, na verdade ele não.

**[09:25]** Vamos rodar todos aqui. E vamos, na verdade rodar todos só pra gente ver se tá tudo certinho com os outros também, né. E pra gente ver esse cara lá do vídeo. Já vamos abrindo ele aqui. Vai ser aqui no vídeo repositório. Repositório. Belezinha. E a gente vai ter o search returns all relations. Esse cara. 224 testes aí de integração. A gente já tem um número bem legal. E boa. O search returns all relations. Belezinha. Passando. Poxa, vamos ver se tá rolando mesmo, né. Ou se isso aqui funciona positivo. O que aconteceu. O que a gente pode ver?

**[10:11]** A gente pode vir aqui e tirar esse cara. E vamos ver se vai passar. Tchan, tchan, tchan. Vem aqui. E roda. Agora é pra ele reclamar que o nosso cache member ali não tá batendo. E é o que vai acontecer. Vamos lá. E belezinha. Reclamou aqui. Cache member. Tinha que ter um. Não tem nada. Ou seja, então ele realmente tá dando certinho. Então boa. Nessa aula aqui a gente colocou essa última parte aí da questão dos relacionamentos. Tá ok. E é isso então. Acho que na próxima aula a gente já encerra esse capítulo e depois a gente parte pra questão da história. Belezinha. Obrigadão por estar comigo mais uma aula e até a próxima. Valeu.

---

← [Testando o retorno dos relacionamentos no search do VideoRepository](../m17-videos-repository/f336-m17-a37-testando-o-retorno-dos-relacionamentos-no-search.md) · [Encerramento do capítulo](../m17-videos-repository/f336-m17-a39-encerramento-do-capitulo.md) →
