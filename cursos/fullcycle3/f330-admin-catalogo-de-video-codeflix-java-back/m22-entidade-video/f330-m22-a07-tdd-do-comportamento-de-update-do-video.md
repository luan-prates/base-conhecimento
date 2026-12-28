---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 7
titulo: "TDD do comportamento de update do video"
duracao: "10:31"
status: parcial
conteudo_id: 9374
video_id: "2270989d-cab3-4381-978c-eeabdd9181af"
temas: []
---

# TDD do comportamento de update do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [Implementando o video validator](../m22-entidade-video/f330-m22-a06-implementando-o-video-validator.md) · [Implementando o comportamento de update do video](../m22-entidade-video/f330-m22-a08-implementando-o-comportamento-de-update-do-video.md) →

## Transcrição

> A legenda da plataforma termina em 07:54 de 10:31. O restante está pendente.

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai começar os testes, o TDD, do comportamento de atualizar um vídeo. Então bora lá, a gente já tem aqui, já tá tomando cara o nosso domínio de vídeo, tá ficando bem legal. Vamos pro vídeo teste e a gente vai trabalhar aqui no nosso teste, que é justamente no comportamento de atualizar, depois de atualizar o vídeo, o banner, o trailer, o thumbnail, o thumbnail half. Então bora com o simples comportamento de update, public void givenValidVideo when calls update shouldReturnUpdated, beleza, bom, vamos lá, basicamente, deixa eu copiar o que a gente tem aqui, do primeiro cara, então, ok, vamos, na verdade vamos trazer tudo aqui pra baixo, porque ele vai ser bem próximo, então vamos trazer, a diferença aqui é esse cara aqui, ele vai vir pra cá, então, a video, e aí a gente vai fazer o seguinte, a gente vai chamar video.with a video, né, pra fazer um clone desse cara, e aí sim a gente vai chamar o update, passando os novos valores aqui, e aí estes por sua vez, actualVar,

**[01:46]** actualVideo, que é o cara que a gente vai verificar aqui, né, perfeito, o que a gente tem que saber aqui, é que equals, tá, já até vi um detalhe que a gente tem que pôr aqui ó, assertNotNull, actualVideo.getCreatedAt, updatedAt, e assertEquals actualVideo.getCreatedAt com getUpdatedAt, né, então eles vão ser iguais logo de cara, aqui, aqui é o seguinte, a gente vai colocar equals o aVideo junto com o getCreatedAt, então o createdAt não deve ser alterado, e a gente vai ter um assertTrue, assertTrue para que o aVideo.getUpdatedAt is before actualVideo.getUpdatedAt, ou seja, o vídeo, a primeira instância, a criação, o vídeo criado, ele deve ser, ter um updatedAt antes do actualVideo que a gente acabou de fazer o update nele, setando uma nova data, perfeito, update, ok, agora o que a gente tem que fazer é o seguinte, vamos colocar aqui ó, uns valores quaisquer, né, testTitle,

**[03:35]** lá, lá, lá, description, year.off, qualquer data, 0.0, true, rating.death, setOff, né, então vai ser vazio, vazio e vazio, beleza, e aí a gente espera que seja atualizado para esses novos valores aqui, e que algumas datas tenham uma diferença do novo valor, beleza, então esse é o primeiro teste de atualização, depois disso a gente quer testar também o método de setar um vídeo, um banner, um thumb, um thumbnail e um trailer, né, então bora lá, agora é o seguinte, agora a gente não precisa mais fazer esse cara aqui com esses dados burros, a gente pode utilizar os valores atuais mesmo, não tem problema, vamos continuar chamando ele de AVIDEO, a diferença é que a gente agora vai usar o AVIDEO.SETVIDEO, e aí a gente vai setar esse cara, finalVar, AVIDEOMEDIA, opa, média,

**[05:22]** áudio, vídeo, média, ponto, if, checksum, abc, name, vídeo.mp4, e rawLocation barra 1, 2, 3, barra vídeos, deixa eu quebrar uma linha aqui, ele vai precisar de mais informação aqui né, então ENCODEDLOCATION, vamos copiar esse cara, passar pra cá, melhor, ENCODED vamos deixar vazio ainda e esse cara a gente vai deixar como PENDING, beleza, esse cara a gente vai setar aqui, então quando a gente setar ele, a gente espera que o actual vídeo mantém esse comportamento, então mude a data do updatedJet pra uma data mais recente, o createdJet não deve ser alterado, isso aqui vai se manter a mesma coisa, a diferença é que agora esse getVideo ele não vai ser mais empty, a gente vai chamar o get dele e comparar com o que a gente acabou de criar, a gente quer que eles sejam iguais, então isso aqui vai estar diferente agora, perfeito, vamos copiar e colar, givenValidVideo, uncalls getVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJetVideo, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJ

**[07:24]** Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet Video, getJet

---

← [Implementando o video validator](../m22-entidade-video/f330-m22-a06-implementando-o-video-validator.md) · [Implementando o comportamento de update do video](../m22-entidade-video/f330-m22-a08-implementando-o-comportamento-de-update-do-video.md) →
