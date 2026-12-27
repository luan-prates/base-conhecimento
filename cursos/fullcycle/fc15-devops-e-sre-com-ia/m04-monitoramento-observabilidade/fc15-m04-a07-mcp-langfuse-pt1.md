---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 7
titulo: "MCP & Langfuse pt1"
duracao: "10:19"
status: transcrita
conteudo_id: 18529
video_id: "9358b0a7-08dc-4fa7-9956-178239ccc55a"
temas: []
---

# MCP & Langfuse pt1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [Instrumentação e Consultas pt2](../m04-monitoramento-observabilidade/fc15-m04-a06-instrumentacao-e-consultas-pt2.md) · [MCP & Langfuse pt2](../m04-monitoramento-observabilidade/fc15-m04-a08-mcp-langfuse-pt2.md) →

## Transcrição

**[00:00]** Vamos lá galera, estamos de volta aí para a gente falar um pouco agora de MCP, para a gente dar as capacidades aí para os nossos LLMs conseguirem consultar dados externos e levar isso para o contexto dele, para ele fazer análise para a gente, e o LangFuse, onde a gente vai conseguir rastrear tudo o que o LLM fez ali, tá bom? Então, o que a gente vai começar aqui? Sobre o MCP, ele é um protocolo aberto que funciona como uma camada de padronização entre os modelos de AI e ferramentas externas. Imagine assim, sem o MCP, cada ferramenta precisaria de uma integração customizada com cada LLM. Beleza?

**[00:46]** Com o MCP, a ferramenta expõe suas capacidades para o LLM. Então, no formato padrão, padronizado ali, que é o do protocolo, do protocolo MCP. Ok? Então, qualquer LLM compatível com chamadas de MCP consegue fazer a chamada. Legal? Então, basicamente, ele vai te dar possibilidades de fazer chamadas externas para complementar o seu contexto ali para a AI te responder, com o generative AI te responder. Tá? Então, a gente vai contar com dois MCPs ali, tá? A gente vai contar com o primeiro MCP, que é o Kubernetes MCP Server, tá bom? Beleza? Que ele vai expor algumas ferramentas como podlist, para listar os pods, podlogs, para obter os logs específicos de um determinado pod, eventlist, para pegar alguns eventos do cluster, deploymentlist, para conseguir puxar a lista de deploys que tem dentro do cluster, e cada um desses será uma tool que o LLM terá a capacidade de chamar ela para pegar os seus resultados e complementar o seu contexto.

**[01:52]** Teremos também o Prometheus MCP Server, que ele vai me dar coisas como métricas, tipo, eu consigo fazer uma query lá dentro, executar uma query com PromQL, que é o padrão de query que o Prometheus te entrega, em intervalo de tempo. Então, se eu quiser pegar, tipo assim, os últimos 30 minutos que meu serviço estava rodando, eu vou conseguir fazer isso, tá? conseguir pegar alguns metadados e algumas informações lá dentro do Prometheus. Então ele tem um query range, series, metadados e assim por diante que o Prometheus vai me entregar. Legal? Então, agora que vem a parte poderosa da Generative AI ali, que a gente consegue trazer coisas externas para dentro dela, que você vai perguntar sobre, por que meu pote está com problema tal coisa?

**[02:44]** Ele vai conseguir fazer as chamadas, ele vai definir as chamadas que ele quer fazer, que ele vê que faz sentido fazer, vai pegar o estado daquele container e vai te devolver o resultado. E esse resultado, ele vai fazer a análise em cima e você vai ler essa análise toda para tentar entender o que está acontecendo. Lembrando que sempre valide. Então, ele vai te dar as informações e você sempre vai validar. O LLM em si sozinho não vai conseguir fazer nada. Então, a tool é muito importante para a gente trazer coisas de fora. Tá bom? Então, basicamente, lá naquela primeira infra que a gente subiu, da nossa infraestrutura aqui, a gente subiu um cara que chama MCP.

**[03:30]** O que é o MCP? Deixa eu fechar essa parte aqui. O MCPO, basicamente, ele vai conseguir pegar o protocolo STDIO. que é um padrão de MCP que a gente tem, que a gente roda com o NPX, e vai subir um container e vai rodar vários serviços ali de STDIO, e isso vai ser disponibilizado para o OpenMBI, que é a ferramenta de conversação que a gente vai usar aqui nessa parte. Beleza? Então, o MCPO, o OpenMBI não tem compatibilidade com o STDIO. Então, o MCPO vai fazer essa tradução para o OpenMBI e o OpenMBI vai conseguir consumir essas ferramentas aqui. Então, é aqui na configuração do MCPO que a gente vai definir quais são os MCP servers e vamos definir aqui Kubernetes, Prometheus e aqui a gente conseguiu até o do lock também, que não está no slide, mas a gente vai ter a possibilidade de usar um lock aqui. Legal?

**[04:28]** Aqui a conexão com o cluster. direto do Prometheus, a conexão com o cluster de observabilidade aqui do Lock, a gente tem essa possibilidade, e aqui é a conexão com o Kubernetes. Descendo aqui um pouco, a gente criou uma CFC Account aqui, uma CFC Account para o MCPO, que essa CFC Account, ela vai ter acesso a essas leituras aqui dentro do serviço, que é tipo, consegue ler pods, verbs, etc, ele consegue puxar essas coisas, e veja, que ele consegue fazer só consultas, tá? Podemos colocar para ele conectar um pod? Sim, podemos colocar. Mas aí, cabe um pouco de risco aí. Legal? Então, aqui é o deployment do MCPO. Ele vai subir, basicamente, o serviço lá e aqui é o service dele. Ok? Então, essa é a configuração do MCPO.

