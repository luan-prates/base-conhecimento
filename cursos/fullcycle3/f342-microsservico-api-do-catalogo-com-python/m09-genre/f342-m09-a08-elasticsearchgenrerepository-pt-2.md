---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Genre"
aula: 8
titulo: "ElasticsearchGenreRepository pt.2"
duracao: "06:42"
status: transcrita
conteudo_id: 15033
video_id: "4a424b8b-af74-4272-9877-c4474c5cec91"
temas: []
---

# ElasticsearchGenreRepository pt.2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Genre](f342-m09-genre.md)

← [Tabela genre_categories](../m09-genre/f342-m09-a07-tabela-genre-categories.md) · [Otimizando a busca de categorias](../m09-genre/f342-m09-a09-otimizando-a-busca-de-categorias.md) →

## Transcrição

**[00:00]** E agora se a gente tem uma nova tabela, a princípio o nosso conector do DeBizu já funciona, ele já estava certinho porque ele está observando todas as mudanças em todas as tabelas daquele banco de dados, mas a gente precisa atualizar o nosso ElasticsearchSync. Então a gente vem aqui nos nossos tópicos e precisa adicionar um novo tópico aqui, que é justamente o nosso GenreCategories. GenreCategories. E claro, se você quiser confirmar que esse tópico Realmente existe, você pode utilizar O nosso MakeListTopics, tá bom? Vamos ver, olha só Tá aqui, ó, GenreCategories e MakeConsumeTopic Topic igual CatálogoDB, genreCategories Perfeito, tá aqui nossas duas mensagens Como esperado Vamos verificar se a gente tem aqui tem um categoria id, talvez, categoria id perfeito, tem um campo categoria id tem um campo de gênero id gênero id, como esperado então a gente já sabe que o nosso tópico do debisum, ou melhor o nosso tópico gênero catégorias está sendo populado, e agora a gente adicionou aqui no nosso ElasticsearchSync o tópico ao qual ele tem que observar também, e a gente vai fazer aquele make delete connector Elasticsearch e docker compose run, vou dar o connect setup mais uma vez, e agora eu espero que o nosso local host 9200 e tudo mais, tenha um novo tópico, genry categories vamos ver, Olha só que maravilha. Está aqui, ó. Perfeito.

**[01:28]** O nosso novo tópico. Está bom? Aqui o index dele, o id dele certinho. E, ó, GenreId, CategoryId, GenreId, CategoryId. Então, como a gente vai fazer agora para dado um gênero, por exemplo, drama, eu quero retornar para nossa API quando eu fizer a busca no meu repositório, ele montado com as categorias associadas eu simplesmente vou ter que fazer uma busca aqui nesse novo índice, gênero e categorias pelo id do meu gênero, por exemplo, Drama, que vai ser esse aqui e pegar todos os category IDs associados a ele, então aqui é o 3B1 e o F54. E só para confirmar, se a gente abrir aqui o nosso índice de Categories, desculpa, de Gêneros, deixa eu vir aqui, Gêneros, você vai ver que o drama realmente é o que tem esse D aqui, tá bom?

**[02:16]** 7, 1, E, 5. Olha só, é o que aparece duas vezes. Então a gente está praticamente simulando um banco de dados relacional então a gente está basicamente simulando um banco de dados relacional mais ou menos, utilizando aqui o nosso Elasticsearch, tá bom? não é onde o Elasticsearch brilha mas é uma das soluções simples que a gente conseguiu fazer aqui com pouquíssimos dinheiros de código para fazer esse relacionamento mas na verdade ainda falta a gente realmente implementar esse relacionamento mas na verdade ainda falta a gente realmente implementar esse relacionamento aqui no nosso repositório deixa eu abrir o nosso repositório Genre Repository então o que a gente tem que fazer aqui quando eu pego o parsedEntity eu agora também tenho que pegar as categorias associadas a ele então na verdade eu tenho que fazer algo como categories igual a fetch categories for genre e aqui eu posso por exemplo passar o genre id, certo?

