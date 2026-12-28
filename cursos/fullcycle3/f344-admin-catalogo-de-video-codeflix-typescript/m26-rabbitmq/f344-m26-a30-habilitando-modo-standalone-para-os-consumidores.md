---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 30
titulo: "Habilitando modo standalone para os consumidores do RabbitMQ"
duracao: "17:02"
status: transcrita
conteudo_id: 12363
video_id: "ba4e0149-24ce-432e-b063-478b74c99f49"
temas: []
---

# Habilitando modo standalone para os consumidores do RabbitMQ

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Teste de integração para o filter de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a29-teste-de-integracao-para-o-filter-de.md) · [O que veremos na autenticação](../m27-autenticacao/f344-m27-a01-o-que-veremos-na-autenticacao.md) →

## Transcrição

**[00:00]** Salve das belezas, continuamos a nossa saga aqui no nosso CodeFlix, nosso time do catálogo. Agora, vamos falar sobre como que a gente vai executar a nossa aplicação e se é um problema, porque, no momento ali, quando a gente executa o startdev ou fosse executar o startprod, ele iria levantar o HTTP e os consumidores do WebTMQ. Então, ficaria tudo dentro do mesmo processo do Node. Então, isso aí pode ser que eu tenha algum tipo de aplicação que eu queira rodar desse jeito, eu não vou nem julgar, sim, eu posso ter algum contexto que eu queira rodar dessa forma, mas isso não é comum. A gente vai sempre querer separar a execução dos contextos, ou seja, eu vou rodar HTTP num processo, vou rodar consumidor no outro.

**[00:52]** Então, a gente precisa separar essas execuções. Imagina lá em produção, quando eu quiser rodar o meu HTTP e quiser escalar, vou escalar somente ele. Se eu criar réplicas do meu container estando dessa forma aqui, eu estou replicando tanto o HTTP quanto os consumidores do WebTMQ. Então, vamos lá, pessoal. Para ficar bem claro, toda vez que a gente faz o next factory create, ele está muito focado com o HTTP. Ele vai acabar levantando o servidor na porta 3.000 e com o comportamento habitual, ele vai levantar os consumidores também. Então, a gente tem que fazer uma separação. E para começar a fazer essa separação, ela começa aqui.

**[01:42]** Nós temos uma configuração que é esse header handlers. Se eu passo ele como falso, vamos parar aqui e rodar o start dev. A gente vai ver que não tem mais aquela mensagem do WebTMQ mod. Encontrei determinados handlers. Agora, se eu coloco ela como true, ele identificou o fake consumer e videos consumers. E claro que a gente vai trabalhar aqui com variável de ambiente. E com variável de ambiente, o nosso objetivo é justamente esse. Então, vamos fazer o seguinte aqui. Aqui eu vou ter um config service.

**[02:30]** Config service. Vou chamar de WebTMQ header handlers. Então, eu vou ter que chegar lá no meu config mod. Tem a parte lá do WebTMQ aqui. Então, isso aqui vai ser um boolean. Aí vamos colocar essa variávelzinha aqui, que vai ser um boolean e é required. Então, agora eu tenho uma nova variável que é obrigatória. Está vendo o que foi bom a gente ter feito toda essa organização? Sem essa organização aqui, ficaria literalmente o caos. Vamos colocar esse cara.

**[03:21]** Quando a gente está querendo rodar em desenvolvimento, a princípio eu vou colocar como true. Quando estiver rodando os testes E2, os testes eu vou sempre colocar false. Então, aqui vai ser false. Aqui vai ser true. E nos testes, sempre false. Aqui também, sempre false. E aí eu tenho que tomar cuidado com o último teste que eu fiz, que envolve criação de consumidor utilizando o Nest, porque ele não vai identificar aqui os consumidores.

**[04:10]** Aí eu teria uma opção, se eu quisesse... Teria várias formas de trabalhar. Eu poderia colocar aqui uma opção. Enable consumers, por exemplo, seria... Poderia até colocar um tipo aqui. Type, ReactMqModuleOptions. Eu vou ter o enableConsumers, que é um boolean.

