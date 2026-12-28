---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 7
titulo: "Testes do comportamento de update do genre"
duracao: "06:54"
status: transcrita
conteudo_id: 8643
video_id: "90e6ce59-44ae-4e94-b18a-2c6d5fa693ff"
temas: []
---

# Testes do comportamento de update do genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Implementando o comportamento de ativar um genre](../m10-entidade-genre/f330-m10-a06-implementando-o-comportamento-de-ativar-um-genre.md) · [Implementando o comportamento de update do genre](../m10-entidade-genre/f330-m10-a08-implementando-o-comportamento-de-update-do-genre.md) →

## Transcrição

**[00:00]** Olá, bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o TDD primeiro do método de update da nosso querido gênero. Então, vamos abrir aqui, vamos direto pro nosso testezinho. A gente já tem alguns bons testes aqui e vamos criar mais um. Eu vou copiar esse do inactivatedGeneral aqui e a gente vai fazendo com base nele. Então, given a validGeneral when call loopDate should receive general loopDate.

**[00:45]** Então, expectedName vai ser ação, o expectedExact vai ser true, vai ter categoria 0. A gente vai criar um gênero aqui com o nome todo tosco em minúscula ação, como se fosse um nome escrito errado, um typo errado. A gente vai criar ele como falso já, então vamos manter de falso, as verificações aqui estão ok. Esse cara a gente também vai fazer dessa mesma forma, a diferença é que aqui a gente vai chamar o loopDate e aqui no loopDate a gente vai passar o novo nome e o novo expectedExactive.

**[01:31]** Bom, vamos então verificar, assertNotNull aqui o id, assertEquals o nome, então a gente vai esperar que ele venha o que a gente passou de expected, o exactive também. A gente vai esperar que a quantidade de categorias seja do mesmo tamanho, actualCreatedEdge, e aqui no loopDate a gente vai ter um parâmetro novo que é o parâmetro de categorias. Então vamos ter aqui, vamos passar uma lista vazia, vou até fazer o seguinte, vamos criar uma categoria aqui, expectedCategories, list.of, categoria de .from, 1, 2, 3.

**[02:27]** Então a gente vai esperar isso aqui como categoria, então a gente vai passar aqui list.of, categoria de .from, 1, 2, 3, ou simplesmente a gente pode passar o expectedCategories. E aí agora a gente vai fazer um match desses dois caras, então o expectedCategories tem que bater com o que a gente tem lá, o createdEdge vai ser igual ao que já era, o updatedEdge vai ser true, ele vai vir com o notNull do updatedEdge, a gente pode até remover esse cara, ele é inútil, e o assertNull, beleza.

**[03:13]** Então esse aqui é um teste de loopDate, a gente até pode mudar o nome, given, invalid, inactive, general, when called, loopDate, shouldReturn, general, loopDate, ok. Agora a gente vai fazer o mesmo no cenário de loopDate, mas ao contrário. Então, ação, e aqui vai ser true, e aqui vai ser false. Legal, então aqui a gente vai verificar assertTrue, assertTrue, e aí depois do loopDate a gente vai verificar assertNull.

**[04:28]** Ele vai para inativo, e o expected aqui vai ser false, as datas vão ser a mesma coisa. Excelente. Ah, também a gente pode fazer o teste do validDate passando um valor inválido, então vamos fazer o seguinte, vamos copiar isso aqui, vamos passar para cá, e a diferença é que a gente vai copiar um assert, esses asserts aqui. Então, expectedErrorCount, expectedErrorMessage, porque no loopDate agora a gente precisa chamar o validDate também né, porque no loopDate o validDate vai lançar a exception de notification assim como no create lançava, porque ele chamava o construtor.

**[05:21]** Então, vamos verificar esse cara aqui, a gente não precisa mais disso aqui, e o gênero precisa, então beleza. Esse categories aqui é ok, a gente pode deixar, é inútil mas a gente pode deixar. Show de bola, e a diferença é que a gente vai ter que passar agora uma string vazia aqui para o nome, que seria o nome inválido. Podemos até replicar esse teste passando o cenário do nome nulo. Então, even a validGeneral, na verdade ele é um gênero válido, when call update with empty name should receive notification exception.

**[06:22]** A mesma coisa aqui por debaixo, só que aqui vai ser o invalidNullName, aqui vai ser uma string, aqui vai ser o nulo, excelente. Bom, vamos fazer o processo do DDD, vamos rodar aqui o nosso testezinho, ele vai quebrar, e aí agora a gente vai para o próximo passo que é fazer a implementação de fato. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o comportamento de ativar um genre](../m10-entidade-genre/f330-m10-a06-implementando-o-comportamento-de-ativar-um-genre.md) · [Implementando o comportamento de update do genre](../m10-entidade-genre/f330-m10-a08-implementando-o-comportamento-de-update-do-genre.md) →
