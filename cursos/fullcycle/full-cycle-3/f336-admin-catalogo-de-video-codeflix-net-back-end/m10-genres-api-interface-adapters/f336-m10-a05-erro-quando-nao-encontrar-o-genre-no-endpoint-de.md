---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 5
titulo: "Erro quando não encontrar o Genre no endpoint de detalhes"
duracao: "04:06"
status: transcrita
conteudo_id: 8676
video_id: "9e28e290-1a47-47c7-bdcb-c434f9a74d55"
temas: []
---

# Erro quando não encontrar o Genre no endpoint de detalhes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Implementando o endpoint de detalhes do Genre](../m10-genres-api-interface-adapters/f336-m10-a04-implementando-o-endpoint-de-detalhes-do-genre.md) · [Trazer detalhes com relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a06-trazer-detalhes-com-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Nesta aula aqui a gente vai prosseguir com o nosso teste de detalhamento do Genra e a gente vai fazer um teste, o teste é a implementação, na verdade a implementação já é para dar certo a gente vai fazer um teste aí de quando não existe, quando não existe o Genra tem que retornar 404 no AppFound então vamos lá, vamos pegar lá os nossos testes novamente testes, né, end-to-end, API, Genra, GetGenra e a gente tem esse GetGenra aqui que a gente fez, ok vou duplicar ele aqui e vou chamar ele de NotFound, NotFound, Ok, NotFound, NotFound, beleza aqui eu já não vou precisar do meu target, na verdade eu vou gerar um aí de randômico, um randomGid, opa, randomGid que vai ser um GidNewGid, Gid ponto, opa, vou descargar aqui, desfazer, usingSystem, Gid ponto NewGid, beleza vai gerar um novo Gid aqui, e aqui eu vou na verdade passar esse randomGid, beleza, e o retorno que eu preciso que eu quero que ele traga é um 404 agora, de fato, 404, e aqui na verdade vai ter do tipo ErrorDetails, ProblemDetails ProblemDetails, do próprio Asp.NET Core, Microsoft Asp.NET Core MVC, beleza, do próprio framework tem um ProblemDetails

**[01:40]** então agora nos Outputs aqui, a gente já sabe que ele vai ter alguns carinhas diferentes, primeiramente o Title, Status, Detail e algumas coisinhas bom, eu vou testar somente o Type, porque o Type eu quero que seja ShouldBe, ShouldBe, NotFound, precisa vir um código assim, NotFound só para indicar o tipo, e eu também vou testar o Output, Output.Details.ShouldBe, e aí eu espero que venha e gera, gera, aqui eu posso usar a circulação, gera a edital, NotFound, NotFound, beleza, e aqui eu passo o nosso randomGid, ok, e é isso que eu espero que aconteça quando ele não encontrar vamos ver se é isso que está acontecendo, vou rodar até os dois, para ele já rodar um depois de rodar o outro também, e vamos ver vamos ver se o NotFound já está funcionando, em tese era para estar, deu algum ruim aqui, ele esperava que gera, tal, tal, tal, NotFound com tamanho de 54, porém o que veio, ah, esqueci o ponto final aqui, NotFound então se eu venho aqui, e rodo esse NotFound, vamos lá, NotFound agora com um ponto, para dar certinho, deu certinho, beleza, essa aula aqui foi bem rapidinha, era mais para mostrar um NotFound também, é bom testar só para ver que ele está retornando certinho

**[03:34]** retornando ali avisando que não encontrou, para não retornar talvez sem alguma notificação de que realmente foi algo que não encontrou, beleza, e bom, na próxima aula a gente parte então para verificar a parte também dos relacionamentos, e aí a gente faz um teste para ver se o relacionamento está vindo certinho quando tem relacionamento também, beleza, essa aula aqui foi isso, na próxima aula a gente parte para testar o relacionamento e a gente já fecha a parte do detalhamento do general, beleza muito obrigado por estar comigo mais uma aula e até a próxima, hein, abração, valeu

---

← [Implementando o endpoint de detalhes do Genre](../m10-genres-api-interface-adapters/f336-m10-a04-implementando-o-endpoint-de-detalhes-do-genre.md) · [Trazer detalhes com relacionamentos](../m10-genres-api-interface-adapters/f336-m10-a06-trazer-detalhes-com-relacionamentos.md) →
