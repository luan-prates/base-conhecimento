---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 3
titulo: "O artefato App"
duracao: "07:26"
status: transcrita
conteudo_id: 18478
video_id: "5946736f-8f08-43fb-8738-8e3cbd5f3810"
temas: []
---

# O artefato App

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [Primeiro execução personalizada de um agente](../m08-session-app-and-runners/fc10-m08-a02-primeiro-execucao-personalizada-de-um-agente.md) · [Primeiro contato com o padrão async](../m08-session-app-and-runners/fc10-m08-a04-primeiro-contato-com-o-padrao-async.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos conhecer o app, que é outro conceito fundamental do ADK, que vai trabalhar junto do Session Service e do Runner. Foram os dois elementos que nós conhecemos na última aula, essenciais para que nós possamos fazer a nossa execução personalizada. Este app, ele acaba envolvendo a gente. Como nós não o definimos de forma personalizada, quando o Runner foi criado, ele internamente acaba criando esse app, mas nós podemos criá-lo de forma personalizada. Veja só. Nós vamos criar, na verdade importar, de google.adk.apps a classe app. E aqui eu vou definir o app.

**[00:51]** Neste app passamos qual é o root agent que já está importado ali em cima, então root agent igual a root agent, e qual é o nome dele. Pode ser operador, conta, como nós definimos ali no runner. Com ele definido, podemos passar apenas app igual a app. Vai ter alguma diferença na hora de executar? Vai porque eu tenho que tirar esse agent igual a root agent, porque agora ele fica somente no app. Não vai ter nenhuma diferença.

**[01:40]** Nós vamos ver aqui que ele vai mandar aquela mesma mensagem, por favor informe o seu ID de cliente. E a questão é, o que é esse app? Por que ele está presente aqui? Qual é a vantagem dele? Vamos navegar para a classe e aqui nós já conseguimos ver uma série de propriedades, como model config, name nós usamos e root agent, que são as obrigatórias. Mas temos plugins, events, compactation config, que é para trabalhar com a compactação dos eventos. Provavelmente você já viu compactação no seu agente de codificação para poder reduzir a janela de contexto. Temos configurações de como esses eventos vão sendo compactados à medida que a janela de contexto vai acontecendo.

**[02:33]** ContextCacheConfig, que é o cache que vai acontecer lá com o LLM, eu poderia colocar quanto tempo que ela vai fazer e outras configurações também. ResumabilityConfig, que é a capacidade de retomada. Vamos pegar aqui o Cloud Code para dar como exemplo. Eu posso mandar uma mensagem qualquer. Na verdade, já aconteceu muita coisa aqui, tool call e mais uma série de outras questões, se eu fechar essa janela e abrir novamente, nós podemos fazer uma retomada. Dá para fazer também com Cloud menos R passando ID, enfim, tem várias formas. Mas também...

**[03:26]** eu posso retroceder ao momento anterior. Então, se eu mandei uma outra mensagem, eu posso voltar lá para o Olá. Então, eu desfiz tudo o que eu fiz antes. Então, isso aqui controla como nós vamos fazer essa capacidade de retomada, de continuar de onde parou, de retornar para onde nós estávamos anteriormente. Então, olhando para tudo isso, não tem muitas coisas nesse app. Esse base model aqui, na verdade, ele é apenas de uma biblioteca chamada Pydantic. Que está presente junto nesse ecossistema do ADK, que é apenas para poder te ajudar a definir as propriedades e validá-las. Enfim, é uma biblioteca bem famosa já na comunidade Python. Então, o app define informações de como que essa aplicação agêntica vai se comportar.

**[04:15]** Então, veja, ele está definindo questões de cache, de retomada. Plugins que controlam como os agentes vão ser executados, eu poderia colocar ali um plugin de debug, de monitoramento, monitoramento, enfim. Imagine que tudo isso aqui poderia ser definido no agente, mas ia ficar sobrecarregado, e também o agente tem os seus subagentes, eu teria que ficar responsável por ficar replicando, ia ficar muito confuso. Então, o app só define como esse projeto agêntico tem que executar. O que o runner vai fazer é extrair essas informações, é uma classe apenas que tem essas informações, ela não faz mais nada.

**[05:05]** Ela vai pegar essas informações, tem até uma validação aqui, na verdade. Ela vai pegar essas informações, olha, entendi que tem esses plugins, etc., ele vai lá, o runner é responsável por criar o contexto da invocação, replicar tudo isso, enfim. Então, o runner que está sendo aqui o... o orquestrador da execução dos agentes. Então, isso precisa ficar muito claro na sua cabeça. Então, o app é um conceito de como você está montando a sua aplicação agêntica, com todas as configurações que você precisa, sem se preocupar em replicar nada para ninguém. Você não define essas questões nos seus agentes.

**[05:51]** Então, isso se replica para todo lado. Imagine que você tem um plugin de monitoramento. Você só... chega aqui em plugins, passa o seu log plugin, ou o que seja, você vai colhendo os eventos que vão acontecendo, vai registrando em qualquer ferramenta que você tenha, enfim, utilizando já os conceitos que nós já sabemos. Nós vamos ir mexendo ainda com esse runner, vai ficando cada vez mais claro, nós vamos aprofundando cada vez mais, mas aqui nós já entendemos como que as coisas funcionam. E aqui eu já acho interessante que... Vendo isso da forma que é, você já começa a relacionar com o que está acontecendo por trás na sua ferramenta.

**[06:43]** Como você acha que está acontecendo aqui no Cloud Code? É muito parecido. Você tem a sessão, vai ter capacidade de retomada, tem essas definições que são replicadas entre os agentes. Quando você está lá no ChatGPT, Cloud AI, Open Code, qualquer coisa funciona exatamente da mesma forma. Então... Se eu tenho que fazer algumas configurações personalizadas, eu defino esse app, mas ele não é obrigatório, como nós fizemos na aula anterior. Mas a tendência é que você faça a definição dele até mesmo para deixar já abertas as configurações que podem ser passadas.

---

← [Primeiro execução personalizada de um agente](../m08-session-app-and-runners/fc10-m08-a02-primeiro-execucao-personalizada-de-um-agente.md) · [Primeiro contato com o padrão async](../m08-session-app-and-runners/fc10-m08-a04-primeiro-contato-com-o-padrao-async.md) →
