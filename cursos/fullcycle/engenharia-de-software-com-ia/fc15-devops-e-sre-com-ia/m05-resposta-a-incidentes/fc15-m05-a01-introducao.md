---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 1
titulo: "Introdução"
duracao: "09:37"
status: transcrita
conteudo_id: 18538
video_id: "99dde91d-c92b-4e31-938e-283671a6bcfc"
temas: []
---

# Introdução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Observabilidade de Agentes pt3](../m04-monitoramento-observabilidade/fc15-m04-a13-observabilidade-de-agentes-pt3.md) · [Agente de Troubleshooting Operacional](../m05-resposta-a-incidentes/fc15-m05-a02-agente-de-troubleshooting-operacional.md) →

## Transcrição

**[00:00]** Fala pessoal, sejam bem -vindos ao módulo 4, penúltimo módulo da nossa matéria. Vamos falar aqui um pouco hoje sobre respostas a incidentes com o suporte de Generative AI. Legal? A gente vai conseguir simular, diagnosticar, mitigar e documentar os incidentes que a gente tem dentro da nossa infraestrutura, dos nossos serviços. Legal? Então, o nosso foco aqui vai ser infraestrutura e control blockchute com AI. E a entrega do sistema completo, configurado e verificado que ele esteja funcionando. E a gente vai construir o MCP e fazer o deploy dele. Alguns MCPs e fazer o deploy deles, vou passar por eles em breve. E a gente vai fazer uma verificação de ponta a ponta do funcionamento.

**[00:47]** No próximo módulo, no módulo 5, já adiantando um pouco, lá para o final, tudo que a gente construir aqui, a gente vai testar no módulo 5. Então boa parte das ferramentas no módulo anterior, no módulo 3 a gente já colocou de pé, agora a gente vai construir algumas ferramentas adicionais e vamos fazer o uso dela aqui para fazer a resposta de incidente de algumas maneiras automatizadas, algumas com interação pelo chat e assim por diante. Legal? Então vamos lá. O próximo slide aqui. Como a gente está fazendo em todos os módulos, vamos passar pelas ferramentas que a gente vai usar no módulo. Vou ler a descrição aqui, porque a gente já está mais do que sabendo quais são essas ferramentas. Então, temos aqui o OpenRBY, OpenCodeGo, LangFusePipeline, que a gente vai usar dentro do OpenRBY.

**[01:44]** Para a parte de Knowledge Base e MCP, a gente vai usar o ChromaDB. Quando a gente sobe o OpenMBI, ele automaticamente sobe um ChromaDB por trás, que ele é um banco de dados voltado para o Vector Store. O Vector Store vai servir para a gente construir uma Knowledge Base. Essa Knowledge Base vai... Usar a técnica de RAG para pegar e fazer uma pesquisa semântica e colocar as informações dentro do contexto da AI para a gente conseguir responder algumas coisas. Vamos usar o FastMCP para desenvolver alguns servidores MCPs aqui, dois servidores adicionais que eu vou falar deles aqui já já. O MCPO que a gente usou na última aula para a gente usar os MCPs de STDIO.

**[02:32]** para fazer a conversão do STDI ou para o formato que o Open Web UI espera, ok? K3D, que a gente vem usando desde a primeira aula, K8S MCP, que a gente vai agora fazer uma mudança, né? A gente fez, a gente deployou o MCP do K8S na última aula, porém aquele MCP, ele é somente para consulta, então é somente um read. Então agora a gente vai ter as oportunidades. de fazer com que o MCP faça algumas requisições dentro do servidor, como rollout, como reiniciar algum pod, como trocar algum deploy e assim por diante. A gente consegue fazer com esse Flux 159 aqui, que ele é um servidor MCP.

**[03:19]** Vou mostrar para vocês, a gente vai atualizar aqui. Prometer os MCP que a gente já tinha deployado. Governance e Simulator, a gente vai ter um incidente MCP. que a gente vai conseguir simular os incidentes. Na verdade, o incidente MCP, a gente vai conseguir ter um ok de tipo assim, ah, eu quero reiniciar um pod. Então, antes de reiniciar esse incidente MCP, vai conseguir fazer essa verificação para a gente. Tipo assim, ah, você quer reiniciar? Ele vai pedir a confirmação para você, um approve ou um reject. Então a gente vai conseguir documentar quando foi reiniciado alguma coisa e quem aprovou e assim por diante. Então a AI não vai tomar essa decisão de reiniciar sozinha.

**[04:06]** Ela vai te sugerir e você vai aprovar ou não. Então a gente tem um fault injection aqui, que esse aqui de fato vai conseguir simular, injetar um problema lá dentro do nosso serviço, a API, para a gente conseguir simular as coisas. E um template aqui de pós-mortem para a gente conseguir... criar um pós-mortem após os problemas. Legal? Então, na etapa 3 a gente vai construir, verificar a estrutura, confirmar o end-to-end e no módulo 5 a gente completa fazendo um teste de ponta a ponta. Ok? Então, vamos lá. Primeiro passo aqui é falar um pouco aqui de workflow de incidente. Então, basicamente, o ciclo completo aqui de resposta para incidente. Então, o que a gente tem aqui?

