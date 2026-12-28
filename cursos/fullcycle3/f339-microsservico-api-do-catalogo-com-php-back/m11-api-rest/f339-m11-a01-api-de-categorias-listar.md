---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "API Rest"
aula: 1
titulo: "Api de categorias listar"
duracao: "10:01"
status: transcrita
conteudo_id: 11210
video_id: "bc4ab7c2-7410-4548-897c-3893f42dc9eb"
temas: []
---

# Api de categorias listar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [API Rest](f339-m11-api-rest.md)

← [Criando query de listar categoria com graphql](../m10-graphql/f339-m10-a05-criando-query-de-listar-categoria-com-graphql.md) · [Api listar categoria pelo id](../m11-api-rest/f339-m11-a02-api-listar-categoria-pelo-id.md) →

## Transcrição

**[00:00]** Continuando, agora o que é que a gente vai fazer? Justamente criar a nossa API. Então, para isso a gente começa aqui a criar a nossa rota. NeedRoutes.API. Lembrando que eu vou seguir essa estrutura de full do largo que ele dá para a criação de rotas de API. Então, se eu conferir aqui dentro de Providers, App, Providers, nós temos nosso RouteSourceProvider e ele define nossas rotas de API com o prefixo API. Se eu quiser não trabalhar com essas rotas web, que faria sentido também, remover isso aqui e remover esse prefixo, ou deixar o prefixo, tanto faz, faria certo também. Então, eu vou deixar de full, de forma que para acessar nossas APIs, coloca o entry point do nosso projeto, barra, API. Se eu usar aqui, a primeira coisa que eu vou fazer aqui é dar uma rota barra mesmo, simplesmente, para dar um response.

**[00:56]** Isso, só para justificar que está respondendo. Perfeito, aqui a gente pode até trabalhar com o AeroFunction, posso deixar esse aqui mais simples. Então, se eu acessar o nosso projeto agora, barra, API, ele já dá esse nosso response aqui. Eu removo esse quest para dar uma limpada aqui e vamos definir nossa rota e categoria. Vamos ajeitar um get, categories, e aqui a gente atrase o nosso controller, que eu ainda não criei esse controller, que é o nosso CategoryController e o método index, tanto faz, o nome do método aqui.

**[01:56]** Vamos criar esse controller, posso até que deixar ele com o prefixo for APIController, acessar o nosso projeto, vamos criar esse category então, PHP, artisan, leio aqui dois pontos, controller, vai ficar dentro de API, com este nome aqui. Fica redundante, o nome do controller, dentro de um namespace controller, API, enfim. Ficou API e API. Agora a gente importa esse cara, importou aqui bonitinho para mim, e vamos implementar o nosso método index, para fazer a listagem. Então o que a gente pode fazer aqui ó, public function, index, que é a listagem de todas as nossas categorias, aqui eu vou ajeitar aquele request, porque eu vou precisar dele para pegar o filtro, o parametrofilter, que eu posso enviar para cá, agora a gente pega o nosso useCase, eu posso injetar o nosso useCase aqui, fica mais fácil para a gente, que é o que lista todas as categorias, que é o cat, all, vai colocar o nosso useCase mesmo, o nome dele, a gente tem muita coisa já, muito recurso.

**[03:14]** O nosso useCase, findCategories, a gente pode injetar aqui ó, findCategories useCase, useCase, a gente tem o nosso useCase, o nosso metadequilt, nesse metadequilt a gente passa o nosso DTO, beleza, então a gente pega o nosso new, input, categories, DTO, e nele a gente passa o nosso filter, o filtro eu posso pegar o nosso request, pegando aqui ó, um parametro, que eu vou definir como filter, ou um valor de full de vazio, que a gente nunca vai ter erro, aqui nós temos o nosso response, é o response de todas as nossas DTOs de saída, tem aquele response items, eu dou um DTO de saída, então por enquanto é só dar um dedo aqui ó, response items, beleza, e para testar esse daqui, existe uma extensão aqui no VS Code, chamada Thunderclient, deixa eu ver se eu tenho ela instalada aqui, a gente vai instalar ela, Thunderclient, não temos nem o nosso remote container, então vou fazer a instalação dela aqui, obviamente você pode tirar o postman também, fica até mais fácil de reaproveitar, a vantagem do Thunderclient é que eu consigo testar dentro do próprio VS Code, vou dar um client aqui de teste,

