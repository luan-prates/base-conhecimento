---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 12
titulo: "Testes integrados do endpoint de listagem de vídeo"
duracao: "13:48"
status: transcrita
conteudo_id: 10279
video_id: "45d021ea-827b-4e10-a68a-a6750db1c248"
temas: []
---

# Testes integrados do endpoint de listagem de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Implementando o endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a11-implementando-o-endpoint-de-delete-de-video-por-id.md) · [Implementando o endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a13-implementando-o-endpoint-de-listagem-de-video.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste, o TDD, do listar vídeos. Então, a listagem simples, que vai ser usada no Admin mesmo. Então, bora lá! Vamos criar aqui um novo testezinho neste nosso arquivo public void even valid parâmetros when all these two videos should return paginated Então, test. Beleza! Vamos lá!

**[00:45]** even when 10, nossos queridos amiguinhos. Vamos começar! finalvar video Vamos instanciar um novo vídeo, que a gente vai usar como retorno. Então, video info como é vídeo Vamos lá listar para ver como é que está este cara. list video use case, ele retorna um video list output. Beleza! Então, video list output.from vídeo, fixture, vídeo. Beleza! Ele gerou um vídeo aqui para nós.

**[01:44]** Perfeito! Já temos o nosso output aqui. Vamos para os próximos. finalvar expectedPage Vou fazer um teste e abaixar isto aqui para ver se é mais fácil de digitar. Ou se fica pior. finalvar expectedTerms vai estar vazio. Quer dizer, na verdade a gente já pode procurar por algo. Então, algo. expectedTerms finalvar expectedPage title finalvar expected direction e aí a gente põe ask finalvar expectedCastMembers Então aqui, vamos colocar só uma string vazia mesmo para facilitar o teste.

**[03:07]** Depois a gente passa as instâncias. finalvar expectedGenerals end1 e finalvar expectedCategories 71 Beleza! Depois disso, finalvar expectedItems a gente vai esperar um item de resposta e finalvar expectedTotal que é igual a 1 também, a gente espera total de 1. finalvar expectedTotal e aí os itens que a gente vai retornar. expectedItems igual a listOfAVideo é basicamente isso.

**[04:01]** expectedItemsCount Beleza! Agora a gente vai mocar a resposta da listagem. Vamos lá em cima e inserir a listagem aqui. Porque a gente ainda não criou ela. listVideoUseCase mockbin Beleza! Apagar um pouquinho aqui. Opa! Na verdade não pode apagar. A gente vai injetar aqui agora o mock. Vamos mocar o comportamento do list execute any then return new pagination expectedPage expectedPerPage expectedTotal expectedItems Perfeito!

**[05:04]** Agora vamos mocar a request. A gente vai ter que ter paciência também. Porque vamos escrever bastante. Então é um get para a barra vídeos com query parâmetro 1 page string valueOfExpectedPage vamos dobrar, ctrl-d duplica a linha. expectedPerPage start não precisamos mais desligar. expectedSearch year expectedDirection search expectedTerms castMembers ids expectedCastMembers ids genres ids expectedGenres e categories ids Beleza!

**[06:25]** A gente espera um media type applicationPage Essa é a request com todos os parâmetros finalVar e request Vamos performar aqui a request finalVar response igualids.mvc.perform e request Perfeito! Agora a gente faz as verificações response. unexpectedStatus is OK unexpected caseOnPath .

**[07:17]** currentPage equal to expectedPage ctrl-d para duplicar perPage expected perPage total expectedTotal items agora a gente vai mudar para restSize expectedItemsCount vou duplicar de cima para passar para baixo items0 vamos comparar os atributos do item na verdade a gente só tem um emVideo a gente está trabalhando com o output direto vamos fazer assim ctrl-alt-v então emVideo finalVar e aqui a gente até pode passar ele para o newVideoPreview é, beleza emVideo esse carinha aqui a gente corta fora, não precisamos dele e aqui no item a gente passa direto

**[08:58]** agora sim emVideo.id vamos comparar aqui title, vamos comparar aqui description createdYet e o updatedYet title description createdYet e updatedYet sendo que esses são do string, porque eles são instantes, beleza fechou, então fizemos a comparação do JSON de resposta agora a gente pode também usar um argumentMatcher finalVar capture igual a argumentCapture.forClass e é deixa eu ver aqui a classe que eu já me esqueci esse categories a gente esqueceu de usar aqui, importante vamos vê-la ali listVideoUseCase, ele recebe um videoSearchQuery, perfeito, então argumentCapture.forVideoSearchQuery verify listVideoUseCase.execute capture agora aqui em baixo capture.getValue finalVar actualQuery beleza

**[10:41]** e agora a gente compara aqui então assert.assertEquals expectedPage.actualQuery.page vamos se duplicar porque a gente vai ter vários, então expectedPerPage expected direction expectedSearch expectedTerms e aí tem mais 3 que é o expected categories categories, só que é na verdade set.off por isso que a gente fez só com um lá, porque aqui é um set ele espera categories.id categories.id.from castMembers set.off castMember id.from expected castMembers e a gente vai comparar também o gênero set.off gêneroid.from expected gêneros perfeito, então aqui tá o primeiro teste, só vamos

**[12:21]** duplicar ele aqui, pra fazer um teste dos valores default given empty params uncrossed for return beleza, então vamos passar aqui em cima, parâmetros customizados, então, sei lá 50 algo title-esque papapá, beleza aqui a gente não vai passar nada disso não vamos passar nada disso empty parameter total a gente espera que o padrão seja, por exemplo vamos colocar 25 page 0 per page 25 termo tem que ser vazio o sort pode ser por title, pode ser por ask castMember tem que ser vazio gênero vazio, category vazio ou seja esse aqui, em tese são os valores default uncrossed division vamos colocar aqui default always should return pagination, beleza então, é isso espero que vocês tenham gostado na próxima aula a gente faz a implementação e ver se os testes estão passando conforme a gente espera vejo vocês lá

---

← [Implementando o endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a11-implementando-o-endpoint-de-delete-de-video-por-id.md) · [Implementando o endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a13-implementando-o-endpoint-de-listagem-de-video.md) →