**[03:10]** e o que vai ser o meu genre id? vai ser o próprio hit nesse source no campo id, certo? vamos só confirmar se é isso mesmo estamos aqui em gêneros, olha só, estou em source no campo id então eu tenho aqui uma string que representa o id desse meu gênero, perfeito? Então, essa função, eu tenho aqui a sintaxe dela já até, peraí, deixa eu só, aqui vai ser um categories, categories, perfeito, tá bom? E aqui a gente vai implementar esse fetch categories for genre, onde eu tenho um gêner que é uma String, só porque ele vem de String do banco, não vem como UUID, se você quisesse parciar para UUID, mas não faz muita diferença aqui para a gente, e ele retorna aqui, por exemplo, uma lista de Strings onde cada String também representa um UUID por baixo dos panos, tá bom?

**[04:00]** E aí a gente vai ter que usar a sintaxe do Elasticsearch que é claro que eu sempre tenho que ficar olhando a documentação deles para fazer certo eu vou escrever aqui a gente tem que montar uma outra query com um term que é basicamente qual o termo de busca e a gente está buscando em genreid.keywords esse keyword é a mesma coisa que a gente tinha usado lá na outra busca cadê? aqui, está bom para o sort por exemplo beleza? porque eu não tô buscando Por um texto, na verdade, eu tô buscando Eu quero uma exact match, né? Quero que seja Exato e não buscar por textos que Contenham aquilo ou algo assim E o gênero id que eu passei aqui Tudo como string, tá bom? Porque o Elasticsearch não sabe lidar Com o UUID diretamente E aí basicamente eu vou fazer A mesma coisa aqui, hits igual self client.search e aí eu vou até copiar daqui de cima, como que faz?

**[04:48]** self client.search só que aqui o index vai ser o nosso catalogdb.codeflix.genericategories com certeza que esse é o index, tá bom? Que vai ser criado. Vamos até verificar aqui de novo na nossa URL catálogo db, code fix, gênero e catégoras perfeito, vou copiar e colar só pra garantir que eu não digitei errado o body, vai ser justamente o body que eu passei e hits, hits, mais uma vez só porque eu tô pegando, né, dentro de hits dentro de hits, tá bom? então, muito parecido com o que a gente faz quando a gente busca uma entidade ali para a gente. E aqui, ou seja, aqui eu vou ter todos os meus GenreCategories, onde o termo GenreId bateu com o que eu passei.

**[05:34]** Ou seja, olhando naquele nosso GenreCategories, ele vai retornar todos os hits aqui, onde GenreId é igual ao valor que foi passado. Então, ele vai retornar uma lista com esse cara e esse cara aqui. Então, no fim das contas, eu preciso só retornar aqui uma lista, HitSource de CategoryId, tá bom? For Hit in Hits, beleza? Então, estou só utilizando uma ListComprehension aqui. Então, estou iterando em cima dessa lista, indo no Source e buscando aqui esse category ID, no fim das contas eu vou retornar esse 3B1 e esse F543 aqui para ele, beleza? E com isso, ah, por que ele está errado? Ah tá, faltou o self aqui, perfeito, eu acredito que agora a nossa API, quando a gente rodar ela aqui, deixa eu mostrar aqui em gêneros, você vai ver que agora sim ela está trazendo, olha só, catégoras com a listagem das categorias associadas.

**[06:32]** Maravilha! Mas tem um problema aqui, eu quero que você pense nessa solução e perceba quais são os tipos de problemas que tem aqui. Eu vou deixar para falar um pouquinho sobre isso na próxima aula.

---

← [Tabela genre_categories](../m09-genre/f342-m09-a07-tabela-genre-categories.md) · [Otimizando a busca de categorias](../m09-genre/f342-m09-a09-otimizando-a-busca-de-categorias.md) →
