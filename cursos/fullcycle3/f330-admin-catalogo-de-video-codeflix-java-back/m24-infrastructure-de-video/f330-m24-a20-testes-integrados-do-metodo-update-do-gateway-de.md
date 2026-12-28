---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 20
titulo: "Testes integrados do metodo update do gateway de video"
duracao: "08:53"
status: transcrita
conteudo_id: 9908
video_id: "6d8d187f-b19a-4dec-9006-646a7c3955b7"
temas: []
---

# Testes integrados do metodo update do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Testes integrados do metodo create do gateway de video](../m24-infrastructure-de-video/f330-m24-a19-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a21-testes-integrados-do-metodo-deletebyid-do-gateway.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste integrado do nosso querido Update. Então, bora lá. Vamos usar aqui o nosso GiveAndReverse com o Create. Ele vai ser muito útil pra gente. Então, vamos trazer ele aqui pra baixo. Ok. When calls update, should persist. Beleza. Então, o que a gente vai fazer aqui? A gente vai, vamos criar um vídeo sem relacionamento nenhum. E depois a gente vai criar um vídeo, vamos atualizar o vídeo, inserir os relacionamentos e alterar as propriedades pra garantir que tá tudo funcionando corretamente. Então, bora lá. Eu vou copiar essa parte aqui.

**[00:56]** Vamos copiar essa parte. Vamos trazer pra cá. E aí eu vou aproveitar aqui o comandinho pra selecionar tudo isso aqui que a gente vai precisar. Vou jogar lá pra ponta e vou trazer tudo pra cá. Vou pôr uma vírgula aqui no final. Beleza. Então, fixture-title, fixture.videos.description, fixture.year, fixture-duration, fixture.videos.rating, e esses caras aqui vão ser vazios. Então, ele não vai ter relacionamento algum.

**[01:46]** E o nosso year aqui é inteiro, então ele precisa ser convertido para year off. Legal. Daí a gente vai já pegar e já vai persistir esse cara direto. VideoGate.create. Então, finalvar a video, igual a isso aqui. E este a video aqui, na verdade a gente nem precisa, a gente pode passar direto pra cá. Beleza. Então, a gente tem aqui um vídeo já persistido agora. É o vídeo que a gente vai usar pra atualizar os valores dele. Vamos persistir aqui uma categoria, vamos persistir aqui um gênero, um cast member, vamos criar novos titles, vamos criar os relacionamentos. E aí a gente vai usar o nosso a video, né, para chamar o método update, passando estes caras aqui e também setando aqui estes caras.

**[02:42]** Então, vamos atualizar este cara aqui. Legal. Então, depois do update ele já atualizou toda a entidade interna. Ah, o que a gente pode fazer também na verdade é o seguinte, ó, video.withAVideo, então vamos fazer um clone aqui do nosso vídeo anterior e aí vamos atualizar o clone para que a gente possa depois usar para comparar as propriedades e garantir que mudou, né, o createdAt, o updatedAt no caso. Então, beleza. Geramos um novo clone do vídeo, fizemos o update das propriedades, atrelamos aqui os vínculos aos resources e aí a gente vai chamar o update.

**[03:27]** Legal. Então, actualVideo, vamos fazer as comparações iguais anteriores, vamos buscar ele no banco, vamos fazer as comparações iguais anteriores e aqui a gente pode buscar um cara a mais que é o seguinte, ó, aqui, vamos colocar aqui no final, assertions, assertNotNull, actualVideo.getCreatedAt e assertTrue, actualVideo.getUpdatedAt is after, né, ele é depois do aVideo.getUpdatedAt, né, o que faz total sentido porque ele precisa, quando atualiza, a gente coloca uma nova data.

**[04:17]** A mesma coisa aqui para esse cara, né, então o persistedVideo.getUpdatedAt tem que ser depois do updatedAt do vídeo que foi o primeiro cara a ser criado. Vamos então aqui fazer um teste, vamos executar o nosso teste. E, opa, alguma coisa quebrou, assertLaunchYear, expectedLaunchYear, actualVideo. expectedLaunchYear, persistedVideo, launchYear, aLaunchYear, ok, está atualizando aqui, launchYear, fixtureYear, ok, o que ele está falando, expected2028, mas atualmente foi 2029, tá bom, então vamos dar uma olhada aqui no update, save, pronto, getLaunchYear, yearLaunched, yearLaunched, bom, analisando assim por cima, aparentemente, tudo ok, certo?

**[05:57]** Transaction, roll it back, bom, vamos rodar com o debug então, para ver se a gente encontra algum problema, vamos rodar aqui com o debug e ver como é que está o do vídeo e ver qual o valor que ele espera setar, tá, então o vídeo ele está com o launchYear 2027, não, a gente vai setar 2027, ele atualmente está 2027 também, tá, por uma coincidência ele pegou o mesmo ano, é isso?

**[06:51]** 2027, 18, vamos ver como é, ah tá, vamos ver como é que está os expected da vida aqui, o debug, o vídeo está isso, 2027, 15, desde 14, ah o resto mudou, o ano só foi que colidiu para o mesmo ano, ok, vamos resumir para ver o que acontece, bom, ele falhou também, expected system design no mercado de vida, ah tá, óbvio, o que aconteceu? Final var updated video, como a gente fez o fork do vídeo, né, e a gente fez o update nesse cara e não assinalou para uma nova variável, a gente estava passando o antigo, por isso que eu não estava atualizando, agora sim, esse vídeo aqui inclusive a gente só deveria usar lá embaixo, perfeito, agora sim, poderíamos inclusive, não, vamos deixar assim é mais fácil para legibilidade, tá, então vamos deixar assim, mas poderia não ter essa variável e passar ele direto aqui dentro, então bora lá, agora provavelmente vai passar e passou com sucesso como esperado, então estamos fazendo a atualização correta e a gente viu que está funcionando tranquilamente o processo de persistir sem e depois atrelar, inclusive pode ser feito o processo reverso também, persistir com resources e depois limpar os resources, então a gente pode depois fazer esse processo inverso também, mas espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do metodo create do gateway de video](../m24-infrastructure-de-video/f330-m24-a19-testes-integrados-do-metodo-create-do-gateway-de.md) · [Testes integrados do método deletebyid do gateway de video](../m24-infrastructure-de-video/f330-m24-a21-testes-integrados-do-metodo-deletebyid-do-gateway.md) →
