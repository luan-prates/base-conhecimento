---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 5
titulo: "Gerando esqueleto de nossa aplicação"
duracao: "06:40"
status: transcrita
conteudo_id: 9885
video_id: "39468378-6183-40d0-9c7b-71f833503e8d"
temas: []
---

# Gerando esqueleto de nossa aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Criando Schema GraphQL](../m04-graphql/f316-m04-a04-criando-schema-graphql.md) · [Criando resolver para Category](../m04-graphql/f316-m04-a06-criando-resolver-para-category.md) →

## Transcrição

**[00:01]** Bom pessoal, agora que nós já temos o nosso esquema, se você perceber o que acontece? Tudo que ele criou aqui, para a gente automaticamente, ele criou baseado num to-do list. Mas eu não quero mais esse to-do list para mim, eu não quero mais esse cara. O que eu quero são esses esquemas aqui então baseado nisso o que eu posso fazer eu posso rodar aquele nosso programa mas ao invés de executar um limite pra gente inicializar o projeto eu vou rodar o programa chamado de generate vou passar a flag aqui generate e o generate ele vai mudar ele vai ler o nosso esquema e vai criar tudo o que a gente precisa para trabalhar nesse formato e não mais na nossa to do list legal então olha só que interessante vou rodar aqui nesse momento prontinho.

**[01:08]** E não tem problema, tá, pessoal, de estar dando esse erro. Ele vai dar esse erro mesmo porque a gente não tem mais nada de to do list. Então ele não vai encontrar, ele está buscando coisas da nossa to do list. Legal? Então o que acontece aqui? De cara, nós vamos começar a ver alguns probleminhas. Tem alguma coisa que é importante você saber tá um problema que fica tudo vermelhinho aqui é loucura do vs code simples assim tá é às vezes o flash vs code aberto ele consegue reconhecer mas não tem problema em relação a isso por enquanto olha só eu vou abrir esse arquivo tá que está dentro da pasta graph, chamado schema.resolver. Eu já vou falar para você o que é um resolver, mas se você for até o fim desse resolver aqui, você vai perceber que eu tenho o meu to-do aqui, que são aqueles caras antigos então ele está falando aqui ó os códigos abaixo foram que foram gerados tá é inicialmente ali e tal eu vou chegar e vou deletar esse meu esse esse meu código aqui e agora se você olhar tá você vai perceber que eu tenho um monte de métodos aqui ó create categoria e create curso a categorias cortes aqui pra mim tem mutações aqui pra gente então o que significa isso pessoal significa o seguinte o greco que o el ele funciona da seguinte forma. Quando você for fazer uma consulta de categoria, para que ele consiga resolver esse problema de categoria,

**[02:54]** adivinha o que ele faz? Ele vai executar algo que a gente chama de resolver. É isso mesmo. Então, por exemplo, vamos imaginar que eu quero criar uma nova categoria. Então, se você perceber aqui, nós já temos um resolver chamado createCategory. E esse resolver de createCategory, o que ele faz? Ele é executado quando nós rodamos uma mutation lá no GraphQL. Para quê? Para criar uma categoria. Então, agora, a gente tem tudo de mão beijada. O que a gente tem que fazer é implementar esses nossos quatro métodos.

**[03:44]** Wesley, você consegue ser um pouco mais claro? Consigo. Olha só o que eu vou fazer. Eu vou dar um go run main.go aqui. Acho que ele é server.go para ele criar o nosso servidor agora aqui. Agora, o que eu vou fazer? Eu vou atualizar esse nosso amigo e se você ver aqui você vai ver agora que eu tenho o que eu tenho os meus tipos que são a gente tem a nossa query ea gente tem a nossa mil teixo com quer e aqui eu tenho quer para categorias e para cursos, entendeu? Então, por exemplo, se eu quiser fazer uma busca de cursos, por exemplo, de categorias, vamos fazer uma busca de categorias, eu vou colocar assim, query, eu vou chamar assim, eu posso escolher o nome dela, vou colocar query categories, e aqui eu vou fazer o seguinte, eu vou falar o que eu quero retornar.

**[04:49]** Eu quero uma categories que tenha o id, o name e a description. Legal? É só assim que você faz a consulta no GraphQL. É dessa forma, basicamente, que o seu front-end, quando tem bibliotecas de GraphQL, vão fazer chamadas, entendeu? E agora, o que eu vou fazer? Eu vou executar e agora, obviamente, a gente vai receber uma mensagem de erro. Por quê? Porque a gente tem esse nosso querido panic aqui que ele deu, porque esse nosso método de categorias, onde a gente lista as categorias, ele está dando um panic. Então, obviamente, a gente vai ter esse problema.

**[05:38]** Então, qual que vai ser o nosso objetivo daqui para frente? Nós implementarmos tudo aquilo utilizando inclusive bancos de dados para que nós tenhamos o que a gente está querendo beleza então daqui pra frente nosso próximo vídeo nós vamos começar a trabalhar de forma interna tá e o que significa trabalhar de forma interna nós vamos criar vamos ver o miolo da nossa aplicação. Nosso caso só vai ter modelo de banco de dados, mas eu poderia ter domínio, eu poderia ter minhas validações, eu poderia ter meus casos de uso, eu poderia ter o que eu quisesse. Então, é importante a gente entender o que é o nosso adaptador que vai para o mundo externo, que nesse caso é o GraphQL, e o que é a nossa aplicação que a gente simplesmente vai atachar com o mundo do GraphQL.

**[06:32]** Beleza? Então, vamos nessa. Vamos até o nosso próximo vídeo para a gente começar a criar a nossa aplicação. Então, vamos nessa.

---

← [Criando Schema GraphQL](../m04-graphql/f316-m04-a04-criando-schema-graphql.md) · [Criando resolver para Category](../m04-graphql/f316-m04-a06-criando-resolver-para-category.md) →
