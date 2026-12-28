---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Domain Genre"
aula: 1
titulo: "Domain Genre"
duracao: "05:57"
status: transcrita
conteudo_id: 12442
video_id: "9015175d-701f-46a2-8bbd-e647dc3e0096"
temas: []
---

# Domain Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Domain Genre](f341-m08-domain-genre.md)

← [Código-Fonte](../m07-implementando-nossa-api-parte-2/f341-m07-a10-codigo-fonte.md) · [Implementando a Entidade Genre](../m08-domain-genre/f341-m08-a02-implementando-a-entidade-genre.md) →

## Transcrição

**[00:00]** E aí pessoal, bem-vindos ao nosso módulo 7, onde a gente vai começar agora a trabalhar com outro domínio. Então a gente fechou o nosso domínio de categoria e agora a gente vai começar a trabalhar com o domínio de gender, ou gênero. E uma coisa importante desse módulo é que a gente vai andar um pouco mais rápido, porque a ideia foi que o primeiro módulo a gente foi fazendo bem aos pouquinhos, bem devagar ali, com bastante detalhe. E agora esse módulo vocês vão ver que é muito parecido com o outro, principalmente porque a gente utilizou as técnicas de Clean Architecture e tudo mais, então vocês vão ver que muita coisa vai se repetir, a gente vai ver aqueles mesmos padrões de use case e na verdade de domínio, começando na nossa entidade, o core da nossa aplicação, e depois passando para o nosso use case e depois passando para a nossa API.

**[00:45]** Então nesse módulo a gente vai tratar especificamente do domínio e no módulo seguinte a gente já vai direto para a nossa API com Django para o domínio de gender. E aqui a gente não vai fazer de novo aquela conversa, porque a gente mais uma vez que está querendo andar um pouquinho mais rápido, não sei se vocês lembram daquela conversa que a gente fez com o cliente no módulo anterior. Então aqui eu vou assumir que a gente já conversou, já resolveu tudo direitinho e vamos apresentar brevemente como vai ser o nosso domínio de gênero. Você vai ver que ele é bem parecido mesmo com o nosso de categoria, com alguns pequenos detalhes. Então, a princípio, a gente vai ver que os atributos do domínio de gênero, eles são o seguinte, ele vai ter um ID, que mais uma vez vai ser um UUID, ele vai ter também um name, que vai ser uma string basicamente, o nome daquele gênero, vai ter um atributo chamado executive, que vai ser um booleano, igual ao nosso categoria, e agora que entra a principal diferença.

**[01:39]** Ele vai ter aqui uma referência a catégorias, e aqui é uma coisa interessante, porque aqui a gente tem um gênero tendo várias categorias, mais uma vez, esse é um requisito que a gente obteve depois de conversar com o cliente, entendendo o nosso domínio, as regras do nosso domínio, e o cliente falou o seguinte, olha, eu quero ter, por exemplo, o gênero romance, e eu quero ver as categorias associadas a ele, eu quero dizer que o gênero romance tem categorias como um filme, um longa metragem, um curta metragem, um documentário, e coisas do tipo. Então, você vai perceber que esse categories aqui, ele vai ser diferente, porque ele não vai referenciar diretamente a nossa entidade categoria, mas sim vai referenciar o ID dela, então na verdade, ele vai ser um conjunto de UUIDs, onde cada UUID, ou melhor, cada elemento desse conjunto, referencia uma entidade categoria, beleza?

**[02:33]** Assim a gente garante que os nossos domínios, apesar de terem uma certa dependência, digamos assim, uma dependência de negócio, mas fisicamente eles continuam separados, eu consigo trabalhar aqui em domínio, consigo trabalhar em categoria, em domínio não, desculpa, consigo trabalhar no domínio gênero e no domínio categoria separadamente, sabendo que em algum momento eu vou ter que fazer essa orquestração entre esses dois domínios, e a gente vai ver que essa orquestração vai ser feita justamente na camada mais externa, que no nosso caso, estou tentando arrastar aqui para a esquerda, consegui, vai ser na nossa camada de Use Cases, que é a nossa camada de aplicação, ou Application Business Rules, como eles chamam aqui, no Clean Architecture, então nessa camada acima que a gente vai fazer essa orquestração de, ah, eu tenho aqui a associação entre gêneros e categorias, tá bom?

**[03:21]** Então até o momento a única dependência de gênero para a categoria vai ser esse UUID, e a gente vai ter alguns métodos, deixa eu colocar mais um aqui, outro texto aqui, a gente vai ter alguns métodos, como por exemplo, a gente vai ter o Change Name, tá bom? Então ao invés de Update aqui eu posso chamar só Change Name, beleza? Esse aí vai ser uma String, vai receber uma String, eu vou ter o Add Category, que é esse método, é o efetivamente mais diferente, digamos assim, que vai receber um UUID, tá bom? E vai adicionar no meu conjunto, nessa lista, digamos assim, de categorias, e é claro que eu vou ter, análogo a esse, eu vou ter o meu Remove Category, tá bom? Que também vai receber um UUID, com D maiúsculo, consegui, beleza.

**[04:07]** E aí, como ele tem esses Active, a gente sabe que ele vai ter aquele método Activate e Deactivate, então você vai perceber que esse nosso domínio, o Genre, ele é muito muito parecido com o outro, com exceção desse Add Category e Remove Category, e aqui na verdade o Change Name nada mais é do que uma versão mais específica do nosso Update Category, que na verdade recebia nome e descrição, mas como o nosso domínio Genre, nossa entidade Genre, só tem nome, a gente pode colocar algo como Change Name, pra deixar bem claro que olha, eu tô aqui mudando o nome, ou tô adicionando uma categoria, ou tô removendo uma categoria dele, beleza? Então esse é o nosso, digamos assim, é o nosso domínio, e a gente vai trabalhar com alguns casos de uso nele, já vamos apresentar aqui os nossos casos de uso também, deixa eu colocar aqui, Use Cases, tá bom?

**[04:55]** No plural, vamos ter só 4 Use Cases aqui, beleza? Aqui vai ser o List, List Genre, vai ter o Create Genre, vai ter o Delete Genre e o Update Genre, e aí esse Update no caso, que vai ser o responsável por receber uma requisição e chamar os métodos aqui de acordo com aquela requisição, por exemplo, eu posso falar, eu posso passar que eu quero atualizar o nome, categoria, adicionar uma categoria, ou remover uma categoria, ou coisa do tipo, e aí ele vai fazer esse update de acordo com os métodos expostos no nosso domínio, beleza? Então você vai ver que esse domínio aqui é quase, na verdade eu diria que até mais simples que o nosso de categoria, com esse complicador aqui, que não é nada demais, a gente vai ver que não é uma grande coisa, só que ele referencia IDs externos, digamos assim, tá bom?

**[05:48]** Com uma dependência externa. Então com essa introdução aqui do nosso domínio, a gente tá pronto pra começar a implementar os nossos Use Cases.

---

← [Código-Fonte](../m07-implementando-nossa-api-parte-2/f341-m07-a10-codigo-fonte.md) · [Implementando a Entidade Genre](../m08-domain-genre/f341-m08-a02-implementando-a-entidade-genre.md) →