**[04:57]** ele queria aqui ó, uma nova opçãozinha, nova extensão aqui, vou abrir ele aqui ó, vai mudar essa parte, é tipo o postman mesmo, aí a gente faz uma nova requisição, um new request, um request com o verbo HTTP GET, para o nosso projeto, que é HTTP, response, barra, barra, local host, na porta 8.1, vamos fazer aqui só para rota barra, para ver se está respondendo certinho, manda enviar, vou dar um erro aqui, vou abrir aqui no navegador só para ver se está tudo certo, o 8.1 está respondendo, barra e API, está certo.

**[05:54]** Aqui eu acho que o problema, na verdade, é porque eu estou fazendo dentro do VS Code, e como essa extensão está instalada dentro de um remote container, esse local host está prendendo o próprio container, e ele não responde nessa porta, vai ter que colocar o IP da minha máquina aqui e daria mais trabalho, enfim, então o que eu vou fazer? Vou fazer esse teste aqui utilizando o próprio postman mesmo, vamos abrir aqui o postman, deixa tudo certo no postman mesmo, vamos criar um novo workspace, tudo certinho, invento o workspace, crio um novo workspace, criei bonitinho, e agora a gente faz a nova request, vamos ver se está respondendo, criei bonitinho, e agora a gente faz a nova request, localhost, 8.1, barra, API, um verbo GET, está respondendo bonitinho, tudo certinho, beleza, e agora se eu faço barra, pegou essa que a gente criou lá, já está aqui, já está aqui, ele deu o nosso responso certinho também, as nossas categorias, beleza, então agora o que a gente pode fazer?

**[07:14]** eu dou um retorno disso daqui, ele já faz a conversão em diesel, uma especificação do próprio Largo, ele consegue converter esses dados em diesel, tudo certinho, e para finalizar, a gente joga isso aqui para um resource, porque aí a gente consegue padronizar esses retornos, então o que a gente faz aqui? vou criar um resource, PHP Arts, leio aqui dois pontos, resource, vou chamar ele de categoria, resource, e agora a gente retorna esse cara aqui, no categoria, resource, para padronizar isso, vou mandar uma collection, passando o nosso response itens para lá, vai dar um erro provavelmente, vamos ver se vai dar erro mesmo, deu um erro aqui, importante a gente ver o erro, não chegou a dar erro não, deu erro sim, está aqui, porque a gente mandou para lá um array de objetos, e ele espera um array de dados, uma collection array de dados, porque eu estou passando na collection, o que eu posso fazer? vem aqui nesse cara que a gente acabou de criar, e aqui a gente retorna os dados um a um, fica mais fácil, também a gente consegue mudar o nome das colunas, para chamar de id, para chamar de identify, se eu quiser, aí depende muito do teu contrato com o fonte-end, então aqui a gente retorna, id, id, e para terminar a coluna, eu também poderia pegar o próprio dado que vem aqui, e fazer um, e converter isso para colete aqui, colete, então retorna colete, passando os dados,

**[08:58]** outra opção, mas acho que assim faz mais sentido, então a gente retorna o id, o name, a gente retorna aqui a description, retornamos também, que mais a gente tem? e por aí vai, se eu quiser formar essa data em um formato diferente, eu poderia formatar aqui, e bota aqui no postman, vamos novamente para ver, aqui ó, agora sim, a gente tem os dados retornados o jeito que tem que ser, dentro de data, nós temos todos os dados aqui, com todas as informações aqui, se eventualmente tivesse outras informações que seriam relevantes, a gente mandaria aqui junto dentro desse nosso response, retornar o id, o name, a description, executive, e é isso que a gente precisa retornar, então a nossa API está pronta, depois só fazer uns testes para ver se está tudo certinho aqui.

---

← [Criando query de listar categoria com graphql](../m10-graphql/f339-m10-a05-criando-query-de-listar-categoria-com-graphql.md) · [Api listar categoria pelo id](../m11-api-rest/f339-m11-a02-api-listar-categoria-pelo-id.md) →
