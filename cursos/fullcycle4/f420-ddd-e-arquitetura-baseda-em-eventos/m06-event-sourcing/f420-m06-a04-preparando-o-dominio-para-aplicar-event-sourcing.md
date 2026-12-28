---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Event Sourcing"
aula: 4
titulo: "Preparando o domínio para aplicar event sourcing"
duracao: "07:06"
status: transcrita
conteudo_id: 17864
video_id: "70f22352-8acd-4d12-89e4-52e1c5d42187"
temas: []
---

# Preparando o domínio para aplicar event sourcing

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Event Sourcing](f420-m06-event-sourcing.md)

← [Event Store](../m06-event-sourcing/f420-m06-a03-event-store.md) · [Implementando o Event Store](../m06-event-sourcing/f420-m06-a05-implementando-o-event-store.md) →

## Transcrição

**[00:00]** Pessoal, nós começaremos nesta aula a implementar Event Sourcing no nosso projeto. E essa implementação acontecerá em três etapas principais. A primeira delas é criar e alimentar o Event Store. Para isso, nós precisamos realizar alguns ajustes no nosso domínio. Precisamos, por exemplo, alterar aquela classe abstrata, Domain Event, para agora ter o ID do evento, o ID do agregado, a versão do agregado. Precisamos ajustar alguns agregados também. E falando em agregados, trabalharemos somente com... Reservation e Run Type Inventory, não trabalharemos com Guest, porque Guest, como eu já falei algumas vezes, é gerenciado por um outro bounded context, aqui nós só replicamos as informações, então deixaremos Guest da forma como ele funciona hoje, tá? E depois, claro, precisamos também definir a tabela que será o nosso Event Store, porque nós vamos utilizar o mesmo banco de dados que utilizamos hoje, porém teremos ali uma tabela de Event Store, e precisamos ajustar também o Unit of Work.

**[00:57]** Nós iremos restaurar os agregados a partir do Event Store na segunda etapa. Então, após nós finalizarmos aqui a primeira etapa, o nosso próximo objetivo é fazer a restauração, reconstruir os agregados a partir dos eventos emitidos. Ao finalizar aqui essa etapa, nós poderemos, por exemplo, depreciar as tabelas Reservations e Run Type Inventories, porque agora nós estamos lendo, nós estamos restaurando... esses agregados a partir do Event Store, então essas tabelas podem ser removidas, até porque o lado da leitura é feito utilizando o MongoDB. Nós fizemos isso ali na última, na nossa última sessão. E por fim, nós vamos otimizar a nossa aplicação com snapshots.

**[01:42]** Nós sabemos que a restauração aqui dos agregados a partir do Event Store pode ser um problema caso nós tenhamos muitos eventos. Não é muito o caso aqui, tá, da nossa aplicação, porém nós precisamos entender como funcionam os snapshots, porque em muitos cenários nós vamos precisar dessa técnica. Então, nós começaremos agora. Vamos aqui começar os nossos ajustes, tá? Nós temos aqui os nossos eventos, todos os eventos eles implementam Domain Events, e aqui na verdade eu já havia feito as alterações, tá, deixa eu verificar aqui, eu só alterei aqui Domain Events, então nós vamos dar só uma olhada. Eu adicionei o ID do evento, então observe que nós temos aqui agora o Event ID, que já é inicializado com um novo GUID. Nós temos o ID do agregado e a versão do agregado com set público.

**[02:30]** Nós veremos por que nós precisamos manter aqui esse set público, tá? Beleza? Então a primeira classe já foi ajustada. Nós vamos precisar agora dar uma olhada também no nosso Aggregate Root. Então todas as nossas raízes de agregação implementam essa classe. E aqui nós vamos alterar esse HashSet para uma List, tá? Vamos manter aqui uma List. Pelo seguinte, é muito importante a ordem em que nós emitimos os eventos. E a lista garante que nós conseguimos percorrer a lista e iterar sobre essa lista na ordem em que os itens foram inseridos, o que não acontece necessariamente quando nós trabalhamos com um HashSet, tá? Então aqui mudar de HashSet para List aqui não terá um impacto...

