---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Video"
aula: 2
titulo: "Definição do Schema"
duracao: "05:37"
status: transcrita
conteudo_id: 12740
video_id: "9dccf854-c9a1-455f-b46d-037b04403b00"
temas: []
---

# Definição do Schema

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Video](f337-m20-api-graphql-video.md)

← [Introdução](../m20-api-graphql-video/f337-m20-a01-introducao.md) · [Atualização do Schema no projeto de testes e2e](../m20-api-graphql-video/f337-m20-a03-atualizacao-do-schema-no-projeto-de-testes-e2e.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nesta aula nós vamos atualizar a nossa API com GraphQL. Então vamos lá, vamos abrir aqui o projeto de API, onde nós temos vários diretórios, nós podemos ver aqui que nós estruturamos o nosso projeto de API de acordo com o agregado, então nós vamos criar aqui uma nova pasta, porque agora nós trabalharemos com o agregado de vídeos, então teremos aqui vídeos. Bom, vamos dar uma olhada aqui em James, em James nós temos GenryPayload, que representa o retorno da nossa entidade, o retorno das informações que nós teremos aqui na busca de gêneros, nós temos GenryQueries, que são as operações que nós permitiremos que o usuário realize, que são os campos, né, quando nós utilizamos a nomenclatura de GraphQL, e nós temos o SearchGenryPayload, que é uma classe aqui que encapsula os nossos itens, que encapsula todos os itens ou todos os gêneros que nós estamos retornando, e nós colocamos também as informações de paginação aqui do lado de fora, beleza? Teremos uma abordagem semelhante aqui, então nós vamos criar essas três classes dentro da pasta vídeos, nós teremos aqui primeiro vídeoPayload, em seguida nós teremos SearchVideoPayload, e por fim nós teremos VideoQueries, seguindo aqui o mesmo padrão de nomenclatura. Vamos primeiro trabalhar na classe VideoPayload, que é uma classe que não tem segredo, que é simplesmente o módulo de vídeo que nós já criamos, tanto no domínio, como na camada de aplicação. Por isso eu vou copiar aqui toda a definição que nós teremos do nosso Payload, e nós vamos revisar aqui o que nós temos. Primeiro eu vou importar

**[01:42]** os uses que nós precisamos importar, beleza? Temos aqui todos eles importados, então nós temos as propriedades básicas aqui de vídeo, ID, título, descrição, ano de lançamento, duração, data de criação, Rating, a URL da Thumb, da ThumbHalf, do Banner, a URL principal da nossa mídia, o Trailer, e nós temos também os relacionamentos, com categorias, gêneros e CastMembers, e aqui você pode observar também que eu criei classes adicionais para cada um dos relacionamentos, tá? Então tem um vídeo categoria Payload, um vídeo gênero Payload, e um vídeo CastMember Payload. Lembrando que neste caso nós temos uma propriedade adicional, que é a propriedade Type. Além disso, eu criei também um método estático aqui, que nos permite transformar um vídeo ModelOutput, que é o retorno do nosso UseCase, em um vídeo Payload, que é o que nós vamos retornar na nossa API GraphQL.

**[02:38]** Então, beleza, já temos aqui a nossa classe principal, o nosso vídeo Payload, agora nós teremos o SearchVideoPayload, que vai ser uma classe também muito semelhante a SearchDingPayload, e por isso eu vou copiar aqui a definição dessa classe. Bom, na verdade, eu adicionei aqui um trecho de código a mais, eu adicionei o SearchVideoPayload aqui dentro, então deixa eu remover, e agora eu vou colocar aqui dentro da classe correspondente. Então, deixa eu pegar aqui a definição desta classe, e nós temos o SearchVideoPayload, que implementa SearchPayload, que é uma classe que nós criamos aqui para auxiliar na criação dessas classes de Search, e nós temos o método fromSearchListOutput, onde nós recebemos o SearchListOutput, divide o ModelOutput, e fazemos essa transformação, inclusive utilizando o método que nós implementamos lá em VideoPayload. Beleza? Então, até aqui nós tratamos simplesmente de conversão de classes, de DTOs de uma camada para outra.

**[03:39]** Agora, o mais importante, de fato, é o nosso vídeo Queries, que é onde nós especificamos as queries que nós teremos aqui para a nossa API GraphQL. E nós teremos aqui, simplesmente, o GetVideosAsync, que eu vou copiar e colar aqui dentro. Deixa eu só importar as referências que nós precisamos. E, bom, então, o nosso campo será o campo vídeos. Lembrando que o HotChocolate vai ignorar esse Get, vai ignorar o Async, e vai colocar tudo em letras minúsculas. É por isso que nós vamos conseguir acessar este método aqui, através da palavra-chave vídeos, que é o nome do nosso campo. Temos todos os parâmetros, PagePerPage, Search, SearchDirection, e recebemos também o documento SelectionToken, e nós recebemos aqui, do nosso ServiceProvider, o IMediator, para que a gente consiga enviar a nossa requisição lá para o nosso UseCase. Dessa forma, nós já temos definido aqui o nosso GetVideosAsync.

**[04:38]** Nós precisamos somente do seguinte. Vamos dar um ProNewModImplemented aqui, só para nós não termos um erro de compilação. E nós vamos dar uma chamada de GenericQueries, para nós pegarmos essa anotação aqui, que ela é obrigatória quando nós estamos definindo as nossas queries. Então é o ExtendObjectType. E bom, com isso, nós já conseguimos aqui na nossa classe Program fazer o seguinte. Eu vou duplicar aqui essa linha 31, que é a linha AddTypeExtension, e vou adicionar PageQueries, registrando assim as nossas queries, e agora essas queries já estarão expostas aos usuários, tá? E beleza, essa é a ideia dessa aula. Nós já definimos aqui toda a estrutura da nossa IP GraphQL, a forma como ela deve ser agora. E na próxima aula, nós já iremos trabalhar com essa nova estrutura, começando, claro, pelos testes. Eu espero que você tenha gostado, e nós nos vemos na nossa próxima aula.

---

← [Introdução](../m20-api-graphql-video/f337-m20-a01-introducao.md) · [Atualização do Schema no projeto de testes e2e](../m20-api-graphql-video/f337-m20-a03-atualizacao-do-schema-no-projeto-de-testes-e2e.md) →