**[04:57]** Então, eu posso colocar esse tipo aqui nessa variável. E a princípio, ele seria como false. Ou eu não precisaria passar nada. Poderia ser, pelo menos, um vazio aqui. Ou eu poderia chamar isso aqui também de options. Ele não é. Se eu colocar essa variável aqui como não obrigatório, ele vai falar só que eu não usei isso aqui.

**[05:46]** Aí eu posso fazer o seguinte, eu posso ver se eu tenho um options, enableConsumers, ou o valor da minha variável. Então, aqui iria sempre preceder sobre o valor do config service. Eu posso passar diretamente ali. Então, isso aqui acaba permitindo que eu possa chegar na configuração aqui e falar assim, opa, eu quero habilitar aí os consumidores. Beleza, vamos só rodar os testes para ver se não quebrou. Isso é muito importante. Ele rodando todos os outros testes aí.

**[06:31]** Pronto, os testes passaram. Temos que ele identificou ali que está correlacionado e está ok. Eu quero aproveitar também para falar sobre essa questão das opções. A gente pode passar as opções desse jeito, que são bem simples. Se você determina um type, esse aqui é um objeto. E eu estou colocando dessa forma justamente para não quebrar o comportamento, que eu posso passar o forro root vazio, vai ser um objeto vazio aqui. E aí eu tenho a segurança de tentar pegar alguma coisa desse objeto, mesmo que seja um defined, eu consigo fazer a captura. Mas a gente tem uma maneira mais formal de trabalhar com essas opções. Essas opções acabam ficando no container de serviços também.

**[07:17]** Então, dê uma olhadinha na documentação sobre isso. Só estou alertando que aqui a gente está trabalhando com a maneira mais direta. Então, ao fazer isso aqui, os nossos testes passaram também indicativo que as variáveis de ambiente estão ok. Agora, nós vamos fazer o seguinte. Nós podemos ter várias maneiras de executar essa aplicação, vários tipos de contextos. Então, eu vou acabar criando aqui uma pastinha cmd, que vão ser os commands que eu vou executar. Então, eu tenho aqui um Revit MQ. Eu vou iniciar essa aplicação como um Revit MQ.

**[08:03]** E aí nós vamos trabalhar com um conceito do Nest chamado de Standalone, do modo que vai... Ele inicia qualquer tipo de contextos. Se eu quero executar o Nest para poder rodar um resultado e retornar alguma coisa na tela. Então, ao invés de usar aqui esse create, sozinho a gente cria um... Chama um createApplicationContext. Então, você passa um módulo, e aí o Standalone não vai iniciar o HTTP, ele só vai pegar o módulo ali e você tem o app à disposição para poder fazer o que você quiser. Então, nesse nosso caso, eu só precisaria fazer aqui no final um init para que ele rode os consumidores para mim.

**[08:59]** Então, aqui o appMódulo e o apply, eu tenho que reimportá-los. E aqui... Do apply, a gente está usando o global pipes. Na verdade, nenhum desses caras aqui a gente precisa. Então, eu não preciso do global config, não. Mas se eu precisasse fazer alguma configuração ali, eu teria que chegar aqui no apply... Aqui no apply... config e mudar o tipo da minha aplicação, porque ele retorna aqui esse...

**[09:46]** nextApplicationContext, que é diferente do que a gente está usando lá. Aí eu teria que só mudar o tipo. Mas a questão aqui é que eu consigo agora iniciar os meus consumidores de forma separada. E para poder facilitar essa execução, o que a gente poderia fazer aqui? Eu vou chegar no meu package.json. Antes, vamos executar direto para ver como que isso funciona. Ficaria assim. Eu faço o npm run start dev, menos, menos, para passar a opção para o executável do nest.

**[10:38]** Vai ser o entry file, vai ser o command, barra, wraptmq. Não precisa passar nada no final. Olha só. Ele executou ali os handlers, porque o nosso env está com... igual a true. Então, em produção agora fica fácil, porque quando você vai pegar o container ali e rodar somente os consumidores, essa variável de ambiente vai ser true. E aí você passa exatamente esse comando aqui. A gente vai determinar ali o de produção, mas a gente vai criar o de produção. Vai passar o comando diferente.

