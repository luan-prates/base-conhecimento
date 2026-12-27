---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 2
titulo: "Agente de Troubleshooting Operacional"
duracao: "07:37"
status: transcrita
conteudo_id: 18539
video_id: "aa761e7b-e76e-4488-8682-d24bafa6d972"
temas: []
---

# Agente de Troubleshooting Operacional

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Introdução](../m05-resposta-a-incidentes/fc15-m05-a01-introducao.md) · [Deploy do Serviço](../m05-resposta-a-incidentes/fc15-m05-a03-deploy-do-servico.md) →

## Transcrição

**[00:00]** Então, um agent de troubleshooting operacional. O que a gente vai fazer aqui? O sistema identifica os erros de código e o cluster e a gente vai sugerir ações e a gente vai decidir usando aqui o OpenAPI e 4 MCP. Então, o OpenAPI vai se conectar aos MCPs via protocolo de stream HTTP para os MCPs que a gente vai desenvolver. O K8S vai usar aquele Flux 159 via MCPO, que eu já tinha falado. E o LLM, que vai dar acesso do LLM ao cluster Kubernetes para consultar log, ler pods, fazer rollout, escalar deployments e assim por diante. E o Prometheus, a gente vai conseguir dar acesso às métricas. Legal?

**[00:48]** Igual a gente tinha feito na última aula. O nosso serviço, default injection. vai rodar em FastMCP, e o serviço de incidentes MCP, que é o guardião ali que vai te pedir para você tomar a decisão, vai rodar também em FastMCP. Já tem ele desenvolvido aqui, vou disponibilizar para você, você sobe na infraestrutura e faça um teste aí também. Ok? O que nome de base que a gente vai usar aqui? Ele vai colocar todas as homebooks do nosso serviço, que são as regras de reiniciar quando tem algum tipo de problema, etc. Então a gente tem quatro arquivos homebooks aqui para a gente colocar. Vou mostrar eles já já para vocês, que vão ser carregados direto pela interface do OpenRBI e vão ficar disponíveis para busca semântica lá dentro dos nossos agents dentro do OpenRBI. Legal?

**[01:42]** O LangFuse vai trackear tudo, a gente vai rastrear tudo, igual a gente já tinha configurado o LangFuse na última aula. Então ele vai trackear tudo na entrada e vai, quando sair, trackear a resposta que vai ser capturada. Isso vai substituir um audit log customizado, etc. A gente vai conseguir rastrear todas as interações através do LangFuse. Então no Open Web UI a gente vai configurar três modelos. Um vai ser o SRE Thresholder, que a gente já tinha configurado na última aula. Na verdade, a gente tinha configurado o Kubernetes Thresholder. Agora vai ser um SRE Thresholder, que vai diagnosticar e sugerir ações. Um Pós -Mortem Generator, que vai conseguir gerar um pós -mortem para a gente com um rascunho.

**[02:30]** Vai gerar um rascunho de pós -mortem para a gente validar. E um SRE Health Monitor, que vai monitorar a saúde geral. em três automações. A gente vai ter três automações que a gente vai conseguir colocar pelo Open Web UI, que ele vai ter um health check, que ele vai ficar a cada cinco minutos rodando para fazer um health check do seu serviço, um SLO monitor, que vai ficar a cada 15 minutos rodando para validar o SLO, e um pós -mortem reminder, que vai ficar diariamente rodando, diariamente, assim, a cada nove horas ele roda e faz um pós -mortem de tudo que aconteceu. Ok? Então a classificação do Blast Eraders, Vai definir o modo de operação. Então, o copiloto ali vai descer os necessários para ações de aprovações humanas e vai ser semi-autônomo, beleza? Então, alguns agentes desses vão ser copilotos dos nossos operadores ali do SRE para fazer a manutenção desse serviço que a gente tem.

**[03:34]** Lembrando que aqui a gente está trabalhando só com um serviço, claro que você pode também expandir para outros serviços do seu cluster, ok? Então, ele não serve só para esse serviço, você pode colocar N outros serviços para serem monitorados ou até o cluster todo por essa stack. Fazer o troubleshoot completo aí do seu Kubernetes ou outros stacks que você tem, ok? Passando aqui para o próximo slide, a gente tem aqui o fluxo que o agent de troubleshoot vai seguir. Então, centralizado ali no meio, a gente tem um OpenMBI, que vai ser a arquitetura centralizada, o ponto central de entrada de dados aqui dos nossos usuários. Então, o OpenMBI vai contar ali com quatro MCPs, o K8S MCP, Prometer os MCP, Acknowled Base e os Incidentes MCP. Ok?

**[04:34]** A gente tem quatro stacks aí que vão fornecer dados para o OpenWebUI, nossa, embolei tudo, para o OpenWebUI fazer o troubleshoot para você. Ok? Então, Acknowled Base vai usar ali por trás um ChromaDB. Falando aqui de Knowledge Base, que é um que se destaca aqui, que não é um MCP, é só uma base de conhecimento onde a gente vai consultar algumas coisas. Então, ele vai usar o ChromaDB. O Incident MCP, como já tinha dito, a gente vai usar o FastAPI. E os outros dois aqui a gente vai usar o STDIO convertido para o MCP. Beleza? O Langfuse vai rastrear tudo. Então a gente vai rastrear.

**[05:20]** todas as partes ali com o Langfuse, e a gente vai ter Agents ali com o CopilotMod, onde a gente pode usar ele como copiloto para a operação de SRE, e a gente vai ter alguns Semi-Autonomous Mode ali, onde eles vão iniciar alguma coisa quanto a diagnosticar, e você vai dar continuidade aprovando ali o segmento de um rollout, de um restart, de um scale de pod e assim por diante. Legal? No final, a gente vai ter o diagnóstico com linguagem natural e um pós-mortem, um draft, que é um rascunho do pós-mortem aí, feito para você entregar o relatório final daquele incidente que aconteceu. Ok, pessoal?

**[06:06]** Continuando, a gente aqui na primeira parte, a gente vai fazer um teste aqui com o Fault Injection MCP. O que esse cara é na prática? Ele é só um cara que a gente está criando à parte. Se vocês notarem aqui na arquitetura, ele não aparece aqui. Mas a gente está criando esse cara à parte para a gente conseguir simular um problema dentro da nossa infraestrutura. Então, a gente vai pedir para ele fazer a simulação de um problema, validar se aquele serviço está quebrado e assim por diante. Então, vamos construir. Porém... Antes de construir, a gente vai fazer uma atualização aqui no nosso serviço. A gente vai colocar o serviço aqui. do App API com deployment de produção.

**[06:54]** A gente vai chamar isso de deployment. A gente vai adicionar alguns alerts brownies aqui que o Prometheus vai fazer o get. vai puxar isso automaticamente para dentro das métricas dele, então esse cara vai ter isso lá dentro. Então esse alert rule é um componente do Kubernetes que o Prometheus consome. Ok? E vamos fazer a configuração do nosso novo MCPO, que como eu disse anteriormente aqui, esse novo MCPO, ele vai ser capaz de destruir, destruir não, né? Ele vai ser capaz de fazer o rollout de alguns serviços, fazer um autoscale de alguns serviços, ele pode fazer N coisas. Ok?

---

← [Introdução](../m05-resposta-a-incidentes/fc15-m05-a01-introducao.md) · [Deploy do Serviço](../m05-resposta-a-incidentes/fc15-m05-a03-deploy-do-servico.md) →
