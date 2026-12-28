---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 95
titulo: "Encerramento do Capítulo"
duracao: "02:50"
status: transcrita
conteudo_id: 10285
video_id: "ada33073-9955-469c-8e07-a1f6eea8bf0e"
temas: []
---

# Encerramento do Capítulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o update do ThumbHalf no UpdateVideo](../m16-videos-use-cases/f336-m16-a94-implementando-o-update-do-thumbhalf-no-updatevideo.md) · [Abertura do capítulo](../m17-videos-repository/f336-m17-a01-abertura-do-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula que a gente vai dar para o segmento, né? Aqui a gente já tem os nossos testes unitários que a gente terminou aí na última aula. Tudo passando. Bonitinho, né? Na última aula também eu falei que a gente ia partir para as próximas demandas. Mas pensando bem aqui, né? E até para a gente não estender muito esse capítulo que já acabou sendo um pouquinho grande, a gente já tem bastante, né? A gente já tem o Create, o Delete, o Get Video, Delete Vídeos, Update Vídeo e Upload Mídias. Então, digamos que a gente não vai precisar usar o Update Vídeo para fazer o upload das mídias, né? A gente pode deixar as mídias, pelo menos os vídeos, já sendo feito o upload, pelo Upload Mídias, né? Lá no Create a gente até criou uma versão que o Create, se ele receber, ele processa, né?

**[00:48]** Mas a gente vai acabar usando o Upload Mídias. E aqui no Update a gente poderia fazer igual ali no Create, mas seria praticamente igual o do Create. Então, a gente não mudaria muita coisa, né? Duplicaria. Então, a cargo aí da gente, e até na aplicação real também, a gente já teria definido bem o uso ali, né? Então, aqui a gente fez só um fallback caso o Create fosse usado. Mas, na verdade, na hora que fazer o update, vai ter o update só dos dados, que vai ser esse aqui, dados, imagens, etc. E, na questão das mídias, vai acontecer pelo Upload Mídias que ele atualiza também, né? Se a gente voltar aqui, a gente vê que ele atualiza as mídias, né? Ele dá um update aqui nas mídias, a gente pode ver aqui, né? Update Vídeo, ele vai subir ali, né? E vai dar um vídeo Update Mídia, ok?

**[01:33]** Esse vídeo Update Mídia, ele pegou daqui do vídeo, né? Que a gente extensionou aqui em cima, né? Na verdade, extensionou, a gente tem um guest lá no repositório, e aí a gente passou para ele ir atualizando aqui. Ele atualiza e a gente dá um update e depois passa a ir fazendo o nosso commit, né? Do Unit of Work, belezinha? Então, nesse momento, a gente não precisa mais do Upload Mídia no nosso update. Então, a gente acabou fechando, né? A gente já fez o Create Vídeo, tá belezinha? Delete Vídeo, Get Vídeo para pegar os detalhes de um vídeo específico, Listagem, atualizar um vídeo também e fazer o Upload das mídias ali do vídeo. Então, é isso que a gente vai ter. E nas próximas aulas a gente parte, então, para fazer a nossa parte ali da infra, né?

**[02:19]** A gente vai quebrar ela em algumas partes, mas na próxima aula a gente fala um pouquinho mais sobre elas. Belezinha? Então, só para a gente confirmar aqui, vou dar um build, só para ver que está tudo buildando. A gente rodou os testes, todos os testes unitários passaram, né? E aí na próxima aula a gente vai entrar um pouquinho nos testes de integração novamente, para fazer o repositório e etc. Vamos ver aqui, não deu erro nenhum, Output, sete projetos dando sucesso. Tudo belezinha? Beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Abração. Valeu!

---

← [Implementando o update do ThumbHalf no UpdateVideo](../m16-videos-use-cases/f336-m16-a94-implementando-o-update-do-thumbhalf-no-updatevideo.md) · [Abertura do capítulo](../m17-videos-repository/f336-m17-a01-abertura-do-capitulo.md) →
