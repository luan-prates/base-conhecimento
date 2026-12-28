---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 9
titulo: "MCP & Langfuse pt3"
duracao: "11:09"
status: transcrita
conteudo_id: 18535
video_id: "38bdf5db-7f7d-411b-88b6-fa2da5dfb491"
temas: []
---

# MCP & Langfuse pt3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [MCP & Langfuse pt2](../m04-monitoramento-observabilidade/fc15-m04-a08-mcp-langfuse-pt2.md) · [MCP & Langfuse pt4](../m04-monitoramento-observabilidade/fc15-m04-a10-mcp-langfuse-pt4.md) →

## Transcrição

**[00:00]** Vamos fazer mais um teste, mas agora a gente vai colocar aqui a chamada de função nativa. Então vamos lá. Vou fazer a mesma pergunta adicionando aqui a ferramenta de novo do Kubernetes. Legal? Vamos mandar. A ferramenta aqui, ela vai pesquisar. Vamos ver. Ok, está pensando. Explorando o LustTools. Então aqui ele já conseguiu fazer uma... tool list do K8S, já tentou explorar, já viu o resultado aqui, a gente tem a possibilidade tool list K8S resource post, então ele já conseguiu retornar esses resultados e tem aqui todos os negócios.

**[00:47]** Então, qual que é legal do nativo? Ele fez duas chamadas, tá vendo? Ele pode fazer mais de uma chamada por vez, ele pode orquestrar isso melhor pra você. Então vamos fazer aqui de novo, vamos fazer uma pergunta um pouco mais complexa agora. Olhe meus pods e verifique qual deles tem maior recurso e quais deles têm pouco recurso e eu posso e eu devo aumentar ou tem muito recurso, muito recurso, e quais deles têm pouco recurso e que eu devo tirar recurso ou aumentar. Então, uma pergunta um pouco mais complexa, no modo aqui de chamada de função nativo, e vamos enviar.

**[01:55]** Vamos enviar. Então, vocês vão notar que ele vai começar a fazer o pensamento, ele vai explorar a lista de tools aqui, vai verificá-la. A gente não tem a tool list com text post. Result, não tem nada aqui. Então, basicamente, o que ele fez aqui? Ele deu um kind pod namespace. Pegou aqui todos os nossos namespaces. Nossos namespaces que a gente tem disponível. E os pods que estão dentro deles. Dentro disso, ele começou a fazer a chamada de cada pod. Pegando quais são os recursos dele. Então, o deploy dele está aqui. Está vendo? Então, ele já começou a fazer várias coisas. Então, lá dentro, ele está dando mais coisas aqui. Então, ele está olhando o contexto. K8sContextPost. Então, aqui ele está pegando o resource. De novo.

**[02:46]** Resource. Está buscando mais resources aqui. Então, ele está olhando o resource de cada um dos meus pods. Isso aqui vai demorar um pouquinho para fazer. Mas vamos deixar ele processar aqui. Assim que terminar de processar, eu já volto com vocês aqui. Porque senão vai ficar o vídeo aqui da tela processando para vocês. Não tem necessidade. Vamos esperar um pouquinho para validar. Pessoal, essa pergunta foi muito para o meu contexto aqui. Estourou o contexto e o computador não conseguiu responder. Então acabou que eu não consegui obter a resposta. Porém, estou rodando um modelo local. Vocês podem ver aqui que o modelo consome bastante memória da minha máquina. Então, assim, em um LLM que está rodando na nuvem ou algo do tipo, você talvez conseguiria essa resposta.

**[03:33]** Talvez não, com certeza você conseguiria essa resposta. Aqui que a gente chegou no nosso final de contexto, fez várias chamadas de tool e não conseguiu resolver, tá bom? Então vamos olhar aqui as perguntas mais simples. Vamos olhar aqui, tipo, quais podem, podes, quais podes, quais, vamos lá, quais, os recursos dos meus pods dentro do namespace namespace de observabilidade vou trocar o namespace opa, esqueci de ativar a tool, vamos lá, ativar a tool, jogar aqui a pergunta de novo e colocar a chamada de função nativa aqui pra gente conseguir Quais os recursos dos meus pods dentro do namespace observabilidade?

**[04:34]** Aqui vai ser mais fácil para ele conseguir a resposta. Se eu vier aqui, está processando meu prompt, minha máquina chegou até e ligava em twin aqui, de tanto processo que ela estava rodando, então ela conseguiu fazer um resource aqui e pegou meus pods. Quero saber quais são os recursos. configurados para eles. Ele vai usar o contexto que já tem e vai conseguir fazer essa consulta para mim. Então ele fez a consulta e conseguiu pegar o recurso de cada um dos pods. Executou cinco tools em paralelo.

