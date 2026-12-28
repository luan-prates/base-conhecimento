---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 8
titulo: "Criando modulo Nest personalizado para RabbitMQ"
duracao: "16:49"
status: transcrita
conteudo_id: 12181
video_id: "ec6013a4-b589-4b8b-b20d-27daf68b5c55"
temas: []
---

# Criando modulo Nest personalizado para RabbitMQ

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Disparando eventos de integração](../m26-rabbitmq/f344-m26-a07-disparando-eventos-de-integracao.md) · [Publicando eventos de upload dos videos no RabbitMQ](../m26-rabbitmq/f344-m26-a09-publicando-eventos-de-upload-dos-videos-no.md) →

## Transcrição

**[00:00]** Salve, Beth. Beleza? Continuamos aqui no nosso Codeflex, nosso admin do catálogo. Agora, para a gente poder brincar com a publicação dos eventos de integração, nós temos que registrar bem aquele módulo do ReptMQ na aplicação do Nest. Nós fizemos aquele registro há algumas aulas para trás, aquele registro básico ali, sem config service nem nada. Então, nessa aula, nós vamos registrar esse módulo de uma maneira mais organizada. Nós vamos criar um módulo para ele. E vai ser interessante, porque vai ter uma especificação que nós vamos colocar nesse módulo, que vai até te esclarecer como funciona por debaixo dos panos a criação desses módulos personalizados, que, normalmente, você faz aquele for-root, for-feature, você acaba instalando uma biblioteca e vê esse funcionamento e não entende por que você coloca um for-root lá na raiz e coloca um for-feature nos seus módulos filhos.

**[01:00]** Então, bora aqui para o VSCode, o que a gente vai acabar fazendo? Eu vou criar um módulo aqui com o Nest, então, eu vou chamar de ReptMQ. O que eu tenho que tomar cuidado é para que esse módulo não tenha o mesmo nome do módulo da Lib. Tem que tomar muito cuidado, porque, senão, o import pode ficar todo zoado. Então, tem esse ReptMQFake que eu vou acabar deixando ele. Eu vou deixar ele em... Então, eu movo aqui a pastinha do ReptMQ para dentro aqui, e aí nós vamos ter o ReptMQModule. Beleza.

**[01:51]** Então, aqui agora, no AppModule, eu não tenho mais... Não vou colocar, senão eu vou ter duas conexões e dá para fazer. Eu vou retirar aqui. Vou deixar somente o ReptMQ dessa forma, com o MQ minúsculo. E agora, eu preciso importar aqui o ReptMQ do GoLevelUp. Então, vai ser ReptMQ. O bom é que ele tem o MQ maiúsculo. Então, aqui, pronto. Aí vai ser um forRootAsync, aí eu passo o ReptMQ. E aqui vai ter o UseFactory, em que nós vamos receber o configService para pegar lá da variável de ambiente que nós já temos a URI correspondente.

**[02:51]** Então, aqui vem a URI da variável de ambiente. Só que a gente colocou de forma diferente, né? ReptMQ URI. Beleza. Colocamos aqui. O que ele está exigindo? Ah, tá. Porque eu vou colocar aqui com uma String. Para ele não nos exoclinar. Agora vem o configService, que eu tenho que fazer a delimitação também. Então, vamos fazer o seguinte aqui.

**[03:41]** Nós vamos ter essa parte, vou copiar aqui do Google, que a gente já tinha criado. Então, aqui vai ser ReptMQ Esquema. Aí temos a variável ReptMQ URI. Simples, apenas uma String padrão. Seja bola. Aí agora vem o JOI. Aqui, ReptMQ. E aqui também, ReptMQ. Então, na verdade, vai ser um JOI.

**[04:36]** Uma String required. Então, eu tiro aqui e passo agora aqui para baixo. Pronto. Então, já estamos validados com essa informação aqui, o que está faltando o Inject do configService, que é global. Beleza. Registramos. Então, o forRoot está indo aqui dentro do nosso próprio módulo. O que basicamente o cara vai fazer fora outras configurações, puxar decorators? Ele vai criar lá a conexão com a mkConnection. Melhor, ele vai criar a instância do mkConnection com a conexão com o ReptMQ.

