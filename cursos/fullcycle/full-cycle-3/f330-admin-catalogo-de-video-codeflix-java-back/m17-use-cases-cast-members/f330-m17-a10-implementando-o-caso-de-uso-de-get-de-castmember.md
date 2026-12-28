---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases cast members"
aula: 10
titulo: "Implementando o caso de uso de get de castmember por id"
duracao: "04:37"
status: transcrita
conteudo_id: 9046
video_id: "dc52b6c2-2a1b-49f5-9933-b0e05b2bc5d1"
temas: []
---

# Implementando o caso de uso de get de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases cast members](f330-m17-use-cases-cast-members.md)

← [Testes unitários do caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a09-testes-unitarios-do-caso-de-uso-de-get-de.md) · [Testes unitários do caso de uso de listagem de castmembers](../m17-use-cases-cast-members/f330-m17-a11-testes-unitarios-do-caso-de-uso-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar de fato o caso de uso de getCastMember por id. Então, bora lá. Eu vou fechar essa classe aqui de teste por hora. Vou expandir aqui o teste e vou vir aqui para o nosso castmember. A gente vai fazer a mesma coisa, então vamos criar um package chamado retrieve. E aí dentro de retrieve, um novo package chamado get. Como o get tem um output, ele gera um resultado, a gente vai começar por ele. Então, castmember output. Ele é um record, como sempre.

**[00:49]** Ele vai ter aqui então, id, name, castmember type, ele vai ter o instant created at e o updated at. E ele vai ter, claramente, um querido factory method a partir do nosso castmember, a member. E é basicamente retornar este cara proxiando aqui os valores. Então, a member.getName, a member.getType, a member.createdAt, a member.updatedAt. Bacana.

**[01:37]** Então, com o output pronto, a gente pode começar a criar de fato o getCastMember by id use case. Como a gente já aprendeu, ele vai ser um sealed abstract. Então, ele vai controlar exatamente quem que pode estender dele. Então, ele é um caso de uso, extends use case, que recebe uma string e retorna um castmember output. E ele permite, deixa eu copiar este cara aqui. Default getCastMember by id. Então, vamos criar este cara.

**[02:23]** Este cara estende de getCastMember by id. Ele é final e vamos implementar aqui o método faltante. Vamos, então, trazer a nossa dependência. Então, final castmember gateway, criar o construtor, final objects require non-null. E beleza, agora a gente já pode fazer a implementação, que é bastante simples. Então, a gente vai chamar o nosso gateway, find by id, passando uma nova instância, gerando o id através do que veio. E aí, se tiver, com o map, a gente vai mapear para castmember output 2.2.from.

**[03:09]** Se não, or else, a gente vai lançar um new not found deception.with castmember. Vamos usar este cara aqui, comandOption v. Lembra que o comandOption m cria o método uv, assinala para uma variável, que vamos chamar de amember id. Ela vai ser final var, e aí a gente vai passar o amember id aqui. Então, deixa eu colapsar para vocês enxergarem melhor como é que ficou.

**[03:54]** Então, assinalei o id que veio, a string, para um amember id, a partir de um castmember id. Passei essa referência para cá, e também utilizei essa referência aqui no not found. Beleza, vamos agora lá para o testezinho, vamos para o testezinho dessa nossa classe. Castmember, retrieve, ele já parou de quebrar, vamos executar aqui o nosso teste. Excelente, como imaginado, ambos os testes funcionaram. Temos o nosso teste, que foi feito com o tdd, e temos agora a nossa implementação do get castmember by id. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de get de castmember por id](../m17-use-cases-cast-members/f330-m17-a09-testes-unitarios-do-caso-de-uso-de-get-de.md) · [Testes unitários do caso de uso de listagem de castmembers](../m17-use-cases-cast-members/f330-m17-a11-testes-unitarios-do-caso-de-uso-de-listagem-de.md) →
