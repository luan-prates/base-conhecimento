---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Model Context Protocol (MCP)"
modulo: "Módulo 07"
aula: 2
titulo: "INDO ALÉM EM SERVICORES MCP: DIFERENTES TRANSPORTS E IDEIAS PARA SEU PRÓXIMO SERVIDOR"
formato: video
duracao: "04:41"
status: transcrita
video_id: "69c41a4eb03302c3295c3b59"
temas: []
---

# INDO ALÉM EM SERVICORES MCP: DIFERENTES TRANSPORTS E IDEIAS PARA SEU PRÓXIMO SERVIDOR

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Model Context Protocol (MCP)](../d03-model-context-protocol-mcp.md) › [Módulo 07](d03-m07.md)

← [PUBLICANDO SERVIDORES MCP EM NPM REGISTRY (PUBLICO) E VERDACCIO (PRIVADO)](../m07/d03-m07-a01-publicando-servidores-mcp-em-npm-registry-publico.md) · [CRIANDO UM AGENTE PARA GERENCIAR OPERAÇÕES DE CLIENTES COM NOSSO CUSTOMERS MCP SERVER E LANGCHAIN.JS](../m08/d03-m08-a01-criando-um-agente-para-gerenciar-operacoes-de.md) →

## Transcrição

**[00:08]** Antes da gente finalmente integrar nossa aplicação eu quero deixar claro que existem outras formas também de transportar o seu MCP aqui nós fizemos com STDAIO ou seja 1 pacote npm que é executado no terminal no ambiente do cliente final mas você pode ter outras opções também então olhando a própria documentação você pode ver lá os tipos de formato como funcionam mas aí como a gente falou o padrão é o STDAIO né como a gente sempre executa aí via npx e vai executar na máquina do cliente então aqui tem exemplo também Tem 1 forma de você fazer o string do http, ou seja, dado sob demanda, como eu falei pra você, às vezes eu quero usar MCP pra processar vídeo sob demanda, processar áudio sob demanda, eu consigo também usando 1 outro tipo de transporte, você tem exemplos aqui também já para integrar e já vira aula para você aí é estender o conhecimento e tem por fim também o Server Cent events ou seja cara você pode receber dados ali do cliente servidor como se fosse request e response entre servidores esse aqui é 1 pouco mais complexo da gente trabalhar mas funciona bem legal também é pra te dar mais exemplos da onde usaria esses caras né vou deixar também como adicional pra você ir atrás entender como tudo isso funciona é olhar pro grafana né no próprio grafana a gente vê lá na configuração do MCP dele que tem lá o server Cent Events Então você consegue ter 1 URL dele nesse caso específico a URL dele vai tá rodando dentro do nosso docker Então você consegue manipular ele e receber esses dados

**[01:49]** sob demanda e fazer ali ele fazer a comunicação de várias e várias chamadas a partir dele outra coisa que pode fazer também é além de você usar o próprio npm pra você poder hospedar o seu serviço se você quisesse hospedar o seu MCP num docker você também poderia então aqui por exemplo ó se você tiver usando docker você poderia passar o comando docker cada comando do docker aqui e a envi do projeto Eu pessoalmente prefiro não usar o Docker nessas situações porque eu acho muito mais fácil 1 usuário comum ter o NoJS instalado e a gente conseguir baixar 1 npm ou a gente conseguir baixar 1 TypeScript por fora do que forçar ele a baixar 1 Docker né? Então aqui o grafana obrigatoriamente quem usa grafana já tá ligado ali de DevOps de serviços e e usar ferramentas externas mas naturalmente dependendo do servidor MCP que você for criar você não vai encontrar isso então é muito importante você dar 1 olhada porque pô como eu te mostrei cara tem 1 mundo de coisas que você pode ver em MCP eu foquei no máximo aqui em mostrar o que que você provavelmente vai fazer no seu dia a dia na minha empresa hoje a gente não tem mCP via http a gente usa o nosso mCP via npm também porque a gente tem o nosso mCP privado Beleza? Então fica bem legal de você trabalhar tem vários e vários exemplos mas a ideia é que você estenda cada vez mais esses exemplos. 1 outra coisa que você pode verificar como eu já mencionei é o nosso ossom mCP Servers né? Então eu vou colocar aqui

**[03:30]** ó ossom mCP Servers então sempre que você está buscando alguma coisa sempre joga esse ossom alguma coisa, que você vai encontrar 1 lista de coisas que você pode manipular no seu sistema operacional, integrar com ferramentas externas e começar a integrar com coisas realmente do seu dia a dia. Hoje por exemplo eu integro com ferramenta de gerenciamento de projetos como o ZenHub no nosso caso, integra com Trello, entrega integra com Slack algumas pessoas já vi integrando também com o Teams, e aí você pode pensar que tudo da sua vida pode virar 1 evento né então recebi 1 notificação externa, eu leio esse evento, envio 1 email, atualizo a minha agenda atualizo 1 documento ou estou fazendo várias reuniões gero 1 resumo cara o mundo está incrível pra AI integrada beleza? Então aqui fica alguns temas pra você realmente ir mais a fundo pra gente buscar então bora pra próxima aula que eu quero mostrar pra você como usar esse nosso mcp direto no nosso len change jaz como se fosse qualquer outro servidor mcp que já usamos por aqui.

---

← [PUBLICANDO SERVIDORES MCP EM NPM REGISTRY (PUBLICO) E VERDACCIO (PRIVADO)](../m07/d03-m07-a01-publicando-servidores-mcp-em-npm-registry-publico.md) · [CRIANDO UM AGENTE PARA GERENCIAR OPERAÇÕES DE CLIENTES COM NOSSO CUSTOMERS MCP SERVER E LANGCHAIN.JS](../m08/d03-m08-a01-criando-um-agente-para-gerenciar-operacoes-de.md) →
