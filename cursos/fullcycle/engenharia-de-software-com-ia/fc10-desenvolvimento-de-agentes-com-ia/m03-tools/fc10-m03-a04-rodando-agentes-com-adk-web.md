---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Tools"
aula: 4
titulo: "Rodando Agentes com Adk Web"
duracao: "09:49"
status: transcrita
conteudo_id: 18101
video_id: "7ce2c364-5a16-4fd3-8132-8fa75e6eed1f"
temas: []
---

# Rodando Agentes com Adk Web

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Tools](fc10-m03-tools.md)

← [Fluxo de Invocação da Tool](../m03-tools/fc10-m03-a03-fluxo-de-invocacao-da-tool.md) · [Aprovando Execução de Tools](../m03-tools/fc10-m03-a05-aprovando-execucao-de-tools.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos conhecer o ADK Web, que é uma interface gráfica, um Developer UI, para que nós possamos rodar e testar os nossos agentes. É uma interface voltada para desenvolvimento. Então, através do browser, nós conseguimos rodar os agentes, ver toda a comunicação que está acontecendo com a LLM, com as tools, interceptar tudo, ver cada detalhe da comunicação. É algo muito melhor do que o ADK run, que serve apenas para poder rodar o agente usando um CLI. Para fazer essa execução, basta fazer o ADK, em vez do run, web, passando o agente. Então, se eu fizer dessa forma, ele vai disponibilizar apenas o agente operador de conta.

**[00:52]** Mas, no nosso projeto, nós temos três agentes. E como nós estamos trabalhando com as convenções do ADK, de ter uma pasta para os agentes e cada agente vai ter o seu agent.py, nós vamos ter o benefício de poder passar apenas a pasta agents. Então, todos esses três agentes vão estar disponíveis. Pronto. Então, a interface já está rodando. Nessa porta 8000, vamos acessá-la. Então aqui em cima, nós selecionamos os agentes.

**[01:41]** Vamos até providenciar um zoom, tomara que não atrapalhe a interface. Eu posso escolher qual agente que eu quero trabalhar. Então, ao selecionar aquele primeiro agente que nós queremos, vamos colocar apenas um Olá, para ver se ele está funcionando. Então, nós já temos um chat para trabalhar, posso digitar qualquer coisa aqui, uma série de opções. Tem várias configurações que podem ser feitas para que você possa fazer a simulação de cenários em cima desses agentes. Então, vamos aqui para o operador da conta, que é o último agente que nós tínhamos criado. Então, eu vou colocar assim, listar minhas faturas.

**[02:31]** Então, ele está pedindo para que eu informe o ID do cliente. Mas antes disso, vamos ver essa parte aqui do lado esquerdo. Então, nós temos dois eventos que aconteceram. Os eventos vão sendo cada passo que o agente vai executando. O primeiro evento é a mensagem que nós enviamos para o agente. E o segundo evento é a resposta que o agente pegou lá do LLM e mandou para cá. Mas aqui nós já vemos... que o agente já reconhece a tool, mas que ele não chamou ela. Por isso que ele está marcado como se ele estivesse desabilitado.

**[03:20]** Então, aqui nós conseguimos ver cada etapa e as informações disso. Nós conseguimos ver também as informações da request. Então, veja só. Eu tenho o modelo que foi utilizado, headers que foram enviados. O System Prompt, então olha só, você é o atendente interativo e tal, mas aqui Embaixo nós temos algo que não foi definido no System Prompt, isso acaba sendo juntado quando o agente é montado. Então ele está falando assim, você é um agente, seu nome interno é operador de conta, porque isso aqui faz total diferença na hora que você tem uma malha de agentes ou...

**[04:12]** vários se comunicando, você pode se referenciar, olha, acesse esse outro agente com o nome tal. Então, por isso que a definição do nome é muito importante, como nós já tínhamos feito antes. Então, ele pega esse valor e gruda lá. Então, nós já vimos aqui que na primeira comunicação, ele envia a tu. Então, veja que a descrição dela é a docstring. Tem o nome, que é o nome da própria função, e os parâmetros. Então, cada detalhe definido ali, a tipagem, ela vai virar contexto. Então, cada detalhe definido vai ser crucial para o sucesso do seu agente, como nós já havíamos conversado.

**[05:02]** E aqui embaixo tem a parte de contents. À medida que nós vamos fazendo a interação, esses contents vão aumentando, que é onde está o histórico de toda a conversa. Então, sempre o content 0 é a primeira interação com o usuário. Ainda mostra que há role user, porque se for uma resposta da LLM, então nós vamos ter uma outra role aqui. Então, temos a resposta. No caso da resposta, o content 0 é exatamente o que a LLM pediu. Então, a LLM retornou isso para a gente. E mais algumas outras informações relativas aos tokens.

**[05:50]** Com essa interação toda desse conteúdo. Então, nós conseguimos ver aqui os tokens de entrada, o total de tokens utilizados. Vamos continuar fornecendo aqui uma outra informação. Vou deixar aqui na parte do gráfico. Temos aqui no evento 2. Agora eu vou digitar cliente 1, 2, 3. Então, nós vemos que ele invocou, a função, a tool, e aqui deu a resposta. Então, nós temos o evento anterior que mostra o que o operador de conta chamou essa tool.

**[06:45]** Mas, aqui em traces vai ficar muito mais visível como que essa comunicação aconteceu. Cada vez que nós... interagimos com o agente, é gerado o que é chamado de invocation ID, que é um ID para aquela invocação. Então eu mandei listar minhas faturas. Acabou caindo no agente, ele fez uma chamada para a LLM, que significa esse call LLM, então a LLM gerou um conteúdo e nós conseguimos ver as informações pertinentes. Veja só. Aqui é toda a informação da request que foi passada e dá response.

**[07:33]** Nós mandamos o system prompt, fica um pouco bagunçado aqui, mas lá na resposta ele está pedindo o ID do cliente. Então, quando nós fazemos a segunda interação, cai no agente, o agente chama a LLM, então ele está passando o modelo, configurações, aqui o system prompt, é como se eu tivesse um array de um monte de informações aqui em determinado momento. Aí aqui na resposta, isso aqui é importante, agora fica claro como que o agente interpreta.

**[08:19]** Porque a LLM vai falar assim, olha, tá, então você vai fazer um function call passando parâmetro client ID com esse valor, chamando a função listar faturas. Então o agente captura essa informação e faz a chamada. E obviamente, quando chegar... Aqui, a LLM retornou o conteúdo para o agente, ele vai lá e invoca. Então nós vemos aqui a resposta da ferramenta. Então o agente faz a chamada novamente, aí agora grudando o resultado final, a function response.

**[09:07]** Então a LLM faz a resposta, que é aqui no de cima. Ele vai pegar, falar pago, não pago, data de emissão, etc. Então, através desse painel aqui do Trace e dos eventos, nós conseguimos acompanhar cada etapa, ver cada informação, ver os tokens que estão sendo gastos nessa comunicação. Além de outras coisas como o estado que nós não utilizamos, os artifacts, os evaluations também que não foram setados, é a plataforma mais amigável para que nós possamos... fazer os nossos debugs, testar os nossos agentes.

---

← [Fluxo de Invocação da Tool](../m03-tools/fc10-m03-a03-fluxo-de-invocacao-da-tool.md) · [Aprovando Execução de Tools](../m03-tools/fc10-m03-a05-aprovando-execucao-de-tools.md) →
