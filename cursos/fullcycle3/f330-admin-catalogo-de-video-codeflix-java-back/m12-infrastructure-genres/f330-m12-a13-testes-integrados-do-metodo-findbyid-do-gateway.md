---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 13
titulo: "Testes integrados do método findbyid do gateway de genre"
duracao: "04:36"
status: transcrita
conteudo_id: 8800
video_id: "6e62ca24-18ac-48ad-aa98-0d4253ba19a8"
temas: []
---

# Testes integrados do método findbyid do gateway de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Implementando o método deletebyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a14-implementando-o-metodo-findbyid-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer o FindById do nosso MySQL Gateway, né, então a gente vai começar fazendo os testes unitários, é claro. Vamos lá, então, eu já tô aqui na nossa classe, na GeneralMySQLGatewayTest, e vou começar a criar um novo teste, né, então isso aqui vocês já sabem de core e salteada. Arroba teste, public void, teste, agora vamos colocar o nomezinho aqui, então, given a preexisted genra when calls findById should return genra.

**[00:45]** Legal, vamos então, vamos até copiar aqui, ó, given, copiar esse cara aqui, a única diferença é que é o seguinte, a gente vai copiar com algumas categorias, vamos criar algumas categorias para ficar mais completinho, né, o nosso querido teste. Então, temos aqui as categorias, vamos adicionar as categorias no nosso gênero, né, então, filmes e séries.getId, vamos salvar com as categorias e vamos verificar que tem um cara no banco. Legal, agora, o when, basicamente, a gente precisa chamar o gateway, findById, passando a genra.getId, vamos chamar o get mesmo, é a mesma coisa que se aplica, então, deveria ter no banco, deveria estar preexistido e a gente tem a certeza disso, o teste é pra isso, então eu vou chamar o get mesmo, porque se não tiver, que ele lance o no such element.

**[01:52]** E aí o then, fazendo a verificação aqui, então, vamos copiar, vamos copiar isso aqui mesmo e a gente corrige aqui embaixo, então, vamos verificar que, opa, faltou a gente criar as nossas pequenas variáveis aqui, ó, faltou a gente criar isso aqui, então, vamos lá pra baixo, vamos passar aqui pra cima. Esse cara aqui é, na verdade, o expected categories, né, legal, esse carinha aqui é o expected, expected is active, show de bola aqui, agora a gente vai verificar que o expectedId é findByExpectedId e a genra.getId.

**[02:45]** Né, esse cara aqui a gente até pode usar aqui, não tem problema, e ele vai ser o expected aqui, então, assertEquals, Equals, Equals, Equals, legal, createdGet, o updatedGet, esse cara aqui não vai ser isso, né, vai ser o updatedGet, assim, e verificar que é nulo, porque ele realmente vai estar nulo, né, a gente está criando como ativo true. Legal, e aí o outro teste é, basicamente, se a gente não persistir nenhuma informação e fazer um get, né, por id, então, não vamos persistir nada, o expectedId aqui, ó, vai ser um id qualquer, genra.id, pronto, 1, 2, 3, não vai ter nada no banco, a gente vai dar esse cara, a gente não vai chamar o ponto get, né, então, ele vai retornar um optional, e aí a gente vai simplesmente verificar aqui, ó, assertTrue do isEmpty, né, então, a gente vai simplesmente verificar que esse cara vai retornar true vazio.

**[04:01]** Opa, a gente não mudou o nome do teste, né, então, given a inveted genra.id, when calls find by id, should return empty, show de bola, vamos executar aqui os nossos testes, esses dois testezinhos vão quebrar, e na próxima aula, a gente vai, de fato, implementar, né, então, ele acabou não quebrando, porque, por padrão, ele está retornando empty aqui, mas é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o método deletebyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a12-implementando-o-metodo-deletebyid-do-gateway-de.md) · [Implementando o método findbyid do gateway de genre](../m12-infrastructure-genres/f330-m12-a14-implementando-o-metodo-findbyid-do-gateway-de.md) →