**[04:53]** Primeira parte, aconteceu um incidente, você vai detectá-lo. Então, a gente vai detectar o incidente e vai disparar esse incidente. Então, vou dar um exemplo aqui. Ah, quando aconteceu de um aplicativo seu cair. Se a gente tiver serviços de monitoramento, igual o New Relic, a gente tem serviços pagos no Datadog, etc. A gente consegue detectar esse incidente. Detectado o incidente, a gente vai fazer a triagem dele. O que é a triagem? A gente vai classificar. Porra, o que caiu? Foi um exemplo, um serviço crucial para a nossa operação? Foi um serviço que roda ali em background, que não é tão essencial assim? Vamos classificar a severidade, o impacto ali, o escopo que aquele serviço que deu problema está atingindo.

**[05:44]** Diagnosticar, investigar a causa raiz, olhar os logs, métricas e eventos. aconteceram para acontecer aquele incidente, mitigar o evento, que é aplicar a correção, rolling restart, se precisar, escalar pod, fazer um patch do sistema, etc., para mitigar o erro. Mitigar o incidente e subir o seu sistema de novo. Confirmar a resolução, fazer os testes, ver se tudo funcionou, restaurar o SLO e assim por diante. E um pós-mortem. O que é um pós-mortem? Ele é o que aconteceu naquele acidente, tudo descrito, quais são as ações que foram tomadas, o que pode fazer para não ocorrer de novo e assim por diante.

**[06:30]** E o que a AI vai ajudar a gente aqui? Ela vai conseguir agrupar os alertas correlacionados, vai conseguir classificar a severidade automaticamente, vai diagnosticar com consulta MCP para acelerar qual é o problema que está dando. A gente vai conseguir identificar isso mais fácil. Vai mitigar, sugerir executar um Rambock via RAG. Ele vai consultar o RAG, ver quais são as operações para restabelecer o serviço e vai fazer essa mitigação para a gente. Vai resolver, confirmar o SNO restaurado e vai... gerar o pós-mortem automático, gerar um draft, ele vai gerar um rascunho do pós-mortem para a pessoa validar. Então é isso aí que a gente vai conseguir ver. E o que a IA não vai ajudar a gente aqui?

**[07:18]** A IA vai amplificar, mas não substituir o julgamento humano em situações críticas. Então, ações que afetam muitos usuários ou dados sensíveis. Decisão humana vai ser obrigatória. Então, se for um serviço que vai afetar, se você tem milhões de clientes, se você tem um serviço que vai afetar esses milhões de clientes, você vai tomar essa decisão, não a própria IA, ok? Dados sensíveis, credenciais, segredos em logs e assim por diante. O humano que vai validar esses vazamentos, se ocorrer algum tipo de vazamento de dados, de problemas aí dentro da aplicação que podem expor dados de clientes, dados de funcionários e assim por diante. Então sempre o humano vai avaliar esse tipo de vazamento.

**[08:05]** E situações ambíguas, casos múltiplos, sem correlação clara. O humano vai investigar e decidir. Então pode ser que sejam vários problemas que ocorreram que precisam de uma investigação um pouco mais a fundo, porque ela não ficou tão clara. Então a gente tem um humano aqui decidindo também. A IA pode tentar te ajudar, mas se ela não chegar a uma conclusão, o humano vai ter que atuar. Então a regra vai ser, a IA sugere, o humano decide em ambientes críticos, a IA age apenas com um blast radius pré-aprovado. Então você aprova para ela fazer, nunca ela faz automático. Isso é sempre um bom uso para evitar que ela faça alguma coisa de maneira automática que você não pediu.

**[08:52]** Ela vai lá e simplesmente faz. A gente evita problemas aí. Vai que já aconteceu, conta um caso, já aconteceu de um amigo meu que ele tem um servidor na casa dele que ele faz o deploy de várias coisas lá, vários serviços para fazer um teste e, determinada vez, ele pediu à IA para fazer a investigação do problema. A IA identificou que o seu servidor está fora aqui. Vou deletar tudo, vou deletar todos os servidores e vou subir tudo do zero. Ou seja, ele perdeu todos os servidores dele. Então, sempre que você for tomar alguma decisão crítica, peça a confirmação antes. Então, a gente vai implementar para a gente conseguir pegar essa confirmação humana antes, Daí vai fazer qualquer coisa.

---

← [Observabilidade de Agentes pt3](../m04-monitoramento-observabilidade/fc15-m04-a13-observabilidade-de-agentes-pt3.md) · [Agente de Troubleshooting Operacional](../m05-resposta-a-incidentes/fc15-m05-a02-agente-de-troubleshooting-operacional.md) →
