---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração Usecases Genres"
aula: 2
titulo: "Implementando exists by ids no categoryrepository"
duracao: "08:06"
status: transcrita
conteudo_id: 8806
video_id: "21ebc177-92ee-45d1-8a17-625612e8b0b5"
temas: []
---

# Implementando exists by ids no categoryrepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração Usecases Genres](f330-m13-testes-integracao-usecases-genres.md)

← [Início dos testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a01-inicio-dos-testes-integrados-do-caso-de-uso-de.md) · [Cobrindo de testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a03-cobrindo-de-testes-integrados-do-caso-de-uso-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E bom, como falamos na aula passada, agora chegou a hora de implementar o nosso método do Gateway de categoria, que é o existsByIds. Então, vamos lá, o que a gente vai fazer aqui? Nesse cara, a gente basicamente vai converter essa lista de categoria aí para uma lista de string, passar a lista de string para o repository, que a gente vai criar o método ainda, e depois converter o que vai retornar, que vai ser uma lista de string com os ids encontrados para a categoria id. Beleza? Então, vamos lá, como é que a gente... Isso aqui é importante vocês aprenderem, galera, porque muita gente não sabe e fica penando, né? Mas como converte o interable para um string? Existe um cara que é stringSupport, e aí você vai chamar o método .string dele, e esse método recebe dois parâmetros, tá vendo? Um splitterator e depois um boolean. Então, a gente basicamente vai pegar aqui o splitterator e a gente vai retornar falso para a paralelização, porque a gente não precisa. A gente vai pegar o getValue e converter ele aqui para a lista. Então, finalVar ids, e esse cara aqui a gente vai mudar para categoryIds, com o s minúsculo. Beleza? Então, já temos todos os ids aqui, então a gente vai passar para o gistRepository.existeByIds, né? Um cara que a gente vai criar, e vamos passar os ids aqui para ele. Vamos lá criar esse cara primeiro. createMethod, beleza,

**[01:43]** beleza, beleza. Esse cara não retorna uma categoria, ele retorna string, tá? Deixa eu só aproveitar e ajustar a identação aqui da minha classe, porque ele está usando um outro, e a gente está usando desde o começo do projeto uma identação com quatro espaços. Então, beleza. Vamos criar o método .existeByIds aqui, ele vai receber então a nossa lista de string, e aí a gente precisa implementar, fazer a query que a gente quer. Então, a gente não fez esse example ainda, e eu estou aproveitando a oportunidade para vocês entenderem. Então, como que a gente cria queries aqui? Existem duas maneiras, né? Todas elas são com a annotation chamada query do Spring Data JPA, e a gente pode criar ela direto como uma query nativa, então vai ser uma query de fato do seu provedor, então seria uma query que a gente executa no MySQL, ou por padrão uma query HQL, então seria uma query do Hibernate, por exemplo, que aí é uma query um pouco diferente, porque o Hibernate vai interpretar e depois converter para uma query nativa, e essa query nos dá mais autonomia e menos acoplamento com o provider, porque essa query consegue ser convertida para um JPA2, um banco de memória. Então, vamos lá, o que a gente vai precisar? Select c.id from category where c.id in 2.ids, beleza? Esse category, reparem que ele começa com

**[03:26]** a letra maiúscula, que é para fazer uma referência para a entidade JPA categoria, que seria essa aqui, só que como a classe se chama Category JPA Entity, teria que ser Category JPA Entity aqui. Para fazer funcionar o Category, a gente vai vir aqui e falar que o nome desse cara é simplesmente Category, tá? Aí agora sim ele vai funcionar esse Category aqui. É melhor a gente fazer isso do que ficar usando Category JPA Entity, né? Category é um nome muito grande, muito complexo, então Category é mais simples, é mais direto ao ponto. Beleza, agora o que a gente precisa fazer aqui? A gente precisa anotar esse cara com o arroba param e falar que o nome dele é Ids, para que ele seja convertido e passado para cá. Show de bola, então basicamente é isso, agora aqui a gente precisa chamar String Map Category de 2 pontos from e devolver toList aqui e aí é isso, estamos prontos.

**[04:32]** Agora vamos lá no Category mais SQL Gateway Test, que ele é um teste integrado e a gente vai fazer o teste para justamente ver se esse cara está funcionando, então vamos lá. Given Preparedness Category, beleza, vamos limpar isso aqui. When calls exists by Ids, should return Ids. Bacana, a gente não vai precisar disso aqui, não vai precisar disso aqui. Filmes, séries, documentários, acerta que tem 0, persiste os 3, acerta que tem 3, beleza. Agora a gente vai, vamos aproveitar que a gente já está fazendo aqui, Given, when, só que o nosso when vai ser o exists by Ids, e aí final var Ids igual a list.of filmes.getId, séries.getId, e aí vamos colocar uma Id fake aqui, vamos criar uma Id fake, então vamos colocar por exemplo, deixa eu pensar, Category Id.from123, legal, então esses vão ser os parâmetros que a gente vai passar para cá, e o que a gente espera de retorno, então vamos criar aqui o expected, expected Ids, é todos menos esse terceiro cara aí que é fake, beleza.

**[06:17]** Então vamos agora fazer o seguinte, actualResult, equals, o expected Id aqui e o resto a gente apaga. Vamos rodar esse nosso teste integrado. Execute, opa, ele falhou aqui, failure to load, application context, deixa eu dar uma olhadinha, error create category. Ah tá, parece que houve um problema na nossa query, vamos dar uma olhadinha se está tudo ok, ah tá, faltou definir o C aqui, beleza, agora vai.

**[07:16]** Faltou definir o C aqui galera, porque como eu estava usando como alias, então eu não tinha feito alias, obviamente não ia funcionar, agora funcionou, então a gente até consegue ver aqui as queries de outra IPA, o count, select os inserts, o count de novo, e aí depois o selectId, o error, tá vendo, funcionou. Já estamos agora implementando, vamos lá no nosso useCase.id, vamos executar o nosso teste, pra ver se ele está funcionando, agora deveria passar também, porque agora a gente tem implementação do método, e aí na próxima aula a gente faz os testes, bacana, passou também. Na próxima aula a gente enche essa classe de testes, movendo todos aqueles testes mocados que estavam no createGeneralUseCaseTest pra cá como um teste integrado.

**[08:02]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Início dos testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a01-inicio-dos-testes-integrados-do-caso-de-uso-de.md) · [Cobrindo de testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a03-cobrindo-de-testes-integrados-do-caso-de-uso-de.md) →
