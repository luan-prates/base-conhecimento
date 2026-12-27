---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 4
titulo: "Primeiro contato com o padrão async"
duracao: "11:25"
status: transcrita
conteudo_id: 18479
video_id: "dc1abc2b-75e8-460a-8800-bf70b095b7e2"
temas: []
---

# Primeiro contato com o padrão async

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [O artefato App](../m08-session-app-and-runners/fc10-m08-a03-o-artefato-app.md) · [Primeiro contato com aplicação web agêntica](../m08-session-app-and-runners/fc10-m08-a05-primeiro-contato-com-aplicacao-web-agentica.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos trabalhar, vamos na verdade ter o primeiro contato com o padrão assíncrono, padrão async, ou async/await, mais conhecido dessa forma. Para quem vem do TypeScript, JavaScript, lá do Node.js, é muito comum de ouvir essas palavras. Nós temos esse padrão implementado no DNA do Node. E nós devemos utilizá-lo com SDK. Eu não vou entrar em grandes detalhes nessa aula, nós vamos pegar... esse main.py e transformá-lo no padrão assíncrono. E já vamos entender a diferença disso, vamos entender por que isso é importante. Esse código que nós construímos tem dois lugares que eles fazem I/O.

**[00:50]** Estou considerando que a criação da sessão vai fazer I/O. e aqui também na hora que eu vou executar o meu agente. Apesar de estarmos utilizando um serviço que gerencia a sessão na memória RAM, o que vai ser mais comumente usado vai ser o serviço de administração da sessão no banco de dados, pois nós vamos ver isso aqui. Então, vamos considerar que vamos trabalhar no banco de dados, com o banco de dados aqui na sessão, e na hora que eu estou executando o meu agente, vai ter chamadas HTTP. Então, Nesses dois lugares aqui na sessão que eu teria o banco de dados e ali embaixo, na hora que eu vou comunicar internamente com o LLM, nós vamos ter o I/O bloqueante.

**[01:55]** E para um script como esse não é problemático. Não tenho questão nenhuma em deixar o meu programa dessa forma aqui. O problema é quando nós estamos fazendo uma aplicação web. Vamos para a lousa. Então, imaginando que eu tenho aqui a aplicação web, tenho várias chamadas que vão chegando. E vamos supor que essa primeira chamada que está chegando na minha aplicação execute um db.fetch, qualquer coisa lá de banco de dados. Então, aqui eu tenho I/O. Enquanto essa chamada não terminar, ela vai bloquear o código que está sendo executado para as outras duas que chegaram.

**[02:55]** Ela vai bloquear a thread. Então, se eu fizer uma chamada para banco de dados, HTTP, trabalhar com arquivos, qualquer coisa desse tipo vai bloquear todo mundo, todo mundo fica esperando. Então isso não é nada eficiente. Então o padrão assíncrono, em resumo, vamos trabalhar com um padrão de event loop numa única thread e vai... processar esses gargalos. Tudo isso eu jogo para essa única thread e através de eventos ela notifica o processo que está processando o que devia.

**[03:46]** Aqui nós estamos falando de concorrência. Entender esses padrões é muito importante. É muito importante. Estamos falando de concorrência. De como nós compartilhamos os recursos CPU através de múltiplas invocações que estão acontecendo. Então, dessa forma que está aqui, se eu pegar essa criação da sessão, essa execução da forma que ela está, e jogar na aplicação web, eu não vou ter performance. Toda hora que alguém fizer uma chamada, vai bloquear os outros. Então, nós não trabalhamos dessa forma. Não é recomendado. Até mesmo se eu chegar aqui e executar meu arquivo, o próprio ADK fala para que a gente migre para o padrão assíncrono.

**[04:44]** Então, aqui nós vamos criar, aqui na sessão eu vou tirar o createSessionSync, vou deixar o createSession, veja que o retorno é totalmente diferente. Enquanto aqui ele já retorna a sessão, se eu tiro, ele vai trabalhar com uma coroutine. Já aqui... nós acrescentamos um async na frente, que é o padrão async for, e mudo para run_async. Enquanto run, vamos olhar o que o run retorna, que é um generator, nós vamos entender esse padrão depois.

**[05:38]** Aqui vai ser run_async, então já vai mudar que ele vai receber um async generator. Esse código aqui não vai executar. Primeiro porque eu vou precisar, aqui quando eu trabalho com... uma coroutine, acrescentar um await, e aí ele vai falar que ele não pode ter um await sem que eu tenha um async. Isso aqui também não vai funcionar. Ele vai falar que não posso ter um async fora de um async function, enfim. Então eu vou ter que colocar isso aqui dentro de uma função. Então nós vamos criar um async function def run_agent.

**[06:30]** Uma função convencional teria apenas o def, mas ela vai ser uma função assíncrona. Então, como o Python trabalha com alinhamento, a gente alinha tudo dentro dela. Então, em essência, o código vai produzir o mesmo resultado. Pronto. Então agora não temos mais nenhum erro. Aqui nós podemos ver, em tipagem, até que ele não vai mostrar aqui, porque ele não conseguiu identificar, mas aqui eu tenho também uma coroutine. E ela, não adianta eu chamar ela aqui dessa forma assim, se eu fizer um run, event direto, ele vai até mostrar um erro que eu não tenho ali, o await, mas eu posso executar ela diretamente.

**[07:35]** Ele está me dando um aviso que nunca essa coroutine, ela vai ser... executada, porque isso aqui é apenas a definição. O Python não trabalha com padrão assíncrono por padrão. Nós precisamos ativar uma das formas, é a própria lib dele que é o asyncio. Então aqui embaixo nós vamos fazer async.io.run Passando esse run agent. Então agora vamos executar esse código e nós vamos ver que não vai mudar nada. Agora ele tirou deprecated do terminal e agora o nosso código está adaptado.

**[08:38]** Quando eu tenho essa rotina, eu poderia executá-la com um await. Mas se eu fizer exatamente dessa forma, se você trabalha com JavaScript, você sabe que isso seria possível no JavaScript, o await só vai ser permitido se... nós trabalharmos dentro de uma async function. Então, por exemplo, se eu tiver aqui uma função qualquer, coloco o async na frente, e aqui eu poderia fazer assim, db.fetch usando o await. Aí aqui eu estaria fazendo o event loop, permitindo que não seja bloqueante. Então todos esses...

**[09:32]** Esse tipo de execução aqui não iria bloquear, os outros poderiam continuar executando. Obviamente, a linha, ela fica... Se eu tiver próximas linhas, aquela execução fica aguardando retornar o resultado aqui. Mas outras execuções que estão ali com correntes, elas não precisam aguardar esse resultado, elas vão fazendo a execução delas. Se tiver também o await, ela empilha... lá na single thread. Depois nós vamos conversar mais sobre isso, só para que a gente tenha um pouco mais de contexto. Então, nesse caso, como eu tenho essa coroutine sendo executada aqui na raiz, nós passamos ela diretamente.

**[10:21]** Quando eu crio uma aplicação web, às vezes nem o async.io eu preciso colocar diretamente, porque o framework acaba nos ajudando a esconder esses detalhes. Mas esse é o ponto. Então, na hora que você vai criar a sessão, na hora que você vai executar o seu agente com o runner, faça com o run async. Mas eu poderia usar padrão síncrono, bloqueante, em algumas situações? Claro, pode usar. Você está fazendo alguns testes locais, está fazendo qualquer debug, não precisa ficar trabalhando com padrão assíncrono. Você não vai precisar de concorrência. Então por isso que é habilitado, tem essa opção, para que você escolha nos momentos adequados, nos momentos determinados. Então com isso aqui agora nós vamos evoluindo, nós vamos entender todo esse processo, vamos criar também uma aplicação web e vamos ampliar nosso conhecimento. Vamos seguindo.

---

← [O artefato App](../m08-session-app-and-runners/fc10-m08-a03-o-artefato-app.md) · [Primeiro contato com aplicação web agêntica](../m08-session-app-and-runners/fc10-m08-a05-primeiro-contato-com-aplicacao-web-agentica.md) →
