---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 5
titulo: "Melhorando a performance com DataLoaders"
duracao: "05:39"
status: transcrita
conteudo_id: 12322
video_id: "16756579-f049-4fec-89e6-4a9e383c8f0c"
temas: []
---

# Melhorando a performance com DataLoaders

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Implementação da query SearchGenre](../m11-api-graphql-genero/f337-m11-a04-implementacao-da-query-searchgenre.md) · [Testes unitários do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a06-testes-unitarios-do-use-case-getgenresbyids.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós vamos começar a falar sobre data loaders. Nós vamos entender qual o problema que os data loaders podem resolver. Primeiro vamos voltar nos conceitos de GraphQL e entender a seguinte possibilidade. Nós podemos em uma única requisição, em um único request, fazer chamadas a mesma query diversas vezes. Então nós temos aqui, como exemplo, a query hero. Essa query espera um parâmetro, que é o parâmetro episode, e ela nos retorna qual é o herói relacionado àquele episódio. Nós poderíamos aqui, por exemplo, fazer uma requisição para obter o herói do episódio empire, e depois fazer uma outra requisição para obter o herói do episódio jedi. Mas, para facilitar, para nós termos uma melhor performance, nós podemos fazer isso em uma única requisição.

**[00:48]** Basta nós especificarmos um alias para cada uma dessas queries, e aí o back-end vai nos retornar essas duas informações, o resultado dessas duas queries, também em um único response, como nós temos aqui. Beleza, nada demais. Da forma como nós construímos as nossas queries até aqui, nós podemos fazer algo semelhante. Nós podemos fazer uma busca, ou fazer diversas buscas, diferentes em uma única requisição. Qual é o problema disso? O problema é que nós vamos ter ali uma ida ao nosso banco de dados, uma query lá no elasticsearch, para cada uma dessas queries, para cada um desses alias. Não seria muito mais interessante se nós tivéssemos a possibilidade de agrupar todos esses parâmetros, fazer uma única chamada ao nosso banco de dados, e depois retornar isso de uma única vez?

**[01:38]** Bom, com certeza nós teríamos uma performance muito melhor. Imagina que nós temos aqui, para essa requisição, sendo chamada essa query 20 vezes, por exemplo. Imagine um cenário onde um cliente deseja fazer uma chamada em batch, ele deseja carregar os dados em batch. Nós teríamos 20 vezes o nosso back-end fazendo uma requisição ao nosso banco de dados. Então nós teríamos aí uma performance não tão legal. E aí que vem a ideia do data loader. Com os data loaders, nós conseguimos agrupar todas essas requisições, e conseguimos tratá-las como se fosse uma requisição única. Por exemplo, aqui na documentação do Hot Chocolate, nós temos o GetPerson. O GetPerson é uma query que recebe um ID.

**[02:25]** Porém, ao invés de nós chamarmos diretamente o nosso use case, nós estamos utilizando um PersonBatchDataLoader, onde nós damos um load async no ID. E o que esse cara faz? O que é esse PersonBatchDataLoader? Isso daqui é uma classe que implementa ou que estende BatchDataLoader de String e Person. String, porque é o ID, o ID da pessoa, é o tipo do ID que nós estamos recebendo nessa query. E Person, que é de fato o tipo de dados que nós estamos aqui esperando retornar nessa query. E quando nós implementamos o BatchDataLoader, nós precisamos aqui implementar o método LoadBatchAsync. E esse método, ele nos entrega um ReadOnlyList com todas as keys.

**[03:11]** Então, quando nós damos um LoadAsync aqui, na verdade, nós estamos acumulando essas keys, e depois o próprio Hot Chocolate, ele chama o LoadBatchAsync com todas as keys acumuladas. E aí nós podemos ter uma chamada ao nosso repositório ou ao use case, que espera uma lista de keys ao invés de um único ID, certo? E aí nós precisamos transformar esse retorno aqui num Dictionary, para que o Hot Chocolate saiba qual resposta é relacionada a qual ID, e consiga retornar essa resposta para os alias que o cliente especificou, para que a gente consiga diferenciar uma query da outra. E bom, essa daqui é uma das formas que nós conseguimos fazer isso, porém nós temos uma outra forma mais simples aqui, que seria sem precisar criar essa classe, nós podemos utilizar um Delegate.

**[04:00]** Nós utilizamos um ResolverContext, que nós recebemos aqui como parâmetro no nosso GatePerson, que é injetado para nós a partir de injeção de dependência, e nós utilizamos o BatchDataLoader e criamos um Delegate aqui para fazer a lógica da chamada ao nosso use case, ao nosso repositório, então transformarmos o resultado em um Dictionary. E só essa alteração aqui já nos entrega uma performance muito melhor. Bom, para nós fazermos isso para o Search, eu acho que a gente não conseguiria fazer isso de uma forma muito simples, porque primeiro nós estamos trabalhando com paginação diferente, então como nós íamos em uma única query lá no Elasticsearch, trazer resultados paginados de uma forma diferente, e cada termo tem uma paginação diferente, pode ter uma ordenação diferente, então assim, não compensa nós criarmos um BatchDataLoader para o Search.

**[04:50]** Então eu pensei em nós criarmos um outro use case, que seria um use case que faz uma busca por um Batch de IDs, então um GetGeneratedByIDs, e aí sim nós conseguimos com esse use case criar um DataLoader para nós simplificarmos esse conceito. A ideia é nós podermos fazer o seguinte, nós podemos executar uma query passando o ID, e nós podemos fazer isso várias vezes, e quando essa requisição chegar ao nosso back-end, a gente simplesmente faz uma única query ao Elasticsearch. Então a ideia é essa, a ideia é nós termos um GetGeneratedByIDs, nós implementarmos isso, criarmos os testes, e assim por diante. Então nós começaremos a trabalhar nesse novo use case na próxima aula.

**[05:36]** Eu espero que você esteja gostando, e nós nos vemos lá.

---

← [Implementação da query SearchGenre](../m11-api-graphql-genero/f337-m11-a04-implementacao-da-query-searchgenre.md) · [Testes unitários do use case GetGenresByIds](../m11-api-graphql-genero/f337-m11-a06-testes-unitarios-do-use-case-getgenresbyids.md) →
