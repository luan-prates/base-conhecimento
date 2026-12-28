---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Genre"
aula: 7
titulo: "Tabela genre_categories"
duracao: "03:26"
status: transcrita
conteudo_id: 15032
video_id: "5b585ef9-c127-454e-9a32-94948f59856f"
temas: []
---

# Tabela genre_categories

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Genre](f342-m09-genre.md)

← [Discussão sobre relacionamento entre gêneros e categorias](../m09-genre/f342-m09-a06-discussao-sobre-relacionamento-entre-generos-e.md) · [ElasticsearchGenreRepository pt.2](../m09-genre/f342-m09-a08-elasticsearchgenrerepository-pt-2.md) →

## Transcrição

**[00:00]** Muito bem pessoal, parecido com o que a gente fez lá nas nossas primeiras aulas de criar a tabela gêneros, aqui agora a gente vai criar aquela tabela que relaciona gêneros com as suas categorias. Aqui tem uns pequenos detalhes, tá bom, que a gente vai acabar tendo que utilizar, como por exemplo, a gente vai ter que ter um id aqui, porque o nosso connector que a gente utilizou, até coloquei aqui uma observação, o nosso ElasticsearchSyncConnector, ele está assumindo que tem um ID naquela tabela, então a gente não pode simplesmente utilizar GenID e CategoryID como uma Primary Key composta, uma Composite Primary Key, né? Normalmente poderia, mas aí, enfim, se quiser fazer você pode também, tá bom? Mas só para facilitar, a gente não tem que utilizar um outro connector, uma outra configuração, eu achei melhor criar aqui esse id, beleza?

**[00:48]** E só para deixar claro, o que eu quero dizer é isso aqui, deixa eu abrir o nosso ElasticsearchSync config, aqui em bin, ElasticsearchSync JSON, aqui, está vendo? Ele espera que tenha um campo id, então se você não quiser que tenha isso, quiser mudar as configurações, você precisaria de um outro desse ou seja, um outro connector que estaria ouvindo digamos assim, registrado no tópico de Generic Categories, então como eu não quero isso, eu achei mais fácil simplesmente criar um id para cada um desses roles aqui, tá bom? Então é por isso talvez seja só isso que você estranhe quando você olhar essa tabela, e aqui no final eu coloquei uma constraint, só porque de qualquer forma apesar de eu ter esse id aqui como primary key, eu quero que essas duas chaves esses dois valores, que sejam únicos entre eles, então eu não posso ter duplicação do mesmo gênero associado à mesma categoria nessa tabela então eu vou copiar isso aqui, deixa eu voltar aqui, e vou rodar no meu MySQL, vamos ver se realmente foi criada show tables, perfeito, nossa tabela voltar aqui e vou rodar no meu MySQL. Vamos ver se realmente foi criada. Show tables.

**[01:46]** Perfeito. Nossa tabela genre categories foi criada. E agora o que eu quero fazer? Eu quero inserir as relações, aquelas que a gente tinha visto aqui. Eu coloquei aqui. Eu quero associar o gênero drama. Deixa eu só ler de novo o que eu escrevi para garantir que eu estou falando certo. Então tá. Eu quero associar o gênero drama às categorias filme e documentário, ou claro, qualquer outra categoria que você tenha criado. E aí para isso, a gente tem essa consulta aqui interna, eu vou rodar para você entender o que ela está fazendo, olha só. Vamos buscar aqui. Select GID CID da tabela gêneros, como G, fazendo um join na tabela catégoras, como C, onde o meu gênero é Drama, tá bom? E onde o C é o filme ou o documentário. Eu faço isso só para buscar esses dois IDs, tá vendo? Eu estou buscando o ID aqui do lado esquerdo do meu gênero Drama e do lado direito o ID de filme e aqui embaixo a mesma coisa, gênero Drama e o ID de documentário.

**[02:40]** Então, basicamente, eu estou pegando isso aqui e vou inserir na outra tabela. Então, basicamente estou pegando isso aqui e vou inserir na outra tabela. Então, é só uma consulta dentro da outra. Então, vou fazer um insert nesses caras, dessa consulta que eu retornei. Então, vamos fazer assim, copiar e colar. Perfeito! E agora a gente consegue fazer um select all from generic categories. E você vai ver que a gente tem um id automático criado para cada uma delas. E o que importa é esse aqui. Esse aqui é o ID de drama associado ao ID de filme. E aqui o ID de drama, de novo, associado ao ID de documentário. E é claro que você tem que atualizar esses nomes de acordo com os nomes das categorias que você criou. Ou conforme você quiser associá-los. Se quiser associar um outro gênero a outra categoria, fique à vontade.

---

← [Discussão sobre relacionamento entre gêneros e categorias](../m09-genre/f342-m09-a06-discussao-sobre-relacionamento-entre-generos-e.md) · [ElasticsearchGenreRepository pt.2](../m09-genre/f342-m09-a08-elasticsearchgenrerepository-pt-2.md) →
