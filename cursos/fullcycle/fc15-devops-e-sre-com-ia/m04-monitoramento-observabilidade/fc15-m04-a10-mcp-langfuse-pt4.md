---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 10
titulo: "MCP & Langfuse pt4"
duracao: "09:51"
status: transcrita
conteudo_id: 18510
video_id: "5d7aca7e-13d6-4732-b647-477d0bcf6f25"
temas: []
---

# MCP & Langfuse pt4

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [MCP & Langfuse pt3](../m04-monitoramento-observabilidade/fc15-m04-a09-mcp-langfuse-pt3.md) · [Observabilidade de Agentes pt1](../m04-monitoramento-observabilidade/fc15-m04-a11-observabilidade-de-agentes-pt1.md) →

## Transcrição

**[00:00]** Então vamos fazer o seguinte, vou descarregar ele no local, vou dar um eject nele aqui, vou iniciar ele de novo, vou ejectar ele, se vocês notarem aqui, deixa eu pegar meu monitor de atividade, como é que ele já estava, quando eu ejectei já desceu aqui, até lá embaixo. Então vamos pegar aqui esse cara, vamos carregar de novo e fazer um teste. Cadê gente? Sumiu? LLM Studio. Vamos carregar ele de novo. Vamos subir ele aqui. Vamos aumentar a capacidade dele aqui. E vamos aumentar aqui para um contexto de 17 mil. Agora ele vai fritar mesmo. Vamos lá. Vamos subir esse LLM aqui. Ok.

**[00:50]** Vamos mandar a mesma mensagem para ele aqui. Aqui eu já aumentei muito o contexto. Deixa eu criar um novo aqui. E vamos jogar aqui de novo. Bora. Agora o contexto vai estar um pouco menor. Olha lá. Está analisando. Está fazendo aqui. Open UI. Do resource. Agora ele foi até mais rápido. Conseguiu já achar. Resource pod. Resource cat k8s namespace. Ó, achou o pod. O pod tal, tal, tal. Run it red. Agora ele está pegando os logs. Pegou os logs. Agora ele vai fazer a parte aqui do... Tem muito log.

**[01:36]** Por isso que estourou o contexto. Então aqui ele me deu a análise completa. Os logs mostram como a API está operacional, está restando em localização HTTP, normais, com código 200 e assim por diante. Então a gente consegue, direto dentro do Kubernetes, fazer essas análises. Legal? Eu vou dar um stop aqui, para não terminar, porque senão meu computador vai fritar aqui. Vou dar um reject aqui. E a gente tem agora o nosso agent aqui rodando. Legal? Então a gente consegue fazer a mesma coisa para o Prometheus, que a gente tem lá. Estou fazendo uma demonstração para vocês aqui. desse carinha, e eu vou deixar o Prometheus e o Lock para vocês configurarem e fazerem os testes aí, e validar o funcionamento dos outros agents. Legal?

**[02:22]** Então, a gente tem aqui algumas perguntinhas que você pode fazer, porque o meu deployer iniciou, vai no Event Lead, mas o query rende aqui, então a gente tem várias possibilidades, tá? Para configurar o Prometheus, bem simples, vamos configurar ele rapidinho aqui para vocês. Então, vamos aqui em espaço de trabalho. Cadê? Painel do admin. Configurações. Integrações. Falei espaço de trabalho, mas não é não, gente. É para o painel do admin. Vamos ver se a gente consegue duplicar esse cara. Será que tem como? Não, acho que não tem como, não. A gente tem que adicionar um novo. Então, vamos lá. Prometheus. Então, aqui tem a descrição. MCP Prometheus.

**[03:09]** O que a gente vai ter aqui? A gente vai ter uma RL base, que vai ser http://mcpo 2 .8000 barra que a gente tem, vou voltar aqui, vamos pegar o nome certinho, do Prometheus. Prometheus. Aqui em avançado você vai manter, barra aqui você coloca nenhum. Faz um teste de conexão, tudo funcionando. Ok, salvo. Então, vamos fazer só um teste rápido aqui com uma pergunta que a gente tem lá dentro. Vamos aqui dentro do nosso troubleshoot do Kubernetes, editar, vamos ativar o Prometheus para dentro dele também. Legal? Agora eu quero ver essa máquina fritar agora de jeito. Kubernetes troubleshoot, vamos pegar lá no nosso slide uma pergunta.

**[04:01]** Que vai usar aqui, tipo assim, por que meu pod reiniciou? Por que meu deployment reiniciou? Na verdade não teve nenhum deployment que reiniciou. Mas vamos fazer essa pergunta aqui para ele, ver o que ele consegue me retornar. Vamos lá. Por que meu deployment reiniciou? Pergunta aqui que está meio sem contexto. Ele vai fazer aqui as chamadas. Agora ele tem o Prometheus para usar também. Vamos ver se ele não vai estourar o meu contexto, né? Está um pouco maior, mas não está muito grande igual os negócios aí. Deu um pod list, não conseguiu achar nada. Pod resource não achou nada. Então aqui, tool investigation pod. Ele já começou a chamar um dos seus diferentes ali. Que legal. Então ele conseguiu fazer isso aqui. Análise do Kubernetes.

