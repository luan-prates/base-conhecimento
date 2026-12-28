---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 4
titulo: "Implementando o endpoint de detalhes do Genre"
duracao: "06:43"
status: transcrita
conteudo_id: 8677
video_id: "aaa6d7b2-0ff2-49a2-8087-ff8c90892e0b"
temas: []
---

# Implementando o endpoint de detalhes do Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Teste do endpoint de detalhes de um Genre](../m10-genres-api-interface-adapters/f336-m10-a03-teste-do-endpoint-de-detalhes-de-um-genre.md) · [Erro quando não encontrar o Genre no endpoint de detalhes](../m10-genres-api-interface-adapters/f336-m10-a05-erro-quando-nao-encontrar-o-genre-no-endpoint-de.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E a gente vai proceder então para implementar o nosso endpoint do detalhamento do gênero, o GetGeneral. Ok? Então, vamos lá. Vamos lá na nossa API. Aqui, tem Controllers, né? A gente vai criar um novo Controller. Eu vou dar um Ctrl-C, Ctrl-V aqui no nosso Category, que a gente já vai trazer ele certinho. Na verdade, ele não vai ser um Category, não. Vai ser, na verdade, o General. Generals, né? Generals, ok. Beleza. Então, ok. Opa! Achei que eu entrei no cara errado. Generals. Ah, ele não renomeou aqui, mas ok. A gente vem aqui e vem Generals, belezinha.

**[00:45]** Ah, esse cara aqui também é Generals. Generals. Mediator, né? A gente pega o Mediator aqui também. A gente vai trazer o Mediator como Priority aí, que vai ser a sua dependência. Ok. Então, aqui eu vou apagar tudo o restante, vou deixar somente o nosso Get. O Get aqui, o restante depois a gente recria isso. Esses caras, esses caras aqui também. Beleza. Por enquanto, o nosso Get aí. Tirar aqui e tirar aqui. Ok. Aqui ele vai bater na rota do nome do Controller, que vai ser a Generals mesmo, que é o que a gente colocou lá. Então, vai bater na rota Generals com o ID aqui. Ele realmente vai produzir uma API Response, só que em vez de Category, Model Output.

**[01:30]** Vai ser General, Model Output. Ok, eu tenho que trazer esse cara. Belezinha. Se não achar, vai ser Problem Details também. Beleza. Eu vou só vir aqui, tirar essa galera daqui, que eu não uso. Aqui também, o nosso Input, aqui está como sendo um ID. Beleza. É um ID também. Só que aqui em vez de ter um Get Category Input, vai ser um Get General Input. Vamos ver. Ok. Get General Input. E aqui o Output. O que está reclamando, né? Ah, está. Verdade. Esse cara aqui é um General Model Output. Ok. Agora ele já deu certo.

**[02:15]** Vamos remover tudo que tinha a ver com Categories, que a gente não usa mais. Removidos. Ok. Bom, em tese, agora eu precisaria trazer esse arrutinho. Vamos ver se ele está funcionando. Esse Get General é o que deu ruim, né? Vamos executar novamente e ver se vai bater. O arrutinho. Vamos ver. É para bater, né? Mas ele faz o Slasher também para ver se está batendo certinho. E vamos ver. Nosso primeiro Endpoint de General. Vamos ver se está funcionando. Opa, deu ruim? Expected the enum to be HTTP status codes OK, but found HTTP unprocessable entity.

**[03:02]** Verde 422. Unprocessable entity, né? Vamos tentar entender o porquê que ele trouxe um unprocessable entity aqui. Bom, eu tenho o Output, né? Passei um ID aqui. Esse ID em tese é para existir. Bom, eu vou rodar no modo Debug, que aí a gente pega qualquer exception que der. Na verdade eu acho que eu tenho que ativar as exceptions, né? Deixa eu ver aqui. Na verdade ele acabou não pegando, mas tem uma maneira que ele pega.

**[03:48]** Mas de qualquer forma também, a gente vai... Vamos lá no nosso Handle Solutions. E aí a gente vai lá no nosso Handle. Que está lá na categoria, né? Perdão, que está lá na Application, né? Aqui nos Cases. Genre. E é o Get Genre. Get Genre. Aqui a gente coloca aqui também um Breakpoint. Vamos rodar a escala. Está batendo os Breakpoints e ver o que está rolando. Unprocessable entity, né? Parece que algo... Algo deu algum ruim aí de agregação, mas... Vamos descobrir. Ok, bateu aqui. Mediator Send, né? Vamos dar o nosso F11 aí para ele entrar.

**[04:34]** Ok. Colocou o ID ali. Um exception. Qual exception que ele nos trouxe? Vou passar aqui para pegar certinho. F10, F10. Exception. Error Constructing Handler for Request Type Mediator Request. Genre. Ok. Unable to reserve... To reserve service, né? Ele não conseguiu achar. E Genre Repository. Talvez a gente não tenha colocado, na verdade. Vamos voltar aqui no nosso Solution. Acreditei que está aqui no Configurations. É verdade. Provavelmente a gente não colocou. Use Case Configurations. Ok. Add Use Case, Add Repositories, Add Transient e Category.

**[05:23]** A gente não colocou aqui o nosso Genre Repository, né? E? Genre Repository. Que é o Genre Repository. Genre Repository. Vamos ver se ele traz. Ah, já está tudo importado aqui. Na verdade, aqui eu posso até quebrar esse cara. Está tranquilo de ler aqui. Bom, perfeito, então. Era isso que faltava. Vamos rodar novamente. Vamos ver se agora ele vai conseguir chegar lá e executar certinho, né? Vamos ver. Engraçado, ele vai trazer o 422. Depois a gente dá uma verificada. Empedidas deveria ser 1.500, né? Alguma coisa interna ali do servidor. Mas vamos ver. Bom, perfeito. Então, agora rodou. Bom, colocando ali o nosso repositório certinho, né?

**[06:09]** Colocando certo. Está certo. E aí rodou bonitinho. Então, já fez o assert ali. Já deu tudo certo. E, beleza. Nosso primeiro endpoint está aí. Está funcional. Aqui no Generous Controller, né? E deu certinho. Daqui a pouco a gente testa o 404 aqui também. Nas próximas aulas aí. Mas a gente vai testando aí por partes. Beleza? Nessa aula era isso. Testar aí o caso feliz. O caso em que a gente encontra. Nas próximas aulas a gente testa os próximos casos de teste desse carinho. E aí depois a gente parte para os outros endpoints. Beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima, hein? Abração. Valeu!

---

← [Teste do endpoint de detalhes de um Genre](../m10-genres-api-interface-adapters/f336-m10-a03-teste-do-endpoint-de-detalhes-de-um-genre.md) · [Erro quando não encontrar o Genre no endpoint de detalhes](../m10-genres-api-interface-adapters/f336-m10-a05-erro-quando-nao-encontrar-o-genre-no-endpoint-de.md) →