**[03:17]** Reset era só para o caso de nós termos eventos duplicados, mas podemos manter aqui a lista sem nenhum problema. E agora, para que a gente consiga manter a nossa aplicação compatível, para que a gente consiga fazer essas implementações de uma forma mais sem muitos problemas, mantendo a retrocompatibilidade, nós iremos criar aqui uma nova classe. Poderíamos fazer isso dentro de AggregateRoot, mas para tudo continuar funcionando, nós teremos uma nova classe. que será a seguinte, nós vamos aqui trabalhar dentro de Shared, nesse projeto compartilhado, onde nós temos esses itens aqui que são compartilhados entre todos os módulos, e aqui nós vamos criar a classe EventSourced. E essa classe abstrata, ela deve ser estendida por todas as classes que implementam EventSourcing, por todos os agregados que implementam EventSourcing.

**[04:10]** Então, aqui nós teremos um abstract, só para garantir que nós não vamos instanciar diretamente EventSource. Beleza? Nós vamos ter aqui dois construtores. E, antes disso, precisamos aqui estender de AggregateRoot. Porque nós sabemos que o que é orientado a eventos, as entidades que são orientadas a eventos, são as raízes das agregações. Então, é por isso que todo EventSource é um AggregateRoot. Nós teremos aqui dois construtores. Vazio, nós precisamos desse construtor vazio aqui, principalmente quando nós trabalhamos com o Entity Framework, nós vamos precisar dele. Precisamos também de um construtor que recebe um ID, que é o ID do AggregateRoot. E nós vamos ter agora uma versão.

**[04:58]** Então, é necessário que todas as raízes de agregação que implementam o EventSourcing tenham uma versão. Então, nós colocamos isso dentro de uma classe específica, uma classe mãe. E agora, nós faremos o seguinte, até o Copilot aqui nos ajuda, isso daqui pode ser até algo interessante, mas vamos por partes, tá? Eu vou alterar esse RaiseEvent, na verdade eu não vou alterar, eu vou criar aqui um override, para isso eu vou tornar esse método virtual, beleza? E aqui em EventSourced, protected, protected, beleza? Eu vou fazer um override aqui em RaiseEvent. Então, nós vamos chamar aqui o nosso RaiseEvent, porém, antes disso, nós vamos incrementar a versão, porque sempre que nós emitimos um evento, nós estamos alterando o nosso agregado, nós precisamos incrementar a nossa versão.

**[05:54]** Lembre-se, cada evento que nós salvamos no Event Store possui uma versão específica, ela é sempre uma versão acima do último evento que aconteceu. Então, vejam mais e mais aqui para todos os eventos. Além disso, como nós adicionamos mais informações aqui no nosso DomainEvent, para que a gente não tenha que alterar todos os lugares onde nós emitimos, onde nós utilizamos esse DomainEvent, nós podemos fazer o seguinte. Aqui mesmo nós iremos setar aqui a versão, só que aqui é a versão do agregado, e vamos setar já o ID também. Porque nós já temos acesso ao ID aqui. Então, Event aggregate ID igual a ID. Dessa forma... Quando nós alterarmos aqui o reservation, né, Para agora ser um event sourced, perfeito, eu não preciso mudar nada, Porque quando eu chamo aqui o meu raise event, Na verdade eu estou chamando esse raise event, Que já incrementa a versão, Que já seta aqui a versão no evento e já seta também o aggregate ID no evento. Então aqui, Os meus ajustes aqui já estão basicamente concluídos para o nosso domínio.

---

← [Event Store](../m06-event-sourcing/f420-m06-a03-event-store.md) · [Implementando o Event Store](../m06-event-sourcing/f420-m06-a05-implementando-o-event-store.md) →
