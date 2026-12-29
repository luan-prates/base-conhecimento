---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Model Context Protocol"
aula: 3
titulo: "Arquitetura do MCP"
duracao: "09:27"
status: transcrita
conteudo_id: 1347
video_id: "979cd632-bee6-4ab5-969e-cf4c9e097af9"
temas: []
---

# Arquitetura do MCP

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Model Context Protocol](dp20-m04-model-context-protocol.md)

← [O que é Model Context Protocol ?](../m04-model-context-protocol/dp20-m04-a02-o-que-e-model-context-protocol.md) · [Tipos de MCPs](../m04-model-context-protocol/dp20-m04-a04-tipos-de-mcps.md) →

## Transcrição

**[00:00]** Bom, então agora que você já sabe o que é o Model Context Protocol, o MCP, vamos entender a arquitetura do MCP, como é que o MCP funciona, quais são os componentes responsáveis, como é que eu faço essa comunicação da minha ferramenta de IA, do meu software de IA, para esse MCP e fazer essa comunicação com os recursos externos, com os prompts e tudo mais. Beleza? Então, aqui eu tenho um diagrama que ilustra exatamente como é essa arquitetura. Começa sempre pelo meu host. Aqui, na arquitetura do MCP, eu vou ter o meu host MCP. O que é esse host MCP? Nada mais é do que a minha aplicação. É o meu Cloud Code, é o meu Gemini CLI, é lá o meu Copilot, é ali o meu código em lang chain, é o meu, enfim, é ali quem vai consumir o MCP. E aí, cada host MCP vai ter diversos Clientes MCPs, vão ter diversos clientes MCPs. E o que é esse cliente MCP? É o componente dentro do meu host, dentro da minha aplicação, que vai me comunicar a um MCP.

**[01:25]** Quando a gente fala aqui em MCP, o MCP aí é o protocolo, vai ser a forma de fazer a comunicação. Então, uma aplicação, um host MCP, ele vai ter diversos clients MCPs, porque eu posso me conectar a diversos servers, diversos serviços diferentes de MCP. Por exemplo, eu posso ter um MCP de Kubernetes, um de Prometheus, um do GitHub e por aí vai. E aí, quem é que vai fazer essa comunicação com os recursos e serviços externos? Vai ser o MCP Server, o servidor MCP. Então eu vou ter o Host MCP, que vai ser a minha aplicação. Eu vou ter o Client MCP, que vai ser o cliente, que vai fazer a comunicação com o MCP Server.

**[02:15]** que vai fazer a comunicação com os serviços externos que eu vou me comunicar. Com o Kubernetes, com o Prometheus, com o Lock e por aí vai. Então é dessa forma que eu vou fazer essa ligação entre os componentes. Eu vou ter o Host, que vai executar a IA e vai hospedar os clientes MCPs. eu vou ter o cliente mcp que vai ser responsável por iniciar e gerenciar a comunicação com os mcps servers e fazer a tradução da IA para o protocolo mcp e aí essa conexão é feita de um para um e aí eu vou ter ali os meus servidores mcps que vão comunicar com os meus serviços E aí eu já antecipei aqui antes, mas eu tenho três tipos diferentes de MCP, e aí cada tipo vai ser implementado de maneira diferente. Eu vou ter aqui o meu MCP server de dados, E aí eu posso acessar um servidor de arquivo, como por exemplo, um arquivo PDF, um banco de dados e por aí vai. Eu vou ter aqui o meu MCP Server de ferramentas, que vai fazer a comunicação com APIs, com outros serviços. Pode fazer a comunicação com serviços de várias formas diferentes. E eu vou ter esse aqui de Prontos. O importante é que você saiba o seguinte, Cada MCP vai ter os seus metadados que vão expor exatamente qual é o objetivo desse MCP e também os recursos que ele vai ter disponível. Por que é importante você saber esses tipos diferentes de dados, de ferramenta e de prompt?