**[05:23]** Esse mkConnection acaba sendo global. Ele é acessível em qualquer lugar. Mas a gente tem que registrar o MessageBroker. Então, vamos colocar assim, Providers. Nós queremos prover aqui a interface do iMessage. Vamos pegar MessageBroker interface. O mesmo nome está aqui. Então, quero prover esse cara. Usando uma Factory, a gente vai ter aqui o mkConnection, que é do tipo mkConnection. No final das contas, vai acabar sendo a instância do ReptMQ MessageBroker passando o mkConnection.

**[06:16]** Então, a gente recebe, injecta aqui a nossa conexão. Poderia até, se eu quisesse, fazer igual ao repositório. Poderia ter o que o inMemory. Aí, eu poderia usar um existente aqui registrado sobre o ReptMQ MessageBroker. O ReptMQ MessageBroker registraria ele de forma separada e usaria o existente. Então, a gente já viu isso aqui no curso também. Mas aí que está a questão. Aqui, eu coloco um export. Eu vou exportar esse serviço que eu tenho aqui.

**[07:04]** Mas, ao declará-lo dessa forma, isso aqui não vai ser acessível nos outros módulos, a não ser que a gente coloque isso aqui como global. E aí, eu tenho que tomar cuidado com isso também, porque o global do Nest faz com que tudo seja global e nem tudo precisa ser global. Esse serviço de publicação até o momento aqui, o serviço do MessageBroker, vai ser usado apenas lá no módulo de vídeo. Não tem um outro lugar para usar esse cara no momento. Então, não precisaria ser global. Mas aí que está a questão. Como que eu faço para poder só permitir que o módulo de vídeos utilize esse serviço e as outras partes da nossa aplicação, não?

**[07:52]** Eu poderia ficar colocando, importar o módulo diretamente aqui? Poderia, né? Mas aí eu já estou colocando. O registro for root, vai acabar duplicando tudo isso aqui. Porque se eu colocar no módulo raiz, colocar dentro do vídeo, ele vai acabar gerando duas conexões. É por isso que existe esse for root e for feature, para que a gente possa ter uma configuração ali de algumas coisas que precisam ser globais daquele módulo e coisas que precisam ser locais. Então, olha que legal que a gente vai acabar fazendo aqui.

**[08:39]** Nós vamos criar essa própria configuração para o nosso módulo. E vai ficar dessa forma... Eu vou deixar isso aqui comentado. Então, esse módulo aqui não vai ter o decorator module. Ele não é obrigatório. Tem gente que começa a mexer com Nest, acha que você é obrigado. Não. Então, eu vou criar aqui um método for root. São métodos estáticos, e outro for feature. For feature. Então, esses dois carinhas, eles acabam retornando aqui para a gente o mesmo tipo, que é um dynamic module.

**[09:27]** Aqui retorna um dynamic module, e aqui retorna um dynamic module também. Que aí fica seguro o que a gente tem que acabar retornando. Então, eu vou pegar esse trecho aqui. É só os importes. Então, eu vou retornar... essa parte. Aí, uma diferença em relação a esse objeto, que ele é parecido com o que é passado para o módulo, mas eu preciso colocar aqui qual é a referência da própria classe. Então, esse nome aqui é igual a esse. Não confundir com a lib que a gente está colocando aqui. Então, estou passando a lib toda bonitinha ali, com as suas devidas configurações.

**[10:19]** Aí, isso aqui que eu estou passando aqui, é o mesmo que eu estou passando aqui. Aí, isso aqui que a gente está fazendo, aqui eu vou colocar que ele é global, exatamente porque eu estou importando ele para que a conexão do AMQP Connection seja acessível em qualquer lugar. E aqui eu coloco o exportes passando a própria lib para que ela seja... para que os serviços dela sejam acessíveis. Então, isso aqui é muito importante. Se eu não passar... o que ela tem de serviços ali que vai ser registrado global porque eu estou fazendo o for-route, não vai ser acessível.

**[11:06]** Então, beleza, aqui fechou. Agora, o for-feature, nós vamos pegar a parte dos providers. Então, eu pego até aqui. Então, eu vou retornar um objeto com aqui o nome do próprio módulo e as configurações de providers. Show de bola. Agora, na hora de fazer o import aqui, vai ser for-route e dentro do VideosMod, o que é um import, e dentro do VideosMod, que é onde nós vamos trabalhar com aquele ouvinte lá do evento de integração, vai necessitar fazer a publicação.

