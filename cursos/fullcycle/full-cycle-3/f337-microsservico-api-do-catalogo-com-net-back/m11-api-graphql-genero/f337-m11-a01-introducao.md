---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "API GraphQL - Gênero"
aula: 1
titulo: "Introdução"
duracao: "03:55"
status: transcrita
conteudo_id: 12027
video_id: "79ebfea7-315e-4db5-b966-3c9f31b713c0"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [API GraphQL - Gênero](f337-m11-api-graphql-genero.md)

← [Implementação do SearchGenre](../m10-gateway-de-genero/f337-m10-a09-implementacao-do-searchgenre.md) · [Definindo o Schema](../m11-api-graphql-genero/f337-m11-a02-definindo-o-schema.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais um módulo aqui do nosso curso, e neste módulo nós iremos trabalhar na nossa API GraphQL. Nós vamos adicionar as queries relacionadas a gênero, e nós teremos ali duas queries. Nós teremos a query searchGeneric e teremos uma outra query, sobre a qual nós vamos falar ainda mais adiante, que servirá simplesmente de exemplo para mostrar para você como funciona um beta loader utilizando o hotchocolate, que é o package que nós estamos utilizando aqui para criar a nossa API GraphQL. Então vamos lá, nós não teremos as mutações, porque eu já expliquei que nós teremos as operações de escrita acontecendo simplesmente quando nós recebermos os eventos de atualização do banco de dados para o admin do catálogo de vídeos. Nós criamos as mutações para a categoria simplesmente para exemplificar, para mostrar para você como funciona as mutações utilizando o hotchocolate, e como nós podemos construir isso em .NET.

**[00:51]** Bom, vamos lembrar aqui primeiramente como funcionam os testes end-to-end. Nós estamos trabalhando com TDD, então a nossa preocupação primeira é ter os nossos testes. Vamos aqui abrir o projeto de testes end-to-end, nós temos aqui a nossa pasta GraphQL com a pasta de categorias, temos aqui em common, uma categoria de test fixture, e já vemos algo aqui interessante, que é o nosso catálogo client. E esse cara aqui, ele é o client gerado pelo strawberry shake automaticamente. Esse strawberry shake, ele é o package que nós utilizamos em conjunto com o hotchocolate, que serve para nós consumirmos os recursos expostos pela nossa API GraphQL. Esse cara aqui, ele é gerado automaticamente. Nós simplesmente passamos para ele a URL, a URI da nossa API GraphQL, ele automaticamente baixa o schema para nós, e nós conseguimos criar arquivos GraphQL, especificando as nossas queries e mutations de acordo com esse schema. Então, vamos dar uma olhada aqui, nós temos primeiro o arquivo de configurações, onde nós colocamos aqui a URL, onde a nossa API está exposta, então nós colocamos ela para rodar aqui localmente, nós rodamos um determinado comando que gera para nós todo o schema, que na verdade baixa o schema a partir dessa URL. E o schema, ele está aqui, em schema GraphQL, nós temos a nossa query, temos aqui as nossas duas mutations, os nossos tipos, e assim por diante.

**[02:17]** E aí, nós conseguimos utilizar esse cara da seguinte forma, nós podemos fazer aqui, por exemplo, GraphQL Client, e nós temos acesso a todas as operações, temos, por exemplo, deleteCategoryOperation, e nós podemos utilizá-lo ou executá-lo a partir do comando executeAsync, e ele espera aqui um ID. E essa definição dessa operação, dessa mutação, ela foi definida nesse arquivo deleteCategory GraphQL. Então, o Strawberry Shake, ele automaticamente identifica esses arquivos GraphQL, e ele lê as mutações e as queries que nós realizamos, e dispõe essas operações a partir do seu client, certo? Então, para que a gente consiga expor o Search Genre e utilizá-lo a partir desse client, nós precisamos primeiro definir o nosso schema, nós precisamos atualizar o nosso schema no nosso projeto API. Nós poderíamos fazer isso diretamente nos testes, nós poderíamos ir digitando e ir considerando os resultados de acordo com o que nós já sabemos como funciona, porém nós teríamos vários erros de compilação, nós não teríamos inteligência para nos ajudar. Então, eu acho mais produtivo nós atualizarmos primeiro no projeto API, mesmo que isso vire um pouco as regras do TDD, mas eu acho que vale a pena nós primeiro, então, atualizarmos a API, atualizarmos o nosso schema, criarmos o nosso arquivo GraphQL aqui nos nossos testes, então, criarmos de fato os nossos testes end-to-end. Depois disso, nós de fato implementamos as operações que nós definimos lá na nossa API, beleza?

**[03:50]** Porém, nós faremos isso na nossa próxima aula. Espero que você esteja gostando e nós nos vemos lá!

---

← [Implementação do SearchGenre](../m10-gateway-de-genero/f337-m10-a09-implementacao-do-searchgenre.md) · [Definindo o Schema](../m11-api-graphql-genero/f337-m11-a02-definindo-o-schema.md) →
