---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 20
titulo: "Implementando o caso de uso de listagem de categorias"
duracao: "09:26"
status: transcrita
conteudo_id: 8354
video_id: "c030653a-703d-4c6d-bd30-c04e7a0e5837"
temas: []
---

# Implementando o caso de uso de listagem de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Testes unitários do caso de uso de listagem de categorias](../m04-usecases-categoria/f330-m04-a19-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Encerramento do módulo](../m04-usecases-categoria/f330-m04-a21-encerramento-do-modulo.md) →

## Transcrição

**[00:00]** Olá, sejam todos bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o nosso último caso de uso aqui da categoria que é o da listagem perfeito? Então, bora lá, né, vamos vir até o package main aqui, a gente vai criar um novo package dentro de retrieve, que é o list, né, então o retrieve vai passar a t2, que é o get-list, e aqui no list a gente vai ter essas nossas caras, né, então, primeiro de tudo, vamos começar pelo output, né, category-list-output, esse cara é um record, e aí ele vai ser um string name, string description, boolean isActive, instant.createdAt, instant.deletedAt, instant.updatedAt, a gente move o updated para cima, né, para ficar igual aos outros, e o category-id aqui como o id, bacana? Então, agora a gente pode ir para o nosso caso de uso, que é list-categories-use-case, esse cara é a abstração e extends de um use-case, e recebe o category-search-query e retorna um pagination-category-list-output, beleza?

**[01:40]** E agora a gente vai aqui partir para o default, né, para a implementação de fato, que é o que extende dele, implementa o método aqui, vamos colapsar para ficar focando aqui no nosso arquivo, e query, a gente sabe, né, que a gente vai precisar do private-final-category-gateway, a gente sabe que a gente vai precisar do construtor, aqui o mesmo de sempre, né, requireObject, requireSnoneNull, e aí beleza, então a gente já tem aqui a base, né, aqui na implementação, o que a gente vai fazer? A gente vai chamar o dis.category-gateway.findAll, passando o aQuery, e aí ele vai retornar um pagination de categoria, né, então a gente quer converter ele para um pagination de category-list-output. Então o que a gente vai fazer? A gente vai criar um cara aqui chamado map, e esse map, ele vai receber uma função mapper, que é basicamente o from desse cara, né, então vamos criar aqui o factory-method, né, então primeiro static-category-list-output-from, category-a-category, então esse cara ele vai ser criado a partir de uma categoria, ah, e aqui na listagem, né, eu acabei mapeando tudo isso, mas se a gente faz, talvez não precise de tudo isso, a gente não precisa da data de atualização, e tampouco, quiçá, a data, a data de direção vamos deixar,

**[03:25]** mas a data de atualização é indiferente pra listagem, né, esse cara a gente só vai utilizar mesmo na hora de fazer um get por id, por isso que lá tem tudo. Então, description, vamos passar aqui a category.createdAt, a category.deletedAt, ok, então id, name, description, ah tá, faltou isActive aqui, então a category.isActive, beleza, já temos o nosso factory-method, e agora a gente tem que criar o map, então vamos aqui até o pagination, e aqui a gente vai criar um cara que é o seguinte, public, ele vai ter um R, né, genérico, então tipo do resultado desse cara vai ser genérico na hora que eu vou inferir na hora que eu estiver fazendo uma chamada, e aí a gente vai chamar esse método de map, igual o que a gente tem no stream, por exemplo, ele recebe um function, né, que vai receber T e vai retornar R, e ele chama mapper, quem que é esse R? R é o resultado, quem que é o T? T é o que ele já tem, e aí é basicamente um dis.items.stream.map, a gente vai passar o mapper que a gente já tem ali, e o toList, né, então beleza, e aí introduz uma nova variável, a new list, final, e aí a gente vai retornar aqui, ó, new pagination, passando

**[05:09]** o valor que a gente já tem aqui, então currentPage, currentPage, total, e os novos itens, opa, e aí new list de itens, excelente, faltou o resultado aqui, que é um pagination de R, e agora sim a gente tem esse nosso método map, que é basicamente, pega a lista que a gente já tem e converte ela numa lista de outra coisa, e a conversão a gente vai passar aqui por parâmetro, tá vendo? Então a gente converte aqui, ele era um findJob de pagination de category, virou um pagination de category list output. Então vamos até o nosso teste lá pra ver se tá funcionando, opa, esse cara aqui na verdade é actualResult, esse cara aqui, currentPage, não é o pairPage, é o currentPage, e vamos ver se tá funcionando.

**[06:17]** Beleza, o primeiro teste passou, né, então toda a comparação aqui tá sendo feita, agora a gente tem que criar os outros testes, então givenEvaluatedResult, givenEvaluatedClarity não tem result, então vamos colocar aqui uma lista de category vazia, ele vai retornar isso, então aqui ele é sempre 0, expectedElementCount 0, expected, aqui é um pagination, aqui é um pagination diferente, porque ele já vai ser um pagination vazia, na verdade a gente vai fazer só por conta da comparação de tipos, e beleza, o categorySize é 0, ele vai comparar com 0, vamos ver aqui, ficou de bola, esse teste também passou, era um teste onde simplesmente a gente só retornou uma lista vazia, e agora a gente vai fazer um teste onde a gente simula uma exception vindo do nosso Gateway, então a gente também não vai precisar desses caras, porque a gente vai simular uma exceção, a gente não vai precisar criar o pagination, não, não, beleza, aqui sim que a gente vai mudar.

**[07:38]** Então, then throw new IllegalState, expectedErrorMessage, vamos declarar aqui, GatewayError, beleza, e aí a gente vai cobrir aqui com o assertions, assertThrows, IllegalStateException, e aí passa para cá, então vamos só quebrar uma linha aqui para ver mais fácil, actualResult vai ser actualException, porque ele vai retornar um erro, e é aqui agora que a gente vai comparar o expectedErrorMessage com o que veio aqui de mensagem, ficou de bola, vamos ver se ele tá passando, e passou também, então, excelente, isso significa que agora todos os nossos testes aqui, todo o cenário da nossa listagem de categorias também está coberto, vamos rodar aqui todos os testes, do modo da ApplicationTest, VerificationTest, vamos rodar tudo aqui para garantir que está tudo funcionando, e beleza, 19 testes passaram em 1 segundo praticamente, então foi absurdamente rápido, esse teste está demorando aqui, tem alguma coisa específica que ele demora, acho que não né, bom, beleza, então é isso, espero que vocês tenham gostado, terminamos agora o último caso de uso, e esse nosso módulo, que foi focado nos casos

**[09:19]** de uso da aplicação, então, que vejo na próxima aula.

---

← [Testes unitários do caso de uso de listagem de categorias](../m04-usecases-categoria/f330-m04-a19-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Encerramento do módulo](../m04-usecases-categoria/f330-m04-a21-encerramento-do-modulo.md) →
