---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 12
titulo: "Criar a interface do gateway de genre"
duracao: "05:05"
status: transcrita
conteudo_id: 8648
video_id: "b019ea7e-73cf-4e69-a29e-5341c2042ee5"
temas: []
---

# Criar a interface do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Implementando o comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a11-implementando-o-comportamento-de-adicionar-e.md) · [Boas-vindas ao módulo de usecases de genre](../m11-usecases-de-genre/f330-m11-a01-boas-vindas-ao-modulo-de-usecases-de-genre.md) →

## Transcrição

**[00:00]** Olá sejam bem-vindos a mais uma aula e na aula de hoje a gente vai fazer o repositório, o Gateway, a interface do Gateway do Genre, do nosso agregado atual então a interface de comunicação para obter informações, um intercâmbio de informações. Vamos lá, vou expandir aqui o menu lateral, ainda estamos dentro de Domain e olha como já está tomando cara o nosso sistema, o Category, bonitão aqui pertinente a Category Genre, coisa de paginação, úteis aqui, então olha como já está tomando uma cara muito bacana, está ficando bem show isso aqui. Então vamos lá, o que a gente vai fazer? A gente vai criar aqui um interface chamada Genre Gateway, então vai ser o Gateway de comunicação do nosso querido Genre. O que a gente vai colocar aqui então?

**[00:55]** Vamos lá, vamos fazer muito parecido com o de categoria, por hora ele não vai ter nenhum método a mais nem método a menos, então, Create, que vai receber um Genre beleza, a gente vai ter o Void Delete By ID, que vai receber um Genre ID, a gente vai ter o Optional Genre, que vai ser o Find By ID, recebendo um Genre ID legal, a gente vai ter um que retorna o Genre, que é o Update, e recebe um Genre, esse aqui é um pouco mais como a gente fala, um gênero, e por último o Pagination de Genre que é o Find All, recebendo um Genre, um Search Query, só que esse Search Query a gente vai fazer o seguinte, a gente tem um Search Query aqui, só que esse cara, ele é um cara, ele é genérico, a gente não precisaria deixar ele aqui dentro de categoria, a gente poderia deixar dentro ou de útils, de útils acho que talvez nem tanto, mas que está dentro

**[02:36]** de Pagination, para a gente reutilizar esse cara, porque ele é um cara genérico, então o que eu vou fazer, a gente vai movimentar ele para dentro de Pagination mesmo, movimentar ele para cá, beleza, e aí a gente vai renomear ele para não vai ser mais Category Search Query, vai ser Search Query apenas, e aí a gente vai receber aqui dentro do nosso Find All, esse Search Query, e aí aqui no Category também, a gente está recebendo um Search Query genérico, beleza, vamos executar todos os testes aqui da aplicação para ver se está passando bonitinho ainda, primeiro vamos executar os testes do Domain, porque eles são mais rápidos, então vamos executar aqui todos os testes do Domain, excelente, todos passaram, do Application, também são rápidos, excelentes, também todos passaram, e alguns testes até que estão demorando bastante, depois a gente poderia ver o porquê que esses testes de creation estão demorando um pouco mais, mas ainda está um tempo muito bom, e agora a gente pode rodar os testes de infraestrutura, que esse demora bastante, principalmente que tem os testes end-to-end, mas é para garantir que está tudo funcionando,

**[04:16]** ainda mais que a gente fez um, não sei se foi o primeiro Refactor do curso, mas que é mover uma classe que já estava sendo usada para um outro pacote e renomear, então isso é muito importante, e é bom que você faça isso com a ajuda da IDE, porque se você fizer na mão, mover a classe na mão, fizer tudo com a mão, você vai ter que atualizar um monte de referência das outras classes que estavam usando ela, então dá um trabalhinho, mas faça usar a IDE para isso, usar a IDE ao seu favor para você aumentar a sua produtividade. Bom, é isso, espero que vocês tenham gostado, no próximo módulo a gente já começa a criar os casos de uso de gênero, e nesse módulo a gente trabalhou no agregado, então vejo vocês na próxima aula.

---

← [Implementando o comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a11-implementando-o-comportamento-de-adicionar-e.md) · [Boas-vindas ao módulo de usecases de genre](../m11-usecases-de-genre/f330-m11-a01-boas-vindas-ao-modulo-de-usecases-de-genre.md) →
