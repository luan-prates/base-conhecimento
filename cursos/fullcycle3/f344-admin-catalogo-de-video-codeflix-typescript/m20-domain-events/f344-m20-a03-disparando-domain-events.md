---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Domain Events"
aula: 3
titulo: "Disparando domain events"
duracao: "16:32"
status: transcrita
conteudo_id: 11976
video_id: "7ce93b7c-6233-4b22-be23-c60ecb11c2b2"
temas: []
---

# Disparando domain events

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Domain Events](f344-m20-domain-events.md)

← [Criando base dos eventos de domínio](../m20-domain-events/f344-m20-a02-criando-base-dos-eventos-de-dominio.md) · [Disparando eventos do agregado de vídeo](../m20-domain-events/f344-m20-a04-disparando-eventos-do-agregado-de-video.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuamos acessando aqui o nosso CodeFix, nosso admin do catálogo. Na última aula, nós criamos ali a base para que a gente possa trabalhar com esses eventos de domínio. Geramos a interface IdleManEvent, que vai sempre exigir que a gente tenha o ID do agregado, a data que ocorreu o evento e qual que é a outra informação que eu não lembro. Deixa eu consultar aqui. Ah, a versão também que eu falei que apesar de a gente não trabalhar, é bom que você já fique ciente ali de que os eventos vão sendo versionados. Também nós criamos dois métodos dentro do AggregateRoot para que a gente possa registrar o evento e disparar. Vai ficar bem claro essa distinção. Então, bora aqui para o VS Code.

**[00:47]** Nós temos esses dois métodos aqui e a gente vai implementar o registro contra o disparo. Vamos começar aqui pelo registro. Eu vou acabar tendo aqui uma coleção desses eventos e poderia ser um array, mas eu quero trabalhar com um set. Ele vai nos dar mais segurança. Vou falar que eu vou ter um set de IdleManEvent e eu inicio ele aqui. Então, toda vez que o agregado iniciar, esse evento está lá, porque se eu tentar aplicar o mesmo evento várias vezes, ele só vai adicionar uma. Então, isso dá segurança para a gente. Então, aqui na hora de fazer o registro, se a gente só está aplicando o evento que eu não estou disparando, eu vou fazer um add nele.

**[01:40]** Ele vai ficar registrado aqui dentro. Se eu fizer um add várias vezes, ele só vai adicionar uma. A gente já falou disso aqui no curso. Então, o meu evento está registrado e esse register handler vai executar um handler e ele é próprio para que a gente possa ouvir o evento dentro do próprio agregado. Isso vai fazer muito sentido lá no vídeo daqui a pouco, quando a gente trabalhar lá com o Established e aqueles uploads. Mas para a gente poder fazer esse disparo aqui, basicamente seria... eu vou acabar tendo alguém que vai emitir o evento.

**[02:36]** Aqui embaixo eu já registrei. Então, o handler vai ser chamado baseado no nome do evento. Está aqui. A gente poderia fazer justamente uma implementação aqui de um objeto e fazer esse controle, mas eu já quero que vocês fiquem expostos à própria implementação de eventos do Node. A gente pode usar a própria base do Node. O Node tem o event emitter, que a gente consegue trabalhar com os eventos. A parte de eventos aqui. Eu consigo criar uma nova instância dele, registrar um handler, fazer um emit, ele já faz todo esse controle. Então, ele implementa aquele padrão mediator, que ele vai coordenar a conversa entre os objetos através dos eventos que vão acontecer.

**[03:26]** Mas eu quero utilizar aqui uma outra lib, que vai ser o event emitter 2. É uma lib muito famosa na comunidade JavaScript, que acaba implementando uma camada em cima do event emitter do Node. Então, não tem problema a gente usar essa lib aqui, mas a gente tem mais poderes. Então, daqui a pouco a gente vai usar ela na camada de aplicação também. Então, ela já fica aqui registrada. A gente vai chegar aqui em cima, ou melhor, colocar embaixo mesmo, event emitter 2. Então, aqui eu vou ter o meu local mediator. Eu estou colocando assim, porque a gente vai ter um outro mediator que vai permitir que os eventos sejam propagados para outros lugares.

**[04:16]** Então, eu vou iniciar a instância desse event emitter 2, a gente coloca assim, para deixar claro que a gente está usando ele. Agora, a gente vai chegar aqui no local mediator, emit, eu vou pegar o ponto constructor, ponto name, e o event. O que está acontecendo aqui? Nós estamos disparando o evento, pegando o nome da própria classe, porque sempre a gente vai ter uma classe sendo passada aqui. Então, se eu tiver um change title, ou melhor, contrário, title change.

**[05:06]** Eu vou ter uma classe, e aqui eu vou pegar o nome dessa própria classe para poder ficar fácil aqui o próprio objeto, beleza. Aí, aqui no register handler, a gente vai pegar esse local mediator, vou falar, quando acontecer o evento em questão, nós vamos disparar o handler. Daqui a nossa implementação básica, depois a gente vai acrescentar mais coisas, porque esses eventos vão precisar de serem disparados para outros lugares, e aí a gente vai ter outras necessidades. Vamos fazer aqui o seguinte agora. Para poder ficar mais fácil o entendimento sobre como isso vai funcionar, vamos criar aqui um teste de unidade do aggregate root.

**[06:15]** Nós vamos ter aqui um stub aggregate, que vai ser do tipo do aggregate root, a gente importa aqui. O id ele vai exigir, a gente não tem construtor nesse caso aqui. Apesar que a gente pode ter aqui, vamos colocar um aggregate id, que vai ser aquele uid. Aí, na hora de colocar aqui as propriedades, eu vou aceitar um name que vai ser uma string, e aqui a gente passa esse name, esse name de propriedade.

**[07:09]** Aí, eu vou passar aqui o aggregate id, vamos colocar... Como é que eu vou passar ele? Eu vou colocar ele como facultade de propriedade, não vou colocar ele como facultativo não. Então, eu passo aqui o id e o name também. Beleza. Então, vamos supor que eu tenha aqui uma operação, colocar um operation, que a gente vai acabar fazendo um name é igual a this name.toUpperCase.

**[07:58]** Aqui não importa o que nós estamos fazendo, mas aí eu quero disparar um evento na nossa regra de negócio. Então, eu vou criar aqui uma classe, que vai ser um StubEvent, que implementa o IdomainEvent. Então, nós vamos ter aqui o aggregate id, que é um uid, a data que ocorreu e a versão. Então, no construtor, eu vou receber o id do agregado, a data que ocorreu, eu posso colocar um newDate, porque eu vou registrar a data que ocorreu esse evento.

**[08:54]** Então, aqui eu posso até colocar 1, porque os dados podem ser públicos. Então, eu posso colocar assim, eu não preciso declarar ali em cima, e o eventVersion pode ser igual a 2, ou melhor, igual a 1. Vou retirar ele daqui. Então, pronto, eu tenho o meu evento. Então, o evento vai ser um objeto comum, que a gente vai chegar aqui, e nós vamos aplicar esse evento. Então, eu gero a instância desse evento, passando o id do agregado, e agora eu quero colocar a informação, porque eu tenho os fatos desse evento, eu tenho que colocar qual é o nome ali daquela operação que aconteceu.

**[09:42]** Eu posso colocar quantos dados eu necessitar. Então, na verdade, vamos colocar 5, vai ser melhor. A gente tem aqui um Disney. Aí, eu tenho esse evento, a gente vai passar o nome para ele. Aqui, eu estou aplicando esse evento. No momento de aplicar, a gente tem que lembrar que eu já estou emitindo. Então, eu posso colocar aqui um onStubEvent, que vai ser do tipo do evento, eu recebi o evento aqui.

**[10:42]** A gente pode colocar aqui... field1, para ter pelo menos alguma operação aqui. O field1 vai ser igual a event.name. Quando acontecer, então, essa operação, esse método vai ser executado, o on vai ser executado automaticamente. Aí, no construtor aqui do meu agregado, a gente vai fazer um register handler do stubEventName, para poder pegar o nome como uma string. E aqui, eu tenho que passar a função, para ela ter o contexto do this, a gente vai chamar o this.onStubEventBind, para passar ela como a função, ela ter o contexto do this, senão a gente vai dar erro na hora que ele for fazer isso aqui.

**[11:48]** Então, isso aqui é o comportamento natural do agregado. Eu já vou registrando para cada evento, eu registro o seu handler local para que ele seja devidamente executado. Então, vamos fazer aqui um teste. DispatchEvents. Então, vamos criar aqui um novo UID, aqui o name, eu posso passar testName. E aí, eu vou fazer essa operação. Depois, eu quero ver se é um name maiúsculo, e aqui não foi, não é? Então, no momento aqui, deu certo.

**[12:36]** Aqui, ele vai falar o quê? Vamos fazer um npm runTest em shared somente. Somente em core shared. A gente está esperando aqui que seja testName, né? Ele vai jogar maiúsculo aqui, a gente está passando ele para o evento, deu certo. Então, olha que legal, pessoal, o que a gente acabou de fazer. Estou criando um handler dentro, ouvindo operações dentro do meu próprio agregado.

**[13:26]** Isso aqui deixa até livre a minha operação, porque eu posso registrar até outros handlers para poder fazer outras regras de negócio, e muitas vezes o que é ruim, você vai colocando métodos aqui, eu chamaria aquele método ali de baixo diretamente, e daqui a pouco você tem vários métodos que vão ser chamados quando aquela operação acontecer, e agora eles estão sendo coordenados através da mediação do local mediator aqui, que faz o disparo. Aqui, no caso, a gente até poderia colocar... O que está faltando aqui? Ele está colocando o toJson, o toJson que eu não implementei, vamos colocar um toJson aqui só para ele não... Se não, depois, quando a gente rodar o tsc, ele vai ficar chiando.

**[14:15]** Além disso, o getEnt também. getEntId vai ser o agregateId, ele não vai chiar mais. A gente até poderia fazer um spy aqui para ver se esse método foi chamado, mas ao ver que ele está fazendo essa chamada aqui, está mais que o suficiente. Está mais que o suficiente mesmo. Para a gente poder fazer um spy, ele já está registrando aqui no construtor, a gente teria que trabalhar com o prototype, a gente já viu como se faz isso, mas a ideia aqui é você ver esse exemplo básico. Aqui, no momento, os eventos de domínio são lidos pelo próprio agregado, para a gente poder ter um exemplo básico.

**[15:07]** Para a gente poder ter essa comunicação entre os métodos e uma interdependência entre eles. O operation não sabe que o onStubEvent vai ser executado após... Ou melhor, após não, antes dele terminar de executar. E o onStubEvent não sabe que o evento está sendo disparado pelo operation event, ele só está interessado no evento. Aconteceu o evento, vai lá, executa. Então, a gente está utilizando... Cadê o... O agregateRoot, pegando o nome do evento, que eu emito com o nome da classe, por isso que eu estou pegando ele como string aqui.

**[15:56]** Aqui eu registrei o handler, quando acontecer o evento, que vai ser uma string, execute aquele handler. Por isso que a gente emite com o nome da classe, para poder bater com o nome do evento, que é a string que foi registrada. Pronto. Agora, com isso aqui feito, nós vamos voltar lá para o vídeo agregate, para a gente poder melhorar a implementação daquele Spublisher. Vai ficar bem bacana. E também você pode criar os eventos para outros agregados também. Eu vou falando disso ao decorrer das aulas também. Então, vamos evoluir nossa saga. É isso aí, e até a próxima.

---

← [Criando base dos eventos de domínio](../m20-domain-events/f344-m20-a02-criando-base-dos-eventos-de-dominio.md) · [Disparando eventos do agregado de vídeo](../m20-domain-events/f344-m20-a04-disparando-eventos-do-agregado-de-video.md) →
