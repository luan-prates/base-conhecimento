---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 5
titulo: "Adicionando a configuração de beans"
duracao: "16:42"
status: transcrita
conteudo_id: 10073
video_id: "9a021b3e-5e37-4db1-b7cf-8466aaf7d2ad"
temas: []
---

# Adicionando a configuração de beans

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Incluindo a biblioteca do rabbitmq ao projeto](../m27-video-domain-events/f330-m27-a04-incluindo-a-biblioteca-do-rabbitmq-ao-projeto.md) · [Qualificando os beans para injeção do spring](../m27-video-domain-events/f330-m27-a06-qualificando-os-beans-para-injecao-do-spring.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar a configuração dos bins do nosso querido RabbitMQ. Na aula passada a gente incluiu a dependência aqui no projeto e agora a gente vai começar a configurar os bins. Então, bora lá. Vamos abrir aqui dentro de search, main, java. A gente tem aqui a parte de configuration, que é a configuração do nosso servidor. E a gente vai começar adicionando uma property nova aqui. Então, ctrl-alt-insert, para ele aparecer esse cara, package-amqp. Beleza. Aí dentro do amqp, ctrl-alt-insert de novo, javaclass, kiwi, properties, properties.

**[00:52]** Legal. Então, quem que a gente vai precisar aqui? Bom, private string exchange. Lembra? Pra ir pra uma fila, a gente precisa mandar pra exchange e através da routing key ele vai pra essa fila. Então, a gente precisa da exchange e também vamos precisar da routing key. Além disso, a gente pode colocar aqui também a string kiwi. No fim das contas a gente não vai usar. Muitas vezes a gente também não vai saber pra qual fila vai. A gente sabe pra qual exchange a gente tem que publicar e pra qual routing key.

**[01:38]** Mas, vamos colocar aqui também. Beleza. Agora, alt-insert, construtor, construtor vazio. Alt-insert, getter e setter para esses três caras. E aí aqui também, alt-insert, toString com esses três carinhas aqui. Vamos trazer o log, private static final logger, logger factory.getLogger, kiwi.properties.class. E por último, implement initializing bin.

**[02:24]** Vamos trazer esse método, afterProperties.set, aqui pra cima inclusive. E aí é basicamente log.debugToString. Vou reforçar aqui, isso aqui galera, isso aqui não é obrigatório. Isso aqui é um gosto meu, uma particularidade minha, que eu gosto de fazer pra que quando a aplicação suba, ele logue as propriedades que estão sendo configuradas aqui. É bom pra troubleshooting, principalmente quando você tem uma aplicação meio grande, com bastante coisa, aí você não precisa mudar, antes era essa aqui a exchange, agora é uma outra, pra qual que tá indo, vamos fazer uma alteração de configuração. Então, eu gosto de deixar assim.

**[03:11]** Beleza. Temos aqui a property. Agora, a gente vai ctrl-alt-insert, a gente vai criar uma nova classe chamada amqp-config. Beleza. Aqui a gente vai colocar as configurações de amqp. Então, arroba configuration, pra dizer pro Spring que esse cara é um bin, que declara outros bins, um bin de configuração. E a gente vai declarar aqui então, public queue-properties, video-created-queue-properties. Então, nome full qualificado aí.

**[03:56]** Esse cara, ele retorna um new queue-properties. E as annotations, a gente vai ter arroba bin e arroba configuration-properties, indo para um caminho de amqp.queues.video-created. Foi de bola. E, bom, novamente, eu fazendo uma configuração de properties, assim, dessa forma, declarando o bin e não colocando o configuration-properties aqui em cima. Por quê? Bom, porque este ainda é o melhor cenário para isso, porque normalmente o microserviço está conectado a mais de uma fila.

**[04:45]** Normalmente são várias, duas, três filas. Claro, nada impede de ser uma, não tem nenhuma regra. Mas, normalmente, um microserviço grande que se conecta a filas está conectado a mais de uma. Então, por isso, para queue é o melhor cenário possível para a gente usar dessa forma, porque ele pode ter duas, inclusive, a gente vai acabar não usando esse properties, mas vamos declarar aqui, pelo aprendizado, vamos declarar duas já. A gente vai declarar duas, que é a do vídeo encoded. Temos, então, duas properties aqui, tá vendo? E a gente reutilizou a mesma classe, senão a gente precisaria criar duas classes diferentes, que não faz sentido, certo? Então, agora, vamos lá no nosso YAML e colocar as configurações que a gente precisa para conectar ao nosso querido RabbitMQ.

**[05:37]** Então, vamos lá. Quem que a gente vai precisar? A MQP, vamos começar assim, a MQP, dois pontos, admin, dois pontos, autocreate. E aí, vamos colocar, por padrão, false. Aí, vamos voltar a uma casa. Queues, dois pontos, videoCreated, dois pontos, as propriedades. Então, exchange, video.events, routingKey, video.created e queue, video.createdQueue.

**[06:34]** Se a gente for lá nas configurações de properties aqui, é queue, routingKey, exchange. Perfeito, agora vou copiar esse cara aqui, vou quebrar uma linha, vou voltar a uma casa e vamos colar. VideoEncoded. Então, exchange, video.events, routingKey, video.encoded, queue, video.encodedQueue. Esses dois primeiros caras são os caras mais importantes, que é o que a gente vai de fato usar. Esse aqui está vindo de gaiato, para a gente usar apenas para a declaração, para a autodeclaração desses caras. Mas esses aqui não precisariam muito na prática. Beleza, então, além disso, o que mais a gente precisa?

**[07:24]** A gente vai precisar vir aqui embaixo agora. Então, a gente tem as configurações aqui do Spring, tem as configurações de DataSource, eu vou colapsar ela. JPA, eu vou colapsar ela. E a gente vai adicionar um novo cara, um novo cara aqui embaixo, que é RabbitMQ, dois pontos. E aqui, a gente vai usar, vai declarar as propriedades de conexão, quais são elas? A primeira, host, dois pontos. A gente vai usar a interpolação aqui, opa, interpolação para amqp.host. Agora, port, a mesma coisa, amqp.port.

**[08:13]** Eu vou usar o Ctrl-D para duplicar essas duas linhas para a gente usar, porque as outras duas serão username. E, por último, password. Perfeito, então, temos esses quatro caras aqui. E agora a gente precisa configurar esses caras lá nos nossos outros properties. Então, vamos configurar no development e vamos configurar também nos demais. Então, vamos lá. Vamos abrir aqui, development. A gente tem as configurações do MySQL, eu vou dar um Enter aqui.

**[08:58]** A gente vai amqp, dois pontos. Host, dois pontos. Localhost, dois pontos. 5, 6, ah não, a porta é em outra propriedade, então port 5, 6, 7, 2. Username, adm under videos. Password, 1, 2, 3, 4, 5, 6. Legal. E aí aqui, a amqp, a gente também tem esse outro cara aqui, que a gente colocou lá em cima. Autocreate, a gente pode sobrescrever aqui. Autocreate, true. Então, para development, o autocreate é true.

**[09:46]** E a gente pode fazer a mesma coisa aqui, copiar esses caras, mas trazer para o production. Aqui no production, vamos colar aqui. A gente vai tirar o admin autocreate, porque o padrão já é falso, tá vendo? No application já é falso, então a gente não precisa dele. E aqui a gente vai colocar as configurações de produção que não são hardcoded. Serão variáveis de ambiente. Então, amqp, underline, rabbit, underline, host. Eu vou copiar esses carinhas aqui, e vou trazer aqui para cá. Então, amqp, underline, rabbit, underline, port.

**[10:32]** Amqp, underline, rabbit, underline, username. E amqp, underline, password. Legal. Perfeito. E aí do test-integration e do test-end-to-end, a gente não precisa configurar agora. Esses são os mais importantes. Não, mentira. Vamos deixar pelo menos o que a gente colocou aqui. Vamos deixar esses caras aqui, só para não dar nenhum tipo de problema de gestão, de interpolação. Então, vamos só apagar esses caras, porque também não precisa deles. E aí, no integration. Beleza.

**[11:19]** O do integration, na verdade, ele vai ser diferente. O do integration é o seguinte. Opa. Do integration. Vamos apagar esse cara. Delete, delete. E aí, o do integration. Delete. Beleza. Do integration, a gente vai fazer o seguinte. A gente vai desabilitar o autoconfigure do Spring, porque a gente não quer que ele configure para o padrão. A gente não quer executar o autoconfigure do Spring. A gente vai configurar e mocar as informações da mão para os nossos testes. Então, o que a gente vai fazer aqui? Spring.auto.configure.2.

**[12:10]** Exclude.2. E aí o caminho aqui para a classe Rabbit. autoconfiguration. Essa aqui. Vamos copiar aqui esse caminho todo, para não ter nenhum typo. E aí, copiar aqui o nome do autoconfiguration class. Excelente. Então, a gente vai dar um exclude nele, porque nos testes a gente não quer usar o autoconfiguração. A gente vai fazer a configuração na mão. E depois, quando a gente for fazer os testes de fato, eu explico novamente isso aqui, para vocês verem a diferença que faz esse cara.

**[12:56]** Então, beleza. E aí aqui no do end-to-end, ele não tem o Spring aqui. A gente pode colocar, porque a gente também vai ter esse cara aqui. Vou colocar aqui para baixo. A gente também vai fazer o exclude aqui no do end-to-end, porque a gente também vai configurar mocado na mão. Beleza. Então, retomando aqui a mqpio.config. Agora eu vou fazer um challenge aqui, que eu vou mostrar para vocês na próxima aula. Então, o que eu queria mostrar? Está vendo que a gente declarou dois bins da mesma classe? A gente declarou dois bins da mesma classe, mas que eles têm nomes diferentes e valores diferentes.

**[13:43]** Têm propriedades diferentes. Mas, como que o Spring sabe qual bin que ele tem que injetar? Então, vou criar aqui uma classe, um exemplozinho. Que é como se fosse um bin, sei lá, um bin que vai se chamar String, que é QueueName. Vamos falar que ele vai exportar um bin. E aí ele precisa de QueueProperties aqui. props.return props.queueName Ao tentar subir o Spring, vamos fazer um teste aqui. Vamos tentar... putz, não tenho nenhum run configurado. Vamos rodar um teste de integração aqui para ver se eu consigo exemplificar esse problema aqui.

**[14:30]** Vou rodar com debug. Muito provavelmente, o contexto do Spring não vai subir. Eu já vou mostrar o erro aqui para vocês. Se eu não me engano, o erro é o do... existe mais de um bin do tipo QueueProperties. Múltiplos bins encontrados quando esperava um só. Perfeito, já quebrou. Vamos ver aqui a mensagem de erro. Unsatisfied dependency exception. Não pôde satisfazer a dependência. Por quê? No unique bin definition found.

**[15:16]** Ou seja, ele não pôde satisfazer a dependência porque teve um bin aqui que ele não encontrou apenas um, ele encontrou dois. E eu estou tentando mostrar aqui estou tentando mostrar aqui a stack trace completa, mas ele não mostrou. Não tem problema. Deixa eu ver se eu consigo executar a aplicação aqui. Os que vão precisar configurar as properties. Se for fácil de executar aqui, melhora ainda. Mas ele vai dar a mesma excepção.

**[16:01]** Unsatisfied dependency exception. Causado por no unique bin exception. Ou seja, o próprio nome já diz. Ele tentou injetar um QueueProperties, mas existiam dois QueueProperties aqui. E aí o Spring não sabe quem ele tem que injetar. E aí ele gera essa excepção. Beleza. Depois a gente resolve isso aqui, porque eu estou sem as variáveis de ambiente aqui. Mas na próxima aula eu vou ensinar para vocês um truque muito maroto de como a gente diz para o Spring qual dos bins a gente precisa injetar. E a gente já vai deixar isso pronto. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Incluindo a biblioteca do rabbitmq ao projeto](../m27-video-domain-events/f330-m27-a04-incluindo-a-biblioteca-do-rabbitmq-ao-projeto.md) · [Qualificando os beans para injeção do spring](../m27-video-domain-events/f330-m27-a06-qualificando-os-beans-para-injecao-do-spring.md) →