**[05:22]** Informação geral. Aqui ele vai me dar o namespace, vai me dar o IP, etc. Aqui a gente tem as portas e assim por diante. Ele vai escrever tudo para mim aqui de cada um dos meus serviços. Então a gente consegue ter uma tool. Para fazer isso. Ah, mas aí vocês podem pensar aí, né? Que vocês estão vendo que toda hora eu estou ativando aqui, estou ativando o recurso aqui, etc. Que chato, né? Toda hora eu tenho que fazer isso para fazer uma pergunta. Aí que vem o pulo do gato. O que a gente pode fazer aqui com o OpenWebWire? Dentro de espaço de trabalho, a gente tem essa possibilidade de criar modelos, tá? Os modelos nada mais são aqui do que agents, tá bom? A gente pode criar esses agents aqui dentro. Beleza? Então, por exemplo, a gente consegue criar um agent, vamos criar um agent aqui, que vai se chamar Kubernetes Troubleshooter. Deixa eu copiar essa palavra Troubleshooter, porque é uma palavra difícil.

**[06:25]** Kubernetes Troubleshooter. Ok? Estamos aqui criando um serviço. Eu já tenho um prompt de sistema pronto para ele aqui, tá bom? Já tenho todos os próprios sistemas aqui. Então, deixa eu puxar esse cara aqui dentro. Colocar aqui para vocês. Default. Specifying space. Default é esse aqui. Tá bom. Então, temos aqui um próprio sistema que vai definir a personalidade do meu agent. Então, tem todas as regras aqui. Vai ficar disponível para vocês. Esse cara aqui. E a gente tem todas as regras do meu agent, tá?

**[07:12]** Lembra lá que eu estava ativando toda hora o nativo? Aqui a gente pode colocar direto a chamada de função. O nó do padrão que funciona, a gama mais ampla. Tá aqui, ó, nativo. Estamos ativados aqui. E aqui a gente tem a possibilidade de ativar as ferramentas, que aqui, Kubernetes, beleza? Então, temos um agent. Opa, faltou criar, selecionar o modelo. Vamos selecionar o modelo básico, que vai ser o nosso Queen 3.5. E vamos salvar. Ok? Então, a partir de agora, aqui na nossa listinha, a gente vai ter um Kubernetes RoboShutter. Que ele já vai vir com aqui a ferramenta ativada. E aqui na chamada, aqui ele não vai mostrar, mas por trás ele está escrito que ele é... Que ele... Que ele está escrito não, né? Está definido que ele vai ser nativo.

**[08:00]** Que ele vai chamar através do native. Então, eu vou perguntar, o que você pode fazer? Vamos saber dele aqui. O que ele pode fazer? Eu sou assistente especializado em todo o que é exatamente o que tem lá, tá vendo? Então, investigação de pod, análise de logs. Então, vamos ver. Posso fornecer resumo de estado atual do namespace, identificação de causa raiz, passos e assim por diante. Então, vamos pegar aqui a análise de log, tá? Analise os logs dos pods do Open Web UI. Eu coloco o LightLM na cabeça toda, eu falo LightLM, mas é o OpenMBI. Então, vamos lá. Analise os logs dos pods do OpenMBI. Então, ele vai lá, pegar o namespace.

**[08:49]** Encontrei, o namespace é o OpenMBI. Beleza, agora ele vai pegar os recursos, vai tentar chamar lá dentro para pegar o log. Então aqui ele pegou os recursos. Excelente, o pod principal do OpenMBI está em execução e pronto. Zero, com zero reinicializações. Agora eu quero verificar os outros, agora eu vou verificar outros pods para ver a televisão completa. Depois eu vou recuperar os logs do container principal. Pode recuperar os logs do container principal. Vamos ver se não estourou o meu contexto também, né? Agora ele está fazendo, executando a ferramenta, pegando o pod, pod logs post, fez a chamada.

**[09:40]** Opa, tomei um 500 aqui, ó. O que eu tomei de erro? 500. Do not exist. Então, pegou aqui um contexto, não achou. Logs. K3dmba cluster. Aqui ele tentou achar. Tô tomando um erro 500. Depracted de erro. Resource pod not found. Não tá achando meu pod. Que coisa, né? Direct name. Ah, agora ele conseguiu aqui, ó. Então ele conseguiu se resolver. O legal do Nate é isso aqui. Ele conseguiu fazer várias chamadas e conseguiu se resolver.

**[10:28]** Então ele listou aqui os resources, não achou nada. Ele listou aqui o namespace post. Conseguiu pegar o Open Web UI aqui do namespace. Conseguiu fazer a chamada e ver os pods que estão lá dentro. E com base no pod, ele conseguiu fazer a consulta e pegar exatamente os logs que estão lá dentro. Toda a parte de log completo. Análise de pods. Lista todos os pods. Específico. Capacidades principais. Ih, ele me respondeu coisa errada. Sou assistente. Ele acabou de me responder coisa errada. Provavelmente é o meu LLM local que está dando problema aqui por causa do tamanho do contexto.

---

← [MCP & Langfuse pt2](../m04-monitoramento-observabilidade/fc15-m04-a08-mcp-langfuse-pt2.md) · [MCP & Langfuse pt4](../m04-monitoramento-observabilidade/fc15-m04-a10-mcp-langfuse-pt4.md) →
