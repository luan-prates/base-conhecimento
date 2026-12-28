---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 13
titulo: "Finalizando encadeamento de categorias"
duracao: "08:38"
status: transcrita
conteudo_id: 9893
video_id: "536e480c-78e2-4ceb-9a58-874e8faa89fb"
temas: []
---

# Finalizando encadeamento de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Dados encadeados](../m04-graphql/f316-m04-a12-dados-encadeados.md) · [gqlgen](../m04-graphql/f316-m04-a14-gqlgen.md) →

## Transcrição

**[00:00]** Bom pessoal, o negócio é o seguinte, tá? Agora que a gente conseguiu fazer essa busca, né? A gente tem uma outra situação que talvez você também tenha pensado, tá? Que é o seguinte, e se eu quiser buscar, por exemplo, né? Aqui eu estou buscando, eu consigo buscar os meus cursos que vêm, eu busco as minhas categorias que vêm meus cursos, mas vamos buscar, por exemplo, somente os meus cursos, que vem... Eu busco as minhas categorias, que vem meus cursos. Mas vamos buscar, por exemplo, somente os meus cursos aqui. Query Courses. Está vindo o meu curso. E se eu quiser buscar o meu curso que venha com a minha categoria? Eu vou criar um outro cara aqui. Query Courses with Category. Se eu chegar agora aqui e colocar a Category, e por exemplo, colocar o ID, o Name e a Description da minha Category, eu tenho que conseguir pegar essa minha categoria do meu curso.

**[00:57]** Vamos rodar? Vamos lá. E olha só que interessante, a gente teve um erro. Por que a gente teve um erro? Porque a gente não tem um método que, uma vez que você passa o nosso curso, você consegue ter a categoria dele. Entendeu que muito louco? E por conta disso, a gente precisa fazer o ajuste no programa, que nem a gente fez o ajuste nesse caso aqui. Legal? Então, como que eu consigo fazer esse ajuste aqui, galera? Bom, de forma geral, ele é bem idêntico ao que a gente fez anteriormente, mas invertido. Então, vamos fazer o seguinte. Olha só, se eu chegar aqui no meu graph, olhar aqui no meu model e olhar aqui no meu course, você vai ver que eu tenho a referência para a categoria, que ele está tentando, e ele acaba ignorando esse ponto.

**[01:55]** Então, o que eu vou fazer? Eu vou remover essa referência aqui e agora aqui eu vou dar aquele generate tá vendo? e na hora que eu der o generate o que que vai acontecer? adivinha só quando eu for aqui no meu resolver e a gente olhar aqui embaixo ele criou um resolver de course aqui, lembra que ele tinha criado um resolver só de category? agora a gente tem um resolver de course e o porquê que nós temos esse resolver de corte porque agora a gente vai ter que implementar um método aqui interessante o que é um método de categoria como assim eu vou ter que pegar qual é a categoria onde o curso e d é igual a o dê do curso entendeu aqui a gente teveendeu? Aqui a gente teve que, no anterior, a gente teve que trazer todos os cursos de uma categoria. Agora a gente tem que trazer a categoria do curso. Legal?

**[02:54]** Como que eu faço isso? Nesse caso, a gente vai ter que fazer relacionamento no nosso query no banco de dados. Então, aqui eu vou no meu curso, tá? No meu curso, não. Eu vou na minha categoria e eu vou no meu curso, tá? No meu curso não, eu vou na minha categoria e eu vou ter que fazer um find na minha categoria by course id. Então eu vou fazer o seguinte, ó, func c category, né? Aqui pra gente e vou colocar find by course id. O onde eu vou passar aqui pra mim o meu o meu course id aqui pra gente vamos ver o que ele trouxe aqui pra gente nessa busca legal vamos ver o papo era um pouquinho que eu fiz besteira fechei calma aí cadê deitabase categoria não tá aqui mesmo sobre vamos lá nem me dei descrito então estou fazendo um select c ponto e de c ponto e nem c ponto description from categories join ele tem que fazer o relacionamento entre duas tabelas, join, quer dizer, join courses, que vai ser CO, onde o C.id vai ser o CO.categoryid.