**[11:24]** O container, a imagem da aplicação, vai ser a mesma coisa. Então, a gente pode colocar aqui no package.json. Vou colocar wraptmq, dois pontos. Consumers. Dev, né? Seria interessante colocar aqui no final. Então, vai ser o npm start dev, menos, menos, menos, menos, entry file, cmd, wraptmq. Então, aqui agora fica fácil.

**[12:19]** wraptmq, dois pontos, consumers, dev. Aí, show de bola. Então, use bastante esse modo standalone aqui, esse modo autônomo, para você poder executar coisas que não são HTTP. Agora, se você tem outros tipos de execução, como você criar um consumidor com K, fica alguma coisa ali da parte de microservices do Nest, aí você pode usar aqui o create microservices. Você é obrigado a usar esse cara se você está usando as estruturas que estão aqui. Deixa eu até mostrar isso aqui, o NestJS. E a gente tem essa distinção.

**[13:09]** O que está aqui em microservices, parte de gRPC, Nats, MQTT, você sempre vai usar o create microservices, mas o modo standalone, ele cria ali o projeto para você, te dá no app e você faz o que você quiser. Nosso caso aqui é só fazer o init. Em outros casos, você vai pegar o seu projeto com um get alguma coisa, pegou um serviço e passou aqui alguma execução ou até os argumentos, passa com os argumentos também que foi passado ali no comando, para você poder executar essa aplicação ou fazer o que você quiser. Você consegue ficar rodando um processo eternamente com esse camaradinha, desde que você tenha alguma coisa aqui dentro do módulo que mantenha o processo de pé ou alguma coisa que você faça aqui no Bootstrap que vai ficar rodando o processo eternamente, conforme você desejar.

**[14:06]** Nós podemos colocar aqui também um comando, que é o prod. Aqui, a gente só passa, porque nós temos o prod aqui, que é o main dist, eu só mudo aqui para prod e mudo aqui para prod. Então, paramos aqui. Ele já compilou lá na pasta dist, então, já tem o comando de produção também, somente para os meus consumidores. Deixa eu ver se isso aqui realmente deu certo, porque... Deixa eu executar com o dev. Eu fiz alguma coisa...

**[14:54]** Na verdade, aqui não é dessa forma, é o que a gente tem que fazer. Node, igual lá em cima, dist, dist-cmd-wraptmq. Agora sim, porque se ele mostrar que aquele application é iniciado com sucesso, significa que o HTTP dele está rodando. Então, foi de bola. Agora temos os nossos... Inclusive, vamos fazer aqui até um teste com o modo de produção. Eu não tenho ali a minha fila que foi criada lá, vamos só fazer uma publicação nela para ver se o consumidor está ok. Eu posso chegar aqui e fazer a publicação de qualquer coisa.

**[15:45]** Quis olhar a publicação. O problema é que eu não tenho nada aqui. Eu tirei os logs também. Vamos... Fazer aqui o seguinte. Pelo menos no videos-consumer. Videos.consumer. A gente coloca um console.log aqui. Se eu rodar o dev uma vez, ele vai compilar. E o prod, ele só vai subir. Chegou ali no nosso consumidor, então pronto, pessoal.

**[16:34]** Fechamos aqui o nosso Reptium Kill. Foi uma saga e tanto. Tenho certeza que muitas pessoas estavam interessadas nessa parte. Inclusive, dá até para você poder, se você estiver interessado e ver de forma antecipada, dá para ver só o Reptium Kill. Já explodia sua mente com o que é possível fazer com o NestJS. Mas vamos seguindo aqui a nossa saga, que a gente tem ainda algumas coisas para poder finalizar o curso. É isso aí, até a próxima.

---

← [Teste de integração para o filter de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a29-teste-de-integracao-para-o-filter-de.md) · [O que veremos na autenticação](../m27-autenticacao/f344-m27-a01-o-que-veremos-na-autenticacao.md) →
