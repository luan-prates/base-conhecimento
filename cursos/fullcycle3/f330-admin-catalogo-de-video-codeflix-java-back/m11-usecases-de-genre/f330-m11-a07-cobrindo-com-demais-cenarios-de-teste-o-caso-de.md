---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 7
titulo: "Cobrindo com demais cenários de teste o caso de uso de atualização de genre"
duracao: "09:15"
status: transcrita
conteudo_id: 8706
video_id: "5b7fcf0c-e3fa-4c2c-815f-e967b8dc42ac"
temas: []
---

# Cobrindo com demais cenários de teste o caso de uso de atualização de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Implementando o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) · [Criando classe base de testes usecasetest](../m11-usecases-de-genre/f330-m11-a08-criando-classe-base-de-testes-usecasetest.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai cobrir aqui o nosso Update General Use Case com mais cenários de teste, né, porque a gente só tinha feito até então o cenáriozinho feliz. Então vamos lá, eu vou copiar esse primeiro cenário feliz, porque a gente vai fazer um outro feliz, mas atualizando as nossas categorias, né, então given a valid command with categories when calls Update General should return. Ok, então quem que a gente vai retornar aqui, né, a gente vai gerar categoria de .from 1, 2, 3 e 4, 5, 6, né, então a gente vai usar esses dois carinhas aí. Agora a gente precisa mocar também, depois do find by id, né, aqui, o category gate e .exists by id recebendo esses caras e a gente vai retornar expected categories mesmo. Beleza? Bacana, na verdade aqui a gente vai usar o n, né, então pro que vier a gente retorna esse cara e depois a gente vai fazer o verify. Show de bola. Agora, o que a gente vai fazer aqui? Vamos adicionar o verify do category gate, times 1, exists by id, expected categories, legal, e isso aqui em tese não muda nada. Então, beleza, vamos ver se atualizou corretamente, né, mesmo com uma listagem de categorias e show de bola, atualizou. Agora a gente pode partir

**[01:46]** para o próximo, que é um cenário infeliz, né, então um cenário aonde retorna um erro. Vamos lá, given a invalid, an invalid command, aqui a gente não vai, pera aí, given an invalid name, when calls update, should return notification exception. Bacana, então a gente vai passar agora um cenário onde o nome, por exemplo, é uma string como nulo. Legal, a gente nem precisava passar o category id, né, então vamos deixar sendo uma listazinha vazia aqui de categoria id, e a gente vai criar também os final var expected error message, e aí aquele que a gente já conhece, name, should not be nulo, e o expected error count igual a 1, né, perfeito. Agora a gente vai invocar o find by id, legal, o category não precisa e o update também não precisa, porque nem vai chegar lá. Aqui a gente vai precisar invocar, né, junto do assert trough, notification exception, e aí

**[03:26]** esse carinha aqui, legal, então actual exception, aí a gente vai verificar aqui assert equals expected error count, .geterrors.size, e o expected error message, .geterrors.get0.message, bacana, e a gente vai verificar que foi chamado uma única vez o gênero no get by id, excelente. Incluso, poderíamos verificar que não foi chamado nenhuma vez, né, o category genre, e o, vou pôr aqui para vocês verem, né, esse assert, ele é meio, ele acaba sendo meio inútil, porque a gente está usando mock e não spy, mas eu vou deixar para vocês poderem ver, que a gente pode colocar aqui time 0, né, então a gente poderia verificar, né, garantir que não foi chamado nenhuma vez esses dois métodos aqui, com qualquer parâmetro que seja.

**[04:36]** Beleza, então vamos rodar o nosso teste x aqui, e ele passou, excelente. Agora a gente pode fazer um teste aonde tem um erro de validação, né, então vamos fazer um erro de validação aqui, inclusive pode ser um erro de validação junto com o erro de nome, né, para a gente já fazer os dois testes de uma vez só, que é o teste com mais de um Então vamos colocar aqui, count 2, erro 1, que é some categories could not be found, e aí 1, 2, 3, é melhor, 4, 5, 6, 7, 8, 9, e o erro message 2 é o do nome, bacana.

**[05:24]** Aqui a gente vai criar essas categorias, né, então, from 1, 2, 3, final var filmes, 4, 5, 6, que vai ser os séries, e documentários, então 4, 5, 6, 7, 8, 9, legal, vamos passar aqui agora, filmes, séries, documentários, legal, agora a gente tem que pôr aqui o mock desses caras, né, então, quando vier category gateway.exists, com qualquer coisa, a gente vai retornar apenas uma lista com filmes, né, que é o 1, 2, 3, legal, então aqui vai dar o erro, primeiro erro é esse, o segundo, deixa eu arrumar o parâmetro aqui, e agora o segundo é esse, o category.exists foi chamado uma única vez, com o parâmetro equatedcategories aqui, legal, vamos ver o que faltou de, ah tá, faltou a gente ajustar o nome, claro, smithing, melhor, smithing não, né, does not exist, should return notification except, vamos executar o nosso testezinho aqui, e também passou, bacana, agora então, falta o último teste, que é um testezinho de cenário feliz também,

**[07:17]** mas que a gente marca o nosso gênero como inativo, né, então, deixa eu copiar esse cara aqui, vou colar aqui embaixo, antes dos cenários de erros, given a valid command with inactive general, when called should return general id, ok, então ele vai criar como o isActiveTrue, e a gente vai passar isActiveFalse, beleza, então, aqui, a gente já pode até fazer um assertzinho aqui, assertions, agenera.deletedAt, né, ele vai ser assert nulo, bacana, estamos garantindo que ele tá nulo, né, então, e consequentemente, assert equals true, melhor, assert equals não, assert true agenera.isActive, então, ele foi criado como ativo, e agora a gente vai mandar pra inativo, então, aqui embaixo, a gente tem que verificar que ele não é mais nulo, ele tem um valor, e o isActive é falso, beleza, vamos rodar o nosso testezão, e show de bola, vamos rodar aqui todos os testes da nossa classe de update, show de bola, a gente até pode rodar todos os testes do nosso módulo application, né, pra garantir que todos os casos de uso estão passando, e 30 testes você executaram super rapidamente, bom, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o caso de uso de atualização de genre](../m11-usecases-de-genre/f330-m11-a06-implementando-o-caso-de-uso-de-atualizacao-de.md) · [Criando classe base de testes usecasetest](../m11-usecases-de-genre/f330-m11-a08-criando-classe-base-de-testes-usecasetest.md) →
