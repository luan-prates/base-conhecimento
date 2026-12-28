---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 9
titulo: "Implementando o endpoint de atualização de vídeo"
duracao: "10:31"
status: transcrita
conteudo_id: 10276
video_id: "7417c5c8-e98b-43db-94df-1fe1615f999d"
temas: []
---

# Implementando o endpoint de atualização de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a08-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a10-testes-integrados-do-endpoint-de-delete-de-video.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do nosso update aqui na Video API. Então, bora começar criando o nosso model. Então, vamos aqui, procurar o package, testar esse cara. VideoModelsOutInsetJavaRecord chamado updateVideoRequest, que ele vai ser igual a esse aqui. A verdade é essa. Até dá pra criar um model chamado VideoFormRequest, sei lá. É um padrão antigo, mas enfim, como eles mudam por fatores diferentes, um muda pra criação e outro pra atualização, vamos deixar ser barato.

**[00:52]** Mesmo que a gente já mantenha até a consistência, porque a gente vai fazendo isso pra todos os outros modelos, os outros domínios. Então, temos aqui o nosso update e agora a gente pode ir para a Video API mesmo e trazer esse nosso novo método aqui. Então, vamos copiar isso aqui, pôr aqui pra baixo. Update. UpdateRevealedByIt'sIdentifier. BootPacking. ProducesApplicationJson, vamos até quebrar uma linha aqui.

**[01:39]** ProducesApplicationJson e ConsumesMediaType.ApplicationJson também. Ele não só produz, como ele consome o JSON. 200 video updated successfully. 404, 502. Vamos adicionar um novo aqui, que é o 522. ValidationErrorWasFound. Ou seja, algum erro de validação fez com que não fosse possível atualizar. E a gente vai aqui, RequestBody, fazer o bind do JSON que está vindo, o payload que está vindo, para o UpdateVideoRequest aqui.

**[02:30]** Vamos chamar de payload. E aqui ele vai devolver um ResponseEntity de interrogação, qualquer coisa, não importa pra gente. Agora, ele pode ser genérico. VideoController, vamos implementar aqui então. Antes de implementar, vamos trazer aqui já o PrivateFinalUpdateVideoUseCase. Vamos usar Alt-Enter, AddConstructorParameter. Aqui eu gosto de dar um Enter, pra ficar cada um no seu quadrado. E aqui, Object.RequiresNum.

**[03:17]** Beleza, agora sim, Alt-Enter aqui de novo, ImplementMethods, ImplementUpdateFinal aqui. E vamos fazer o nosso querido Update, que é basicamente, é muito parecido com isso aqui em cima. Vamos criar o comando UpdateVideoCommand.with. Vou até copiar aqui os parâmetros. Beleza. E aqui é um Integer, ele espera um Integer.

**[04:02]** Ah tá, claro, porque o Update não tem aquela sobrecarga. Então, vamos fazer aquela sobrecarga, amiga. Que vai ofuscar esses parâmetros, que a gente não vai passar. E a gente pode passar aqui, uma chamada para o Quiz, com todos esses parâmetros. Apertei Alt, segurei, e aperto o mouse arrastando pra baixo. Tudo passando com Nulo. Beleza. Ctrl F4. Então, já temos esse carinha aqui.

**[04:49]** Tá faltando algum parâmetro? Nosso Title, Description, Year, Launched, Duration, Opened, Published, Rating, Categories. Vamos ver aqui então. String, String, String, Integer, Double, Boolean, Boolean. 1, 2, 3, 4, 5, 6, 7, 8, 10, 11. Vamos ver o que tá faltando aqui. 1, 2, 3, 4, 5, 6, 7, 8, 10. Vamos abrir do lado aqui pra ver. Ah, óbvio, falta um ID. Beleza, agora sim.

**[05:36]** Então, finalvar, a command, prova, isso aqui. Beleza. Dis, updateUserCase, execute, a command, Home, finalvar, output. Aqui a gente tem o nosso output. E, basicamente, respondente.ok, videoAPIPresenter.presentOutput, que é converter esse updateVideoOutput em um updateVideoResponse.

**[06:27]** GuestMember, cadê? Vídeo, Models, OutInsert, JavaRecord, UpdateVideo, opa, OutPush não. Shift F6, UpdateVideo, Response. Então, a gente tem o request, temos o response. E a response, na verdade, só tem um campo que é o ID. Não precisa derrubar mais nada. Aqui no present, a gente vai criar esse método que retorna o updateVideoResponse. Deixa eu fechar aqui pra gente focar no centro da tela.

**[07:15]** Então, a gente recebeu o output e a gente simplesmente vai retornar um newResponse com o output. ID aqui. E bonito, bem feito. Vamos executar, então, todos os nossos testes aqui, só pra facilitar, mesmo que a gente não precise executar novamente o do create e o get, mas como temos dois para atualizar, então a gente já executa tudo. Executando. Executando o nosso teste, vamos ver se tem alguma coisa.

**[08:18]** Outra coisa que passou aqui, mas aparentemente está tudo certo. Opa, passou um não. ExpectedHeader, Location. Ah, claro, a gente não devolveu o header, né. Pode devolver ele aqui, ó. É, não dá pra gente usar um facilitador assim.

**[09:06]** Não dá pra gente usar um facilitador assim, então a gente tem que usar o builder. O ok, sem nada. Ponto, header. Deixa eu ver se tem a location aqui. Ah, location, beleza. Agora sim, ponto body. Perfeito, vamos passar a executar de novo esse teste, mas agora que a gente já colocou o do create e o get, a gente pode executar de novo esse teste, mas agora que a gente tem o location, ele possivelmente irá passar. Ah, e tem todos esses acertos ainda pra serem executados, né. Então ainda tem chance de falhar, mas vamos lá.

**[10:04]** Pô, tá muito lento o Gradle. Como eu falei, ele foi ainda mais lento assim. Ae, agora sim. Então, todos os testes passaram por sucesso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de atualização de vídeo](../m29-api-de-video/f330-m29-a08-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a10-testes-integrados-do-endpoint-de-delete-de-video.md) →
