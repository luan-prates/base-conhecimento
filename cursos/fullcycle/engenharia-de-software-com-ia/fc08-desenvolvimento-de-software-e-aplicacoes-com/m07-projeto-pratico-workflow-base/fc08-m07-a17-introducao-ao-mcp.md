---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 17
titulo: "Introdução ao MCP"
duracao: "10:35"
status: transcrita
conteudo_id: 17693
video_id: "a7f48179-45af-44b5-bf9f-c1ef8ba6c1b0"
temas: []
---

# Introdução ao MCP

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Confrontando rules e skills](../m07-projeto-pratico-workflow-base/fc08-m07-a16-confrontando-rules-e-skills.md) · [Workflow dos servidores MCP do projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a18-workflow-dos-servidores-mcp-do-projeto.md) →

## Resumo da plataforma

### Model Context Protocol
Model Context Protocol (MCP) é um padrão aberto para conectar uma LLM a capacidades externas sem obrigar o modelo a conhecer diretamente cada API, banco de dados ou ferramenta. O ganho central está em transformar acessos externos em uma interface padronizada, consumida por clientes como Claude Code, Claude Desktop, Cursor ou VS Code. Isso reduz improvisação do modelo, melhora a segurança operacional e evita gastar contexto explicando manualmente como cada integração funciona.

### Por que o MCP existe
Uma LLM, sozinha, não executa consultas em banco nem integrações externas de forma nativa; ela apenas infere texto e pode tentar montar chamadas com base no contexto disponível. Esse caminho é caro em tokens, lento em sessões longas e perigoso quando exige credenciais ou detalhes sensíveis da infraestrutura. O MCP existe para deslocar essa responsabilidade para um software intermediário preparado para expor capacidades de forma controlada.

### Arquitetura cliente-servidor
O lado que hospeda as capacidades externas é o MCP Server; o lado integrado à ferramenta de IA é o MCP Client. O cliente descobre o que o servidor oferece, envia solicitações e devolve os resultados para a LLM dentro do fluxo de interação. A comunicação pode ocorrer por HTTP, Server-Sent Events ou STDIO, mas o modelo mental permanece o mesmo: o cliente pede, o servidor executa ou consulta, e a resposta volta ao modelo.

### MCP Server como adaptador de contexto
Retomando o cenário de integrações como GitHub, a LLM não precisa chamar a API do serviço diretamente. Em vez disso, ela conversa com um MCP Server que já conhece a integração e entrega exatamente o contexto necessário para aquela operação. Esse servidor atua como uma camada de adaptação entre a ferramenta externa e o consumo pela LLM, encapsulando detalhes técnicos e reduzindo a necessidade de inferência livre.

### Os três artefatos do protocolo
Um servidor MCP pode expor três tipos de artefatos: Tools, Resources e Prompts. Tools representam operações executáveis; Resources representam dados ou documentos consultáveis; Prompts representam instruções reutilizáveis fornecidas pelo próprio servidor. Essa separação organiza claramente o que é ação, o que é leitura de contexto e o que é aceleração de tarefas por meio de templates de prompt.

### Tools
Tool é uma capacidade executável exposta pelo servidor, normalmente com entrada e saída bem definidas. A LLM escolhe uma Tool quando infere que precisa realizar uma ação, como consultar, processar ou transformar dados. O valor está em substituir comandos improvisados por operações explícitas, com contrato mais previsível e menor ambiguidade.

### Resources
Resource expõe conteúdo para leitura, não comportamento executável. Ele serve para disponibilizar documentos, estados, registros ou qualquer dado que a LLM precise consumir como contexto estruturado. A diferença para Tool é decisiva: em Resource, o servidor entrega informação; em Tool, ele realiza uma operação.

### Prompts
Prompt, no contexto do MCP, é um artefato reutilizável publicado pelo servidor para orientar tarefas recorrentes. Um servidor ligado ao GitHub, por exemplo, pode oferecer um prompt para redigir uma pull request com estrutura adequada e boas práticas de descrição. Isso padroniza interações frequentes e reduz a necessidade de o usuário ou a LLM reconstruírem instruções do zero.

### Discovery e seleção de capacidades
Antes de usar um servidor, o cliente executa um processo de discovery para identificar quais Tools, Resources e Prompts estão disponíveis. Esses metadados precisam chegar ao contexto operacional da LLM para que ela saiba o que pode acionar. O problema histórico era o volume: muitos servidores e muitas Tools inflavam a janela de contexto, o que tornava o uso menos eficiente.

