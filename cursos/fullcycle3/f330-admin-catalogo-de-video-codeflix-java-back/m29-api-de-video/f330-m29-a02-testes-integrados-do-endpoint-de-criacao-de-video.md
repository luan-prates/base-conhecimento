---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 2
titulo: "Testes integrados do endpoint de criação de video full"
duracao: "17:53"
status: parcial
conteudo_id: 10214
video_id: "93d54ab9-e94e-4cfa-9962-fc654d2c529d"
temas: []
---

# Testes integrados do endpoint de criação de video full

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Criando controller de video](../m29-api-de-video/f330-m29-a01-criando-controller-de-video.md) · [Implementando o endpoint de criação de video full](../m29-api-de-video/f330-m29-a03-implementando-o-endpoint-de-criacao-de-video-full.md) →

## Transcrição

> A legenda da plataforma termina em 10:32 de 17:53. O restante está pendente.

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste integrado do endpoint mais complexo, por assim dizer, o endpoint mais diferentão que a gente tem na API de vídeo, que é o endpoint que cria full, que cria o vídeo com todas as mídias. Que na prática, na prática mesmo, eu acho que ele nem vai ser usado. Vamos colocar ele aqui, vai ser legal para a gente aprender como fazer. E tem até um mecanismo novo que a gente vai aprender, que é justamente como enviar vídeo, através de um teste, como enviar um arquivo através do teste para a API e como receber esses arquivos.

**[00:49]** Então, sem mais delongas, bora lá. A gente vai precisar aqui do nosso querido arroba.moc.mvc. A gente vai precisar também aqui do ObjectMapper. Beleza, então, auto-hide. E vamos precisar do createVideoUseCase. E esse aqui vai ser o arroba mocbin. A gente não vai precisar do bin agora, a gente vai mocá-lo. Beleza, vamos então para o nosso teste. Public void given a valid command when calls createFool should return an id.

**[01:56]** Perfeito. Então, esse aqui é o exemplo criando o fool, enviando as informações e enviando também já as mídias. Então, given when 10. Perfeito. Vou colocar aqui. Vamos lá, agora a gente tem um... vamos aproveitar, vamos até o createVideoUseCase. Vamos copiar daqui. Todos esses caras aqui que muito longe não né, que a gente vai acabar precisando aqui já já. Então aqui, Gabriel e Wesley. Então vamos colocar esses caras aqui.

**[02:42]** Final var Wesley. Esse cara aqui a gente não precisa. Quer dizer, os membros a gente até precisa, mas vamos deixar só. Só da maneira simplificada aqui, usando Wesley.getValue. Beleza. Vamos também agora... opa, por que está com getId aqui? .getId.getValue.

**[03:30]** Beleza, a mesma coisa para esse cara aqui, o Tec. Final var. Fazer pra cá. E a mesma coisa para a categoria. Opa. Aulas. Final var. Beleza. Então já temos aqui os nossos três carinhas. Wesley, aulas, Tec, title, pá pá pá. Beleza. Ok. Colocar aqui.

**[04:18]** .getValue. Show de bola. Agora a gente vai criar então as mídias. As mídias, vamos lá. Aqui a gente vai acabar, não vamos precisar. Final var. ExpectedVideo. Ele vai ser meu MockMultipartFile. É através desse cara que a gente vai enviar uma mídia, um arquivo para o backend. Através do MultipartFile. Então o parâmetro. VideoFile. O nome, Video.mp4. O formato, então é Video.mp4.

**[05:09]** E, por último, os bytes. Então, .getBytes. Vou deixar sem nada mesmo. Show de bola. Copiar esse carinha aqui. E a gente coloca aqui um trailer. Final var. E aí ele é trailerFile. Trailer. E aí trailer. Final var. Agora o banner. Banner. Vamos copiar aqui também.

**[05:57]** Var. Thumbnail. E, por último, o ThumbnailAll. Então aqui é o banner. Banner. Ele não é o .mp4. Ele é um Image.jpg. E aqui vamos colocar simplesmente o banner. Ou seja, copiar e passar para cá. Passar para cá. Aqui é Thumbnail. Opa, é só Thumb. E esse aqui é ThumbnailAll.

**[06:48]** Thumbnail. ThumbnailAll. Também não é .mp4 aqui. Thumb. ThumbnailAll. Perfeito. Então já temos os nossos arquivinhos aqui que eles serão enviados. E aí, por último, aqui a gente vai usar o próprio moquito.when. Vamos fazer o import. Opa. Import estático. CREATE VIDEO USECASE.EXECUTE N.

**[07:43]** RETURN VIDEO CREATE VIDEO. E aí o IG. A gente não tem. Então vamos colocar aqui o final var. EXPECT IG.VIDEO IG.UNIQUE. E aí ele retorna um IG.GET VALUE. Perfeito. Então já temos os dados mocs aqui. Já temos o given. Agora a gente vai para a parte de instanciar a request. Então, mocmvcrequestbuilders.multiparty para barra vídeos. Vou pôr o import estático aqui.

**[08:32]** Final var e request. E aí a gente vai começar a colocar vários parâmetros aqui. Porque é tudo via parâmetro isso aqui. Então, começar com o file. EXPECT VIDEO. File. EXPECT TRAILER. File. EXPECT BANNER. File. EXPECT THUMBNAIL. File. EXPECT THUMBNAIL OFF. Agora o restante. Então, title. EXPECTED. TITLE.

**[09:19]** Aqui não é parte. Aqui é parâmetro. Vamos precisar agora de description. EXPECTED DESCRIPTION. Vamos precisar de vários. Então deixa eu pôr aqui de vários e a gente vai mudando. EAR LAUNCHED. LAUNCHED. EXPECTED LAUNCH EAR. PONTO GET VALUE. E aí a gente tem que formatar para STRING PONTO VALUE OFF. DURATION. EXPECTED DURATION. PONTO TO STRING. Deixa eu ver se faço o TRUE STRING.

**[10:04]** Ah, beleza. OPENED. EXPECTED OPENED. STRING PONTO VALUE OFF. EXPECTED OPENED. PUBLISHED. STRING PONTO VALUE OFF. EXPECTED PUBLISHED. EXPECTED RATING.

---

← [Criando controller de video](../m29-api-de-video/f330-m29-a01-criando-controller-de-video.md) · [Implementando o endpoint de criação de video full](../m29-api-de-video/f330-m29-a03-implementando-o-endpoint-de-criacao-de-video-full.md) →
