---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração Usecases Genres"
aula: 3
titulo: "Cobrindo de testes integrados do caso de uso de criação de gênero"
duracao: "04:50"
status: transcrita
conteudo_id: 8807
video_id: "2852c0b7-0c1f-42cd-84b3-9c74b7188c11"
temas: []
---

# Cobrindo de testes integrados do caso de uso de criação de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração Usecases Genres](f330-m13-testes-integracao-usecases-genres.md)

← [Implementando exists by ids no categoryrepository](../m13-testes-integracao-usecases-genres/f330-m13-a02-implementando-exists-by-ids-no-categoryrepository.md) · [Testes integrados do caso de uso de get de gênero por id](../m13-testes-integracao-usecases-genres/f330-m13-a04-testes-integrados-do-caso-de-uso-de-get-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e agora a gente vai continuar então os nossos testes integrados do Create General Use Case. Vamos lá, como é que a gente estava fazendo? A gente estava indo lá no nosso Create General Test, no caso, no teste do próprio caso de uso mesmo, só que esses aqui, como eles são testes unitários e utilizando o Moquito, a gente vai só copiar e tirar tudo que for Moquito para fazer um teste mais real, então vamos lá, vou colar aqui o segundo, esse aqui, esse aqui a gente vai inverter, então vamos criar sem categoria, o primeiro ali a gente já criou com categoria, esse aqui a gente vai criar sem categoria, vamos fazer o seguinte, sem categoria, então lista vazia, expected category id, esses Moqs a gente vai tirar, então não tem Moq algum, vai chamar o caso de uso, vai retornar, beleza, e a gente vai copiar esse cara, vamos copiar esse cara para cá, então vamos trazê-lo aqui, beleza, e aí expected name, vamos corrigir aqui, vai ter que corrigir de todos, show de bola, ah tá, ele tá falando que realmente não tem, então não tem problema, vamos deixar

**[01:43]** assim mesmo, vamos lá pegar o próximo teste aqui então, depois a gente executa a classe inteira de testes, tá, então, given the value of a command with inactive genre when calls create, beleza, então esse aqui é criar com o gênero inativo, expected name, vamos tirar o Moq aqui, não tem mais Moq algum, e aí vamos copiar esses Asserts aqui e trazer pra cá, e a gente vai ter que mudar né, porque esse aqui ele vai criar inativo, bom, esse cara vai estar inativo e esse cara vai ser Assert Not Null, beleza, vamos pro próximo, vamos trazer pra cá, esse aqui é given a invalid empty name, beleza, então esse aqui é um teste de cenário de erro, ele vai passar, tá, aqui não tem muito segredo a gente até pode deixar esses verifies aqui pra garantir que nada foi, nenhum daqueles métodos foi chamados, mas é mais por uma questão de capricho mesmo, não precisaria de fato ter, beleza, invalid no name também, deixa eu aproveitar e mudar esse cara pra expected igual a gente tá fazendo nos outros, pra manter o padrão, beleza, beleza, então já passamos quase todos, vamos trazer mais esse aqui agora, esse aqui é given a invalid

**[03:23]** comment, recalls created general and some categories does not exist, should return domain exception, tá, esse cara aqui eu vou pular, por quê? Porque o próximo teste aqui ele já tem, já cobre esse cenário e o cenário de um nome inválido, ele já retorna duas exceções de uma única vez, então esse cara aqui ele é mais importante pra gente, vamos lá em cima, vamos copiar esse aqui ó, o gênero criado, vamos trazer lá pra baixo, porque aqui a gente vai ter um só gênero e os outros dois eles, eles simplesmente não vão estar presentes, então vamos criar os séries aqui só pra manter a compatibilidade, e aí o séries vai deixar de existir lá, beleza, series.getid, bacana, vamos tirar o mock, beleza, então ele vai chamar e vai fazer o assertion aqui, show de bola, é isso aí, vamos rodar todos os testes então, garantir que tudo tá funcionando, e perfeito né, todos os testes passaram, temos aqui a nossa classe bonitinha rodando, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando exists by ids no categoryrepository](../m13-testes-integracao-usecases-genres/f330-m13-a02-implementando-exists-by-ids-no-categoryrepository.md) · [Testes integrados do caso de uso de get de gênero por id](../m13-testes-integracao-usecases-genres/f330-m13-a04-testes-integrados-do-caso-de-uso-de-get-de-genero.md) →
