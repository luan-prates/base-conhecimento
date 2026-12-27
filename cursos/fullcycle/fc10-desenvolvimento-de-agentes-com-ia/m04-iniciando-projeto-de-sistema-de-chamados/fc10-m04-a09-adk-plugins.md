---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Iniciando projeto de sistema de chamados"
aula: 9
titulo: "ADK Plugins"
duracao: "07:04"
status: transcrita
conteudo_id: 18564
video_id: "ad5994b5-850f-4c6b-bf1c-7cfc82141e4b"
temas: []
---

# ADK Plugins

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Iniciando projeto de sistema de chamados](fc10-m04-iniciando-projeto-de-sistema-de-chamados.md)

← [ADK Hooks](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a08-adk-hooks.md) · [Introdução aos workflows](../m05-workflows/fc10-m05-a01-introducao-aos-workflows.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre plugins. Plugins é um recurso do ADK que permite colocar os hooks dentro de uma classe. Então nós criamos tudo em loco e podemos reusar através dos nossos agentes. Então dentro de um plugin nós podemos colocar before run, before agent, after agent, before model, podemos colocar um conjunto, para atender alguma necessidade. O legal é que a gente vai reusando ele através dos agentes, ele não é específico para um agente. Eu posso criar um plugin e reusar diante de todos os agentes que eu tenho. Ele serve para que nós possamos mudar comportamento, fazer log dos dados, preparar alguma coisa, interferir. Nós falamos isso na aula anterior, olhando para o BeforeModel, por exemplo.

**[00:57]** Nós podemos ver se um tipo de request vai acontecer. Nós já temos a resposta para ela. Não precisa ir lá para a LLM. Tem também o uso dos eventos, que é muito poderoso. Podemos capturar todos os eventos, fazer log, mudar este evento, adicionar mais dados, adicionar delta de estado, enfim, fazer um monte de coisas. Então, a ideia para mostrar esse plugin funcionando é pegar a ideia da última aula. e criar um plugin para isso. Eu já fiz toda a transformação nesse arquivo aqui de plugins.py com todo o comportamento. É a mesma coisa, porém está em uma classe. Então nós criamos um plugin dando um nome, estendendo de base plugin do próprio ADK, e aí tem que ser definido quais hooks que você vai interceptar.

**[01:52]** Então tem o beforeModelCallback, afterModelCallback e o afterAgentCallback. todos trabalhando em conjunto. A diferença é que antes nós tínhamos aquela variável das requests pendentes, ela ficava fora, agora ela fica dentro da própria classe para poder gerir. Eu até coloquei o isEmptyResponse fora, mas poderia ficar dentro também. Tem o log que tem que ser colocado e o node, que é aquela mensagem para forçar o modelo a responder alguma coisa. Está fora isso que está fora. Tudo poderia ficar dentro, na verdade, do... plugin se a gente quisesse. Mas agora, a forma de encaixá-lo, eu comentei os hooks que eu tinha feito na aula anterior, a forma de encaixá-lo é no app. E essa é uma diferença interessante, porque uma vez que eu tenho o hook no agente, ele fica preso, apesar de eu poder criar uma função que é reusável, a gente consegue até passar uma lista desses callbacks, mas você acaba fazendo assim, que às vezes é um comportamento mais genérico.

**[03:00]** E aí você acaba usando, queimando ali a questão do seu hook interno para colocar um callback. Então, um plugin é bem melhor porque nós conseguimos até mesmo testar esse agente sem esses hooks, porque nós podemos levantar apenas o agente, fazer alguns testes diretos. Inclusive, a gente até consegue falar ali para o Odeka Run e o app. Posso até comentar o app. e não usá-lo. Então, nós colocamos aqui plugins e chamamos o plugin. Então, vamos lá para o plugin de retry do modelo. Temos que iniciá-lo dessa forma. Ele vai exigir que eu coloque um nome, mas o nome nós podemos até passar aqui com init.

**[03:52]** Vamos fazer aqui o self name. Aí podemos dar o nome de Model Retry Plugin. É a identificação dele. Pronto. Então, na verdade, aqui nós podemos colocar o nome igual a nome, porque senão ele vai chiar. Pronto. A gente pode deixar dessa forma aqui o nome ou o próprio nome default. Ok. Então, imaginando que a gente não tem nenhum código como esse aqui, também ia ficar bem melhor.

**[04:43]** Aí agora vem um pouco da luta. Aqui é aleatório. Eu vou tentar novamente brincar com Ticket Receptionist quando acontecer um retry. Nós vamos ver aqui no terminal. Usando o Gemini 2.5 Flash não é tão difícil de fazer. Deu certo até rápido. Então temos aqui o warning e a primeira tentativa. Nós temos cinco tentativas, são muitas. Então esse comportamento está dentro do plugin. Então imagine situações genéricas que você poderia ir reutilizando através do seu agente, e não somente coisas que você poderia reutilizar. Mas nós podemos usar plugins específicos para aquele agente também.

**[05:30]** Então tem um comportamento que você quer mudar, alterar, para não ficar usando os hooks. Pode ser até usar os plugins de forma padrão. Porque fica até legal, a gente consegue testar de forma separada, enfim, nós podemos criar a malha de plugins e adicionar no app. E o plugin tem um comportamento diferente de um hook, que enquanto o hook está intrínseco no agente, o plugin é espalhado para todos os agentes daquele app. Então, como nós temos o Ticket Receptionist e o Ticket Classifier, esse plugin vale para ambos. Enquanto em um callback, imagina, eu coloco aqui, se eu quisesse fazer com que esse comportamento fosse padrão para todos os agentes e não usasse plugin, eu teria que colocar sempre todas as funções em todos os agentes.

**[06:24]** Daria muito trabalho para ficar fazendo até uma lista de quais callbacks nós podemos colocar. Você chega lá no app, declara e pronto. Então, lembra do que nós falamos de o app é o blueprint? Ele cria o contrato, depois o runner fica responsável por espalhar isso para todos os agentes, através da execução do runner. Então, aqui agora nós temos o nosso plugin, ele não é obrigatório, mas eu vou deixar ele aqui como referência para que você lembre do conceito e também possa criar os seus ou até reutilizar esse se você quiser.

---

← [ADK Hooks](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a08-adk-hooks.md) · [Introdução aos workflows](../m05-workflows/fc10-m05-a01-introducao-aos-workflows.md) →
