---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Pontapé Inicial"
aula: 3
titulo: "Conhecendo a API REST a ser construída"
duracao: "03:41"
status: transcrita
conteudo_id: 11467
video_id: "e9302fd3-0764-49f1-ac45-fff3c8c3d338"
temas: []
---

# Conhecendo a API REST a ser construída

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Pontapé Inicial](f344-m01-pontape-inicial.md)

← [Arquitetura do projeto prático](../m01-pontape-inicial/f344-m01-a02-arquitetura-do-projeto-pratico.md) · [Dinâmica das aulas](../m01-pontape-inicial/f344-m01-a04-dinamica-das-aulas.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando a nossa saga aqui no nosso admin do catálogo, agora vamos ter uma ideia ali da API REST que a gente tem que construir ali para poder servir o front-end administrativo. Eu tenho uma documentação aqui no Postman, bem em breve, para que a gente tenha uma ideia, já vai esclarecer quais são os desafios que a gente tem que desenvolver aqui. Nós vamos ter a parte de categorias desses vídeos, para poder categorizá-los. Então, nós vamos ter um CRUD dessa categoria, que é onde nós vamos iniciar, montando ali toda a nossa modelagem com o Domain Driven Design. Então, é um CRUD. A gente vai poder listar essas categorias aqui, vai ter filtro, vai ter paginação, não tem esses parâmetros aqui, mas vai ter isso. Um post para a categoria, para poder gerar essa categoria, posso passá-la em nome, não está aqui, mas tem a descrição, se ela vai estar ativa ou não, porque, às vezes, eu posso desativar a categoria por algum motivo.

**[00:59]** Vou poder fazer também a atualização da categoria, passando de qual é o ID, nós vamos trabalhar, na verdade, com o UID em vez de um ID inteiro. Passamos também as mesmas informações para serem atualizadas, e depois a exclusão com o verbo delícito. Então, sempre trabalhando com os verbos e com a arquitetura REST. Nós vamos também ter os gêneros. Importante citar aqui a diferença entre categoria e gênero. Que categoria seria... Ah, isso aqui é um filme, ou é um documentário, ou é infantil. Já em genres, cuidar que, às vezes, você possa imaginar que isso aqui está errado. Tem gente que pensa que o gênero é em inglês.

**[01:44]** Isso aqui se refere a sexo. O genre, que vem lá do francês, mas está no inglês, é assim que se pronuncia, genre, ele tem a ver com esses gêneros aí, que é ação, comédia. Então, eu posso ter um documentário, que é comédia. Eu posso ter um filme, que é ação. Então, a gente vai fazer a mesma coisa, mas aqui em gênero, a gente tem uma diferença que ele vai ter uma relação com a categoria. Então, no documentário, quais são os gêneros que eu tenho? Eu tenho ação, eu tenho terror, eu tenho comédia. Em filmes, eu tenho quais gêneros? Que aí, a gente vai conseguir rastrear melhor os vídeos. Nós vamos ter também o cast member, que são justamente os membros ali que fazem parte daquele conteúdo.

**[02:34]** Tem o diretor, tem o ator, a gente poderia incluir mais, mas nós vamos trabalhar com esses dois. Então, na hora de fazer o post e o put, nós vamos passar o nome e o type dele, que vai ser ator ou diretor também. Então, vai servir para a gente poder fazer essa consolidação. Isso aqui vai ser basicamente idêntico de categoria. E o último, a última parte, vai ser a parte do vídeo. Aqui vai consolidar tudo. O vídeo está relacionado com categoria, está relacionado com gênero, está relacionado com cast member. E tem a parte dos uploads, então, ele agrega muita coisa. Nós vamos ter uma série de informações. Tem título, tem a classificação. Tem a descrição dele também, vai ter as imagens, enfim, tem muitas coisas lá.

**[03:23]** Então, esse aqui é o nosso desafio. Nós vamos criar esse microserviço aqui, essa pay rest, utilizando esses conceitos de DDD, Clean Architecture e outras coisas também, utilizando, obviamente, o NestJS, JavaScript, TypeScript e mais um monte de outros libs. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Arquitetura do projeto prático](../m01-pontape-inicial/f344-m01-a02-arquitetura-do-projeto-pratico.md) · [Dinâmica das aulas](../m01-pontape-inicial/f344-m01-a04-dinamica-das-aulas.md) →
