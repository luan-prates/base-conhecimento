---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de Categória"
aula: 8
titulo: "Polimento dos testes e das configurações"
duracao: "08:35"
status: transcrita
conteudo_id: 11060
video_id: "4073e8a2-f698-434c-9619-6cee6869bc96"
temas: []
---

# Polimento dos testes e das configurações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de Categória](f334-m05-api-graphql-de-categoria.md)

← [Implementando a query de categoria](../m05-api-graphql-de-categoria/f334-m05-a07-implementando-a-query-de-categoria.md) · [Implementando a mutation de salvar categoria](../m05-api-graphql-de-categoria/f334-m05-a09-implementando-a-mutation-de-salvar-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais um vídeo. E no vídeo de hoje, a gente vai polir algumas configurações que a gente fez aqui e os testes que a gente fez do nosso GraphQL. Eu vou ensinar pra vocês uma outra técnica bem bacana, usando variáveis, que é uma funcionalidade muito importante, desde o nosso teste. Perfeito? Então bora lá. O que a gente vai fazer em primeiro lugar pra polir os nossos testes? Em primeiro lugar a gente vai entrar na annotation que a gente criou, que é a GraphQLControllerTest. Daqui eu quero remover essa linha aqui, esse import ObjectWrapperConfig. Por quê? Porque se a gente analisar aqui a annotation do GraphQL, ele já fala que ele configura automaticamente JSONComponent, que é uma annotation utilizada pra customizar o ObjectMapper e pra declarar componentes do ObjectMapper. Aqui no caso a gente tá usando um configuration padrão.

**[01:15]** Então a gente vai simplesmente mudar para JSONComponent e agora sim esse cara passa a ser considerado em alguns lugares importantes e a gente não precisa mais declarar aqui. Aqui no JSONTest também não é necessário. Por quê? Pelo mesmo motivo, se a gente entrar na annotation ele fala a mesma coisa, que ele auto-configura JSONComponent. Então fica mais enxuto, menos uma linha de configuração. Vamos ver se em algum outro lugar tem. Aqui também é a mesma coisa, não precisa. Por quê? Porque o WebMVC também inclui JSONComponent aqui, então também não precisa. É isso aí, beleza. Então agora a gente já deixou um pouquinho mais enxuto. Uma segunda coisa que eu esqueci na última aula é que, vamos lá pro nosso teste. Aqui é importante a gente passar pra ele qual o controller que a gente tá manipulando, que é o da categoria GraphQLController, que é pra ele justamente só injetar este controller aqui e não os outros. Eu só tô testando esse cara em específico.

**[02:47]** E agora sim, por último, o que eu queria ensinar pra vocês. Vamos aqui embaixo. Aqui embaixo a gente tá fazendo, a gente tá trabalhando com categorias dessa maneira e a gente tá trabalhando com vários parâmetros aqui, tá vendo? Vários parâmetros com interpolação de texto. Essa interpolação de texto não é bacana. Por quê? Porque lembra que até comentei lá nas primeiras aulas desse módulo, falando das variáveis, que o objetivo dela é facilitar você usar uma única query e ficar trabalhando com o JSON de variáveis para que o próprio GraphQL entenda e faça a interpolação pra gente. Então, é justamente pra não ter que ficar fazendo na mão essa interpolação pra toda vez que você vai passar uma query, você ficar manipulando a query. Você declara a query uma única vez e só passa os parâmetros, só muda as variáveis. Então, como que a gente vai refatorar pra receber variáveis aqui? Vamos lá, é super simples. Eu vou dar um ctrl-x aqui pra tirar a query e a gente vai usar agora a keyword query e dar um nome pra ela. Então, allcategories.

**[04:15]** E aí a gente vai colocar aqui o... abre e fechar... chaves... colchetes... colchaves... vixi, eu nem sei, tá osso. Mas então, agora sim, declaramos aqui... é super importante dar um nome pra query, inclusive pra facilitar a observabilidade, troubleshooting, etc. Então, é importante fazer isso e aí embaixo vão de fato todas as queries que você quer passar. Então, por exemplo, a gente tá chamando o category aqui, mas poderia ter também castmembers, várias queries sendo executadas, várias informações sendo solicitadas a partir de uma única request pro GraphQL. Só isso que precisa? Não. Agora a gente precisa declarar aqui em cima que essa nossa query recebe parâmetros. Então, como a gente declara esses parâmetros?

**[05:17]** Dólar e aí o nome. Então, dólar search, dois pontos, string. E aí você declara o tipo do parâmetro. Vou mostrar o próximo. Page com dólar, dois pontos, agora deixa eu só ver lá como é que a gente declarou o tipo do nosso querido page. Vamos confirmar aqui. Int, beleza, igual no Kotlin. Int, dólar sign, pair, page, dois pontos, int. Cadê? Search, dois pontos, string e direction. Opa, faltou dólar sign. Dólar sign e aqui dólar sign direction, dois pontos, string também. E aqui embaixo a gente passa dólar sign search, dólar sign page, dólar sign pair page, dólar sign search, dólar sign direction. Perfeito, então a gente captura as variáveis aqui em cima e passa elas aqui embaixo e a gente não precisa mais do formatted. Agora, o que a gente faz? Aqui, antes da gente chamar o execute, a gente vai precisar passar as variáveis. Então, vamos lá. Search, expected

**[06:58]** search, variable, page, expected page, variable, pair, page, expected pair page. Duplicar a linha aqui com ctrl z pra ser mais rápido. Search, expected search e por último, direction e expected direction. Show de bola. Agora, vamos executar todos os testes aqui pra garantir que tá tudo certo, não quebrou nada. Todos os testes passaram e acho que a gente só tem esses testes aqui por enquanto. É isso mesmo, a gente só tem esses testes, mas nada impede né, vamos rodar todos os testes aqui, vou dar um clean pra limpar o cache e test e a gente roda todos os testes da nossa aplicação de novo pra garantir que tá tudo certo. Já passaram 13 né, que são os testes unitários do application e domain e agora sim, todos os testes passaram. Demos uma pulidinha aqui no nosso object mapper, demos uma pulidinha aqui nos nossos testes, agora a gente tá trabalhando com variáveis e demos uma pulidinha aqui também no nosso GraphQLControllerTest. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando a query de categoria](../m05-api-graphql-de-categoria/f334-m05-a07-implementando-a-query-de-categoria.md) · [Implementando a mutation de salvar categoria](../m05-api-graphql-de-categoria/f334-m05-a09-implementando-a-mutation-de-salvar-categoria.md) →
