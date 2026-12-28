---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "CQS e CQRS"
aula: 7
titulo: "Segregação de banco de dados"
duracao: "08:32"
status: transcrita
conteudo_id: 17851
video_id: "96ab0ce8-680e-4e3d-956b-c3cfd5758af5"
temas: []
---

# Segregação de banco de dados

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [CQS e CQRS](f420-m05-cqs-e-cqrs.md)

← [Revisando os demais use cases](../m05-cqs-e-cqrs/f420-m05-a06-revisando-os-demais-use-cases.md) · [Emitindo os eventos de domínio](../m05-cqs-e-cqrs/f420-m05-a08-emitindo-os-eventos-de-dominio.md) →

## Transcrição

**[00:00]** Pessoal, nós iremos agora falar sobre segregação de bancos de dados. Bom, eu já disse para vocês que não é uma necessidade, não é porque você está adotando CQRS que você tem que segregar os bancos de dados, porém, acaba se tornando algo natural para as aplicações que justificam a adoção de CQRS, porque geralmente são aplicações complexas, são aplicações que demandam muitos recursos, principalmente do lado da escrita. Então, ter um banco de dados... exclusivamente para essas operações de leitura otimizadas, desnormalizado, é muito benéfico para essas aplicações, porque elas precisam de uma baixa latência, de um alto throughput e assim por diante. Então é comum que você vá trabalhar com dois bancos de dados ao utilizar CQRS.

**[00:46]** Bom, eu mostrei para vocês esse diagrama aqui na aula de introdução, onde nós falamos sobre o fluxo, onde nós falamos sobre a arquitetura em um nível mais alto. Mas nós vamos relembrar aqui, é muito importante, tá? Então nós temos aqui o usuário que ele faz qualquer alteração através da UI, ele envia um comando aqui, ele está chamando também de mensagem, no nosso caso nós estamos trabalhando com esses comandos de forma assíncrona, então não necessariamente é uma mensagem que vai ser enviada de forma assíncrona, tá? Esse comando ele chega aqui no lado da escrita, no command side ou right side, esse comando ele chega ali no nosso domínio, E dentro do domínio nós vamos fazer alguma alteração. Então o estado do nosso domínio será alterado.

**[01:32]** E quando isso acontece, as informações claras são persistidas aqui nesse banco de escrita normal, mas o domínio também emite um evento. Ele emite um evento de domínio para que nós possamos enviar uma mensagem. Para sincronizar o banco de dados de leitura. Então agora é importante notar que qualquer alteração que acontece aqui no nosso domínio precisa ser notificada. Antes nós não precisávamos notificar tudo, porque nós tínhamos um único banco de dados, a persistência já acontecia de forma natural, porém, agora tudo que é alterado aqui no domínio precisa ser notificado para ser capturado por um event handler que vai então... emitir uma mensagem ou então um evento de integração.

**[02:19]** Esse evento de integração vai ser capturado por um consumidor que vai fazer a persistência dessas informações no banco de dados de leitura, que geralmente vai ser um banco de dados desnormalizado, um banco de dados NoSQL ou qualquer outro mecanismo que você escolher. Então, esse daqui é o fluxo, por isso que eu foquei bastante nos eventos de domínio, porque nós vamos precisar deles aqui. E bom, então nós vamos precisar de fazer algumas alterações na nossa aplicação, tá? Na parte agora, na camada de domínio, nós teremos alguns eventos adicionais, nós já tínhamos alguns eventos, porém nós vamos precisar adicionar alguns. Então nós temos aqui o evento de reservation created, reserva criada, que nós já tínhamos, nós vamos precisar adicionar mais informações a esse evento.

**[03:07]** Nós já tínhamos também o de reserva cancelada, Também vamos precisar fazer algum ajustezinho aqui. Agora, todos os demais eventos não existiam, E nós vamos precisar adicioná-los. Então, Para cada alteração de status aqui da reserva, Nós teremos um novo evento. E aí você pode se perguntar, Bom, será que eu não posso criar um evento, uma classe aqui mais genérica? Pode, Você poderia criar, por exemplo, Reservation Status Changed, Como nós temos aqui do lado direito. Porém, geralmente nós temos no nosso domínio eventos que eles têm... Que eles têm um significado mais específico de negócio, Que eles são mais específicos. Então é comum que a gente tenha eventos desse tipo aqui, Mas vai da sua aplicação aí, vai do que o time adota. Então teremos esses eventos adicionais e teremos também eventos Relacionados à atualização da disponibilidade dos quartos.

