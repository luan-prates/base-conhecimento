---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Orquestração de eventos na camada de aplicação"
aula: 2
titulo: "Criando mediator para administrar os eventos de domínio"
duracao: "13:02"
status: transcrita
conteudo_id: 12153
video_id: "9f230afc-6ea3-4481-bd86-afd81b3f3c11"
temas: []
---

# Criando mediator para administrar os eventos de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Orquestração de eventos na camada de aplicação](f344-m23-orquestracao-de-eventos-na-camada-de.md)

← [Adicionando agregados no unit of work](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a01-adicionando-agregados-no-unit-of-work.md) · [Impedindo duplicação de publicação de eventos](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a03-impedindo-duplicacao-de-publicacao-de-eventos.md) →

## Transcrição

**[00:00]** Salve-das, beleza? Conte-nos, saiba que nós somos o Flixus Team do catálogo. Uma vez agora que o Unit of Your Work tem acesso a todos os agregados que estão fazendo parte da regra de negócios, ele rastreia, ele armazena, a gente conhece todos esses agregados, ali na camada de aplicação, onde estão os nossos use cases, nós temos que ter algum agente, algum serviço que vai pegar esses agregados do Unit of Your Work e vai começar a despachar esses eventos para que os ouvintes sejam notificados. Então, bora aqui para o VSCode, que vai ser um pouco daquela ideia que a gente já fez com o próprio Aggregate Route.

**[00:45]** Nós não temos o nosso mediator local, então, o padrão mediator que coordena a notificação entre os vários objetos, nós vamos ter agora o mediator para poder lidar ali na camada de aplicação. Aí, então, eu vou criar um cara aqui na parte de shared. A gente tem a parte de eventos aqui, ele tem a ver com... Eu vou colocar uma parte de domínio em eventos para ficar fácil de achar. Então, eu vou chamar ele aqui de mediator, ou a gente poderia colocar talvez um domain mediator. Domain event mediator. Então, eu vou ter um export domain event mediator.

**[01:41]** Esse camaradinha vai receber aqui no construtor o event emitter do Node. A gente já usou ele aqui, mas a gente está utilizando o event emitter 2, que é mais eficiente, tem outras possibilidades, mas é construído ali em cima do event emitter do Node. Então, a primeira coisa, eu vou registrar um listener que vai ouvir um evento. O evento vai ser a referência, o nome da própria classe do evento. Então, eu vou receber aqui qual é o evento que eu quero ouvir e o handler que vai ser executado, que eu vou colocar como N, mas vai acabar sendo um método que vai executar quando esse evento acontecer.

**[02:30]** Então, a gente chega aqui com o event emitter on, quando esse evento acontecer, eu vou executar o meu handler. Acredito que isso aqui não seja novidade, porque a gente já fez isso lá no agregado de vídeo. Então, em algum lugar, a gente vai rastrear todos os ouvintes e ligá-los com os eventos, eles já ficam ali preparadinhos, quando acontecer o evento, ele vai ser executado. Agora, eu preciso fazer a publicação dos eventos. Então, eu publico eventos a partir de um agregado. AggregateRoot é do tipo AggregateRoot. Então, nós vamos extrair agora todos os eventos desse agregado.

**[03:17]** Então, eu vou fazer aqui um for para cada evento que eu tiver em Aggregate. E aí, nós não temos lá os eventos aqui. Esses eventos não são um set, dá para passá-los aqui no for. A gente vai interagindo ou não. O que ele... Ah, tá certo. Então, primeira coisa, eu vou pegar aqui qual é o event className, que eu consigo pegar do evento constructor.name, que eu tenho a instância do evento que está armazenada ali na coleção de eventos do AggregateRoot.

**[04:04]** Então, eu peguei o nome dele. Aí, nós vamos chamar o evento emitter, emit, async, porque muito provavelmente esses ouvintes vão executar código que vão ter promessa. Então, aqui vai ter que ter um await. Se eu colocar apenas o emit, vamos supor que o meu método ali execute uma promessa, eu tenha quatro ouvintes para aquele evento ali. Eles vão executar em paralelo. Aqui eu quero que cada ouvinte seja executado de forma sequencial, senão a gente não teria controle sobre o que está sendo executado ali. Então, eu vou emitir o evento pelo próprio nome da classe, passando o objeto do evento para que o ouvinte seja notificado.

**[04:56]** Então, esse nosso publish aqui, ele tem que ter esse async. Beleza. Então, olha só, a princípio não é muita coisa, mas é um pouco complicado de colocar na cabeça o que está acontecendo, de entender o que está acontecendo aqui. Vamos colocar pelo menos uma pastinha de testes para criar aqui um domênio, event.mediator.ts e spec. Esqueci. Spec. Então, tenho aqui o describe.

