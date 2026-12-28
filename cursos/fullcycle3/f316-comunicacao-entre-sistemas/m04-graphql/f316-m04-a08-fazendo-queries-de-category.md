---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 8
titulo: "Fazendo queries de Category"
duracao: "05:26"
status: transcrita
conteudo_id: 9888
video_id: "e2abeb21-068c-4743-9e08-7279c38f18a5"
temas: []
---

# Fazendo queries de Category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Persistindo Category via Playground](../m04-graphql/f316-m04-a07-persistindo-category-via-playground.md) · [Implementando CourseDB](../m04-graphql/f316-m04-a09-implementando-coursedb.md) →

## Transcrição

**[00:00]** Bom meu povo, vídeo anterior nós fizemos o que? Adicionamos uma nova categoria. Agora, o que eu vou fazer? Eu vou fazer a mesma coisa, a gente tem que fazer a mesma coisa para o curso, mas antes de a gente fazer isso para o nosso curso, eu quero poder listar as minhas categorias tá? como que eu listo as minhas categorias? bom eu vou ter que de cara aqui no miolo da minha aplicação no nome que eu tenho meu create eu vou ter que fazer um find all né? então vamos lá funk c category vou dar um find all mesmo, find all aqui pra gente Vou dar um find all mesmo. Find all.

**[00:47]** Aqui para a gente. O que vai ter nesse find all? Ele vai selecionar ID e Name from Categories. Se tiver algum erro aqui nessa busca, ele vai retornar. Depois ele vai fechar essa conexão das linhas que ele está aberto. E agora ele vai criar uma categoria em branco, um objeto desse de categoria em branco. E daí ele vai fazer um for e vai pegar o seguinte. Para cada vez que ele dá um for, ele vai dar um scan e ele vai falar, olha, o id da categoria nova que está criando é esse id. O name é esse name, o description é esse name o description é esse description e ele cria esse objeto, quando ele criar esse objeto ele dá um append aqui pra gente, tá vendo? ele vai dando um append pra cada um que ele vai trabalhando, tá? Isso é detalhe obviamente de implementação de Go principalmente quando a gente está trabalhando com SQL puro, tá? mas basicamente é isso mesmo a gente está trabalhando com SQL puro.

**[01:45]** Mas basicamente é isso mesmo. A gente cria um slice de categoria aqui em branco para cada vez que ele dá um for nessas três variáveis, a gente dá um append criando uma nova categoria e adicionando aqui nesse slice. E depois a gente retorna esse slice de categorias ali no final para a gente. Legal? Fechado, galera. Então fizemos a nossa busca de categorias. Como que nós vamos resolver aqui? Vamos fechar por enquanto esse nosso cara. Se você perceber, a gente tem uma query que retorna categorias para a gente. Então, nós vamos fazer a mesma coisa que a gente tem aqui no nosso schema resolvers.

**[02:36]** Se você olhar aqui, a gente tem categories aqui, se você perceber. E nesse categories que a gente tem tem o que a gente vai fazer a gente vai invocar essa nossa busca aqui pra gente tá então não pode ter muito segredo a gente vai fazer essa busca como que essa busca vamos lá categorias aqui ó perceba que é uma query category, tá? Então eu vou colocar o seguinte, vou criar categories, error, dois pontos igual a r.categorydb.findall. Se tiver erro, ele vai retornar o erro com uma categoria em branco, legal? Caso contrário, agora a gente vai ter que criar aquele category model, que é esse cara aqui que a gente quer entregar, e fazer um append, fazer um loop, para a gente ir enchendo essa category de resultado.

**[03:32]** Então, como que nós vamos fazer assim? Vou criar um var, categories model, que vai ser um model category, e agora eu vou fazer um loop. Para cada category que eu encontrei aqui, eu vou fazendo um append aqui dentro para eu poder retornar então vamos lá ó eu vou estar e trabalhar com esse cara aqui ó olha o que ele fez então pra cada categoria né aqui é o índice está então a gente não precisa, estou ignorando Então, para cada categoria que ele lê Do nosso banco de dados Ele vai preparar esse model específico Aqui para o GraphQL E depois vai retornar ele para o GraphQL Então, agora que a gente tem esses categorias Vamos ver se ele vai funcionar Eu vou finalizar a minha aplicação.

**[04:28]** Vou rodar de novo a minha aplicação. E agora eu tenho o meu query categories. Legal? Então vamos rodar aqui. Query categories. E olha só a nossa categoria aqui. Ah Wesley, não quero descrição. Tiro o description. Where are the categories? Não vem description. Isso que é o mais bacana de você poder trabalhar com GraphQL. Você escolhe os campos que você quer. Do jeito que você quer. Legal? E fica tudo muito mais fácil, principalmente do lado do front-end. Legal? E fica tudo muito mais fácil, principalmente do lado do front-end. Legal? Bom, demos um passo, mais um passo agora aqui. Então, o próximo passo que nós vamos ter que fazer é referente a cursos, né? Mas se você perceber, não vai mudar muito até agora. Só vai ter um detalhe que a gente vai ver um pouquinho mais pro final aqui desse capítulo.

**[05:24]** Legal? Então, vamos nessa.

---

← [Persistindo Category via Playground](../m04-graphql/f316-m04-a07-persistindo-category-via-playground.md) · [Implementando CourseDB](../m04-graphql/f316-m04-a09-implementando-coursedb.md) →
