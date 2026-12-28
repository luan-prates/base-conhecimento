---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Base conceitual"
aula: 5
titulo: "Event sourcing"
duracao: "08:03"
status: transcrita
conteudo_id: 10063
video_id: "abfb5c8e-5f57-4329-8e0b-5d2c7f90d882"
temas: []
---

# Event sourcing

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Base conceitual](f325-m01-base-conceitual.md)

← [Event Carried State Transfer](../m01-base-conceitual/f325-m01-a04-event-carried-state-transfer.md) · [Event colaboration](../m01-base-conceitual/f325-m01-a06-event-colaboration.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre Event Carried State Transfer, nós também falamos sobre Event Notification e agora a gente vai falar sobre um assunto que ele é bem visado inclusive na nossa área que é sobre Event Sourcing. Vamos lá, vamos falar sobre Event Sourcing. Provavelmente, se você já ouviu falar sobre Event Sourcing, provavelmente junto com essa palavra, às vezes a gente fala sobre CQRS, Command Query Responsibility Segregation e normalmente isso é utilizado em conjunto com Event Sourcing, mas afinal de contas, o que é Event Sourcing, galera? Event Sourcing é a forma de você conseguir capturar os eventos que acontecem em um determinado sistema e você colocar, armazenar esses eventos em um banco de dados e normalmente esse banco de dados, ele pode ser um Time Series Database, ou seja, um banco de dados focado em uma linha do tempo. E o porquê que isso pra gente é extremamente importante? Porque você consegue, ao longo do tempo, pegar tudo o que aconteceu dentro de um determinado sistema e isso nos ajuda muito. Por que eu estou dizendo isso?

**[01:45]** Vamos pensar o seguinte, quando você tem uma conta bancária, por exemplo, você tem o seu saldo, como que você sabe o seu saldo? Bom, o saldo não foi alterado simplesmente por ser alterado, o seu saldo, no final das contas, é a soma desde quando você abriu essa conta, de todos os seus depósitos menos todos os seus débitos, ali você vai ter o seu saldo. E o que acontece? Para eu ter toda essa informação, eu tenho que ter o registro de todas as transações que aconteceram. Agora, uma coisa interessante, se a gente perder alguma dessas transações, eu nunca mais vou conseguir recuperar o seu saldo de uma forma correta, legal? Então, você trabalhando com event sourcing, o que você vai ter no final das contas é ter todo o histórico de tudo que aconteceu dentro de um sistema e eventualmente você consegue dar um replay disso aí e reprocessar essas informações. E isso eu já vi acontecer diversas vezes. Existem, aqui inclusive, na Full Cycle a gente já fez isso, existem sistemas que a gente resolveu mudar uma determinada regra de negócio, mas para fazer isso funcionar eu teria que pegar todos os eventos de tudo que aconteceu e dar um replay. Já aconteceu de coisas assim, de a gente ficar dias fazendo replay, ou seja, é mandando todas aquelas

**[03:26]** requisições do zero para daí a gente ter um determinado resultado que a gente estava esperando, mas nós pudemos fazer isso. Por quê? Porque nós tínhamos um banco de dados com todos os nossos eventos. Então, isso aí para a gente é uma das coisas extremamente importantes. E o mais interessante disso é que, além de você ter essas informações, você consegue fornecer essas informações para uma eventual auditoria. Tem empresas que isso aí não é opcional, você tem que ter essas coisas guardadas. Se eu não me engano, existe um banco de dados que chama Datomic e esse banco de dados é utilizado pelo Newbank. E a grande sacada desse banco de dados é que não existe delete, update determinado nos registros. Se você for alterar um dado, ele cria um novo registro e faz alteração do nome, mas você tem a versão anterior, ou seja, ele mantém a versão de tudo que aconteceu dentro do banco de dados. Então, você acaba já tendo, no final das contas, uma auditoria, você acaba fazendo event sourcing automaticamente, vamos dizer assim. Uma coisa interessante também é que, vamos imaginar que você trabalha com um sistema, por exemplo, de stream de dados, com Apache Kafka da vida. Normalmente, quando você trabalha com esses sistemas de stream, todos os eventos que você publica, eles vão ficar dentro de um tópico. E você consegue colocar um período de retenção nesse tópico, para que todas as

**[05:12]** informações que você vá publicando, elas fiquem guardadas. E, eventualmente, quando você precisar, você pode navegar sobre aquelas informações, mesmo se você já leu ou já processou alguma vez. Então, sim, existe uma forma bacana que dá para você fazer, sei lá, com Apache Kafka, para trabalhar com event sourcing. Normalmente, o que é muito comum, somente para já te adiantar, é que existem dados que são muito antigos, mas você ainda vai manter. Então, você acaba separando o tipo de storage para esses tipos de dados. Por exemplo, você pode pegar dados que têm acima de um ano, que são poucos acessados, e você deixa armazenado num tipo de storage, sei lá, no S3, que é mais barato. E os dados quentes, você deixa mais novo. Vou dar um exemplo para você, que tem uma coisa que é muito interessante, que é um projeto chamado de Bookkeeper. É da Apache, chama Apache Bookkeeper, e eles criam algo que a gente chama de books. Esses books, no final das contas, são uma carteira de dados que você coloca as informações lá dentro, e você, uma vez que ela fecha, ela é imutável ali. E daí, você vai guardando, e você pode até deixar, por exemplo, sendo armazenado num S3 da vida. Você pode deixar armazenado, utilizando outros formatos de dados, num disco físico mesmo, e você utiliza outros formatos de bancos de dados. Mas, o mais interessante

**[07:00]** de tudo isso, é você saber que existem ferramentas que elas conseguem trabalhar dessa forma. O Bookkeeper, por exemplo, ele é utilizado pelo Apache Pulsar. O Apache Pulsar é um concorrente do Apache Kafka, e ele trabalha exatamente nessa parada. Você consegue ter retenção infinita, quando você está lendo os dados mais recentes, você lê de um cache. Se o dado é um pouquinho mais velho, você lê dos books que estão disponíveis, e se o dado é muito antigo, se é cold data, esse cara já está lá no Glacier, por exemplo, da AWS. Você tem que esperar alguns minutos para você conseguir recuperar, por exemplo. Mas, o mais importante de tudo, é entender que eventos acontecem no sistema, você pode armazenar todos esses eventos, e no final do dia, você pode fazer o replay. Obviamente que, falando, pode parecer muito simples, a ideia é simples, mas a execução, ela pode ser extremamente complexa.

**[07:58]** Beleza? Um grande abraço para você, e até o nosso próximo vídeo. Legendas pela comunidade Amara.org

---

← [Event Carried State Transfer](../m01-base-conceitual/f325-m01-a04-event-carried-state-transfer.md) · [Event colaboration](../m01-base-conceitual/f325-m01-a06-event-colaboration.md) →