**[04:06]** porque cada um deles vai ter uma diferença na implementação. Eu vou fazer a implementação de uma forma diferente e a forma de expor essas informações também vai ser diferente. Fabrício, o que muda na hora de conectar os recursos? Na hora de conectar os recursos, a gente vai ver aqui na prática que não muda muita coisa. Mas é importante que você saiba esses três tipos, você saber que tem os servers, o client que vai fazer a comunicação com o host, para que na hora que você for configurar e na hora que você for consumir, você saber exatamente como fazer. E aí você percebe que essa arquitetura aqui, ela me dá uma série de vantagens em relação ao uso do MCP e ao consumo nas minhas ferramentas. Ela me dá esse desacoplamento, Porque quando eu crio um MCP Server, eu posso ter esse MCP Server disponibilizado. Vou dar um exemplo aqui do próprio GitHub. O GitHub tem um MCP Server disponibilizado nos servidores deles.

**[05:15]** e eu consigo me comunicar com esse MCP Server utilizando várias ferramentas diferentes com apenas um servidor MCP em execução. Então, eu tenho um reaproveitamento, eu tenho um desacoplamento e eu tenho uma centralização. Eu posso, aqui com o Cloud Code, me conectar nesse MCP Server, você pode, da sua casa, também se conectar e todo mundo pode se conectar. É claro que O MCP Server, ele é o que? Ele é um software, ele é um programa desenvolvido em Node, desenvolvido em Python, pode ser desenvolvido em várias linguagens diferentes. Então toda a preocupação aqui de acesso, escalabilidade, segurança, eu preciso ter aqui também.

**[06:03]** certo, mas ele me dá esse desacoplamento, ele me torna possível escalar os meus serviços conectando à inteligência artificial, disponibilizar os meus serviços conectados à inteligência artificial, eu consigo ter um isolamento, reutilização, abstração, E ele também é um serviço agnóstico. Agora, nem tudo são flores. Quando a gente trabalha com MCP, eu tenho também algumas desvantagens e alguns cuidados que eu preciso ter. Primeira coisa, fica claro aqui que eu tenho problemas de latência. Se você tem uma ferramenta de IA que está rodando local na sua máquina e você está acessando esse cara remotamente, você vai acessar o servidor do GitHub ou você vai acessar um MCP server que está rodando em um outro servidor, você vai ter problemas em relação à latência, a tempo de resposta, dependendo do comportamento daquele código ou da arquitetura.

**[07:03]** a distribuição dele na nuvem ou na internet. Você acaba tendo também dependência com comunicação de internet. Eu tenho também uma complexidade inicial. Você fazer esse setup de MCP na sua ferramenta ou no seu projeto, no seu código de agente de IA e tudo mais, é uma preocupação adicional. Você precisa fazer esse setup, conectar no MCP Server. Muitas vezes você vai ter que executar esse MCP Server junto. Você acaba tendo essa dependência entre os serviços. E eu tenho também a questão da conexão aqui, que a conexão vai ser de 1 para 1. Então eu vou ter também uma conexão ali presa, entre aspas, com o MCP Server. Eu já vou adiantar uma outra coisa aqui para vocês. Aqui no caso, no curso, a gente não vai abordar isso.

**[07:56]** mas o debug do MCP Server também não é algo simples de fazer. E um outro ponto também importante é questão de segurança. O servidor MCP Server muitas vezes vai ter acesso a recursos chaves da sua empresa. Quando a gente fala em um servidor MCP de Kubernetes, eu tenho um software que está acoplado a uma IA, que tem acesso a um cluster Kubernetes meu de produção. Cara, isso é um risco. Se você tiver ali uma ferramenta de IA que tem ali algum bug, algum comportamento inesperado, ele pode acabar executando uma ação no seu ambiente que vai gerar indisponibilidade. Você pode acabar tendo dados sensíveis da sua empresa sendo expostos aqui nesse modelo, nesse acesso aqui via MCP. Quando a gente fala em MCP também, o MCP é um software e muitas vezes você quando vai se conectar a serviço, você precisa ter um token, uma chave de API de autenticação. Então é importante você ter muito bem guardado também essas credenciais de acesso para que você não acabe expondo as suas aplicações, as suas ferramentas ou os recursos da sua empresa, certo?

---

← [O que é Model Context Protocol ?](../m04-model-context-protocol/dp20-m04-a02-o-que-e-model-context-protocol.md) · [Tipos de MCPs](../m04-model-context-protocol/dp20-m04-a04-tipos-de-mcps.md) →