**[04:50]** Deixa eu abrir isso aqui de novo. E openada. Vamos pegar aqui um Prometheus / docs. E aqui a gente vai conseguir exatamente todas as possibilidades dele. Está aqui. Então, vamos formatar aqui. A gente tem todas as tools que ele tem disponível para ser usada pelo LLM. Então, ele até agora está no Prometheus aqui. No Prometheus 1, no K8S. Ele está tentando achar um namespace de MBA App, sem especificação de contexto. Então, eu acho que ele não vai conseguir achar. Get Cluster Health Post Tool. Ah, esse aqui é legal. Esse cara aqui... Ele é do Prometheus. Essa chamada aqui é do Prometheus. Tu, vamos ver. Tu, Get Cluster. Vamos ver.

**[05:44]** Opa, não consegui copiar. Vamos ver. Vamos pesquisar essa tu aqui. Tu, Get Cluster. Get Cluster. Não, não é do Prometheus não. Esse aqui é do K8s mesmo. Ele ainda está fazendo algumas coisas lá dentro do Prometheus. do K8s, do Diagnostic, Namespace Diagnostic. Então aqui tem uma saída, PVC Usage, e assim por diante. O computador começou a fritar de novo aqui, gente. Tá ventoinha, tá fazendo até barulho. Não vai dar não. Vou cancelar aqui, como eu não tenho nenhum LLM pago, eu não vou dar continuidade aqui não, mas se vocês tiverem, sugiro vocês testarem aí as ferramentas do Prometheus que a gente tem disponível.

**[06:48]** Então, a gente tem várias aqui. Diagnostic Namespace. Ah, essa ferramenta é essa aqui mesmo. Diagnostic Namespace. Aqui, ó. Diagnostic Namespace. Ele está chamando o Prometheus ali, que está conectado com o nosso... Vamos ver como é que está a memória lá? Vou mostrar para vocês a memória. Está queimada. O computador até esquentou aqui agora. Então... Vamos injetar esse modelo aqui para dar uma descansada na máquina aqui. Mas vocês conseguem usar. Está vendo que ele está usando já as tools do Prometheus, que está retornando informações sobre o nosso cluster Kubernetes. Então, PVC usage, a gente tem aqui várias atividades que a gente pode fazer a chamada lá dentro do cluster. Esse aqui, esse cluster health-check que também ele fez a chamada lá dentro. Então, se estiver tudo conectado bacaninha, ele consegue trazer os resultados lá de dentro do cluster Kubernetes e puxar essas informações para a gente, tá?

**[07:45]** Para meter os dados no monitoramento lá de dentro do cluster. Ok, pessoal? Então, vamos ver aqui a observabilidade, né? Se a IA está operando na sua infraestrutura, quem observa a IA? Então, agora a gente vai passar aqui para a parte do LensFuse. Então, todas as perguntas que a gente fez, tudo que a gente chamou, todas as pipes que a gente chamou, a gente vai precisar ver o que está acontecendo, tá bom? Então a gente vai ter algumas pipelines aqui dentro do próprio Light do OpenMBI, que vai fazer esse report para dentro do LensFuse, e lá a gente vai conseguir ver todas as partes aí das chamadas que a gente está fazendo, tá bom? Então o LensFuse vai ter um filter function dentro do OpenMBI, beleza? Então a gente vai criar esse filter function, toda chamada que eu fizer vai passar por isso.

**[08:39]** Passar para esse filtering function e vai enviar para o nosso LensFuse. Toda chamada que eu fizer dentro do OpenAPI e a gente vai conseguir ver a observabilidade, tá bom? Então, a gente viu aqui um pouco de MCP, fizemos uma demo aqui de um troubleshoot conversacional. Claro que eu tive uns problemas aqui com o LLM local, porém, vocês aí, se tiver um LLM pago, uma API que vocês usam, vocês podem testar que ele não vai dar problema, vocês vão conseguir puxar tudo certinho. E aqui na observabilidade de IA, a gente... Viu que vai usar o LensFuse Filter dentro do OpenMBI para fazer o rastreio disso, ver realmente o que está acontecendo dentro do OpenMBI, lá dentro do LensFuse. Então, o próximo bloco aqui, a próxima parte, a gente vai ter a observabilidade de agente. Então, a gente vai criar esse LensFuse Filter, vai colocar dentro do OpenMBI e vai ver ali, basicamente, como essas informações são entregues para a gente.

**[09:38]** Então é isso, pessoal, nessa parte aqui é isso. Nos vemos na próxima e última etapa desse módulo. Abraço, tchau.

---

← [MCP & Langfuse pt3](../m04-monitoramento-observabilidade/fc15-m04-a09-mcp-langfuse-pt3.md) · [Observabilidade de Agentes pt1](../m04-monitoramento-observabilidade/fc15-m04-a11-observabilidade-de-agentes-pt1.md) →
