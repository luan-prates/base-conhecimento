---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 6
titulo: "Testes integrados do endpoint de atualização de gênero"
duracao: "03:40"
status: transcrita
conteudo_id: 8870
video_id: "76fd0dab-f479-4d1a-93e9-95fc42a53ef3"
temas: []
---

# Testes integrados do endpoint de atualização de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Implementando o endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a05-implementando-o-endpoint-de-get-de-genero-por-id.md) · [Implementando o endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a07-implementando-o-endpoint-de-atualizacao-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TDD, o teste integrado do UpdateGeneraById. Então vamos lá para a nossa classezinha de teste. A gente precisa ir lá em cima e injetar o nosso bin. Então ele vai ser o private UpdateGeneraUseCase, mockbin, legal. E ele vai ser muito parecido com o create aqui. Então eu vou copiar tanto o create correto e o create com invalid name. Vou levar lá para baixo e a gente vai começar com base neles. Então when calls UpdateGenera, should return GeneraId. Beleza, expected name é a ação, categorias, isActiveTrue, expectedId.

**[00:58]** Nesse caso a gente pode gerar aqui, ao invés de usar esse expectedId, vamos fazer um newGenera para ficar um pouquinho mais coeso. ExpectedIsActive, então finalVarAGenera, legal. E aí vamos usar esse cara aqui, então getValue. When call UpdateGeneraRequest, legal. E aqui também é UpdateGeneraOutput. Beleza, o output é com base num Genera.

**[01:44]** Legal, então aqui não vai ser post, vai ser put para o GenerousPapaId, expectedId aqui, vamos passar string agora para não errar de novo. Ok, e no print o resultado vai ser um ok, esses caras aqui também não precisa, só fazer a verificação do id e aqui do update. Legal. Given an invalid name, vamos corrigir esse cara, aqui em cima também está assim. O A e o M sempre confundem muito, A e M.

**[02:33]** Given an invalid name, when call UpdateGenera, shouldReturnNotification. Aqui vai ser a mesma ideia, então deixa eu trazer esses caras aqui. Vamos trazer eles para cá, trazer tudo aqui. Vamos colocar aqui. A genera, expectedId, e a diferença é que tum, tum, tum. Show de bola. Agora esse cara aqui é um put, corrigi ele também, então put para id, passando aqui o expectedId que é uma string. Beleza, vai performar, não vai ter esse cara, vai ter os erros sim. E esse cara aqui agora é o update também. Show de bola. Vamos executar aqui os testes para garantir que eles estão quebrando. Beleza, os dois estão quebrando.

**[03:32]** E na próxima aula a gente vai fazer de fato a implementação do update. Então vejo vocês na próxima aula.

---

← [Implementando o endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a05-implementando-o-endpoint-de-get-de-genero-por-id.md) · [Implementando o endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a07-implementando-o-endpoint-de-atualizacao-de-genero.md) →