**[03:57]** Antes nós não tínhamos esses eventos, Agora precisamos também emití-los para que eles sejam Atualizados no banco de dados de leitura. Esses eventos de domínio são mapeados para eventos de integração, Então nós vamos ter event renders para cada um desses domain events e eles Vão simplesmente criar um evento de integração que Vai ser publicado em um event bus, Então nós temos ali um event bus que abstrai essa lógica de emissão de eventos, De eventos de integração e depois... Esse evento será capturado pelo nosso consumidor. É claro que no meio nós teremos um sistema de mensageria, Nós podemos trabalhar com o RabbitMQ, com o Kafka, mas aqui no nosso exemplo, Para nós trabalharmos de uma forma mais simples, Mais didática, nós vamos utilizar o próprio banco de dados, O próprio Postgres, ele mesmo vai persistir, Vai manter ali os nossos eventos, E para isso nós estamos utilizando aquela abstração de EventBus que eu já mencionei com vocês.

**[04:57]** Que eu já mencionei para vocês, melhor dizendo. Então, nós vamos ter esse mapeamento. Eu quis simplificar aqui do lado dos eventos de integração. Então, No lado dos eventos de integração, eu criei eventos mais genéricos. Mas também é interessante criar eventos mais específicos, mais especializados, Para que quem está se inscrevendo, para quem deseja consumir aqueles eventos, Consiga consumir especificamente os eventos que ele precisa. Então, às vezes alguém vai precisar ou tem um consumidor Ali que precisa somente dos eventos de reserva paga. Bom, ele precisa, nesse caso, Se inscrever em todos os eventos de Reservation Status Changed E ignorar todos os que não forem de reserva paga. Então, ele precisa lá de acessar, às vezes, Um campo daquele evento para identificar isso. Então, Por isso que é interessante, às vezes, Ter um pouco de mais granularidade nesses eventos.

**[05:51]** Mas aqui nós estamos simplificando. E aqui para a parte de... Disponibilidade de quartos, nós teremos o evento de Eventory Changed. Beleza? Então, essa daqui vai ser a estrutura dos nossos eventos. E com isso nós temos alguns problemas. Nós resolvemos o problema de uma alta demanda de recursos para leitura, de latência, porém isso introduz problemas. Agora nós vamos ter uma consistência eventual. Então, nós podemos ter o cenário em que nós... atualizamos alguma informação no nosso sistema, porém ela ainda não está disponível para leitura. Quando nós vamos acessar aquela informação, ela ainda está com as informações antigas. Isso porque o banco de dados de leitura é eventualmente consistente.

**[06:39]** Pode ser que a gente tenha esse problema, um delayzinho aí para que as informações se tornem de fato consistentes. Nós temos que lidar agora com perda de eventos, lembrando que... E aqui já entram duas coisas, principalmente, temos a parte de mensageirinha, então nós precisamos lembrar daquela semântica de entrega de eventos de cada sistema, vai depender muito do que nós estamos utilizando ali como broker, então precisamos lidar com isso. Precisamos lidar também com o fato de, às vezes, eu comitar uma transação no banco de dados para um determinado comando, porém... a aplicação cai, acontece algum problema e eu não consigo publicar o evento. Então eu tenho aí também um cenário de perda de eventos.

**[07:25]** Eu tenho que lidar agora com ordenação de mensagens, então as mensagens podem chegar fora de ordem, e às vezes o meu sistema não suporta isso, pode ser um problema essa ordenação de mensagens, porque se eu atualizo uma informação duas vezes em sequência, porém... essa ordem é diferente, ela chega diferente no meu consumidor, eu vou ter ali o meu banco de dados de leitura inconsistente, certo? Eu preciso lidar agora com mensagens duplicadas, então pode acontecer de ter duplicidade nessas mensagens, e é por isso que eu tenho que criar consumidores idempotentes. Agora eu tenho mais dificuldade também para fazer o debugging, eu tenho que trabalhar mais a parte de observabilidade, de tracing, de logs, de métricas e assim por diante.

**[08:13]** Então tem mais componentes de infraestrutura e tudo isso nos leva a uma maior complexidade operacional. Então, segregar o banco de dados é algo interessante, porém não vem de graça. Nós temos que arcar agora com todos esses novos problemas que eles precisam ser resolvidos, eles não podem ser negligenciados.

---

← [Revisando os demais use cases](../m05-cqs-e-cqrs/f420-m05-a06-revisando-os-demais-use-cases.md) · [Emitindo os eventos de domínio](../m05-cqs-e-cqrs/f420-m05-a08-emitindo-os-eventos-de-dominio.md) →