### Janela de contexto e ativação seletiva
Lembra da preocupação anterior com economia de contexto em skills e regras: aqui o mesmo princípio reaparece na seleção de capacidades externas. Ferramentas mais modernas evitam enviar tudo para a LLM e filtram apenas os artefatos correlacionados com a solicitação atual. Mesmo assim, a escolha dos servidores MCP continua sendo uma decisão de arquitetura, porque excesso de integrações disponíveis pode degradar custo, foco e previsibilidade.

### Aplicações no fluxo de desenvolvimento
Servidores MCP úteis para desenvolvimento vão além de integrações com GitHub e APIs corporativas. Há servidores para navegador e Developer Tools, permitindo inspeção de elementos, apoio a debug e interação com ambientes de teste; isso se conecta naturalmente ao uso de ferramentas como Playwright, já referenciado antes. O efeito prático é ampliar a capacidade operacional da LLM em refatoração, debugging e testes sem transferir para o modelo a responsabilidade de conhecer cada integração em baixo nível.

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre Model Contact Protocol. Eu quero explicar o que significa esse protocolo, porque ele é um dos pilares para que você possa estender os recursos que o seu modelo pode acessar. E nós temos que entender não só como ele funciona, mas as motivações também. Então nós vamos nos preocupar com essa parte aqui. mas ainda temos duas coisas a serem configuradas na nossa fundação que não precisam ser configuradas agora, que são as skills de planejamento de fase e de research que nós vamos deixar para o momento na hora que nós formos implementar a primeira funcionalidade do sistema. Mas nós temos dois servidores MCPs a serem configurados, nós vamos configurar isso na próxima aula, mas eu quero que você preste atenção exatamente...

**[00:56]** nos porquês. O MCP foi criado pela ANTROP, que significa Model Contact Protocol, ou protocolo de contexto do modelo, para que nós possamos estender esse contexto do que o modelo pode fazer no final das contas. Temos um site desse padrão, que é esse Model Contact Protocol. Você pode acessar. É um padrão aberto, quaisquer ferramentas vão utilizar, quaisquer frameworks que trabalham nessa parte de IA vão dar suporte a isso. E logo aqui de cara tem essa imagem que demonstra como que esse protocolo funciona. Então nós temos quaisquer ferramentas como Cloud Desktop, Cloud Code, a sua IDE, o cursor, o VS Code, qualquer coisa assim, que vai comunicar com uma LLM.

**[01:54]** Ele usa esse protocolo para acessar coisas externas, como bancos de dados, APIs externas como o do Git, do Sentry, Microsoft, Google, tudo isso vão ter servidores MCPs, ou coisas de produtividade, Slack, Google Mapas, enfim. Nós temos que pensar que o LLM... não sabe fazer diretamente uma consulta com o banco ou acessar APIs externas. Se você começar a fazer uma interação com ele, ele vai fazer inferências e vai acabar fazendo os comandos corretos. Mas aí também vão entrar questões de segurança, nós vamos passar a senha do banco de dados para ele poder fazer esse acesso, essa senha vai acabar entrando lá no modelo.

**[02:43]** Mas também, até ele fazer essas inferências do que ele tem que fazer, imagine em toda a sessão... Ele vai ter que entender a chamada, quais são os endpoints, como que ele tem que fazer as coisas. Você vai gastar uma série de tokens. Então, isso iria atrasar qualquer comunicação externa que fosse necessária ao nosso uso ali do dia a dia com as sessões que nós abrimos. Então, para isso serve esse MCP. Um padrão para estender a IA. permitindo que ela acesse esses recursos de forma mais segura. Então, sempre nós vamos ter na frente dessas ferramentas, qualquer coisa que a gente vá acessar, um software, que a gente chama de MCP Server.

**[03:36]** E quem está acessando, manipulando a IA, a gente chama de MCP Client. Então, nós temos uma arquitetura cliente-servidor. E existem várias formas... do cliente se comunicar com o seu servidor MCP, como HTTP, Server Center Events, STDIO. Isso depende do tipo do servidor MCP, da máquina que você está, enfim. Mas, no final das contas, é sempre um cliente fazendo uma solicitação. Nós temos um MCP Server para o GitHub, que você pode rodar na sua máquina. Então, a questão é que, ao invés da IA ficar acessando a API do GitHub, diretamente ela vai comunicar com esse servidor MCP que está mais preparado para entregar o contexto que a IA precisa.

**[04:30]** Eu gosto de mostrar um exemplo para deixar bem claro como funciona esse MCP Server. É um novo software que você está criando que não tem nada além, ele só tem essa padronização do protocolo. Nós implementamos um software que tem... Três tipos de artefatos que o MCP provê, ele define. Tools, Resource e Prompt. Olha só esse software em Python. Então eu poderia rodar isso aqui que vai expor uma Tool, um Resource e um Prompt. Com a Tool é uma operação que eu posso fazer, eu recebo dados, processo alguma coisa, retorno alguma coisa ou apenas recebo esses dados, consulto e retorno.

