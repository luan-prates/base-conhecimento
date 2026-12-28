---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 19
titulo: "Configurando os beans dos usecases de vídeo"
duracao: "06:46"
status: transcrita
conteudo_id: 10295
video_id: "f7241c5c-95a3-4035-8499-03e22aadc17d"
temas: []
---

# Configurando os beans dos usecases de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Cobrindo os testes com cenários infelizes](../m29-api-de-video/f330-m29-a18-cobrindo-os-testes-com-cenarios-infelizes.md) · [Testes manuais de regressão](../m29-api-de-video/f330-m29-a20-testes-manuais-de-regressao.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a configuração dos bins do vídeo. Então, dos bins de use cases do vídeo, pra ser mais explícito. Então, bora lá. Vamos abrir aqui a parte de configuration, a parte de use cases, e a gente até já tem aqui alguns use cases configurados, como updateMedia, statusUseCase. E a gente vai incluir todos os outros. Então, bora lá, que aqui é um processinho meio braçal mesmo. Então, createVideoUseCase, return new default createVideoUseCase. O gate ele precisa do mais o que? Nossa, ele precisa de um monte de coisa. Vamos copiar isso aqui tudo. Vamos trazer pra cá. E vamos incluindo eles aqui no nosso construtor. Vai, amado.

**[01:03]** Bastante coisa. Então, vamos aqui quebrando um a um, paciência. Mantendo aquela qualidade padrão deploy de cestas. Objects.requiresNoneNull. Objects.requiresNoneNull. Objects.requiresNoneNull. Objects.requiresNoneNull. Perfeito. Então, já temos aqui tudo. Vamos lá. CategoryGated, CastMemberGated, GeneraGated, MediaResourceGated. Perfeito. E aí, arroba.bin. Beleza, o create já foi. Vamos fazer o seguinte, vamos duplicar, porque provavelmente o updateVideoUseCase deve ser quase a mesma coisa de dependência. Então, updateVideoUseCase. Ou não é? VideoGated, agora o CastMemberGated, tá. A única diferença é que o VideoGated vem na frente. Ok. Agora vamos public getVideoById. Returning new defaultVideoGated. Opa, defaultGetVideoById. Perfeito.

**[02:34]** Delete. Public deleteVideoUseCase. Returning new defaultVideoUseCase. MediaResourceGated. Beleza. Então, create, update, get, delete. Falta o do media aqui também. Então, public getMediaUseCase. defaultGetMediaUseCase. Então, é basicamente MediaResourceGated apenas.

**[03:21]** Beleza. O que mais que a gente precisa aqui? Vamos dar uma olhadinha aqui no nosso vídeo Controller. Create, get, update, delete. List, faltou list. Ai, faltou o upload também, upload. Beleza, list e upload. Então, bora lá. Vamos pôr o upload aqui embaixo, uploadMediaUseCase. New defaultUploadMediaUseCase. MediaResource.

**[04:08]** E a escrita do vídeo também. MediaResourceGated e o VideoGated. Beleza. MediaResourceGated e o VideoGated. Acabei duplicando aqui sem querer. Beleza. E agora o list. ListVideoUseCase. In, return new defaultListVideoUseCase. Show de bola. Então, temos aqui todos os nossos casos de uso configurado. Vamos tentar até subir a aplicação aqui. Cadê? Não tenho aqui fácil.

**[05:04]** Aqui, vamos ver se está com as configurações. Caraca, perdi as configurações já de novo. Ah, então tá bom. Vamos ter que setar aqui esses caras, senão ele não vai subir mesmo. Vamos colocar aqui, acho que eu coloquei aqui no comentário quais são as que precisa. A gente precisa deste. Igual a A. E precisamos deste. Então, vou colocar os dois aqui. Este aqui é FC3 ou de Flix. E este aqui é um valor específico que eu acho que eu tenho. Deixa eu pegar aqui, aqui está fácil. Par. Beleza. Show de bola. Agora vamos rodar a aplicação. Deixa eu ver se a aplicação salvei. Salvei. Beleza. Rodar a aplicação.

**[06:07]** Ok. Ok. Criando. Show de bola. Então, a aplicação subiu com sucesso. Lembre-se que você precisa estar com o Docker de pé aí. O meu já está de pé aqui no caso. E o meu MySQL também já está de pé aqui. Eu vou até abrir o NotaGrip pra gente ver aqui na próxima aula, quando a gente vai fazer o teste de regressão. Mas é isso. Está tudo funcionando corretamente. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Cobrindo os testes com cenários infelizes](../m29-api-de-video/f330-m29-a18-cobrindo-os-testes-com-cenarios-infelizes.md) · [Testes manuais de regressão](../m29-api-de-video/f330-m29-a20-testes-manuais-de-regressao.md) →
