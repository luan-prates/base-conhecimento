---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain Events"
aula: 7
titulo: "Teste unitário do EventHandler"
duracao: "07:36"
status: transcrita
conteudo_id: 10793
video_id: "19728e30-ba4e-40ad-942e-85c6559f1afe"
temas: []
---

# Teste unitário do EventHandler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain Events](f336-m19-domain-events.md)

← [Implementação do DomainEventPublisher](../m19-domain-events/f336-m19-a06-implementacao-do-domaineventpublisher.md) · [Implementação do EventHandler](../m19-domain-events/f336-m19-a08-implementacao-do-eventhandler.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Na aula anterior, nós criamos juntos o nosso Domain Event Publisher, que é a classe responsável por capturar o evento que aconteceu lá no nosso domínio e encaminhar este evento para cada um dos Event Handlers inscritos para aquele tipo específico de evento. E aqui pessoal, na nossa aplicação, o que nos interessa em termos de evento é quando um vídeo é enviado para o nosso Admin do Catálogo de Vídeos, seja um novo vídeo ou seja um vídeo já existente, nós queremos atualizar a mídia desse vídeo, em qualquer um desses casos nós queremos ser notificados. E por que nós queremos ser notificados pessoal? Porque nós precisamos enviar este vídeo lá para o serviço de encoder através de uma fila no Revit MQ, beleza?

**[00:45]** Pessoal, um Event Handler deve sempre ser implementado na camada de aplicação, portanto nós não teremos ali, nesse Event Handler, uma chamada direta para o Revit MQ, nós não estaremos interagindo com o Revit MQ diretamente através do nosso Event Handler, porque nós estamos na camada de aplicação. E quem precisa fazer essa integração com o Revit MQ é um componente lá da nossa camada de infraestrutura, é um Adapter, então, se nós relembrarmos os conceitos de arquitetura hexagonal, quando nós temos essa interação com componentes externos, nós temos que criar um Adapter. E para este Adapter nós teremos uma porta, e essa porta sim foi definida lá na nossa camada de aplicação, que é uma interface, a interface eMessageProducer. Então, o que o nosso Event Handler vai fazer, no final das contas, é simplesmente reencaminhar o evento de vídeo uploaded para este Adapter, através da porta eMessageProducer, beleza?

**[01:45]** Espero que tenha ficado claro. Nós vamos começar aqui trabalhando no nosso caso de teste, então nós vamos ter simplesmente um caso de teste, porque é muito simples, é só o encaminhamento do evento, e como nós estamos trabalhando com TDD, primeiro nós começamos pelos testes unitários, beleza? Eu estou aqui com o projeto aberto, estou aqui com a interface do nosso E-Domain Event Handler aberta, e temos aqui um método Handle. Pessoal, eu vou só renomear este método aqui, porque ele é um método assíncrono, e nós esquecemos de colocar um Async aqui no nome do método, para manter aqui um padrão e como boa prática, é bom nós colocarmos o Async aqui no nome do método, beleza? Então, eu já refatorei aqui o método Handle, nós vamos agora, no nosso projeto UnitTest, na pasta Application, nós iremos criar uma nova pasta aqui dentro de Application, que será chamada Event Handlers, eu já tinha aqui uma pasta criada para isso, então eu vou abrir aqui no meu File Explorer, vou excluir esta pasta, beleza, eu vou criar aqui a pasta novamente, chamada EventHandlers, beleza, agora sim funcionou, e aqui nós vamos criar um novo arquivo, que será uma classe chamada SendToEncoderEventHandlerTest, beleza?

**[03:15]** Então é um nome bem sugestivo, está claro qual é a nossa intenção com este EventHandler, nós vamos tornar aqui esta classe pública, e nós vamos criar o nosso primeiro caso de teste, na verdade o primeiro e único, vai ser um método assíncrono, chamado HandleAsync, no nome do método que nós acabamos de renomear, inclusive, beleza, pessoal, vamos colocar aqui o FactualTrade, eu vou copiar aqui de alguma outra classe de teste, só para facilitar um pouco, beleza, também para garantir que nós vamos manter o mesmo padrão, aqui no lugar de CreateCastMember, nós precisamos alterar para EventHandlers, perfeito, a primeira coisa que nós precisamos fazer é criar um Mock, então nós vamos criar aqui um Message Producer Mock, que será um Mock de eMessageProducer, que aporta para o nosso Adapter responsável por enviar as mensagens ou os eventos lá para o RabbitMQ, beleza?

**[04:23]** Essa interface nós definimos em uma das primeiras aulas deste módulo, está definida lá na nossa camada de Application, bom, agora nós precisamos configurar este Message Producer Mock, nós vamos configurar aqui o método SendMessageAsync, se nós olharmos para a assinatura deste método, nós vemos que ele envia um tipo T, que é um tipo genérico aqui, no nosso caso, nós estamos trabalhando com eventos do tipo VideoLoadedEvent, beleza? Vamos adicionar uma quebra de linha aqui, para ficar mais fácil de nós visualizarmos, e agora nós precisamos aqui, falar que este método vai retornar um TaskCompleted, task.completedTask, beleza, simples assim, e agora nós vamos criar aqui o nosso Handle, na verdade o nosso Handler, FireHandler, é igual a new SendToEncodeEventHandler, isso, agora sim, está certo, bom, com certeza nós não encontraremos aqui a referência para esta classe, porque nós ainda não criamos, e agora o que nós precisamos fazer é criar um evento, então eu vou chamar aqui VideoUploadedEvent, vou chamar aqui de Event, vou dar um new, este evento ele espera receber um Guide, que seria o ID do vídeo, e o FilePath, nós vamos colocar aqui um Path genérico, vídeo.mp4,

**[06:08]** tá bom? É um nome de vídeo aqui, genérico, então na pasta Medias, o arquivo vídeo.mp4, que seria mais ou menos o que nós encontraremos ali no GCP, beleza? Agora nós temos o nosso Handler, e o nosso evento, basta nós chamarmos HandleAsync, HandleAsync, beleza, o Visual Studio já nos ajudou com isso, passando este evento, este método ele é assíncrono, portanto ele precisa de um await aqui, e o que nós precisamos verificar aqui pessoal, nós só precisamos verificar se o nosso Handler encaminhou a mensagem para o nosso MessageProducer, nós vamos aqui copiar este trecho de código, vamos copiar aqui o Setup do nosso mock, só que ao invés de Setup nós vamos ter um Verify, e o que nós vamos verificar pessoal, se o método SendMessageAsync foi chamado como instância do nosso evento, na verdade é exatamente a mesma instância que nós encaminhamos para o nosso Handler, e este método ele precisa ter sido chamado exatamente uma vez, exatamente uma vez.

**[07:21]** É isso pessoal, não tem mais nada que nós precisamos verificar, não tem nenhuma tratativa de erro, não se faz necessário aqui neste momento, então o que nós precisamos fazer agora é de fato implementar o nosso Handler, e nós faremos isso na próxima aula, então eu vejo vocês na aula seguinte.

---

← [Implementação do DomainEventPublisher](../m19-domain-events/f336-m19-a06-implementacao-do-domaineventpublisher.md) · [Implementação do EventHandler](../m19-domain-events/f336-m19-a08-implementacao-do-eventhandler.md) →
