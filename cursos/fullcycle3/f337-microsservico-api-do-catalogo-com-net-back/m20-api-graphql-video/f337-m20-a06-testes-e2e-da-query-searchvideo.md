---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 6
titulo: "Testes e2e da query SearchVideo"
duracao: "05:05"
status: transcrita
conteudo_id: 12744
video_id: "10c299e1-4f00-46f3-80d8-6f0e3bf71d30"
temas: []
---

# Testes e2e da query SearchVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Criação do arquivo SearchVideo.graphql para testes](../m20-api-graphql-video/f337-m20-a05-criacao-do-arquivo-searchvideo-graphql-para-testes.md) · [Implementação da query SearchVideo](../m20-api-graphql-video/f337-m20-a07-implementacao-da-query-searchvideo.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e nessa aula nós implementaremos a classe Search Vídeo Teste, onde nós teremos todos os cenários de teste para a busca de vídeos através da nossa API GraphQL. Os cenários que nós utilizaremos, os exemplos, serão os mesmos que nós utilizamos no módulo anterior para os testes de integração. Então é por isso que eu nem vou perder muito tempo explicando esses cenários, eu simplesmente vou colar aqui o conteúdo dessa classe, lembrando que todo o código está disponível lá no nosso repositório, mas claro que nós vamos aqui passar por esses testes para nós entendermos o que está acontecendo. Primeiro nós precisamos importar os usings que nós estamos utilizando aqui, beleza, deixa eu fechar aqui essa aba, agora vamos verificar esse problema aqui, nós precisamos criar um alias, repository.dtos, vamos aqui então colocar um using, repository.dtos, fsequidflix.catalog, domen.repository.dtos, beleza.

**[00:56]** Já temos aqui agora a nossa classe sem nenhum erro de compilação, e agora nós vamos entender os cenários. Primeiro nós temos um cenário onde nós passamos um termo de busca e passamos informações de paginação, então nós verificamos se a quantidade de termos retornada foi a quantidade correta e nós verificamos também a propriedade total, que indica quantos documentos que deram match com aquela busca, porém a quantidade de itens retornada, a quantidade de itens retornada, melhor dizendo, ela vai depender dos parâmetros de page e per page, beleza. Aqui nós primeiro indexamos os documentos que nós queremos, então nós temos uma lista de vídeos aqui, uma lista de filmes, com os mesmos exemplos novamente, que nós utilizamos no módulo anterior, nós indexamos todos esses documentos, nós damos um refresh aqui para garantir que nós vamos obter todos os documentos salvos lá no Elasticsearch a partir da próxima busca, e nós então utilizamos aqui o search video da nossa GraphQL Client, tá, esse search video, lembrando, está disponível porque nós criamos esse arquivo GraphQL aqui na aula anterior, quando nós compilamos o projeto, automaticamente a query que nós definimos aqui neste arquivo, ficou disponível para nós, e é por isso que agora nós conseguimos aqui chamar search video .executeAsync, passando todos os parâmetros que nós definimos nos nossos inline data, beleza. Depois disso nós verificamos as propriedades, nós verificamos aqui a quantidade de itens, nós verificamos, na verdade verificamos primeiro né, se o items ele não é nulo, depois verificamos currentPage, prePage, total, e a quantidade de items, então nós iteramos sobre esses itens para nós verificarmos se os valores de cada propriedade foram

**[02:39]** retornados corretamente, então é um cenário bem simples aqui, é um cenário que garante que de fato a nossa busca está funcionando, e logo em seguida nós temos um outro método, onde nós validamos a ordenação, então nós recebemos como parâmetro o orderBy e o direction, nós fazemos um processo semelhante né, primeiro nós indexamos uma lista de vídeos de exemplo, nós vamos no refresh, nós utilizamos aqui sempre o page1, nós não estamos interessados na paginação, então é por isso que nós pegamos a primeira página, e nós setamos o prePage como sendo igual a examplesCount, para a gente ter certeza que todos os itens serão retornados na primeira página, em seguida nós faremos alguns mapeamentos aqui, já que nós temos uma diferença entre o searchOrder que nós estamos utilizando aqui do nosso repositório, isso, o searchOrder do nosso repositório, o direction, e o direction do nosso GraphQL, já que quando nós utilizamos o Strawberry Shake, ele cria novos enums de acordo com o que nós definimos lá no nosso esquema, então é por isso que nós temos dois searchOrder, um searchOrder do GraphQL e um searchOrder do repositório, são dois enums diferentes, apesar de terem os mesmos valores, beleza, depois disso nós fazemos um clone da nossa lista de exemplos, nós precisamos desse clone, porque nós precisamos ordenar primeiramente, de acordo com esses parâmetros, nós passamos aqui o orderBy e o direction, nós ordenamos essa lista, obtemos ela e setamos aqui no expected list, em seguida nós fazemos de novo a mesma chamada ao searchVideo, e depois nós verificamos cada propriedade e

**[04:20]** verificamos aqui através de um for tradicional, se os itens eles estão na ordenação correta, porque nós verificamos aqui o outputItem como sendo o item no índice i, e verificamos o expected como sendo o expected também no índice i, então nós garantimos que se todas as propriedades aqui são iguais, isso significa que os vídeos estão na ordem correta, na ordem que nós de fato esperávamos, beleza, e dessa forma nós finalizamos mais uma aula, na próxima aula nós iremos trabalhar no nosso API Adapter, para de fato nós conseguimos executar esses testes e verificarmos se a nossa API está funcionando da forma como nós gostaríamos, eu espero que você tenha gostado, vejo você na nossa próxima aula.

---

← [Criação do arquivo SearchVideo.graphql para testes](../m20-api-graphql-video/f337-m20-a05-criacao-do-arquivo-searchvideo-graphql-para-testes.md) · [Implementação da query SearchVideo](../m20-api-graphql-video/f337-m20-a07-implementacao-da-query-searchvideo.md) →
