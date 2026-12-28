---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 60
titulo: "Teste do cenário feliz do ListVideos Part II"
duracao: "06:07"
status: transcrita
conteudo_id: 10090
video_id: "36313340-a07c-4639-a2fb-5d9261239469"
temas: []
---

# Teste do cenário feliz do ListVideos Part II

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste do cenário feliz do ListVideos Part I](../m16-videos-use-cases/f336-m16-a59-teste-do-cenario-feliz-do-listvideos-part-i.md) · [Implementando o cenário feliz do ListVideos](../m16-videos-use-cases/f336-m16-a61-implementando-o-cenario-feliz-do-listvideos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar procedimento, então, ao nosso teste de liste de vídeos. A gente começou aqui, a gente fez a parte do Arrange, né? Então, a gente executou e agora a gente precisa fazer a parte do Assert. Então, aqui no Out, a gente vai ver que... na verdade no Output, né? A gente vai ver que a gente vai ter alguns carinhas, né? A gente vai ter o Items, Total, vai ter o Page, o Page mesmo, qual página, e outros carinhas aí. Então, vamos lá, vamos começar pelo Page, né? O Page, a gente pode fazer aqui o Should Be. Então, a gente pode pegar do Input, que tem que bater com o mesmo do Input, que é o Input.Page. É verdade, nosso Input ainda não está tipado, então Input.Page tem que bater.

**[00:45]** Outro caso também é o Output.PerPage, Output.PerPage tem que bater, né? Então, Should Be. E aí a gente põe... é, exatamente, Input.PerPage. Outra coisa também legal a gente testar aqui é o Output. É... deixa eu só ir lá nele, né? Output. A gente tem o Page, PerPage, o Total e o Items, né? O Total também a gente tem que verificar se vai dar certinho. Então, vem aqui no Total. Total. Should Be. Só que esse também não é Input, não. Esse Total, ele vai ser o Total de Items que eu tenho. Vem aqui no meu ExampleVideoList.Count.

**[01:31]** E aí o meu Total vai ser esse cara, vai ser esse Count. E aí também, né, como eu coloquei o máximo de 10 itens e o máximo de 10 itens por página, então aqui eu sei que ele vai vir um Total também, né? Então, o meu Items aqui, eu coloco, né, que tem que ser também Should Have Count. Should Have Count igual ao Total também do ExampleVideoList. Então até aqui tudo certo. E agora então eu preciso verificar se os itens que retornaram realmente são os itens ali que vão bater. Então eu vou fazer aqui o Output.Items. E aí eu posso aqui fazer um For Each.

**[02:17]** Posso fazer um ToList para fazer o For Each. E aí para cada Output Item, eu entro aqui em um loop para fazer o Assert de cada item aí. Então eu vou pegar só o nosso ExampleItem aqui, var ExampleItem igual. Então eu pego o nosso ExampleList, ExampleVideosList, ponto. Mando aqui um Find mesmo. E falo para ele, né, acha o carinha que o ID bate com esse ID aqui.

**[03:02]** ID igual ao nosso OutputItem.ID. Ok, então agora já temos o ExampleItem, na verdade eu tenho que verificar se o ExampleItem não deve ser nulo. Should not be nulo. Perfeito. E aí uma vez com ele eu vou fazer o meu teste aí se o meu ExampleItem vai bater com o meu OutputItem. E aí para ficar mais fácil eu vou voltar aqui e pegar que a gente fez o teste lá no nosso GetCachedMember. Ou, perdão, no nosso GetVideo, né. GetVideo. Aí eu tenho aqui o nosso GetVideoTest. E tem esse carinha aqui que eu já estou testando todo mundo. Fechar aqui.

**[03:51]** Vamos voltar e aqui a gente vai testar todo mundo igual a gente fez ali, né. Aqui, beleza, nosso Output. Output. Agora vai ser OutputItem. OutputItem.ID, OutputItem.CreatedData, OutputItem.Title, OutputItem.Published, OutputItem.Description, OutputItem.Duration, OutputItem.Rating, OutputItem.Prelaunched, OutputItem.Opened, OutputItem.Thumbnail, OutputItem.Thumbhouse, OutputItem.Banner, OutputItem.Media, OutputItem.Creator, OutputItem.Categories.IDs, OutputItem.CachedMemories.IDs, OutputItem.GeneralIDs. Ok. E aqui em vez de ExampleVideo eu vou ter o ExampleItem.

**[04:39]** Na verdade eu posso até chamar de ExampleVideo, né? ExampleVideo, aí já vai bater provavelmente. Bom, e aqui o nosso OutputItem, ele está falando que não tem categoria de IDs. Video does not contain a definition for... ...categoria de IDs. Ah, verdade, verdade. Aqui esse cara não é nosso vídeo, não. É o nosso... VideoOutput, né? VideoModelOutput. Eu acabei colocando errado, perdão. É o VideoModelOutput, não o VideoVideo. Então, bom. Ele está falando aqui que o restante está tudo em control. Aqui eu vou fazer... Tenho a certeza que vai ter.

**[05:25]** Ah, e bom, então aqui eu estou testando todos os itens do retorno aí. Todos os itens, beleza. Ele vai passar em todos. Bom, e é isso. Então, testei o Output, testei isso. Também quero só confirmar se ele chamou aqui todos os itens como OK. Vamos lá. Fazer o mockVerify. VerifyAll. E boa, perfeito. Nosso teste está aí, então. A gente na próxima aula parte para implementar de fato ali, né? Os itens que estão faltando aqui. E rodar para ver se o teste vai passar. Se está trazendo certinho aí todos os nossos itens, beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Abração, valeu.

---

← [Teste do cenário feliz do ListVideos Part I](../m16-videos-use-cases/f336-m16-a59-teste-do-cenario-feliz-do-listvideos-part-i.md) · [Implementando o cenário feliz do ListVideos](../m16-videos-use-cases/f336-m16-a61-implementando-o-cenario-feliz-do-listvideos.md) →
