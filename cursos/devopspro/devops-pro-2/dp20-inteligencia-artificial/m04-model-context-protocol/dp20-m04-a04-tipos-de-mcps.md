---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Model Context Protocol"
aula: 4
titulo: "Tipos de MCPs"
duracao: "08:02"
status: transcrita
conteudo_id: 1348
video_id: "e697da74-3af7-4127-891c-c76a8d4eb8a5"
temas: []
---

# Tipos de MCPs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Model Context Protocol](dp20-m04-model-context-protocol.md)

← [Arquitetura do MCP](../m04-model-context-protocol/dp20-m04-a03-arquitetura-do-mcp.md) · [Repositórios MCP](../m04-model-context-protocol/dp20-m04-a05-repositorios-mcp.md) →

## Transcrição

**[00:00]** Ok, baseado nesse modelo aqui de arquitetura, o client MCP, o servidor MCP e também as ferramentas, eu tenho também a forma de conexão no meu MCP, como eu vou me comunicar com o meu MCP Server. O MCP Server pode ser comunicado, pode ser gerada aqui a comunicação com ele de duas formas diferentes. Eu posso me comunicar aqui com o MCP Server utilizando o STDIM e o STDOUT, que é o STDIO, o Standard Input e Output. ou eu posso me comunicar com o MCP Server utilizando conexão HTTP, utilizando conexão Stream com HTTP, certo? Então eu tenho a comunicação mais local utilizando STDIO e também a remota utilizando HTTP, certo? Então o STDIO Ele é mais utilizado quando você vai executar o seu MCP Server aqui de forma local. Você vai rodar tanto a sua aplicação quanto o MCP Server de forma local na sua máquina.

**[01:17]** Você vai ter os dois sendo executados e aí o client MCP ele vai escrever as mensagens utilizando aqui JSON no STDIM do processo e ele vai receber aqui o retorno utilizando o STDOUT. Então o client escreve no STDIM do servidor no MCPServer e ele vai receber ali o STDOUT. e eu posso ter aqui os meus logs também no stder para saber o que está acontecendo. Quando é que eu recomendo que você utilize esse modelo local, esse mcp server local? Quando você estiver rodando tudo de forma local na sua máquina. Por exemplo, eu tenho um cluster kubernetes que eu vou me conectar. Esse cluster kubernetes você vai se comunicar utilizando o kubectl na sua máquina.

**[02:13]** Se você já tem o KubeConfig, se você já tem o KubeCTL instalado na sua máquina, você pode rodar o MCP Server localmente e ele vai conectar ao cluster Kubernetes. Ah, Fabrício, eu quero disponibilizar esse cluster Kubernetes para diversos usuários diferentes que vão utilizar diversas ferramentas de IA diferentes. você não vai utilizar esse modelo. Utiliza local só quando você estiver trabalhando com recursos locais. Um outro exemplo que eu gosto de dar aqui de uso de MCP Server local é o MCP de FireSystem. Você ter ali o MCP Server conectado ao FireSystem, o sistema de arquivos da sua máquina. Você quer que a IA acesse os arquivos da sua máquina, acesse aí o File System, você pode fazer isso. Um outro MCP Server que tem disponível, não sei se você já testou, mas existe um MCP Server para você conectar a sua IA no Google Chrome. E aí a IA navega pelo Chrome, acessa site, pega ali informações e tudo mais.

**[03:14]** é um exemplo de uso local também. Então, cara, você vai utilizar recursos locais, você vai utilizar ferramentas CLI, você está fazendo desenvolvimento, ou você quer ter ali uma comunicação com o MCP Server que tenha uma baixa latência, que tenha um tempo de resposta rápido. Cara, se isso é um fator crítico, utiliza aqui de forma local, certo? Então, você Sempre que você quiser trabalhar de uma forma mais independente e também mais segura, porque você está rodando tudo ali de forma isolada na sua máquina, utiliza esse cara. Então você tem uma série de vantagens. Performance, simplicidade, segurança, porque você está rodando tudo local. Você não precisa de muita configuração adicional. Você vai ver que isso é bem simples de fazer. Você vai ter uma gestão do ciclo de vida também do seu MCPC da sua aplicação.

**[04:09]** muito mais controlada quando você roda local. E eu tenho também uma série de desvantagens. É claro, você disponibilizando o local, só você vai ter acesso. Você não tem ali a disponibilidade para outras pessoas. Você vai ter um acoplamento maior, porque junto com a sua ferramenta de IA, você vai ter que rodar o MCP Server na sua máquina. você não vai conseguir escalar o seu serviço de MCP, porque vai também estar na sua máquina. E, cara, se o servidor MCP aqui morrer, se você tiver aqui um processo rodando, a comunicação é via STDI em STD out, você não tem persistência e nem controle de sessão. Então, esse modelo aqui é realmente utilizado para ser executado de forma local, beleza?

**[05:00]** Já a conexão Streamable HTTP, a conexão remota utilizando HTTP, você vai trabalhar utilizando uma das formas mais conhecidas hoje no mercado de comunicação remota, que é o HTTP. Mas aqui você ainda tem um plus, que você vai fazer uma conexão de forma bidirecional utilizando o streaming. Ele vai trabalhar aqui basicamente como um WebSocket. Você vai se comunicar aqui, vai ter a comunicação direta e vai utilizar conectado diretamente com a sua ferramenta de IA. Então, com isso, você tem um endpoint, você tem um server que vai ser disponibilizado para várias ferramentas diferentes. E aí, com isso, você consegue ter também gerenciamento de múltiplas sessões, onde você vai se conectar com o client, vai ser criada uma sessão de usuário e aí você vai se comunicar com esse serviço e aí você acaba tendo também um contexto de usuário aqui nessa comunicação via HTTP certo agora tem um ponto aqui muito importante eu acabo tendo uma latência maior porque pô eu tô trabalhando aqui de forma remota E aí, isso também faz com que você acabe tendo o seu recurso aqui exposto de forma aberta, utilizando um endpoint. É claro que você pode fazer mecanismos próprios de autenticação, utilizando aqui tokens, API keys ou ALF.

**[06:46]** mas isso precisa ser implementado. Você precisa ter essa implementação aqui utilizando essa comunicação HTTP, certo? E você vai utilizar ele em servidores remotos, em ambientes de cloud e principalmente quando a gente fala em comunicação de aplicações baseadas em microserviços. E aí você vai ter toda essa série de vantagens de acesso remoto, escalabilidade, as suas sessões. É claro que isso vai trazer uma série de desvantagens como latência, segurança, custo e também a preocupação de escala em relação à aplicação, certo? Então, esse cenário aqui eu gosto de recomendar só quando você está realmente criando um produto, quando você está criando uma solução de plataforma ou algo do tipo.

**[07:38]** Ah, tô rodando local, tô rodando, cara, no Cloud Code e vou me comunicar alguns recursos externos. Cara, utiliza o MCP Server na sua máquina. Ah, Fabrício, mas é difícil de gerenciar. Calma que a gente vai ver isso com mais carinho. Eu vou mostrar pra vocês como resolver esse problema de setup e dependência, beleza?

---

← [Arquitetura do MCP](../m04-model-context-protocol/dp20-m04-a03-arquitetura-do-mcp.md) · [Repositórios MCP](../m04-model-context-protocol/dp20-m04-a05-repositorios-mcp.md) →
