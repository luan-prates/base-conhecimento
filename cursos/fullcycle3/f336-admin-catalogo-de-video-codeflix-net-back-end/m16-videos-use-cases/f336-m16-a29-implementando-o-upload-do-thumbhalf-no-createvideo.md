---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 29
titulo: "Implementando o upload do ThumbHalf no CreateVideo"
duracao: "06:15"
status: transcrita
conteudo_id: 9903
video_id: "bdbbe095-993a-49fc-a79f-a8ce88a00520"
temas: []
---

# Implementando o upload do ThumbHalf no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o upload do banner no CreateVideo](../m16-videos-use-cases/f336-m16-a28-implementando-o-upload-do-banner-no-createvideo.md) · [Refactoring do use case](../m16-videos-use-cases/f336-m16-a30-refactoring-do-use-case.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo, bem-vinda a mais uma aula. Então, bora lá, parte aí para implementar tanto o teste quanto a implementação mesmo aí da parte do banner. Perdão, o banner a gente já fez. Vai ser o ThumbHalf agora, né? Então, eu venho aqui na Application, né? Vídeo, Create Vídeo e Create Vídeo Teste. Beleza? Bom, aqui eu tenho Create Vídeo with Thumb, Create Vídeo with Banner, né? E agora, Create Vídeo with Half Thumb, né? Deixa eu só confirmar o nome desse carinha. Vamos lá no domínio, Search Domain, Entity, Vídeo, ThumbHalf, na verdade.

**[00:57]** Vamos lá. Create Vídeo with ThumbHalf, Half, Create Vídeo with ThumbHalf. Tudo bem, beleza. Vamos aqui, Accepted, ThumbHalfName, beleza. Aqui a gente põe ThumbHalf. Belezinha, e lá embaixo a gente espera que a ThumbHalf. ThumbHalf, ThumbHalf, bata, né? ThumbHalf, beleza.

**[01:47]** E no Input também a gente precisa adicionar o ThumbHalf. Aqui vai ser ThumbHalf, só que a gente não tem ainda, então a gente vem aqui e adiciona. Aqui no File Input, a gente vai ter também o ThumbHalf agora. File Input, ThumbHalf, por depois vai ser NULL, e aqui embaixo a gente coloca ThumbHalf, ThumbHalf também. Mas aí voltando aqui no nosso teste, nosso teste está ok, algumas coisas aqui não tem, não tem ThumbHalf lá no Output, no Input também não tem ThumbHalf. E é o que a gente vai implementar agora, então bora lá.

**[02:35]** Já que no Input a gente adiciona o ThumbHalf, ThumbHalf, ok, vai ser NULL, beleza. Lá no Output também a gente adiciona o ThumbHalf aqui para o final. String ThumbHalf, beleza. Aqui embaixo está igualando, porque agora a gente precisa também do ThumbHalf. Aqui, ThumbHalf, beleza. Então no Input e no Output a gente já tem esses caras, vamos lá para o nosso Create Video, para o nosso case de fato.

**[03:25]** Create Video, Create Video, e aí aqui, na verdade já abriu o teste, vamos lá. Ah, mas aqui ele ainda está reclamando, vamos ver o que ele está reclamando aqui. ThumbHalf ele recebeu, belezinha. Ah tá, mas faltou o H aqui, ThumbHalf. Agora é para parar de reclamar, aí é para parar de reclamar. Beleza, então, vamos lá no nosso Application, Application, Use Cases, Video, Create Video, Create Video. E aqui embaixo a gente já tem alguns, vamos colocar aqui o ThumbHalf também.

**[04:12]** Se o Input tiver ThumbHalf, ThumbHalf, aí a gente, vou chamar de ThumbHalf aqui também. Beleza, vou fazer o Upload, vou chamar aqui de ThumbHalf. Vou fazer o Upload aqui da ThumbHalf. Aqui também, ThumbHalf. Então, Selection Token, Ok, e eu dou um Update ThumbHalf. Update, ThumbHalf. Ok, vamos ver aí se o teste vai passar.

**[04:59]** Vamos já rodar todos, para garantir que está tudo ok. Que nada quebrou nada. Opa, algo quebrou sim, ThumbHalf dos MapExists. Belezinha, vamos lá. Vou dar o teste, teste, e rodar. E boa, tudo passando, belezinha.

**[05:44]** Na próxima aula então, a gente parte para fazer um pequeno Refactoring no nosso Using Case, só para ele ficar mais fácil de ver. E a gente fecha a parte das imagens, que é a parte do Storage que a gente vai criar. Por enquanto a gente só criou uma interface com o Storage. Uma interface do Storage, e nas próximas aulas a gente vai para a parte de infra e vai implementar de fato, usando o GCP, vai ser bem legal. E a gente vai dando continuidade nas próximas aulas então. Muito obrigado por estar comigo mais uma aula, e até a próxima. Valeu, abração.

---

← [Implementando o upload do banner no CreateVideo](../m16-videos-use-cases/f336-m16-a28-implementando-o-upload-do-banner-no-createvideo.md) · [Refactoring do use case](../m16-videos-use-cases/f336-m16-a30-refactoring-do-use-case.md) →