**[05:43]** Vamos criar os nossos testes de unidade. Aí a gente pode criar aqui um stub aggregate.keyStand de aggregate.root. Ele vai exigir aqui duas coisas, tem que implementar aqui um getEntityId, vamos colocar aqui um id, que vai ser um uid e apenas um name para ter alguma coisa. Então, aqui a gente retorna o thisId e aqui o toJson. Beleza.

**[06:33]** Então, vamos colocar aqui uma variável para o nosso mediator, que vai ser do tipo set. Estou fazendo com beforeEach para cada vez ele criar a instância ali e a gente pode brincar com ela sempre. Então, eu vou ter um mediator que vai ser um nil da classe, mas aí eu tenho que passar o event.emitter para ela. Vamos colocar o event.emitter separado aqui. Então, event.emitter. Importei do lugar errado, tem que ser o event.emitter2.

**[07:19]** Então, passamos para cá. Beleza. Agora, vamos fazer aqui um método que ele precisa registrar handlers. Aí eu chamo o meu mediator, vou fazer um register, eu tenho que ter um evento aqui pelo menos acontecendo. A gente nem precisa criar um método de ação aqui, eu poderia colocar um action que eu recebo um name e aí a gente acaba fazendo um...

**[08:07]** Qual que é o método aqui? ApplyEvent. Aí precisa de ter um evento, vamos criar aqui um evento. Implement. Aí, domain.event. A gente vai precisar... Quais são os dados aqui que eu não lembro de cabeça? São esses aqui, né? Então, esse aqui a gente já passa ali que é o UUID. Aí eu tenho a data que ocorreu, eu posso gerar aqui dentro. E o event.version é igual a 1.

**[09:00]** Então, tem a data, tem a versão do evento. Então, aqui a gente aplica o new stub. Eu tenho que passar o name também. Então, vamos aqui, nameString. Então, aqui eu passo o thisName. Então, agora aqui eu vou registrar o stub event.name E aqui vem o listener. Se eu quero fazer qualquer coisa, que seja um console.log da vida, aqui a gente pode, na verdade, precisa publicar eventos.

**[10:00]** A gente já faz um teste, não precisa ser um teste elaborado. Então, a gente registrou aqui o listener no mediator. Agora, eu vou fazer a geração do agregado, aí eu faço aqui a action test, né? Então, do mediator, eu faço o meu publish passando o meu agregado. Então, isso aqui é uma promessa. Vamos executar. Vou até rodar aqui com esse teste do console. Como que a gente garante que isso aqui está ok? Eu posso colocar aqui que a gente espera, pelo menos, uma acertação. Então, olha só, deu certo.

**[10:51]** Se eu colocar aqui o teste 1, ele vai dar errado. Então, significa que quando ele publicou, o ouvinte, que ele tem que estar registrado antecipadamente, recebe a notificação. E aí, a gente pode trabalhar com algo mais elaborado, como uma classe, como é tudo rendo, fazer outras coisas. A gente vai acabar fazendo dessa forma, mas aqui é só para entender de fato. Então, o agregado pode ter 500 eventos e a gente acaba fazendo a publicação de todos. Então, vai ser esse domain event mediator que nós vamos usar na camada de aplicação para poder propagar os eventos. E nós temos um evento, principalmente, para ser propagado...

**[11:37]** Na verdade, são quantos eventos que a gente tem em vídeo? Camada de domínio, nós temos os dois eventos. Quando o vídeo é criado, a aplicação do encoder não vai precisar dela porque a gente não vai ter o pilote na criação, mas esse evento aqui vai ser o principal que vai acabar notificando lá a outra aplicação que nós temos um novo pilote que aconteceu. Mas isso aqui já deixa muito claro. Então, posso registrar vários ouvintes para o mesmo evento, para outros eventos e tudo mais. E aí, a gente vai executando o que quiser. Então, aqui é o que é importante, aqui não está como promessa, mas se eu tivesse, por exemplo, vários eventos sendo registrados, daria até para a gente poder brincar para ver se eles executam sequencialmente, mas eu preciso que esse aqui execute e depois esse aqui execute, porque a gente está executando várias coisas ao mesmo tempo no decorrer da regra de negócio e não pede totalmente o controle sobre o que está acontecendo.

**[12:50]** Vou até deixar com o async para passar aqui o teste com a promessa. Show de bola, pessoal. Então, vamos continuando aqui a nossa saga. É isso aí e até a próxima.

---

← [Adicionando agregados no unit of work](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a01-adicionando-agregados-no-unit-of-work.md) · [Impedindo duplicação de publicação de eventos](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a03-impedindo-duplicacao-de-publicacao-de-eventos.md) →