**[05:20]** É uma ferramenta que permite que esse servidor estenda qualquer comportamento. Já com o resource, eu posso expor documentos, dados que a LLM vai consumir. Enquanto na tool são operações que, quando ela entende que tem que fazer alguma coisa, ela invoca essa ferramenta, já em resource são apenas dados, eu não faço nenhuma operação. Então, vamos supor que o GitHub... tenha dados pertinentes sobre qualquer coisa, eu poderia ter os resources. Ele passa o nome do recurso, ele vai lá e retorna aquele conteúdo. E já em prompts, um servidor pode expor prompts úteis. Imagina que eu estou no GitHub, poderia expor prompts para criar uma pull request, boas práticas na hora de você criar uma descrição.

**[06:13]** Você pode passar dados e ele te retorna um prompt que você vai acabar executando no seu servidor. Então, imagine que você está interagindo com a sua ferramenta de codificação, seja Cloud Code ou qualquer outra, esses servidores MCPs, eles são identificados por essa ferramenta, então ele descobre que, ah, tenho aqui determinadas tools, eu posso ter N tools, posso ter N resources, posso ter vários prompts. Então, é passado isso para a LLM e aí ela decide o que chamar. Então, nós podemos colocar metadados aqui. Então, essa tool vai consultar alguma coisa. Então, quando o usuário está pedindo, manda uma mensagem, ele infere, ah, preciso consultar isso. Então, eu tenho uma tool, eu tenho um resource ou posso usar um prompt para poder desempenhar essa situação.

**[07:09]** Eu coloquei uma imagem que representa exatamente isso que nós estamos falando. Aqui embaixo, nós temos um diagrama que mostra o funcionamento. Então, você é usuário, faz um prompt lá para a sua ferramenta, seja o cursor, O Cloud Code ou qualquer coisa assim. Então, é passado o prompt mais essas tools disponíveis e os outros recursos também. Nesse processo, já aconteceram outras coisas de identificar, chama discovery, você faz o discovery do seu servidor MCP e sabe quais recursos ele tem. Então, a LLM recebe isso. Ela infere que tem que fazer uma chamada de uma tool com os determinados argumentos.

**[08:00]** Então, volta para a sua ferramenta, para o MCP Client. E ele sabe que ele tem que invocar essa tool. Então, ele vai lá e faz a invocação para o MCP Server. Se o MCP Server estiver conectado com API, ele vai lá e faz a chamada, a API devolve a resposta para ele. Então, o MCP Server devolve o resultado para o Cloud Code, para a ferramenta, e ela manda o resultado para a LLM, e a LLM manda o resultado de volta, infere que ela tem que fazer outras chamadas também. Então, esse aqui é o diagrama de sequência. para mostrar como que as coisas funcionam. Isso aqui são sistemas se comunicando, mas a questão é que o MCP precisa saber das suas potencialidades, do seu potencial.

**[08:51]** E para ele saber dessa potencialidade, essas informações dos MCP servers, têm os metadados, isso é passado para o contexto dele. Então isso acaba enchendo o contexto dele. Isso já foi um problema mais para o passado, porque se você tivesse muitos servidores MCPs plugados aqui na sua ferramenta, tinha que fazer o discovery e vamos supor que tinha 200 tools incluídas. Tinha que passar sempre essas 200 tools lá para a LLM para ela saber o que existe. Então, inflava a janela de contexto. Hoje já temos isso resolvido porque você só passa as tools que são... tem um processo inteligente de identificar quais são as tools correlacionadas. Se eu tenho 200 tools identificadas nos meus 50 servidores MCPs, eu só preciso de 4, então só passa 4, mas isso depende da ferramenta também.

**[09:46]** Então nós devemos tomar cuidado, escolher muito bem quais servidores MCPs nós vamos adicionar ali no nosso contexto. Às vezes você tem vários servidores MCPs, mas você só ativa alguns. Mas a questão é que existem vários, não somente esses que a gente está falando de GitHub, existem para o Chrome, para que a LLM consiga acessar o Developer Tools, acessar os elementos, conseguir fazer debug, entender os elementos que estão na tela. Existem muitos servidores MCPs úteis que... quando nós estamos falando de desenvolvimento, vão fazer total diferença para que você faça refatoração, debugging, testes e etc. Nós já vimos a questão ali do Playwright. Então, aqui está a nossa introdução ao MCP.

---

← [Confrontando rules e skills](../m07-projeto-pratico-workflow-base/fc08-m07-a16-confrontando-rules-e-skills.md) · [Workflow dos servidores MCP do projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a18-workflow-dos-servidores-mcp-do-projeto.md) →
