---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Membro de Elenco"
aula: 1
titulo: "Introdução e definição do Schema"
duracao: "06:00"
status: transcrita
conteudo_id: 12705
video_id: "7a6a61ee-146f-43e7-97a9-0ef2673ff6aa"
temas: []
---

# Introdução e definição do Schema

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Membro de Elenco](f337-m16-api-graphql-membro-de-elenco.md)

← [Implementação do SearchCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a08-implementacao-do-searchcastmember.md) · [Atualização do Schema no projeto de testes e2e](../m16-api-graphql-membro-de-elenco/f337-m16-a02-atualizacao-do-schema-no-projeto-de-testes-e2e.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais um módulo aqui do nosso curso e neste módulo nós iremos alterar a nossa API GraphQL para agora expor uma nova query. Nós exporemos a query SearchCastMember. Então, relacionado ao agregado de CastMember, de membro de elenco, nós teremos simplesmente essa única operação. Nós teremos somente SearchCastMember porque nós não precisamos de mutações e não precisamos de queries adicionais. Lá para categorias nós criamos algumas mutações, mas simplesmente para exemplificar. E para gêneros nós também criamos uma query adicional para mostrar o conceito de data loaders. Mas agora que nós já temos esses conceitos, basta nós focarmos naquilo que nós precisamos, certo? Então, vamos lá! Nós iremos trabalhar aqui no nosso source do projeto e aqui no projeto de API nós iremos modificar o nosso esquema.

**[00:48]** Nós iremos adicionar essa nova operação com os tipos relacionados ao esquema da nossa API GraphQL. Então, vamos lá! Para isso nós precisamos adicionar aqui um novo diretório, que será o diretório para CastMembers. E aqui nós teremos três arquivos, seguindo o mesmo padrão que nós já seguimos para as demais entidades, os demais agregados. Nós teremos primeiro uma classe que representa o payload dos membros de elenco. Então, nós teremos aqui CastMemberPayload, beleza? Então, será uma classe. Nós teremos uma outra classe, que será a classe SearchCastMemberPayload, que é como se fosse um wrapper, como se fosse um agregador onde nós teremos primeiras informações de paginação. Então, nós teremos uma propriedade Items com todos esses CastMembersPayload.

**[01:37]** Beleza? Nós teremos agora, por fim, uma última classe, que será a classe CastMemberQueries. Aqui é onde nós vamos especificar as operações, no nosso caso, simplesmente a operação de SearchCastMember. Vamos definir as propriedades do CastMemberPayload, que são as mesmas propriedades com as quais nós trabalhamos até aqui, tá? Que é o id, o nome, o CastMemberType e a data de criação. Estamos deixando aqui o set privado, não teria muita necessidade, mas nós podemos deixar privado, e nós teremos um método estático aqui para transformar o CastMemberModelOutput, que o nosso use case retorna, em uma instância de CastMemberPayload. O SearchCastMemberPayload também é uma classe muito simples, onde basta nós estendermos de SearchPayload, que é uma classe abstrata que recebe aqui um tipo genérico, tá?

**[02:28]** Então, vamos se lembrar aqui, nós temos as informações de paginação, o CurrentPage, o PerPage e o Total, e temos a propriedade Items, que é um ReadOnlyList de T-Payload, que é o tipo que nós passamos aqui no nosso caso, CastMemberPayload. Beleza, teremos métodos aqui também, teremos um método, na verdade, aqui dentro, e outro método aqui em CastMemberPayload, mas faremos isso mais adiante. E agora nós vamos definir a nossa operação. Então, nós teremos aqui um método, que será o método GetCastMembersAsync. Esse daqui vai ser o nosso método. E o nome do método, como você já sabe, como eu já expliquei, é muito importante, porque ele define a operação que o usuário vai chamar quando estiver interagindo com a nossa API GraphQL.

**[03:13]** Aqui nesse caso, nós teremos o seguinte, nós teremos que essa operação, as informações de CastMembers serão expostas a partir da query CastMembers, tá? Então, nós sabemos aqui que o client que nós estamos utilizando, o Packaging, na verdade, que é o HotChocolate, ele vai ignorar o Get, vai ignorar o Async e vai colocar aqui o C em minúsculo, tá? Isso automaticamente, de acordo com as convenções. Beleza, precisamos aqui agora informar quais são os parâmetros. Primeiro, nós vamos precisar aqui de um service, tá? Um service que vai ser o Mediator, beleza? Quando nós colocamos essa anotação de service, essa informação não fica exposta. Então, nós não teremos isso exposto lá no nosso esquema.

**[03:58]** Isso aqui é simplesmente para que a gente consiga executar a nossa lógica. Então, eu vou colocar aqui Mediator. E agora sim, nós teremos os nossos parâmetros. Nós teremos aqui, primeiramente, um page. Então, qual é a página que o usuário deseja obter. Nós teremos a quantidade de itens por página. Teremos aqui o per page, com o valor default 10. Nós teremos, em seguida, um search, que vai começar aqui com o valor default de vazio. Teremos o sort, beleza? Opa, deixa eu colocar aqui certo. O sort. Teremos a direção. E, por fim, teremos o nosso cancellation token. Então, vamos colocar aqui cancelation token. E vamos importar o nosso search order.

**[04:45]** Beleza, e aqui nós vamos ter um true, new, not implemented, exception. Porque nós podemos implementar isso somente depois de nós já termos o nosso teste. Mas a definição do esquema já está aqui. É isso que nós precisamos. Claro, nós precisamos também de adicionar aqui uma anotação. Deixa eu verificar aqui qual anotação que é. Essa anotação aqui, que diz que essa classe contém queries do GraphQL. Que devem ser expostas através do nosso esquema. Perfeito, agora nós iremos, para registrar isso, nós precisamos navegar até o nosso program. E aqui nós vamos duplicar essa linha aqui, query, ou melhor dizendo, genry queries. E vamos alterar para cast member queries.

**[05:34]** Beleza, já temos aqui agora o nosso esquema definido. Na próxima aula, nós iremos utilizar esse esquema para atualizar o esquema que está definido lá no nosso projeto de testes em end-to-end. Para que o nosso projeto de testes em end-to-end funcione, é preciso que esse esquema esteja atualizado. Porém, nós faremos isso na nossa próxima aula. Eu espero que você esteja gostando. Nós nos vemos lá.

---

← [Implementação do SearchCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a08-implementacao-do-searchcastmember.md) · [Atualização do Schema no projeto de testes e2e](../m16-api-graphql-membro-de-elenco/f337-m16-a02-atualizacao-do-schema-no-projeto-de-testes-e2e.md) →