**[04:19]** O que isso significa? Ele vai buscar na tabela de categorias, e na tabela de cursos, onde o ID da categoria vai ser igual o category ID de cursos. E daí ele vai trazer esse registro para a gente. E se você não sabe isso, amigo minha amiga você tem que pelo amor de deus estudar sql urgente tá é o rm são bons mas você tem que saber se quer legal então aquele está fazendo essa busca é passando corte aí dia aqui pra gente e depois ele vai fazer o esquema o scan é ele vai pegar o resultado e vai falar o ID, o resultado do ID é esse, o name é esse, e o description é esse aqui para a gente.

**[05:13]** Se tiver algum erro, vai retornar a categoria em branco. E o erro, caso contrário, ele vai retornar uma nova categoria com o erro em branco. Legal? Lembrando, pessoal, pelo amor de Deus, tá? Se você sentiu dificuldade aqui nessa parte com SQL, vai estudar SQL. Porque um join é algo bem simples. Essa parte aqui. Select.id, ele vai grudar essas duas tabelas onde o relacionamento das duas estão baseadas no ID. Legal? Agora que nós temos isso, o que a gente vai fazer no final das contas? Aqui nesse nosso esquema.resolvers, o que a gente vai fazer simplesmente? Nós vamos conseguir trabalhar daquela forma aqui que a gente está trabalhando.

**[06:03]** Que vai ser o quê? Vamos pegar. Eu quero fazer essa busca para pegar minha categoria. trabalhar naquela forma aqui que a gente está trabalhando que vai ser o que vamos pegar eu quero fazer essa busca para pegar minha categoria então vou colocar só categoria vírgula erro dois pontos igual r.categoriedb.findbycourseid onde eu vou passar o curso id aqui pra gente se tiver erro ele vai retornar erro caso não tiver ele vai retornar os dados da categoria aqui pra gente e tá pronto tá então agora toda vez que eu quiser buscar uma categoria de um curso em específico a gente vai ter esse tipo de resultado aqui. Legal? Então, agora a gente vai rodar o nosso programa.

**[06:53]** E, finalmente, eu vou executar essa mesma query agora aqui. E agora sim. Então, agora eu estou buscando os meus cursos e eu consigo saber quem é a categoria desse meu curso porque eu tô trazendo essa informação aqui pra mim a uefa não quer a descrição da categoria tira a descrição daqui quando executou um a descrição sumiu a não quero a ida catê o pacuí que ainda não a não quero a da minha categoria clico aqui rodo vem só o nome da categoria a não quero a descrição do meu curso não tem problema vou trazer aqui vem o curso sem descrição a grande sacada de você conseguir trabalhar com o greve que o ls você simplesmente faz as chamadas e você consegue escolher quais campos que você quer, quais campos que você não quer.

**[07:49]** E quem faz tudo isso por trás de fazer essas execuções, no final do dia, são esses nossos resolvers que fazem essas chamadas. Beleza? Bom, pessoal, eu acho que era essa a pegada que eu queria passar para você em relação a GraphQL. Eu acho que o mais importante de tudo é você entender o conceito, porque detalhes de implementação, mais para frente, coisas que você for precisando, e eventualmente, inclusive, em outra linguagem de programação, vão ser realmente detalhes. O mais importante de tudo nesse momento é você conseguir entender que você tem os seus resolvers, você tem suas mutações, você tem suas queries inputs e os seus types que você vai trabalhar no GraphQL beleza? é isso aí galera, um grande abraço pra você e até a próxima

---

← [Dados encadeados](../m04-graphql/f316-m04-a12-dados-encadeados.md) · [gqlgen](../m04-graphql/f316-m04-a14-gqlgen.md) →
