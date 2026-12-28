---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "GraphQL"
aula: 5
titulo: "Criando query de listar categoria com graphql"
duracao: "03:52"
status: transcrita
conteudo_id: 11164
video_id: "5f4cdf24-1a54-4b74-b7cc-1a508850a325"
temas: []
---

# Criando query de listar categoria com graphql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [GraphQL](f339-m10-graphql.md)

← [Testando graphql com client do postman](../m10-graphql/f339-m10-a04-testando-graphql-com-client-do-postman.md) · [Api de categorias listar](../m11-api-rest/f339-m11-a01-api-de-categorias-listar.md) →

## Transcrição

**[00:00]** Então agora a gente vai tornar uma única categoria eles são todas as categorias já funcionou agora a gente usa a lógica para listar uma única categoria. Então aqui dentro de app, GraphQL, Carry, a gente vai criar aqui agora uma nova Carry chamada CategoryCarry eu poderia até jogar isso pra dentro de um subdiretório para ficar mais organizado dependendo se a gente for ter muitas Carrys, muitos módulos, talvez interessante. Por hora aqui tá ok. Se eu copiar daqui ó, vou copiar tudo aqui, fica mais fácil pra gente. A gente vai em renomear. A gente quer Category no singular, o name é Category. Eu copei até mesmo pra ficar mais fácil com os imports porque são muitos detalhezinhos. Remove esse use case porque aqui a gente vai utilizar um use case chamado CategoryUseCase. Aqui a gente retorna simplesmente não uma lista, mas um único registro. Aqui nos argumentos eu vou receber um carinha chamado id, o name eu vou deixar de id, o type ele é string, que é o id desse carinha e nas regras eu vou deixar obrigatório, então eu preciso informar o id. Aqui no execute a gente passa o new inputCategoryUseCase, passando o id, sendo o id que eu sempre vou receber aqui, nem preciso utilizar o save. Pronto. E aqui a gente tem simplesmente o

**[01:44]** response com a categoria, que é o único objeto. Ou ele vai dar um exception, ele tem que dar, caso não encontre realmente tem que estar no exception. Se não quisesse, vou dar um try aqui ó, vou usar um try, capturar o exception e mudar o comportamento. Não é o que eu quero. Tá ok. E agora vamos registrar esse carinha. Onde que a gente registra ele? Vamos lá no nosso configuração, o GraphQL, a gente vem aqui em nossos esquemas, default, temos aqui nossas carries, vou duplicar esse, vou abrir de categoria, singular, e aqui a gente passa o nosso CategoryCarry. Perfeito. E vamos testar esse carinha aqui. A gente vem no Pushman, vamos lá no Pushman, vou usar aqui o nosso esquema. Agora, eu vou pegar aqui de categoria, eu quero o id e o name, só esses dois por enquanto, só pra gente testar aqui. Se eu mandar enviar vai dar erro, porque ele espera aqui ó, de forma obrigatória o id como parâmetro, pra ver se não passa nossas validações, o nosso fio de id obrigatório.

**[02:57]** Agora se eu passo o id, eu podia ter listado antes, deixa eu ver se eu abro a última carry aqui, só pra eu pegar algum id, deixa eu pegar um id aqui no rando aleatório, um id que existe, já que você está vendo dados reais. Eu passo o id, bonitinho, mando enviar, agora, trouxe pra mim, apenas o id e o name, para as informações que eu preciso. Então eu quero o id e o name, agora eu quero a description, e agora eu quero o executive, e o createAt. Muito legal. Mando enviar, vai lá, trouxe pra mim a informação que eu preciso, exatamente como eu preciso. E o legal, como a gente está utilizando o Elasticsearch para ouvir os dados aqui ó, se eu passo um id com informações a mais, ele consegue ainda assim fazer esse filtro, ao invés de continuar funcionando da mesma forma. É isso aí, e bora continuar.

---

← [Testando graphql com client do postman](../m10-graphql/f339-m10-a04-testando-graphql-com-client-do-postman.md) · [Api de categorias listar](../m11-api-rest/f339-m11-a01-api-de-categorias-listar.md) →
