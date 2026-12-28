---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 4
titulo: "Criando Schema GraphQL"
duracao: "07:36"
status: transcrita
conteudo_id: 9884
video_id: "1beff397-e097-4e6b-a9d8-c46b901218cd"
temas: []
---

# Criando Schema GraphQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Gerando esqueleto do servidor GraphQL](../m04-graphql/f316-m04-a03-gerando-esqueleto-do-servidor-graphql.md) · [Gerando esqueleto de nossa aplicação](../m04-graphql/f316-m04-a05-gerando-esqueleto-de-nossa-aplicacao.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior nós tivemos a oportunidade de subir o nosso servidor GraphQL. Agora a gente vai começar a brincar com a nossa aplicação utilizando o GraphQL, obviamente. Então, uma coisa que você tem que perceber, independente da linguagem de programação que você for usar com o GraphQL, GraphQL é só uma forma de você expor a sua aplicação. REST é só uma forma de você expor a sua aplicação. gRPC é só uma forma de você expor a sua aplicação. Command Line Interface é só uma outra forma de você expor a sua aplicação. Então existe o que é o centro da sua aplicação e as portas os adaptadores que você coloca pra você acessar sua aplicação de fora então o que a gente vai fazer inclusive a partir daqui vai ser o que nós vamos criar uma aplicação simples internamente essa nossa aplicação só vai ter modoódulo de banco de dados.

**[01:05]** Ela vai ser burrona mesmo, tá? A gente não vai criar camada de domínio, a gente não vai fazer nada, porque o nosso objetivo aqui é só mostrar essa utilização do GraphQL. Legal? Então, vamos lá, pessoal. O grande ponto agora que eu quero fazer é o seguinte. Se você abrir essa pastinha aqui, Graph, você vai ver que nós temos aqui um local onde nós temos um model, tá? Model e model generated, legal? Esse nosso model generated aqui é, são um conjunto de structs que foram geradas a partir daquele esqueleto. Mas o grande ponto de tudo isso é que para que esse módulo ter sido gerado, nós precisamos de um esquema do GraphQL.

**[01:57]** Que é esse arquivo aqui, olha só que interessante, chama esquema.graphqls. Então eu vou abrir aqui, lembrando também uma coisa muito importante, olha só que interessante, chama esquema.graphqls, legal? Então, eu vou abrir aqui, lembrando também uma coisa muito importante, se você está no Visual Studio Code e não está colorido certinho, vai nas extensões, digita graphql, vai ter essa opção aqui, esse pacote aqui. Espera um pouquinho, esse está em preview, espera um pouquinho, GraphQL Language, GraphQL Language Features. Ele tem aqui da GraphQL Foundation, legal? Então isso aqui é importante para você baixar, somente para ele ficar coloridinho, você ter um suporte melhor, inclusive do seu VS Code, legal?

**[02:48]** Então o que acontece nesse nosso caso aqui eu vou apagar tudo legal e agora eu vou criar simplesmente a dois camaradas categoria e cursos legal imaginar que eu tenho ali é um tem um curso que faz parte de uma categoria, eu tenho uma categoria que pode ter vários cursos, legal? Pelo menos a gente trabalha com relacionamento aqui. Então, o que a gente vai fazer? Eu vou criar um type aqui chamado category, esse type category vai ter um id, tá? E onde o id aqui, o resultado desse id aqui, ele vai ser do tipo ID, mas obrigatório. Eu vou colocar que o name dele é uma string, obrigatório. O description não é obrigatório.

**[03:33]** E ele vai ter aqui para a gente, courses, que vai ser uma lista de cursos aqui que ele vai ter que trazer quando nós formos... Ele tem que ter essa lista para mostrar que a gente precisa desse relacionamento. Legal? Agora, o que eu vou fazer? Eu vou criar um type chamado course aqui para a gente. Nesse course eu tenho o id. Eu tenho o name, que vai ser uma string aqui para a gente. Tenho description e eu vou ter, adivinha quem? A minha categoria. Legal? Tenho description e eu vou ter, adivinha quem? A minha categoria. Legal? Então, a categoria tem vários cursos e um curso tem uma categoria. Tem um belongs to e has many, basicamente. Agora, o que acontece? Quais são as informações que eu preciso criar para gerar uma nova categoria?

**[04:28]** Então, aqui no GraphQL, a gente tem um conceito que a gente chama de inputs. Os inputs, basicamente, eles nos ajudam a fazer entrada de dados. Então, eu vou criar um input aqui, chamado de new category. E esse input aqui, ele vai falar para mim quais são os campos que eu preciso para criar uma nova categoria. Que é uma string, um name e uma description. E eu vou fazer a mesma coisa para o nosso new course. Então, eu vou colocar aqui e olha só que interessante. Name, que é uma string, description, que é uma string, e o category ID, que ele é um ID aqui para a gente. Legal? Com isso, pessoal, eu já tenho as nossas entradas de dados porém o que acontece o greco que o el ele permite que nós façamos o que consultas legal olha só que interessante eu posso fazer consultas utilizando o greco é eu vou criar um type aqui chamado query.

**[05:26]** E nesse type query, o que eu vou querer fazer aqui? Eu vou fazer apenas a listagem, não vou fazer o by ID. Então, eu vou colocar assim, apenas, eu quero fazer uma consulta de categorias e de cursos. Ou seja, eu vou trazer as categorias e eu vou trazer os cursos. Então, toda vez que eu quiser fazer uma busca, eu falo, eu quero buscar por categorias e vou trazer os cursos a então toda vez que eu quiser fazer uma busca falou quero buscar por categorias quais são os campos que eu quero trazer e ele vai trazer ali pra mim então percebo o seguinte ó input são os dados de entrada a gente tem o nosso modelo aqui e a gente tem algo no greco que o é o que a gente chama de mutation o que é uma mutation mutation é quando você vai fazer uma alteração naqueles modelos você vai adicionar dados você vai mudar dados não interessa o que você vai fazer então nesse caso a gente vai criar duas mutações uma mutation para criar uma nova categoria e uma mutation para criar um novo curso. Basicamente é isso.

**[06:26]** Então eu vou colocar assim, type mutation. Legal? E aqui, olha só que legal. Create category, que vai ter um input do tipo new category, que é esse input aqui. E ele vai retornar aqui para a gente uma categoria. Eu vou ter um curso que recebe um new curso que retorna um curso aqui para a gente. Então, essa que é a nossa ideia para a gente conseguir criar o nosso esquema. Isso aqui, galera, é um esquema próprio para GraphQL. Legal? Se você perceber, não tem muito segredo, né? Você tem a query, você tem a mutation. A query são todos os tipos de consulta que você vai querer e a mutation são todos os tipos de intenção de mutação, de mudança.

**[07:14]** Pode ser criação ou qualquer coisa que você vai alterar ali na hora que você vai trabalhar em cima dos registros dos modelos que a gente tem. Beleza beleza no próximo vídeo a gente vai ver como que nós vamos conseguir fazer essas mudanças aqui beleza então vamos nessa

---

← [Gerando esqueleto do servidor GraphQL](../m04-graphql/f316-m04-a03-gerando-esqueleto-do-servidor-graphql.md) · [Gerando esqueleto de nossa aplicação](../m04-graphql/f316-m04-a05-gerando-esqueleto-de-nossa-aplicacao.md) →
