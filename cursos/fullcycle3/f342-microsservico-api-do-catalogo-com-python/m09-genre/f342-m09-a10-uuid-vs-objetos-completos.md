---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Genre"
aula: 10
titulo: "UUID vs Objetos completos"
duracao: "02:18"
status: transcrita
conteudo_id: 15035
video_id: "c3cdee1f-52ad-4dcc-aef1-94f3b7fa118d"
temas: []
---

# UUID vs Objetos completos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Genre](f342-m09-genre.md)

← [Otimizando a busca de categorias](../m09-genre/f342-m09-a09-otimizando-a-busca-de-categorias.md) · [Testes para ListGenre](../m09-genre/f342-m09-a11-testes-para-listgenre.md) →

## Transcrição

**[00:00]** Pessoal, só queria levantar mais um pequeno ponto aqui de discussão, que eu acho importante que a gente entenda as decisões que a gente está tomando, quando elas são por simplicidade ou quando são pelo negócio e tudo mais. Aqui, eu coloquei UUID versus objetos completos. Por quê? Você percebeu, a gente está retornando catégorias só como uma lista de idês, que foi o padrão que a gente seguiu lá no nosso outro projeto também. Mas, se quiséssemos, a gente poderia sim fazer com que Categories, na verdade, fosse aqui um objeto completo nesse sentido, olha só. A gente teria Categories como uma lista de objetos também. Inclusive, o Elasticsearch é muito bom nisso, tá bom? Em fazer documentos e subdocumentos, né? Então, um objeto alinhado dentro de outro. E quais vantagens e desvantagens? A desvantagem é que, é claro, ocupa mais espaço, precisa de mais implementação e tudo mais.

**[00:53]** E a vantagem é que você conseguiria, por exemplo, buscar índice de gêneros. Você poderia definir que a sua busca é para incluir o nome de categorias também. Então, pode não fazer muito sentido aqui, por exemplo, mas, por exemplo, se você quisesse buscar, né? Então, no seu endpoint de vídeos, a princípio, eu estaria buscando só pelos títulos do vídeo ou descrição ou alguma coisa do tipo. Se você fizesse dessa maneira aninhada, você poderia fazer algo como ah, não, se ele buscar por drama, vai trazer tantos vídeos que tem um drama no título deles, quanto os vídeos que tem uma categoria ou um gênero com o nome drama. Enfim, é importante que você entenda essas vantagens e desvantagens e que você entenda basicamente que aqui não tem certo e errado, tá bom? A gente optou pelo caminho mais simples para não ficar muito grande, muito extenso esse projeto, tá? A gente está tentando reduzir um pouco o tamanho desses projetos, mas eu quero que você entenda que você tem que saber por que você está tomando uma decisão. A gente optou ter a relação entre esses dois objetos, tá? Mas você poderia sim, inclusive como é um banco de dados não relacional, o Elasticsearch, ele é por documento, você poderia sim ter essa questão de é quase uma, eles chamam de denormalização, né? Que geralmente em bancos de dados relacionais a gente evita isso, a gente tem algo mais normalizado, que a gente só tem a referência entre os idês, mas aqui não é um erro fazer isso na Elasticsearch não tá bom? Então é uma decisão sua de negócio fazer isso ou não então essa aula 10 aqui foi só pra trazer esse ponto, eu acho que é legal vocês terem isso em mente ter essas vantagens e desvantagens e pensando o que você quer implementar e como fazer isso, perfeito?

---

← [Otimizando a busca de categorias](../m09-genre/f342-m09-a09-otimizando-a-busca-de-categorias.md) · [Testes para ListGenre](../m09-genre/f342-m09-a11-testes-para-listgenre.md) →
