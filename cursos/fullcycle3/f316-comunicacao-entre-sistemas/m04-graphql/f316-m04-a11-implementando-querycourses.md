---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 11
titulo: "Implementando QueryCourses"
duracao: "04:17"
status: transcrita
conteudo_id: 9891
video_id: "ba1c067e-4024-47e3-a6e7-a10dbc9dfe08"
temas: []
---

# Implementando QueryCourses

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Criando resolver de CreateCourse](../m04-graphql/f316-m04-a10-criando-resolver-de-createcourse.md) · [Dados encadeados](../m04-graphql/f316-m04-a12-dados-encadeados.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente criou o Resolver para a gente criar um novo curso. Agora a gente precisa criar um Resolver para a gente buscar o nosso curso. Legal? Então vamos fazer isso aqui. Eu vou aqui nos meus Resolvers. Legal? E está tudo bem. E eu vou aqui no meu curso. Opa, Schema Resolver. Tudo bem. E eu vou aqui no meu curso. Opa. Schema resolver. E aqui eu vou nos meus courses que está aqui. Para trazer todos os meus cursos. Onde a gente tem o meu find all. Legal? Então isso aí é um ponto importante para a gente se ligar. Então eu tenho os meus courses igualzinho que a gente tem da categoria. Então vamos implementar. Eu vou ter courses, vírgula, error, dois pontos igual a course db find all.

**[00:51]** Se não tiver nada, ele retorna o erro e o course vazio. Caso não tenha erro, a gente vai percorrer todos os cursos aqui embaixo no formato do modelo que a gente está esperando. Legal? E a gente retorna. Idêntico, tá do modelo que a gente está esperando legal ea gente retorna idêntico tá o que a gente fez com as categorias está eu tenho os modelos lembrando que esse modo é o model do grefg uel legal e aqui a gente vai trabalhar a gente só faz o apende né aqui pra gente. Então, vamos lá. Vai fazendo um append. Pessoal, qual que é o grande ponto aqui? Eu vou fazer a busca pra listar todos os dados dos cursos. Mas perceba que eu não estou falando ainda qual é a categoria.

**[01:39]** Perceba, por enquanto. Talvez você já tenha até pensado nisso, mas perceba que eu não estou falando ainda qual é a categoria. Então, uma vez que eu tenho esse resolver resolvido, o que eu vou fazer? Eu vou parar, vou rodar meu server de novo e agora eu vou fazer uma query aqui para a gente. Agora eu vou fazer uma query aqui para gente. A query que eu vou fazer é query, query courses. E aqui eu vou colocar courses, onde eu tenho o id e o name aqui do meu curso. Vou fazer a busca, query courses, e ele está trazendo aqui os meus cursos aqui para a gente.

**[02:29]** Legal? Maravilha, pessoal! Eu acredito que está tranquilo por enquanto para a gente entender tudo isso. Mas, porém, contudo, todavia, existe um detalhe muito importante. O GraphQL é conhecido por ter algumas pegadinhas. E quais são essas pegadinhas? Nested Informations. O que isso significa? Sabe quando a gente tem informações encadeadas? Então eu tenho um curso que tem as categorias, as categorias que tem não sei o que, e ele vai gerando um monte de informação às vezes a gente não quer isso e o mais importante a gente não quer que o nosso banco de dados faça isso você concorda comigo?

**[03:17]** porque senão a gente vai sair fazendo um monte de query maluca e às vezes a gente nem vai utilizar o dado, entendeu? Isso aí é um dos pontos mais importantes. E é por conta disso que no próximo vídeo a gente vai ver como que a gente consegue trabalhar com essas informações encadeadas aqui no nosso na nossa aplicação com GraphQL utilizando o Go. Mas, lembrando, pessoal, isso, inclusive esse conceito que eu estou te falando, é aplicável para qualquer linguagem de programação. O GraphQL, isso aqui é GraphQL, não é Go. A gente está implementando o nosso server GraphQL com Go. Mas, eventualmente, você pode e você vai encontrar por exemplo, muitas aplicações que implementam isso com Node, tem o Apollo Server, coisas desse tipo.

**[04:12]** Beleza? Então vamos lá no nosso próximo vídeo para a gente entender esse detalhe. Vamos nessa!

---

← [Criando resolver de CreateCourse](../m04-graphql/f316-m04-a10-criando-resolver-de-createcourse.md) · [Dados encadeados](../m04-graphql/f316-m04-a12-dados-encadeados.md) →
