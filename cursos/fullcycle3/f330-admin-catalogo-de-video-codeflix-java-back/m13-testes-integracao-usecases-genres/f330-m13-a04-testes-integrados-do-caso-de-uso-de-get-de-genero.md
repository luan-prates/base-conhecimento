---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração Usecases Genres"
aula: 4
titulo: "Testes integrados do caso de uso de get de gênero por id"
duracao: "03:07"
status: transcrita
conteudo_id: 8808
video_id: "f791b5c5-ff70-41cf-842c-bb1a19fad9ef"
temas: []
---

# Testes integrados do caso de uso de get de gênero por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração Usecases Genres](f330-m13-testes-integracao-usecases-genres.md)

← [Cobrindo de testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a03-cobrindo-de-testes-integrados-do-caso-de-uso-de.md) · [Testes integrados do caso de uso de delete de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a05-testes-integrados-do-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e nessa aula a gente vai fazer o teste integrado do getgenuaby.id Então vamos lá, assim como a gente fez nos outros, vamos vir até aqui a camada de application pra gente se basear realmente nos testes que a gente já fez aqui, só que a gente vai utilizar eles, fazer eles agora de maneira integrada. Então vamos expandir aqui, retrieve, get e vamos colocar aqui uma nova classe, tirar o sufixo test pra pôr o sufixo it. Beleza, como aqui são poucos métodos já vamos copiar tudo e já vamos trazer pra cá, bacana. Agora vamos anotar com o arroba integration test, isso aqui a gente vai usar auto-irig Vamos tirar o default também, bacana. E aqui vai ser auto-irig também, esse aqui a gente remove porque ele não faz diferença pra gente. Deixa eu colapsar pra enxergar melhor. Então, given a valid id, when calls getgenuabyid should return genuabyid. Ok, então o que a gente precisa fazer aqui é criar o genuabyid, então genuabyid.create e a gente passa eles aqui pra dentro e essa categoria não pode ser simplesmente assim, a gente vai ter que criar a categoria mesmo, então vamos copiar essa lógica aqui do create genuabyid e trazer pra cá.

**[01:30]** Vamos precisar do category gateway, então private category gateway, beleza. Então temos aqui séries, vamos criar mais um, pra ficar dois igual o teste mockup dele, então vamos criar o filmes também, vamos passar esses ids pra cá, séries.getid, filmes.getid, criando expected id, vamos tirar o mock, então agora não tem mais mock, e aí, beleza, esse cara aqui a gente pode tirar, não precisamos mais, bacana, então desse primeiro teste é isso, aqui a gente tem que fazer a mesma coisa, vamos corrigir esse cara pra fazer igual a gente fez com o outro, então basicamente contains all e aí expectedcategories.size igual igual.size e e, e aí vai ser um assert true aqui, bacana, no de baixo a gente só vai tirar o mock mesmo, porque ele já é um teste cenário infeliz, então é só isso que precisa.

**[02:47]** Vamos executar nossa classe de teste, e pa pa pa, excelente, então testes integrados no caso de uso pronto. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Cobrindo de testes integrados do caso de uso de criação de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a03-cobrindo-de-testes-integrados-do-caso-de-uso-de.md) · [Testes integrados do caso de uso de delete de gênero](../m13-testes-integracao-usecases-genres/f330-m13-a05-testes-integrados-do-caso-de-uso-de-delete-de.md) →
