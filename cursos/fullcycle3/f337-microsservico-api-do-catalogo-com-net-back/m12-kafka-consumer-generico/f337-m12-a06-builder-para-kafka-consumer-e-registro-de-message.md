---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Kafka Consumer Genérico"
aula: 6
titulo: "Builder para Kafka Consumer e registro de Message Handlers Parte 1"
duracao: "08:58"
status: transcrita
conteudo_id: 12252
video_id: "a0844866-f30e-49f8-a28f-76757abe26e6"
temas: []
---

# Builder para Kafka Consumer e registro de Message Handlers Parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Kafka Consumer Genérico](f337-m12-kafka-consumer-generico.md)

← [Dividindo CategoryMessageHandler de acordo com as responsabilidades](../m12-kafka-consumer-generico/f337-m12-a05-dividindo-categorymessagehandler-de-acordo-com-as.md) · [Builder para Kafka Consumer e registro de Message Handlers Parte 2](../m12-kafka-consumer-generico/f337-m12-a07-builder-para-kafka-consumer-e-registro-de-message.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E, bom, agora nós já temos o nosso Kafka Consumer refatorado, já é um consumer genérico. Nós temos os nossos message renders divididos, já de acordo com suas responsabilidades. Nós já testamos, então, tudo está funcionando corretamente. Porém, tem uma coisa ainda que não está legal, que é o nosso Service Registration Extension. Agora nós temos uma complexidade muito grande para nós configurarmos o nosso Kafka Consumer. Nós precisamos instanciá-lo manualmente, de forma explícita, para isso, nós precisamos obter todas as dependências antes, enviar essas dependências aqui para o nosso consumer através do construtor, e, em seguida, nós precisamos fazer a adição dos message renders com as respectivas condições para que eles sejam criados e invocados.

**[00:48]** Bom, nós temos uma complexidade aqui para a criação de um objeto. E, quando nós pensamos em complexidade para a instanciação, em complexidade para a criação de instâncias, nós logo pensamos em design patterns criacionais. Então, se nós quisermos aqui estruturar melhor a criação desse Kafka Consumer, nós podemos utilizar um design pattern criacional. Temos ali, por exemplo, o Factory Method, temos o Abstracted Factory, temos o Singleton, temos o Prototype e temos também o Builder. E o Builder, eu acho que é o que faz mais sentido para o nosso cenário. Então, caso você já conheça o Builder, com certeza vai ser tranquilo para você seguir esse passo a passo que nós faremos aqui para criar esse Builder para o Kafka Consumer. Caso contrário, vai ser uma oportunidade para você aprender e nós já vamos ver isso logo na prática, sem muita teoria.

**[01:39]** Vamos ver como ele funciona para que você entenda a ideia. Podem parecer muitos passos, pode parecer complexo, mas eu recomendo que você revise essas aulas, que você assista mais de uma vez caso você não entenda, porque é algo que nós utilizamos no nosso dia a dia e pode nos ajudar bastante. Eu já vi sendo utilizado em muitos projetos, já precisei implementar algumas vezes. Então, eu acho que vale muito a pena nós entendermos como funciona esse design, esse padrão de design criacional. Bom, antes de nós começarmos de fato a criar esse Builder, vamos pensar primeiro em como nós utilizaríamos o Builder. Então, vamos imaginar que nós já temos o Builder criado, que a lógica para a criação já está ali. Como nós gostaríamos que esse Builder fosse chamado?

**[02:24]** Como nós gostaríamos de interagir com ele? Vamos pensar no seguinte, então. Vamos ignorar essa parte aqui por enquanto e vamos fazer da seguinte forma. Nós teremos aqui os nossos services, claro, tudo começa a partir dos nossos services. Afinal de contas, nós precisamos configurar o Service Provider. Nós teremos aqui, eu pensei em nós termos um método de extensão chamado Add Kafka Consumer, passando aqui o tipo genérico, categoria Payload Model, que é o tipo de mensagem que nós iremos consumir nesse Kafka Consumer. Esse daqui seria o método inicial, que seria um método de extensão, onde de fato o nosso Builder seria instanciado, o Builder seria criado, ele seria também adicionado no nosso Service Provider para que quando o Service Provider tentasse subir no nosso Hosted Service, ele já tivesse ali o Builder em mãos e ele já conseguisse chamar o método Build.

**[03:23]** Nós vamos ver na prática como isso funciona. Então, beleza. Temos aqui o primeiro método adicionado. Nós precisamos, para nós criarmos o nosso Kafka Consumer, das configurações para conexão com o Kafka e do nome do tópico, por exemplo, para que a gente consiga ouvir ou receber as mensagens desse tópico específico. Então, nós podemos ter aqui um método chamado Configure. Configure, ele de fato já viria do nosso Builder. Nós teremos aqui Configure. E aqui nós podemos passar, eu pensei para nós termos aqui uma abordagem mais genérica, nós poderíamos passar a seção da configuração onde nós temos essas configurações desse consumidor. Então, nós podemos fazer da seguinte forma.

**[04:08]** Nós vamos receber aqui como parâmetro no Edge Consumers agora uma instância de iConfiguration. Vamos receber aqui um iConfiguration. Nós já podemos, inclusive, navegar aqui até o nosso projeto de API, até Program, e enviar aqui Builder.Configuration. Beleza, aqui no nosso Configure nós teríamos Configuration.GetSection e nós poderíamos passar aqui Kafka Configuration. Que é a chave da nossa configuração lá no nosso App Settings que é justamente esse cara que nós estamos aqui dando Binding. Então, nós iríamos passar Category.Consumer. Vamos só conferir se é isso mesmo. Deixa eu verificar aqui. Mas eu imagino que é isso mesmo.

**[04:53]** App Settings, nós temos aqui Category.Consumer. Perfeito. Então, as configurações elas estão presentes nessa seção. Mas para simplificar nós podemos fazer algo ainda mais simples. Vamos primeiro criar uma constante aqui. Será uma constante privada do tipo String e nós chamaremos de Kafka.Configuration.Section. Beleza. Esse cara aqui será o Kafka.Configuration e nós teremos aqui uma outra constante chamada, deixa eu só ajustar, Category.Consumer.Configuration.Section onde nós iremos passar a chave para a configuração do nosso Category.Consumer.

**[05:39]** Beleza. Dessa forma nós já podemos substituir esse cara aqui dentro. E aqui nós podemos fazer o seguinte, nós podemos obter aqui um Kafka.Configuration Kafka.Configuration que vai ser Configuration.GetSection e nós vamos passar aqui o nosso Kafka.Configuration.Section. Beleza. Dessa forma nós podemos aqui, então, utilizar esse Kafka.Configuration que nós obtivemos e obter de dentro dessa seção a seção Category.Consumer.Configuration.Section. Perfeito. Já temos aqui, então, a obteção da nossa configuração. Em seguida, uma vez que nós tenhamos configurado já o nosso consumidor para que ele se conecte ao Kafka nós precisamos especificar o Service Renders.

**[06:28]** Então, nós vamos aqui ter um método que eu vou chamar o If e o tipo do Service, do Message Render, melhor dizendo. Message Render. Então, teremos aqui o It Save Category Message Render. Esse aqui é o primeiro Render que nós iremos registrar. Mas, para que esse Render seja chamado é preciso que uma condição seja atendida. Então, nós podemos, em seguida, ter um método aqui, que será o método WAN ponto WAN e aqui, de fato, nós vamos especificar essa condição que nós colocamos aqui embaixo. Então, vamos, inclusive, replicar aqui. Perfeito. Temos aqui, agora, a estrutura básica do nosso Builder. Se nós lermos o que nós acabamos de codificar, nós temos adicione o Kafka Consumer para consumir as mensagens do tipo Category Payload Model.

**[07:19]** Configure a partir da configuração que está na seção Category Consumer Configuration Section. Utilize esse Message Render, Save Category Message Render quando a operação no payload da mensagem for Create, Read or Update. Beleza. Temos aqui, já, o nosso primeiro Message Render adicionado. Porém, nós precisamos adicionar mais Message Renders. Para o caso de categoria, temos somente mais um. Como nós poderíamos fazer isso? Poderíamos ter aqui, agora, uma propriedade chamada End. Certo? Só para que fique mais fluente a linguagem, a forma como nós estamos codificando. E aqui nós poderíamos repetir essa mesma lógica. With e esse Message Render aqui.

**[08:08]** E a condição. When Message, Message Payload Operation is Delete. E é isso. Eu havia pensado na forma de utilização desse Builder exatamente desse jeito. Nós temos o configure primeiro, nós temos depois o With, Message Render. Quando determinada condição for verdadeira. E com outro Message Render, quando essa outra condição for verdadeira. E assim por diante. Nós podemos, aqui, encadear quantos Message Renders, com quantas condições forem necessárias para que o nosso consumidor funcione. E dessa forma, nós temos a estrutura básica do nosso Builder. Porém, agora, nós precisamos pensar como nós iremos implementar isso. Como nós iremos fazer com que isso funcione.

**[08:54]** E nós faremos isso na nossa próxima aula. Então, eu espero que vocês estejam gostando. E nós nos vemos lá.

---

← [Dividindo CategoryMessageHandler de acordo com as responsabilidades](../m12-kafka-consumer-generico/f337-m12-a05-dividindo-categorymessagehandler-de-acordo-com-as.md) · [Builder para Kafka Consumer e registro de Message Handlers Parte 2](../m12-kafka-consumer-generico/f337-m12-a07-builder-para-kafka-consumer-e-registro-de-message.md) →
