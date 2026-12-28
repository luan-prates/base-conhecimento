---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 11
titulo: "Testes e2e da query GetGenresById"
duracao: "06:21"
status: transcrita
conteudo_id: 12328
video_id: "87f3b67d-0271-4c0e-80ca-2f98512e18d7"
temas: []
---

# Testes e2e da query GetGenresById

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Atualizando o schema GraphQL para os testes](../m11-api-graphql-genero/f337-m11-a10-atualizando-o-schema-graphql-para-os-testes.md) · [Implementação da query GetGenresById](../m11-api-graphql-genero/f337-m11-a12-implementacao-da-query-getgenresbyid.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora que o nosso esquema já foi atualizado, nós podemos, de fato, criar a nossa classe de teste. Então, dentro da pasta que nós criamos lá no anterior, a pasta GetGeneriesByIDs, nós iremos adicionar uma nova classe, que será a classe GetGeneriesByIDs com o sufixo de teste. Beleza? Nós vamos aqui definir a nossa collection, e nós vamos utilizar a feature base que nós temos, o Generate Test Feature, que está aqui na pasta Common. Nós iremos declarar esse cara aqui dentro, private read-only, beleza? E nós iremos criar um construtor para nós recebermos essa instância. Para que a gente não se esqueça, nós vamos já definir aqui um IDisposable, a implementação do IDisposable, e nós vamos chamar aqui a nossa FeatureDeleteAll, para garantir que depois da execução de cada um dos cenários, todos os documentos gerados lá no Elasticsearch sejam excluídos.

**[01:02]** E vamos aqui criar de fato o nosso teste. Bom, nós teremos aqui um único cenário de teste, será um teste assíncrono, e o nome desse teste será GetGeneriesByIDsWhenReceivesValidIDsReturnsGeneries. Nós teremos esse único cenário, tá? Não faz nenhum sentido nós criarmos algum outro cenário, acho que esse daqui já é suficiente, e nós vamos colocar aqui o nosso fact e o nosso trait. Opa, deixa eu copiar aqui novamente, fact e trait, beleza? A HeureGraphQLGeneriesGetByIDs, certinho. E o que nós precisamos aqui? Primeiro nós precisamos de chamar o nosso Elastic Client e inserir alguns documentos como exemplo para que a gente tenha algum documento para buscar.

**[01:54]** Então vamos aqui colocar Elastic Client e vamos referenciar fixture.elasticclient, só para facilitar um pouco a nossa vida. Nós vamos obter uma lista de gêneros como exemplo, então nós vamos chamar aqui fixture novamente, getGeneriesModelList, vamos deixar aqui o valor padrão, o count padrão, e agora nós já podemos aqui chamar um await, elasticclient, indexManyAsync, passando os nossos exemplos. Logo em seguida nós vamos chamar aquela operação de refresh, que nós vimos quando estávamos testando o searchAsync, nós vimos que é necessário darmos esse refresh, vamos dar aqui um refreshAsync, beleza?

**[02:39]** Agora nós já temos os nossos documentos lá no Elasticsearch, em seguida nós vamos definir quais são os gêneros que nós desejamos que sejam retornados no nosso teste. Nós teremos aqui o genery 1, que vai ser examples na posição 3, por exemplo, poderia ser qualquer posição, tá? E nós vamos ter aqui o genery 2, e nós vamos colocar examples na posição 5, por exemplo. Perfeito, agora nós já podemos obter o nosso output a partir da chamada do nosso client, então nós teremos aqui await, feature, GraphQLClient, teremos getGeneriesByIDs, e nós vamos chamar aqui o executeAsync.

**[03:24]** Deixa eu só fechar aqui essa janela para facilitar a nossa visualização, nós vamos chamar aqui genery ID1, vamos passar também o genery 2, e vamos passar um cancelationToken None. Certo, eu acho que é somente isso que nós precisamos por enquanto, isso, nossa chamada já é essa, nós já temos o nosso output em mãos, e agora nós esperamos que esse output, claro, seja diferente de nulo, então vamos definir aqui um output should be not null, not be null, beleza, nós esperamos que o nosso data também seja diferente de nulo, então vamos colocar aqui should not be null, e agora nós podemos fazer a comparação de cada uma das propriedades, então nós vamos comparar primeiro a propriedade name, então vamos aqui colocar output.data.generyIDname, should be genery 1 name, nós vamos colocar a mesma coisa, eu acho que eu falei errado, não é genery ID, é genery 1, vamos colocar agora a comparação com a propriedade isActive, beleza, vamos colocar agora para createdAt, nós temos agora, isso daqui para nós não termos um problema no createdAt, vamos colocar um ponto date, nós já fizemos assim algumas outras vezes, por conta da precisão e do formato da data,

**[05:05]** quando nós adicionamos no banco de dados, então nós vamos colocar, vamos comparar simplesmente a data, não precisamos comparar o horário, e agora nós vamos comparar também catégorias, deixa eu colocar de novo, catégorias, e nós precisamos que as catégorias sejam equivalentes, be equivalent to, genery 1, catégorias, beleza, agora para genery 2, nós temos uma única comparação, na verdade nós nem precisamos desse ponto de exclamação aqui, porque esses caras aqui, basta nós colocarmos uma vez, e genery 1 não é nullable, então nós vamos aqui remover, beleza, e por fim, teremos aqui uma comparação de nome, porém para genery 2, então nosso genery 2 aqui, ele deve ser igual a genery 2 que nós adicionamos no Elasticsearch, e bom, a ideia do teste era exatamente essa, então se nós implementarmos a nossa query, e nós obtermos esse mesmo retorno, conforme o que nós salvamos no Elasticsearch, significa que funcionou, tá, o nosso teste está concluído, nós iremos trabalhar na implementação na próxima aula, então vejo você lá.

---

← [Atualizando o schema GraphQL para os testes](../m11-api-graphql-genero/f337-m11-a10-atualizando-o-schema-graphql-para-os-testes.md) · [Implementação da query GetGenresById](../m11-api-graphql-genero/f337-m11-a12-implementacao-da-query-getgenresbyid.md) →
