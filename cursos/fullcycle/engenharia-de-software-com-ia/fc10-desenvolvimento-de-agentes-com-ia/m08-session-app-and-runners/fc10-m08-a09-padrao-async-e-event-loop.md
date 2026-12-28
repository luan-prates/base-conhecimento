---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 9
titulo: "Padrão async e event loop"
duracao: "11:50"
status: transcrita
conteudo_id: 18484
video_id: "23e3fd32-482f-41ce-a53e-81d93f005c5e"
temas: []
---

# Padrão async e event loop

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [Padrão generators](../m08-session-app-and-runners/fc10-m08-a08-padrao-generators.md) · [Persistência da sessão no banco de dados](../m08-session-app-and-runners/fc10-m08-a10-persistencia-da-sessao-no-banco-de-dados.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o padrão assíncrono e o padrão event loop, que estão sendo utilizados pelo SDK para que nós possamos lidar com a concorrência de uma forma melhor, de uma forma eficiente. Primeiro, quando nós estamos trabalhando com o padrão assíncrono, significa que eu executo algo e isso tem um determinado tempo até eu ter a resposta. sendo que eu não bloqueio nesse intervalo outras coisas que podem acontecer. Eu executo algo, isso pode vir a ser executado depois. Várias ferramentas, linguagens, implementam esse padrão.

**[00:48]** Eu posso trabalhar com o padrão assíncrono em mensageria. Porque muitas vezes, quando a gente fala de event loop, é uma das formas... de implementar padrão assíncrono. Então, quando nós temos um async await, estamos trabalhando com padrão assíncrono. Quando nós fazemos os famosos callbacks, eu faço, sei lá, uma execução assim. Aí faço um run, aí passo aqui uma função, que obviamente não tem nada a ver com Python, mas quando eu faço isso aqui, é assíncrono, porque até mesmo o próprio código que está vindo depois...

**[01:35]** vai ser executado. Não vai ser bloqueante. Em algum momento posterior, eu vou receber aqui o valor e vou fazer algum processamento. Agora, quando eu tenho um createSessionSync, aí aqui estaria errado com await, eu tenho uma tarefa bloqueante. E aí nós podemos voltar àquela imagem que nós já havíamos conversado. Se esta primeira chamada que aqui está, ela bloqueou, ela não utiliza o padrão assíncrono, as outras n requests que estão chegando na minha aplicação web, todas elas vão ficar esperando a execução dessa que terminar, que ela bloqueia.

**[02:33]** Quando eu estou utilizando o padrão assíncrono, é diferente. Ela executa... e libera para que outras tarefas concorrentes, nós estamos falando de concorrência, olhando para a mesma thread. E não paralelismo quando nós olhamos para múltiplas threads. Então, quando nós utilizamos esse await com async, isso aqui é, eles andam em conjunto, em outras linguagens também é assim, isso faz com que quando essa linha vai ser executada, aqui nós estamos utilizando... o armazenamento da sessão em memória, mas poderíamos trabalhar com um banco de dados.

**[03:23]** Se eu estou fazendo um banco de dados, vai acabar fazendo uma chamada TCP. Então, quando nós fazemos essa chamada TCP, todo o tempo até receber a resposta do banco de dados, nós não bloqueamos a execução de outras tarefas. Ela fica livre para poder executar. Esse código, obviamente, ele é bloqueante naquela execução, porque eu preciso da sessão para poder continuar a fazer as outras coisas. Mas quando a gente fala não bloqueante, é em relação a outras tarefas que estão chegando na minha aplicação. Então, ele libera o controle.

**[04:13]** E assim vai. Então, quando nós estamos falando desse padrão assíncrono, por trás está sendo implementado com... o event loop, ou seja, é um loop de eventos, ou uma estrutura circular de eventos que vão acontecendo. Eu tenho nessa mesma thread que eu estou, que eu rodo aqui o meu projeto, eu vou ter uma estrutura, eu fiz um desenho para poder representar isso, para poder ficar mais fácil. Dentro dessa single thread eu tenho esse event loop que controla essas tarefas.

**[05:02]** bloqueantes, que não vão ser bloqueantes, eu faço uma chamada await HTTP GET. Então, ela fica suspensa até que se receba o valor. Então, ele cede o controle ao looping. Quando ela executa, nós ficamos esperando o controle. Então, eu posso receber uma outra tarefa ao mesmo tempo, que vai fazer uma consulta no banco de dados. Fez a consulta, cede o controle ao looping. Mas uma outra que já tinha executado, quando chegou o resultado, o loop retoma, devolve o valor ali para o código onde nós estávamos e o processamento continua. Neste event loop, nós vamos ter, como se fosse um while eterno, um while true, que vai ficar checando uma fila de eventos.

**[06:03]** Então, eu tenho nessa fila de eventos um HTTP que foi feito, algo de banco de dados, algo que está no disco. Nós fizemos a execução, estamos aguardando o valor. Existe também o chamado de file descriptor e quando eu faço essa execução o kernel me devolve um inteiro e é o identificador que eu consigo verificar qual é o estágio daquela execução. Utilizando essa fila de eventos e um file descriptor que é feito, nós conseguimos verificar o status e também ser notificados sobre aquilo que aconteceu. Então, esse while true fica sempre verificando essa fila de eventos.

**[06:49]** Opa, eu tenho ali um resultado, então deixa eu mandar para o código correspondente. Imagine que eu possa ter aqui... N tarefas de N chamadas HTTP. No caso, estamos utilizando aqui o HTTP como exemplo. Várias tarefas de várias requests diferentes. Então, a grosso modo, é assim que está acontecendo por trás. E é isso que está liberando para que nós possamos ter várias tarefas distintas acontecendo ao mesmo tempo. E onde que isso se conecta com generators? Olha só. O que nós temos aqui, na verdade, nós já tínhamos visto que um await retorna uma co-rountine, mas olha só esse run async.

**[07:46]** Se retorna um async generator. Na verdade, tanto a co-rountine quanto esse async generator, Todos os dois trabalham com generator, porque a ideia é que eu tenha uma função que eu consiga controlar a execução dela. Mas aí, adicionando a questão assíncrona. Esse await, na verdade, é como se ele fosse um yield. Obviamente, ele não vai retornar essa função e enviar mensagem. Mas esse await é uma cessão do controle. Olha, estou fazendo aqui a execução, tiro o controle de mim, mas eu só quero o valor quando ele vai ser retornado.

**[08:37]** Então, nesse caso aqui, como nós estamos tendo... uma chuva de eventos, mas somente trabalhar com o padrão generator não permite que você seja assíncrono, então com o async generator permite que tudo que está aqui dentro seja executado com o padrão assíncrono / event loop, que é a forma que o padrão assíncrono está sendo implementado. Então nós vamos ter aqui dentro, na verdade vão ser múltiplos awaits, uma sequência de awaits. que vão sendo executadas lá. Vai ter LLM, vai ter questão de sessão, pode ter também questão de memória, pode ter N coisas.

**[09:23]** Tudo que tiver aqui dentro, as tools também que vão ser executadas, nós fazemos, pode chamar banco de dados, pode chamar disco, pode chamar N coisas. Então, nesse caso aqui, essa função, olha só, ela é apenas uma função assíncrona. Ela está descrevendo que ela retorna YSyncGenerators. Quando nós olhamos para uma função como essa aqui, ela está retornando apenas um dicionário. Não significa que toda função assíncrona retorna. Nós já vimos que a função assíncrona por padrão vai ser uma coroutine. Mas essa função que está aqui, na verdade esse método que está aqui, código mais abaixo, ele tem o yield.

**[10:30]** É porque a combinação do generators mais o async acaba sendo o async generators. Eu controlo a execução da função que vai fazer um monte de coisas e permito que ela use o padrão assíncrono com o event loop para que ela não trave, para que ela não gere execuções bloqueantes. Para deixar bem claro o que nós estamos fazendo. Nós vamos ter... os yields aqui. Seria a mesma coisa da gente fazer dessa forma. Está vendo aqui em cima que ele está nos dizendo que é um generator, mas na verdade aqui embaixo ele está corrigindo.

**[11:20]** Quando eu faço async com yield, async generators. Quem muda um pouquinho é obviamente porque eu tenho um controle mais apurado. Mas esse entendimento é crucial. Então eu tenho um controle apurado de vários retornos, permitindo executar tarefas bloqueantes de forma não bloqueante.

---

← [Padrão generators](../m08-session-app-and-runners/fc10-m08-a08-padrao-generators.md) · [Persistência da sessão no banco de dados](../m08-session-app-and-runners/fc10-m08-a10-persistencia-da-sessao-no-banco-de-dados.md) →
