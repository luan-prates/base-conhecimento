---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 4
titulo: "Criando suite de testes"
duracao: "11:06"
status: transcrita
conteudo_id: 10342
video_id: "3e92b8fe-16f7-4bcf-999a-bad44dd1f925"
temas: []
---

# Criando suite de testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Registrando eventos](../m03-manipulando-evento/f325-m03-a03-registrando-eventos.md) · [Testando Register](../m03-manipulando-evento/f325-m03-a05-testando-register.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente criou uma forma de registrar os nossos eventos, o que eu vou fazer? A gente precisa testar, então eu vou criar um arquivo aqui chamado event-dispatcher-test.go para que nós possamos testar esse método que a gente acabou de criar. Para isso, eu vou precisar de criar um evento e criar um handler, sem isso eu não consigo testar, porque é dependência. Então eu vou fazer o seguinte, vamos ajustar isso aqui, eu vou criar um evento aqui chamado de test-event aqui para mim. Esse test-event vai ter um name, que é uma string e ele tem um payload aqui, que é uma interface vazia.

**[00:57]** Agora que eu tenho isso, eu vou criar um método chamado de getName, que ele vai retornar o nome do evento, vou criar um getPayload aqui, que ele vai retornar o payload aqui pra gente e a gente vai ter um getDateTime, func e getDateTime aqui pra gente. Com isso, eu já tenho o meu evento que eu vou precisar utilizar aqui pra gente. Um outro cara que eu vou ter que fazer é criar o nosso event-handler, então eu vou fazer assim ó, type test-event-handler, vou colocar apenas um id aqui, com um valor inteiro, pode ser, e agora eu vou simplesmente, eu nem precisava colocar nada de, uma função chamada handle recebendo um evento aqui.

**[01:56]** Essa função precisa fazer alguma coisa? Não. Eu vou até deixar esse nosso amigo desse jeito. Então, agora eu tenho um evento e eu tenho um handler, legal? E o nosso objetivo, nesse caso, vai ser o quê? Nós vamos registrar esse evento pra ver se tá tudo funcionando legal. Então como que a gente pode fazer, pessoal? Você concorda que tudo que a gente vai ter que fazer vai ser muito repetitivo? Toda hora eu vou ter que instanciar um evento, toda hora eu vou ter que instanciar um handler, toda hora eu vou ter que fazer a mesma coisa? Você lembra que quando a gente começou a falar de testes, e os testes que a gente fez teve muito código repetido, muito código repetitivo?

**[02:49]** Isso aí tava acontecendo por quê? Porque a gente tava copiando e colando. Agora, nesse momento do curso, a gente vai dar um plus pra forma de a gente testar utilizando o Google. E como que isso é feito? A gente vai utilizar aquele nosso pacote Testify, mas o Testify vai nos ajudar com, adivinha com? Com algo que a gente chama de suíte de testes. É isso mesmo. Eu vou colocar aqui, pra gente poder utilizar aqui. O que uma suíte de testes faz para a gente? Ajuda a gente a preparar os nossos testes pra que a gente não precise ficar repetindo o código o tempo inteiro.

**[03:35]** E é isso que a gente vai fazer. Olha só que legal. Eu vou fazer o seguinte, eu vou criar um type aqui chamado Event Dispatcher Test Suíte, e aqui eu vou querer colocar tudo que eu preciso pra eu testar esse programa várias vezes sem ficar repetindo. Então o que eu vou fazer? Olha só que legal. Eu vou colocar assim, suíte.suíte, vou ter que baixar a dependência aqui, o mod tire aqui pra gente. Então ele já baixou aqui a nossa dependência. E agora, aqui eu vou falar o seguinte, olha, eu vou ter um evento, que o nome dele é evento, que eu vou chamar ele de TestEvent. Esse TestEvent aqui. Eu vou ter um outro evento aqui também, que eu vou chamar, que vai ser um TestEvent.

**[04:24]** Vou chamar aqui o Event2. Eu vou ter um handler, que vai ser um TestEventHandler. Eu vou ter também um handler2, que vai ser um TestEventHandler. O handler quer dizer 2 e um handler3 aqui. E por último, eu preciso de um EventDispatcher aqui pra gente. Legal? Então com isso, pessoal, eu já consegui definir o que a minha struct de suíte vai ter. Agora, essa propriedade aqui muda as coisas completamente.

