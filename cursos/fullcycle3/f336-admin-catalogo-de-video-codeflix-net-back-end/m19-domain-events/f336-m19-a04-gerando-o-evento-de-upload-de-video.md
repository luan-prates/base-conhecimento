---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain Events"
aula: 4
titulo: "Gerando o evento de Upload de Video"
duracao: "06:42"
status: transcrita
conteudo_id: 10790
video_id: "2fa20bba-3068-4932-b014-3f6e363189df"
temas: []
---

# Gerando o evento de Upload de Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain Events](f336-m19-domain-events.md)

← [Testes unitários do AggregateRoot](../m19-domain-events/f336-m19-a03-testes-unitarios-do-aggregateroot.md) · [Testes unitários do DomainEventPublisher](../m19-domain-events/f336-m19-a05-testes-unitarios-do-domaineventpublisher.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Nas aulas anteriores nós criamos as interfaces, classes abstratas e tudo aquilo que poderia servir de base para que o nosso domínio publicasse os eventos que acontecessem no próprio domínio. E agora chegou a hora de nós criarmos de fato esses eventos. E no nosso caso aqui, o que nos interessa no domínio do Admin do Catálogo de Vídeo é quando a mídia de um vídeo subir. É quando alguém fizer o upload da mídia de um vídeo, seja de um vídeo recém-criado ou seja de um vídeo já existente, como a mídia já existente e agora nós queremos atualizar essa mídia, não importa. Em ambos os casos nós queremos notificar que esse evento aconteceu no nosso domínio. E onde que é o melhor lugar pra nós colocarmos esse evento?

**[00:47]** Bom, faz todo sentido nós colocarmos dentro da nossa raiz de agregação vídeo, não é? Porém, nós vamos colocar isso no construtor e se nós dermos uma olhada aqui no construtor do nosso vídeo, não faria sentido nós emitirmos o evento nesse momento, porque nós nem estamos recebendo a mídia desse vídeo no construtor. Então, qual que seria o melhor lugar pra nós colocarmos a emissão desse evento? Vamos dar uma olhada aqui em alguns métodos e nós podemos ver aqui que temos o Update Mídia. Então nós podemos instanciar um novo vídeo, esse vídeo pode estar salvo, pode estar persistido no nosso banco de dados, porém ele pode não ter uma mídia associada a ele ainda, isso não é o problema. Porém, nós precisamos de ser notificados quando de fato nós fizermos o upload da mídia.

**[01:35]** Então o melhor lugar pra nós fazermos isso, pra nós emitirmos esse evento é dentro do Update Mídia, beleza? Porém, antes de nós trabalharmos aqui no método Update Mídia, nós precisamos criar de fato uma classe que represente o modelo do nosso evento. Então nós vamos criar aqui uma nova pasta no nosso domínio, chamada Events. Nós adicionaremos uma classe dentro dessa pasta, que é a classe VideoUploadedEvent. Lembrando que quando nós trabalhamos com eventos, nós colocamos os nomes no passado, porque é algo que já aconteceu, certo? Nós vamos tornar essa classe pública, e essa classe com certeza precisa herdar a classe DomainEvent que nós criamos nas aulas anteriores.

**[02:26]** Bom, e o que nós precisamos informar nesse evento? Temos somente duas propriedades aqui que nos interessa, que é um Guide chamado ResourceID, que é o ID da mídia, é o identificador da mídia, do objeto que nós estamos criando, e nós também precisamos do FilePath. Bom, onde essa mídia está salva? O nosso microserviço de Encoding precisa saber onde o arquivo está salvo, para então fazer o download do arquivo e fazer o encode do arquivo, beleza? Nós precisamos agora definir um construtor, vamos passar essas duas, as duas propriedades, o ResourceID e o FilePath, e nós só vamos chamar aqui o Base, para nós chamarmos o construtor do DomainEvent.

**[03:14]** Vamos remover aqui todos os Users que nós não precisamos, e aqui está, esse daqui é o modelo do evento, beleza? Se nós precisarmos de passar outras informações, se o microserviço que está inscrito e que está recebendo esses eventos precisar de mais informações, nós teríamos que adicionar nessa classe. Agora nós vamos voltar aqui para a classe Vídeo, aqui no nosso método UpdateMedia, nós vamos transformar aqui esse método em um BlockBody, beleza? E agora sim, nós podemos chamar o nosso método RaiseEvent, que nós implementamos lá no nosso AggregateRoot, e nós vamos criar um novo evento de VídeoUploaded. E aqui nós precisamos passar o ResourceID, que seria vídeo.this.id, ou somente id, porque nós já estamos na própria instância, e que o path seria o path que nós estamos recebendo por parâmetro aqui nesse método.

**[04:15]** E é isso, pessoal, o nosso domínio já está notificando que um vídeo subiu, que um vídeo foi atualizado. Nós vamos salvar aqui essa classe, e agora, como é de costume e de boa prática, nós vamos executar os testes unitários para ver se nós não quebramos nada. Estamos executando, e beleza, todos os testes continuam passando. Porém, agora nós precisamos ir nesses testes unitários, dar uma olhada nos testes unitários, e adicionar testes para este UpdateMedia, ou adicionar novos Verifies, novos Asserts para os métodos de teste do UpdateMedia, beleza? Então, vamos dar uma olhada aqui nos testes, nos testes que nós temos implementado.

**[05:00]** Na verdade, eu vou abrir aqui o UnitTest, vou até o Domain, vou abrir o nosso Entity, Vídeo, e VídeoTeste. E agora, vamos dar uma olhada aqui se nós encontramos o UpdateMedia. Update, UpdateWithRating, beleza, beleza, vamos lá. UpdateBanner, UpdateMedia. Aqui está, então, o que nós precisamos verificar aqui no UpdateMedia? Bom, nós precisamos verificar que quando nós atualizarmos uma mídia, nós precisamos emitir um evento, correto? Então, aqui, a única coisa que nós precisamos adicionar nesse método é ValidVideo.EventsShouldHaveCount 1.

**[05:47]** O que isso quer dizer? Que os eventos do nosso vídeo, agora, devem conter um evento, devem conter uma instância, beleza? Vamos salvar, e agora nós vamos executar os nossos testes novamente, vamos verificar aqui se nós conseguimos encontrar qual que foi o teste que nós alteramos, aqui, VídeoTeste, UpdateMedia. Esse daqui é o caso de teste. Vamos executar somente ele, vamos dar um run aqui, vamos verificar se ele continua funcionando, continuou funcionando, vamos executar todos os testes novamente para verificar se está tudo certo. Está tudo certo, e é isso, pessoal. Por essa aula, o nosso planejamento era isso. Nas próximas aulas, nós continuaremos com os outros componentes que compõem toda essa parte da publicação de eventos, inclusive os event handlers.

**[06:40]** Então, vejo vocês na próxima aula.

---

← [Testes unitários do AggregateRoot](../m19-domain-events/f336-m19-a03-testes-unitarios-do-aggregateroot.md) · [Testes unitários do DomainEventPublisher](../m19-domain-events/f336-m19-a05-testes-unitarios-do-domaineventpublisher.md) →
