---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain Events"
aula: 3
titulo: "Testes unitários do AggregateRoot"
duracao: "05:33"
status: transcrita
conteudo_id: 10789
video_id: "a6043cbe-10bb-429e-a7e7-4097d8fd4311"
temas: []
---

# Testes unitários do AggregateRoot

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain Events](f336-m19-domain-events.md)

← [Criação das Interfaces e Classes Abstratas para Domain Events](../m19-domain-events/f336-m19-a02-criacao-das-interfaces-e-classes-abstratas-para.md) · [Gerando o evento de Upload de Video](../m19-domain-events/f336-m19-a04-gerando-o-evento-de-upload-de-video.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula do nosso curso. Na aula anterior nós estivemos trabalhando ali nas classes bases, nas interfaces e nas classes abstratas para nós implementarmos o domenio events e nós também trabalhamos na classe aggregate root. Nós adicionamos aqui a lista de eventos, nós adicionamos dois métodos, o método raiseEvent e o método clearEvent. Esses dois métodos são extremamente simples, então não tem nenhum segredo aqui, é o events.add e o evento que nós estamos tentando emitir, que nós estamos tentando enviar e o clearEvent que somente limpa a lista. E nós acabamos não implementando os testes unitários ainda. Por ser muito simples, eu acabei desenvolvendo, acabei criando aqui o código para implementação, porém não fizemos os testes unitários e é o que nós vamos fazer agora, beleza?

**[00:48]** Então nós vamos aqui no nosso projeto unit tests, aqui na pasta domain nós iremos criar uma nova pasta, a pasta seedwork. Até agora nós não tivemos nenhum teste para as classes e interfaces do seedwork, até porque são classes abstratas, são interfaces e nós não vamos testar interfaces, não faz sentido, não tem implementação. Porém agora nós adicionamos aqui lógica no aggregate root, nós precisamos testar essa classe. A primeira coisa que nós vamos fazer pessoal, é criarmos a classe aggregate root test. Porém, nós não conseguimos criar uma instância de aggregate root para nós testarmos, já que essa é uma classe abstrata. Portanto, o que nós vamos fazer é criar uma fake dessa classe. Então nós vamos aqui em seedwork, vamos adicionar uma classe chamada aggregate root fake e essa classe, por sua vez, vai implementar aggregate root, beleza?

**[01:51]** Dessa forma nós conseguimos testar de forma indireta o aggregate root. Nós também precisamos pessoal, criar uma classe fake do domain event, porque o nosso domain event também é uma classe abstrata, nós não conseguimos instanciar, então nós criaremos aqui domain event fake e da mesma forma essa classe vai herdar domain event. Então, beleza, temos aqui os nossos fakes criados, dar somente um public aqui, e agora sim, agora nós vamos trabalhar na classe aggregate root test. Vamos tornar aqui essa classe pública e o primeiro método que nós vamos testar é o método raise event, beleza? Bom, para deixar nosso código organizado como nós já temos feito, para deixar os nossos testes organizados, melhor dizendo, no nosso test explorer, nós vamos adicionar o fact com o display name e o trait, beleza? Então, fact display name com a name of raise event, que é o nome do nosso método de teste, e o trait domain aggregate root, beleza? A primeira coisa que nós podemos fazer, que nós precisamos fazer aqui na verdade, é criar um novo domain event, nós vamos chamar o nosso domain event fake, e também criar, claro, o nosso aggregate root, nós vamos dar um new aggregate root fake. E dessa forma nós já podemos aqui passar para o nosso act, que é chamar o método raise event, passando esse domain event que nós criamos aqui. E agora nós vamos fazer o assert, então

**[03:36]** bem simples, né pessoal? Não tem nenhum segredo aqui nesse teste. Então, nós vamos chamar aqui events should be, should, na verdade, have count 1. Então, quando nós dermos o raise de um evento, nós esperamos que a nossa lista de events tenha um evento, porque nós estamos criando aqui um novo aggregate root, sem nenhum evento, nós adicionamos um evento, então nós esperamos que a lista tenha exatamente um evento. E nós podemos copiar aqui esse método inteiro, que vai servir de base para o nosso clear events. Nós vamos alterar aqui o name of do nosso fact para clear events. Agora o nosso raise event, ele faz parte do nosso arrange, nós precisamos adicionar um domain event antes de nós limparmos para verificar se o método funcionou. E aqui no nosso act, agora nós teremos act clear events. E agora o que nós precisamos verificar é se o nosso event, a nossa lista de event está vazia. Então, should be empty.

**[04:53]** E é isso pessoal, não temos mais nada aqui que possamos testar para essa classe. Uma classe bem simples, dois métodos muito simples. Vamos dar um rebuild aqui na solution. Beleza, não tivemos nenhum problema. Aqui nós já podemos ver que os nossos casos de teste foram adicionados, o clear events e o raise events, mas nós vamos executar todos os nossos unit tests também para nós conferirmos se nós não quebramos nada nas classes que nós trabalhamos aí na última aula. E está aqui, todos os nossos testes passaram, tudo está perfeito. E vejo vocês na próxima aula.

---

← [Criação das Interfaces e Classes Abstratas para Domain Events](../m19-domain-events/f336-m19-a02-criacao-das-interfaces-e-classes-abstratas-para.md) · [Gerando o evento de Upload de Video](../m19-domain-events/f336-m19-a04-gerando-o-evento-de-upload-de-video.md) →