**[05:10]** Por quê? Porque agora eu vou pedir para a minha suíte ser rodada. E como que eu faço? Eu coloco assim, func testSuite, por exemplo. E aqui eu vou receber o nosso teste e vou pedir para o meu sistema do Go de testes rodar essa minha suíte de teste. Wesley, mas o que isso significa? Significa que agora todos os métodos que eu colocar aqui dentro, que façam parte do nosso EventDispatcherTestSuite, vão ser executados e a gente vai poder aproveitar essas informações aqui pra gente. Como que a gente vai fazer isso?

**[05:57]** Vamos lá, pessoal. Nossa grande pegada aqui vai ser o seguinte. Olha só que interessante, que eu quero começar a testar e depois a gente termina junto. Vou colocar assim, func, aí eu vou colocar suíte, e a suíte é a minha EventDispatcherTestSuite. Deixa eu colocar aqui pra mim. Por enquanto eu vou deixar sem o setup, a gente já vai falar sobre isso, tá? E aqui eu vou colocar assim, testeEventDispatcherRegister, legal? E como eu estou usando essa minha suíte, tudo que eu rodar aqui dentro, a gente vai ver que vai funcionar.

**[06:43]** Como assim? Eu vou fazer o seguinte, assertTrue é igual a true aqui pra gente. Opa, eu tenho que receber aqui o nosso s agora, quer dizer, a nossa suíte aqui agora. E na hora que eu vou receber, no final das contas, a minha suíte, é a minha suíte.t Legal? Então o que vai acontecer? Eu quero mostrar pra você o que vai acontecer. Quando eu rodar o meu teste de suíte, todos os métodos da minha suíte, que inclusive começam com teste, vão ser executados, e aqui é onde a gente vai rodar os nossos testes.

**[07:35]** E aí eu vou conseguir ter acesso a todas essas propriedades pra eu poder utilizar na hora que eu quiser. Legal? Então essa que é a pegada. Vamos rodar esse teste aqui, goTeste, e rodou, tá vendo? Então isso aqui é a forma como a gente prepara uma suíte de testes, ou seja, eu não tenho que ficar repetindo um monte de propriedades pra gente. Legal? Então o que eu faço para que essas propriedades estejam preparadas na hora que eu quiser? Eu posso fazer algo desse tipo, tá? Deixa eu te mostrar aqui. Eu vou criar uma função chamada de setupTest. O que o setupTest faz? O setup é rodado entre cada método que a gente vai trabalhar.

**[08:24]** Então esse nosso amigo do setup vai ser executado. Imagina, a gente executa esse método. Antes desse método executar, o setup roda. Legal? Essa que é a nossa ideia. E daí, no nosso setup, eu posso fazer coisas, por exemplo, como eu posso colocar aqui a nossa suíte.event e eu posso criar, por exemplo, que ele é um novo evento. Legal? Ou eu posso colocar suíte.eventDispatcher, legal? É igual a newEventDispatcher, legal? Agora uma coisa que é importante é suíte.eventDispatcher, né?

**[09:10]** Então agora eu tô criando um novo eventDispatcher aqui pra gente. Obviamente que eu preciso colocar nosso ponteirinho aqui, legal? Então agora eu inicializei o meu eventDispatcher. Agora é a mesma coisa, por exemplo, com o meu eventHandler. Então eu vou colocar que o meu suíte.handler é igual a um teste.eventHandler. Suíte é um handler2 em branco, handler3 é um handler3 em branco. E agora eu posso, por exemplo, criar um novo evento pra mim.

**[09:57]** Então eu posso chegar e falar o seguinte, ó, suíte.event é igual a um novo evento aqui pra mim, legal? E eu posso criar um evento2, o evento2 aqui pra mim. Então toda hora que o meu teste rodar, esses dados vão ser preparados do zero pra mim. Então não tem que ficar preocupando em repetir código. E uma coisa interessante é que eu posso ter, no final das contas, também algo que a gente chama de teardown. O que que isso significa? Quando o nosso método acaba de ser executado, simplesmente a gente roda alguma operação que a gente pode desfazer, gerar informações ou qualquer coisa desse tipo. Então essa que é a nossa grande pegada aqui, legal?

**[10:45]** No próximo vídeo a gente vai implementar, de fato, os nossos testes do nosso register. Eu só queria deixar meio que bem explicado aqui pra vocês toda essa pegada da suíte. A suíte nos ajuda muito a evitar repetição de código, beleza? Então vamos nessa, até o nosso próximo vídeo.

---

← [Registrando eventos](../m03-manipulando-evento/f325-m03-a03-registrando-eventos.md) · [Testando Register](../m03-manipulando-evento/f325-m03-a05-testando-register.md) →
