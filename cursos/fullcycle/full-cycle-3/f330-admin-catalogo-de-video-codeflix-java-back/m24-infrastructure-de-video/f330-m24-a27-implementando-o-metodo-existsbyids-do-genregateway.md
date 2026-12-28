---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure de video"
aula: 27
titulo: "Implementando o método existsByIds do genregateway"
duracao: "05:35"
status: transcrita
conteudo_id: 10387
video_id: "5d905559-936f-4180-90db-1693b26adf5d"
temas: []
---

# Implementando o método existsByIds do genregateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure de video](f330-m24-infrastructure-de-video.md)

← [Corrigindo problemas de refactors](../m24-infrastructure-de-video/f330-m24-a26-corrigindo-problemas-de-refactors.md) · [Implementando o método existsByIds do castmembergateway](../m24-infrastructure-de-video/f330-m24-a28-implementando-o-metodo-existsbyids-do.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar o método do General Gateway, o xsysById do General Gateway que ficou faltando. Então, a gente acabou esquecendo dele, não pegamos esse cara nos testes, porque nenhum teste passou aqui, nenhum teste integrado passou aqui. Então, pra vocês verem a importância de um teste integrado. Vamos fazer a implementação dele aqui agora, vamos depois fazer o do Cast Member e testar as mesmas. Então, vamos fazer a implementação e o teste aqui, tudo junto. Vamos então, só pra ser ágil, vamos pegar ali o CategoryMySQLGateway, a gente vai implementar basicamente da mesma forma aqui. Vamos trazer pra cá a diferença que a gente tem aqui, generaIds, e vamos colocar aqui o nosso querido FinalSqlGenerator, generaId, e aí diz generaRepository, não existe, então a gente vai criar esse método. Vamos até copiar aqui.

**[01:17]** Vamos colar aqui. xsysById, g, g, g. Aí diz que aqui é genra, só verificar. EntityName, TableName, então a gente aqui, vamos colocar o nome de genra, e aí a gente pode agora usar genra aqui também. Então, select genraId, rgId, e aí diz. Perfeito. E a gente converte para genraId. Vamos lá agora no nosso genraGatewayTest, aqui a gente não tem nenhum teste disso, não temos, não temos nenhum teste com isso, então vamos fazer aqui um teste extra. Cadê o do givenAValidGenraActive, genraXSavingFlush, beleza. Vamos usar esse aqui, ó.

**[02:25]** Só, a gente nem precisa verificar esse cara aqui, genraRepository também não, vamos apagar isso aqui. O nosso objetivo é usar o xsysById, então não precisamos nos preocupar com isso, opa, e nem com isso. Vamos dar um delete aqui. Basicamente, expectedName, na verdade a gente nem precisa também se preocupar com isso aqui. Vamos colocar um nome qualquer aqui, genra1, expectedIsPresent, na verdade, como ele vai no banco e busca uma quantidade por id, ele só retorna os que existem, então vamos colocar expectedItems1, e expectedId é basicamente esse aqui. Então, beleza, vamos lá. GenraSavingFlush, isso aqui não faz diferença pra gente, e aí ele recebe, vamos passar aqui, list.of 1, 2, 3, que seria um genérico, e o expectedId.getValid. Ele espera que sejam dois genraIds. Então, genraId.from, e basicamente é esse aqui mesmo. Dá até pra ficar em uma única linha. Beleza, assertEquals, expectedItems,

**[04:09]** então ele nem é genra.count, é isso aqui, .size, e basicamente a gente pode, expectedId igual a .get0.getValid, e aqui a gente compara o valid com o valid. Perfeito, então vamos executar esse testezinho aqui. Opa, faltou mudar o nome aqui, né? Given, eval.evalidGeneraIds, Given to genraIds, and when persisted, when calls exist by IDs, should return persistedID.

**[05:05]** Beleza, então vamos rolar esse teste aqui agora. Excelente. Então, o nosso teste passou, implementamos o existsById do genra, e aí na próxima aula a gente implementa o do castMember. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Corrigindo problemas de refactors](../m24-infrastructure-de-video/f330-m24-a26-corrigindo-problemas-de-refactors.md) · [Implementando o método existsByIds do castmembergateway](../m24-infrastructure-de-video/f330-m24-a28-implementando-o-metodo-existsbyids-do.md) →
