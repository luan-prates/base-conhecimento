---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 8
titulo: "Testes integrados do endpoint de atualização de vídeo"
duracao: "07:48"
status: transcrita
conteudo_id: 10275
video_id: "3780e1c5-5f7a-492f-a2ba-bf6ff55f7741"
temas: []
---

# Testes integrados do endpoint de atualização de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Implementando o endpoint de get de video por id](../m29-api-de-video/f330-m29-a07-implementando-o-endpoint-de-get-de-video-por-id.md) · [Implementando o endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a09-implementando-o-endpoint-de-atualizacao-de-video.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o TDD, o teste do Update Vídeo. Então, o teste do método de atualizar um vídeo, um teste integrado, igual a gente já vem fazendo. Então, bora lá. Vamos abrir aqui. Vamos juntos. Então, estamos trabalhando dentro da parte de Infrastructure. Todos os testes integrados estão aqui. Vamos ir pra parte de Teste, Infrastructure novamente. Vídeo. Opa, vídeo não. API. Vídeo, API, Teste. Vamos lá pra baixo. E vamos criar o nosso novo teste aqui. Então, public void given valid a valid comment when calls update video should return video.id Perfeito. Arroba teste do Jupyter, que é o JUnit 5. E aí a gente pode, na verdade, a gente pode copiar isso aqui, porque o nosso teste vai ser muito parecido com isso, não é verdade?

**[01:28]** Então, vamos copiar este camarada. Esse camarada, a gente vai mudar algumas coisinhas. Então, vamos colocar aqui já o throws exception, que a gente sabe que precisa. Given Wesley Alastech expected id. Ok. Todas as informações. Aqui não vai ser create video request, vai ser update video request. Title description, duration, launched year, open and published rating, members, categories and genres. Aqui vai ser update video use case com update video output. O output já existe, vamos importar ele.

**[02:20]** Vamos lá em cima trazer essa nova dependência aqui. Private update video use case. Update video use case. E aí aqui em cima a gente tem o nosso mockbin aqui. Perfeito. Vamos lá para baixo agora. Acommon. Ok, ele vai quebrar porque ele não existe. Barra vídeos. E aqui tem o id expected video.getValue. Então, a gente vai fazer um put, mock MVC, requestBuilder, um put, ctrl-alt-o para já formatar, ctrl-alt-l para organizar imports, ou ctrl-alt-o para organizar imports, ctrl-alt-r para formatar. Sempre pegar o vício de executar esses comandos. Beleza. Aqui já está o when, perform, is, ok, location, com o id.

**[03:33]** E ele vai retornar esse id aqui. Depois a gente vai com update video common, argument capture para esse cara, para a gente fazer aqui todas as verificações que é basicamente isso mesmo. Aqui a gente tem as resources também, mas eles vão estar vazios. Genre, title, description. Perfeito. É isso aí. Ok. Vamos aproveitar já e fazer também o teste infeliz. Então vamos copiar esse carinha aqui. Vamos fazer o teste infeliz. A gente acabou não fazendo os testes infelizes para os demais testes.

**[04:18]** E a gente cobre no próximo vídeo, depois de todos os métodos, a gente faz um só de cenário infeliz para eles. Então vamos aproveitar para já fazer aqui. Então aqui, vamos passar isso aqui mesmo, ok, expected id aqui. E vamos passar um title inválido. Então vamos colocar aqui um title, uma string vazia. E aí a gente precisa declarar outros dois caras, que é final var expectedErrorMessage igual a title should not be empty. Perfeito. E aí a gente pode dobrar esse cara aqui para mudar para expectedErrorCount. E a gente coloca que a gente espera o erro de 1.

**[05:26]** E esse aqui é o title inválido que a gente vai passar. O pdateVideorequest com o title. Ok, aqui a gente vai retornar, então, then, throw e a gente vai retornar um notificationException.withNewErrorExpectedErrorMessage Perfeito. Então a gente vai fazer o put, json, json, escreve o comando. E a gente vai esperar aqui um isUnprocessableEntity com esse header. Ok. Ok. E aí a gente, na verdade, vamos substituir esses dois aqui. Na verdade eu só substituí de cima.

**[06:19]** E esse aqui de baixo a gente vai message equals to expectedErrorMessage. E a gente pode também até verificar aqui o outro carinha, que é errors. errors.hasSizeExpectedErrorCount. E aqui errors.0.message, que é igual aquela mensagem. E aí, então, até temos o then. Na verdade a gente vai fazer o seguinte, vamos copiar isso aqui. FinalVar, response, e aí aqui a gente coloca response, todas as verificações, e mais um cara que é Virar isso aqui. VerifyUpdate.n. Beleza.

**[07:30]** Bom, é isso. Fizemos os dois testes aqui, cenário infeliz e o cenário feliz. Na próxima aula a gente implementa esse método mesmo. Então, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de get de video por id](../m29-api-de-video/f330-m29-a07-implementando-o-endpoint-de-get-de-video-por-id.md) · [Implementando o endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a09-implementando-o-endpoint-de-atualizacao-de-video.md) →
