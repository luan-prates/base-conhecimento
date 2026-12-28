---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 11
titulo: "Arqutietura do runtime do ADK"
duracao: "13:31"
status: transcrita
conteudo_id: 18486
video_id: "b38bf68f-a479-40a5-82ef-73b169e64514"
temas: []
---

# Arqutietura do runtime do ADK

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [Persistência da sessão no banco de dados](../m08-session-app-and-runners/fc10-m08-a10-persistencia-da-sessao-no-banco-de-dados.md) · [States](../m08-session-app-and-runners/fc10-m08-a12-states.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre a arquitetura do runtime do ADK. Agora nós temos condição de ver todos esses componentes trabalhando em conjunto. Já criamos todo esse processo de forma manual. Nós temos que entender bem tudo o que acontece desde quando o usuário envia sua mensagem. Nós já vimos o app, o runner, o session e falamos um pouco do invocation context. Agora nós vamos entender... para valer o que está acontecendo desde quando o usuário envia uma mensagem até quando o LLM responde e tudo o que está acontecendo por trás. É crucial que você entenda isso, porque vai melhorar o seu conhecimento com o próprio ADK e também para a construção de aplicações ágeis com qualquer outro framework.

**[00:49]** Nós já vimos que tudo começa com o runner. O runner que é o nosso grande facilitador. Quando nós estamos falando de turno, estamos falando de invocação. Então significa que o runner foi provocado por alguém. O usuário mandou uma mensagem, ou alguém está utilizando o nosso agente. Nós conseguimos ver isso aqui no ADK Web. Toda vez que eu mando uma mensagem, é gerado o invocation ID, que é um UID. Então acontecem algumas coisas. Vai ter ali a resposta. que é retornada para o usuário. Pois quando ele envia uma próxima mensagem, é gerado um novo Invocation ID. Pode acontecer N coisas.

**[01:42]** Então o runner gera esse Invocation ID e semeia um objeto que é o Invocation Context, o contexto da invocação. É um objeto efêmero, ele não é gravado em nenhum lugar. O que é gravado é a sessão. Ele pode ser remontado a qualquer momento. Então ele pega o app, o session service e o gerenciamento de plugins, o app, nós já vimos que não é obrigatório colocar, se nós não colocarmos ele vai definir um dele, mas nós podemos criar o nosso app, que não tem nenhuma lógica, é apenas um blueprint declarativo, é apenas um contrato com o nome, o root agent, plugins, configuração de cache, configuração de retomada e compactação dos eventos.

**[02:35]** E obviamente isso aqui já vai conter, como ele tem o agente, toda a nossa árvore de agentes. Então eu tenho o invocation ID que já foi gerado, a sessão também que já foi gerada anteriormente, e é interessante observar no run async que eu não passo a sessão, eu passo apenas o ID da sessão nele, porque como ele tem acesso ao session service, ele prefere consultar a sessão lá dentro. Nós criamos a sessão ou consultamos uma sessão já existente, nós já vimos isso. Vamos aqui até um... Esse aqui acaba gerando a sessão, enfim, mas ele precisa de uma sessão. E também temos o SessionService, porque ele vai administrar, ele que vai fazer as chamadas para fazer o save da sessão, e o agente e as configurações dele, que vem aqui do app.

**[03:34]** Então, esse objeto é feito uma cópia dele... e passada para os agentes, então atinge todo mundo, todo mundo tem as suas configurações e tudo mais. Então, logo de cara, nós já vemos o benefício de não invocar o agente de forma direta. Então, tenho essas camadas que me permitem organizar a execução do agente. E a cada vez que nós vamos tendo essa invocação, nós já vimos que nós temos os eventos. Nós podemos navegar entre os eventos aqui do lado, nós temos os 14 eventos, e esses eventos ficam dentro da função e eles vão sendo armazenados.

**[04:24]** Nós já vimos no armazenamento da sessão, nós já vimos que há uma tabela de sessões e uma tabela de eventos. Então, a cada evento que vai sendo produzido, nós temos ali os 14, ele vai gravando esses eventos. Ele usa uma operação de append event, que grava o evento, mais o state delta, que são os dados daquele evento. Por exemplo, o agente, principalmente o subagente, acaba produzindo um resultado. Nós podemos ter uma output key, vamos supor que seja XPTO. Então, esse XPTO...

**[05:15]** acaba fazendo parte do state e de outras coisas também que podem ter sido definidas nas tools. Então, é o estado ali do evento. Ele não muda. Mas esse state também está presente dentro da sessão. Esse aqui é o que é o atual, considerando que eu estou no estágio atual daquela sessão. Estou aqui na minha última mensagem. Então, eu tenho qual é o estado geral. Mas cada evento tem o seu estado congelado. Assim, nós conseguimos fazer... a construção, então ele vai fazendo o armazenamento. E aí, nós temos uma cardinalidade, porque nós sempre olhamos bem para banco de dados, nós podemos falar que uma sessão tem N eventos que aconteceram, obviamente, nessa sessão que nós vimos ali, tem 14 eventos, e uma invocação, ela faz parte, obviamente, de uma sessão, mas ela tem também os seus N eventos, porque vendo aqui no trace, essa invocação que aconteceu, essa que está aqui, quando eu digitei o cliente 123, que vai acabar desencadeando na chamada de listar faturas e até o finish task, que vai ser uma outra tool que é nativa do ADK, nós temos vários eventos que estão acontecendo aqui.

**[06:49]** Nós temos o evento da mensagem do usuário, então, userMessage. Temos a resposta da LLM, que é o functionCall, que ele está pedindo. Olha, chama aí a listafaturas. Mas temos também o functionResponse, que é a resposta da tool. Então, veja que interessante. Só nesse invocationId, eu já tenho esses três aqui. Logo de cara, porque sempre que eu tenho uma tool, eu tenho o functionCall e o functionResponse. Posso ter outros N. Um invocation tem N eventos.

**[07:39]** Então, nós podemos ter uma visibilidade interessante sobre o que está acontecendo. O runner é o orquestrador da invocação, ele gera o objeto, o agente invoca, vai recebendo a resposta da LLM, chama tools e a partir disso os eventos são gerados e o runner vai gravando à medida que eles vão sendo gerados. Aqui embaixo, nós temos uma cascata da invocação que mostra com mais detalhes tudo o que está acontecendo. Então, temos o usuário que acionou o runner via run async e mandou uma nova mensagem. Então, o runner gera o invocation ID, carrega a sessão e grava esse primeiro evento, que é a mensagem do usuário. Então, ele gera o invocation context.

**[08:32]** Aciona o agente, que no caso seria o coordenador, mas aqui nesse ponto, quando ele gera o invocation context, ele aciona o session service e já salva os eventos no banco de dados. Ele faz um append event, ele vai adicionando os eventos lá na tabela do banco de dados. Quando chega no agente, ele faz uma operação de contexto .agent igual a self, que é o this do Python, apenas para falar que ele é o agente que está rodando no momento, apesar de o contexto já vir com o agente. Mas imagine que eu possa ter um transferToAgent, então mudo o controle, então isso aqui sempre garante que eu vou ter o agente correto no contexto da invocação.

**[09:24]** Aí tem uma classe chamada BaseLLMFlow, que ela vai repetir, vai fazer um loop, até que nós tenhamos um isFinalResponse. Lembrando que o isFinalResponse não é uma propriedade, ele é apenas um método em que nós fazemos algumas verificações. Verifico algumas coisas do evento, está vendo aqui em cima o evento? Verifico algumas propriedades para saber se esse evento é a resposta final do agente. Então, a cada execução que nós fazemos, vai se rodar esse run onStepAsync, que vai chamar o generateContent, ou seja, aqui ele vai fazer a chamada para a LLM, e nós vemos esse generateContent aqui, que nós chamamos e recebemos a resposta.

**[10:24]** Então, quando o agente retornou um resultado, ele pode ter retornado um function call, então vai fazer com que o agente execute esse function call. Então, aqui também é gerado um evento. Então, eu tenho sempre... Eu volto aqui novamente para o agente. O agente que vai acabar invocando essa tool. Aí a tool recebe uma resposta. Aí eu venho aqui para cá novamente e chamo o LLM de novo. O LLM vai me dar uma resposta, no caso agora vai ser a final. Então, ela é retornada para o usuário. Então, isso aqui roda. Apenas uma comunicação com o LLM.

**[11:17]** Se foi para a tool, vai voltar aqui novamente e vou executar de novo. Ah, pedi para fazer outra coisa, aí volta de novo até que eu tenha a resposta final. Então, ele vai gravando o que for necessário. Então, ter a visibilidade de tudo isso aqui é interessante. Relacionado com os eventos que nós vemos aqui, nós temos noção de tudo que está... acontecendo. Nós já vimos esse comportamento que quando a tool vai ser executada, como essa aqui que foi executada, temos a resposta que ele pediu um function call.

**[12:06]** Então isso aqui vai gerar um evento. Quando ele executar a tool, vamos ter o function response. Você pode ver esses detalhes, mas aqui em Trace a gente consegue ver. Nós já tínhamos visto isso no curso. Então tem essa cadeia de eventos que sempre vai sendo remontada. Como o invocation context é um objeto para aquela invocação, então imagine que eu parei o meu agente e voltei no dia seguinte a conversar com ele naquele mesmo session ID. Então, essa próxima mensagem que eu enviar aqui vai ser a mensagem com todos os eventos agregados. Ele vai juntar. Nós podemos ver.

**[13:05]** Por exemplo, nessa mensagem, que dá para marcar aqui, nós temos o System Prompt, as Tools e mais todas as partes de comunicação. Então, com isso, ele sempre é efêmero, ele sempre gera a parte das informações existentes.

---

← [Persistência da sessão no banco de dados](../m08-session-app-and-runners/fc10-m08-a10-persistencia-da-sessao-no-banco-de-dados.md) · [States](../m08-session-app-and-runners/fc10-m08-a12-states.md) →