**[05:21]** Ele vai servir somente porque a gente está usando o Open Web UI. Se você estivesse usando um cursor... um Cloud Code ou até o próprio Open Web UI, vocês precisariam só desse arquivo aqui de configuração. Mas como eu quis trazer o Open Web UI aqui para vocês verem a capacidade dele também, que é uma interface amigável, que a gente consegue usar, etc. Eu coloquei o MCPO aqui para a gente usar lá dentro dele também. Combinado? Aqui é o deploy do Open Web UI. Então, a gente tem alguns detalhezinhos aqui. Aqui, por exemplo, nas variáveis de ambiente, a gente já tem aqui o OpenMBI API base, que basicamente está apontando para o meu host local, onde está rodando o meu LM Studio. Sim, vamos usar o meu modelo local, porque eu não vou conectar nenhum modelo em nuvem.

**[06:11]** Vou usar o modelo local aqui, que é aquele Llama que a gente vem usando nas últimas aulas aí. Legal? Então, aqui o OpenMBI Secret Key. que basicamente é só uma chave de aqui, eu coloquei esse aqui por padrão. Então aqui a gente vai ter um Enable Hotel, então ele consegue fazer os exports para o Hotel Collector, beleza? Ele consegue fazer também essa parte. A gente vai na próxima, na próxima, na próxima parte, ver duas maneiras de fazer esse export aqui para o Hotel Collector. Então essa aqui é uma maneira e a gente vai ter outra possibilidade de a gente fazer esse export também da parte do OpenMBI aqui. E lá dentro dele a gente vai configurar a parte de conexão com os nossos serviços MCP que estão dentro do MCPO.

**[07:02]** Então vamos lá. Lembrando que essa stack já está toda deployada, então quando a gente subiu lá no começo a nossa infraestrutura de observabilidade mais o OpenMBY, eles subiram todos juntos. Tá bom? Então, está tudo conectado aqui e tudo deployado. Fechou? Vamos para o nosso próximo slide aqui. Então, vamos lá. Troubleshoots conversacional. Então, basicamente, eu consigo, com esse cara, fazer algumas consultas. Então, a gente consegue abrir o OpenMby e fazer algumas consultas de qual pod que tem mais erros. com a métrica de saturação dos últimos 30 minutos, porque o deployer reiniciou e assim por diante. Então, a primeira parte, nós vamos configurar o MCPO, desculpa, o OpenMBUI com o MCP mais prometeus, usando o MCPO.

**[07:55]** Vamos fazer três perguntas aqui e observar as chamadas das tools e validar as respostas que contêm os dados reais, ok? Então, validar o pronto QL gerado pelo LLM e as levas ou funções que podem estar erradas, tá? Então, a gente vai conseguir validar isso aqui também. Então, vamos lá, vamos começar a nossa demo aqui para fazer esses testes com o OpenRBY. Na primeira parte aqui, vamos fazer só uma checagem aqui, ver se o nosso LM Studio está de pé, está aqui, o serviço está rodando, vou dar uma limpada nos logs aqui, o serviço está de pé, rodando certinho, com o modelo Queen 3 .5, ok? Está aí de pé, rodando dentro da minha máquina. Então, se você configurou certinho lá... a parte de ingress, a gente vai ter aqui um open, é o weby, né, que eu dei o nome pra ele, .test 2 .8080.

**[08:49]** Essa é a carinha do nosso open weby. Legal? Deixa eu fazer só uma configuração aqui nele. Não, não vou fazer configuração nenhuma por enquanto, não. Vou só dar um oi aqui pro meu serviço. Vou dar um oi pra ele. O nosso QIN 3 .5 aqui. Legal? 3 .5, 50B, eu mandei um oi, ele me respondeu. Se a gente olhar nos logs aqui, aqui está o nosso log da chamada que eu fiz agora. Inclusive foi até bem rápido a chamada dele. Então vamos colocar um exemplo aqui. Conte -me uma piada. Opa, coloquei piana, coloquei errado. Claro, aqui está uma piada, já fez a resposta para a gente aqui. Fechado? Então temos o Open Web UI respondendo através do nosso serviço local.

**[09:38]** Ah, detalhe, aqui está desativado o Fink. Vamos selecionar o perfil aqui de Fink, ativar ele e vamos chamar de novo. Vai ver se o Fink vai funcionar. Olá, como você pode me ajudar? Então agora ele começou a pensar. Então, basicamente, agora ele está usando o fim, que é a capacidade de pensamento dele, que ele vai pegar esse texto meu, mandar para ele mesmo, Sugerir respostas para ele mesmo, Aumentar o contexto dele e me devolver o resultado. Então, basicamente, ele fez isso e me trouxe esse texto aqui.

---

← [Instrumentação e Consultas pt2](../m04-monitoramento-observabilidade/fc15-m04-a06-instrumentacao-e-consultas-pt2.md) · [MCP & Langfuse pt2](../m04-monitoramento-observabilidade/fc15-m04-a08-mcp-langfuse-pt2.md) →