**[11:56]** Aqui nós vamos registrar. Pode até ser depois aqui. Na verdade, pode ser até antes dos outros módulos. Vou colocar RabbitMQMod for-feature. Então, ele aqui vai ter acesso ao serviço de publicação. Beleza. Então, já vamos fechar aqui o arco. Em providers, nós temos aqui os handlers. O handler, que já está registrado aqui, ele não vai mais... Ele não vai mais poder ser registrado dessa forma porque aqui, agora, já vamos colocar o que ele precisa. Eu não vou terminar de implementar e testar nessa aula, mas já vou deixar pronto.

**[12:43]** A gente vai ter aqui um MessageBroker, que vai ser do tipo da interface, iMessageBroker, ou de bola. E agora, a gente vai ter que fazer aqui com useFactory. É exatamente o que ele está fazendo aqui para mim. Então, aqui eu tenho o meu iMessageBroker. Importei a interface e coloco o Inject, exatamente como o Copilot fez aqui. Então, colocamos toda a complexidade para o arquivo. Veja que o nosso módulo de vídeo, mesmo assim, já tem algumas configurações, mas está ótimo aqui.

**[13:34]** De bola. Vamos rodar aqui o StartDev. A gente fez muitas configurações. Vamos ver se deu tudo certo. A gente até consegue colocar um console.log aqui, por exemplo, no construtor, para ver, de fato, o que veio no MessageBroker. É importante ver isso. Vamos ver. Esse resultado aqui já deu certo, porque ele pegou ali o MQConnection, conseguiu pegar direitinho. Então, a gente tem aqui uma variação. Agora, todo mundo que quiser o WrappedMQ vai ter que importar um Power Feature. Show de bola, pessoal. Cripemos o módulo, então, só para recapitular.

**[14:21]** Fizemos a separação para ter as duas necessidades, globais e local, de um módulo, que isso é muito comum, que já é feito nos módulos do Nest. Feitas, já está funcionando. Já fica como referência também para que você raciocine. Reflita ali, se você precisa de tudo global. Nem sempre é assim. Quanto mais coisas globais, mais coisas para a memória. Está indo mais memória, sua aplicação vai ocupar. Então, a gente tem que ter o bom senso de analisar o que é necessário ou não. Toda vez que alguém quiser fazer alguma coisa, eu uso o Power Feature e a gente está reusando o módulo, o que vai facilitar os nossos testes agora. Porque toda vez que eu quiser testar alguma coisa com o WrappedMQ, eu faço um For Root.

**[15:15]** E, às vezes, eu estou testando apenas o consumidor, eu não precisaria desse cara, só precisaria desse aqui, do For Root. Ah, eu tenho lá que mexe a publicação, alguém está necessitando do iMessageBroker, então eu faço um For Feature. Então, isso aqui é muito top. Inclusive, até se eu quisesse abstrair mais, eu poderia criar um módulo de MessageBroker que usaria um WrappedMQ, porque se eu tivesse WrappedMQ Apache Kafka, não sei se vocês estão entendendo onde que eu quero chegar com essa história aqui. Porque eu posso ter um MessageBroker que uma hora usa Kafka, outra hora usa WrappedMQ para uma aplicação, obviamente, que é bem maior, mas por que essa aplicação estaria usando os dois também?

**[16:07]** Teria que ter um bom motivo, mas a abstração, o driver, permite que eu mude isso a qualquer momento. Tendo um módulo de MessageBroker, permite que eu configure essa mudança, permitindo que o meu broker aqui não fique preso necessariamente no registro, o MessageBroker, dentro do módulo do WrappedMQ. Mas, enfim, isso tudo vai da necessidade e a gente não precisa ficar pirando a um certo nível. Isso aqui já está ótimo, já está abstrato, e aqui a gente não sabe quem é o MessageBroker no final das contas. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Disparando eventos de integração](../m26-rabbitmq/f344-m26-a07-disparando-eventos-de-integracao.md) · [Publicando eventos de upload dos videos no RabbitMQ](../m26-rabbitmq/f344-m26-a09-publicando-eventos-de-upload-dos-videos-no.md) →
