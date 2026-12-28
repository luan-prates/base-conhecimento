---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 10
titulo: "Atualizando o schema GraphQL para os testes"
duracao: "05:59"
status: transcrita
conteudo_id: 12327
video_id: "2584f4ef-7704-49cf-97d7-242d7296fe9b"
temas: []
---

# Atualizando o schema GraphQL para os testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Implementando GetGenresByIds no repositório](../m11-api-graphql-genero/f337-m11-a09-implementando-getgenresbyids-no-repositorio.md) · [Testes e2e da query GetGenresById](../m11-api-graphql-genero/f337-m11-a11-testes-e2e-da-query-getgenresbyid.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos criar os testes end-to-end para a operação de busca de gênero pelo IDE que nós iremos adicionar na nossa API relacionado ao use case que nós acabamos de criar, o get-genres-by-ids. Para isso é preciso que no nosso projeto de testes end-to-end o arquivo schema.graphql seja atualizado. Nós temos por enquanto somente duas queries, que são as queries de categorias e de gêneros. Nós não temos a query de busca pelo IDE. Para que a gente atualize, nós vamos fazer como nós fizemos para a busca de gêneros, nós iremos navegar até o nosso projeto de API, aqui em genry-queries, nós iremos adicionar a nossa query de busca pelo IDE, sem implementação por enquanto, só para que a gente consiga atualizar o nosso schema. Então nós iremos aqui adicionar um método público assíncrono, que retorna um genry-payload, o nome desse método será get-genry-assync, e esse método ele espera receber como parâmetro o ID do tipo guide, e também o cancelation-token, já que nós estamos trabalhando com o método assíncrono. Por enquanto vamos lançar o node implemented exception, beleza, e agora eu vou rodar a aplicação. Para isso é preciso que os containers do Elasticsearch e do Kafka estejam rodando, estejam de pé na nossa máquina, eu já fiz isso, e agora que a nossa aplicação já foi iniciada, eu posso navegar até o terminal, acessar a pasta do nosso projeto de testes end-to-end, e rodar .NET GraphQL Update. E agora o nosso schema foi atualizado, se nós olharmos aqui no arquivo schema.graphql, nós temos uma nova query, que é a query genry, onde nós precisamos obrigatoriamente passar um ID.

**[01:43]** Perfeito, já temos o nosso schema atualizado, agora trabalhando nos testes propriamente ditos, nós podemos adicionar aqui uma nova, uma nova passa, um novo diretório abaixo de genrys, que será o diretório getgenrysbyids, e nós iremos aqui adicionar um arquivo GraphQL. O nome desse arquivo também será getgenrysbyids, e aqui dentro nós vamos colocar a definição da nossa query. Podemos colocar o nome que nós desejarmos, eu vou colocar getgenrysbyids para manter o padrão, e aqui nós teremos, a ideia é que a gente teste várias chamadas dessa mesma query, várias chamadas da query de genry que nós acabamos de definir. Então, nós vamos fazer o seguinte, nós teremos aqui primeiramente genry, nós vamos passar um ID qualquer, e esse ID ele vem dos parâmetros da query, então nós teremos aqui genry id 1, será do tipo UIID, e será um parâmetro obrigatório. Nós podemos pegar esse cara, e passar ele aqui para dentro, tá? E em seguida nós podemos colocar os campos que nós queremos que seja retornado, então nós vamos colocar aqui todos os campos, IDNames, ActiveCreatedAt, e Categories, beleza? E agora nós precisamos dar um alias para o retorno dessa query, porque nós teremos mais de uma chamada para a mesma query, então nós teremos aqui genry 1, e vamos atribuir ao retorno dessa query. Perfeito, vamos adicionar uma nova chamada à query genry, nós teremos agora genry 2, e nós vamos chamar aqui genry novamente, ID, e nós vamos passar um outro ID. Vamos passar aqui agora o genry id 2,

**[03:27]** e nós vamos aqui, diferente da primeira query, nós vamos retornar simplesmente o name, para mostrar que nós temos total flexibilidade com a forma como nós obtemos os dados a partir de uma chamada GraphQL. Bom, nós poderíamos ter várias outras chamadas aqui, poderíamos ter 20 gêneros, por exemplo, porém eu acho que esses dois casos aqui já são suficientes para mostrar o funcionamento dos data loaders, e até para mostrar o funcionamento das chamadas GraphQL, o que nós conseguimos fazer com essas APIs GraphQL, beleza? Se nós darmos um build aqui na nossa solution, vamos lá, build solution, nós iremos verificar aqui que, se nós olharmos os logs, nós temos catalog client started, generate catalog client started, e depois completed, ou seja, toda vez que nós damos um build no nosso projeto, ele verifica os arquivos GraphQL aqui dentro, e ele atualiza o nosso client. Nós podemos verificar isso se nós navegarmos até o nosso genry fixture, onde nós obtemos aqui o nosso GraphQL client, e nós podemos chamar aqui o GraphQL client, e nós veremos que agora nós temos um get genrysById, se nós chamarmos aqui o chasync, nós podemos informar um GMA de 1, um GMA de 2, e um cancellation token, e nós receberemos como retorno um operation result de I get genrysById result, que nos retornará os nossos dois gêneros, tá?

**[04:57]** Então, como exemplo, vamos colocar aqui, guide-empty e guide-empty, nós teremos aqui o nosso var result, certo? Essa operação é assíncrona, então nós podemos chamar aqui um getAwaiter e um getResult. Agora, esse result, se nós olharmos, nós temos aqui o data, e nós vamos ter genry1, com todas aquelas propriedades que nós temos, createdAt, categories, exactive, name, id, e assim por diante, porém, se nós vermos aqui em genry2, nós temos simplesmente o name, então ele cria tudo que nós precisamos, de acordo com o que nós definimos lá no nosso arquivo GraphQL. Beleza, nós já temos então aqui o nosso client atualizado, já temos tudo pronto para nós criarmos o nosso teste, mas para que a gente não tenha uma aula muito longa, por enquanto será isso, na próxima aula, de fato, nós utilizaremos o nosso client nos nossos testes. Eu espero que você tenha gostado, e nós nos vemos na nossa próxima aula.

---

← [Implementando GetGenresByIds no repositório](../m11-api-graphql-genero/f337-m11-a09-implementando-getgenresbyids-no-repositorio.md) · [Testes e2e da query GetGenresById](../m11-api-graphql-genero/f337-m11-a11-testes-e2e-da-query-getgenresbyid.md) →
