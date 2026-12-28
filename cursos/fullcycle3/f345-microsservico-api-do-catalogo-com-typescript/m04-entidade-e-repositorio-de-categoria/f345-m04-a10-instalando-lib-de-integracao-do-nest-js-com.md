---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Entidade e repositório de Categoria"
aula: 10
titulo: "Instalando lib de integração do Nest.js com ElasticSearch"
duracao: "04:06"
status: transcrita
conteudo_id: 13780
video_id: "d86a3a22-c722-4b52-bafa-fd4351c884a7"
temas: []
---

# Instalando lib de integração do Nest.js com ElasticSearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Entidade e repositório de Categoria](f345-m04-entidade-e-repositorio-de-categoria.md)

← [Criando classe para converter agregado em documento e vice-versa](../m04-entidade-e-repositorio-de-categoria/f345-m04-a09-criando-classe-para-converter-agregado-em.md) · [Criando operação de inserir Categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a11-criando-operacao-de-inserir-categorias.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos com essa saga aqui da nossa API do catálogo. Agora nós vamos começar a utilizar uma lib em cima da própria lib do Elasticsearch com Node, que vai ser uma lib criada pelo próprio time que mantém o NestJS. A gente tem o Elasticsearch do NestJS, que é uma camada em cima do Elasticsearch para o Node, que permite que a gente faça as nossas chamadas ainda de forma mais simples e ainda vai ter um módulo que depois a gente vai conseguir integrar com a nossa aplicação do Nest. Então, bora lá para a gente poder entender todo esse contexto. Essa aqui é a lib. Eu acredito que até na documentação, eu não sei se tem essa... nest.js.doc Eu não sei se tem essa... NesJS doc.

**[00:48]** Até fiquei com dúvida agora se isso existe na documentação. Nem existe. Poderia ser acrescentado, né? Mas essa lib aqui, ela trabalha com a versão 7 para cima. Então, só fazer esse npm install. Mas esse npm install, mas esse npm install a gente não precisa instalar a lib do Elasticsearch com o Node, somente a lib do nest, porque a gente já instalou a versão 7.17 que a gente já está frisando, né? Então, olha só, 7.17 está aqui e agora a lib, a versão 10.01 que é a que a gente vai usar. Beleza. Então, vai ter um módulo que a gente vai iniciar aqui com o nosso projeto.

**[01:35]** Por enquanto, eu não quero criar essa parte de integração com esse módulo, porque a gente não tem ainda aquela pasta para poder organizar os nossos módulos, nem vai utilizar isso no momento. Então, eu só quero me preocupar por enquanto em criar aqui o repositório. Não vou fazer nenhuma implementação nessa aula. A gente só vai ter o export class category elastic search repository que vai implementar o icategory repository e aí ele vai exigir aqui que a gente tenha todos aqueles métodos lá então está aqui tudo que a gente tem que fazer Mas Obviamente para lidar Com a lógica desses métodos Eu vou precisar de receber alguma coisa no construtor Aqui como Injeção de dependência Então nós vamos precisar aqui de duas coisas A primeira coisa, eu vou colocar assim Private ESClient.

**[02:48]** Aí não seria o client lá da própria lib. A gente vai ter o tipo da lib do nest. Então vai ser elastixsearchservice. A gente até olhar essa lib aqui. Ela estende lá do client. E aí nós vamos ter algumas outras facilidades. Isso é uma delas, mas é a mesma coisa. Então as operações vão ser as mesmas que estão lá naquele roleplay que eu já acrescentei para vocês. Além disso, eu vou precisar saber qual é o índice que eu quero trabalhar. É o banco de dados onde eu vou armazenar as minhas informações. Beleza. Então em posse disso aqui agora, eu posso fazer um ESClient e eu tenho lá o índice e o índex. Eu posso fazer tudo o que eu quiser aqui.

**[03:36]** Então, a dinâmica agora vai ser usar a escarinha e o índex, o valor do índice, qual é o banco de dados, que a gente quer fazer as nossas operações. Isso aqui não vão ser complexos, alguns vão ter algumas lógicas, e a gente vai aprendendo como manusear o Elasticsearch. Então essa aula aqui é bem curtinha, só queria mostrar isso para vocês. A partir da próxima aula nós vamos começar a criar o nosso repositório. Então vamos evoluir nossa saga. É isso aí, e até a próxima.

---

← [Criando classe para converter agregado em documento e vice-versa](../m04-entidade-e-repositorio-de-categoria/f345-m04-a09-criando-classe-para-converter-agregado-em.md) · [Criando operação de inserir Categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a11-criando-operacao-de-inserir-categorias.md) →
