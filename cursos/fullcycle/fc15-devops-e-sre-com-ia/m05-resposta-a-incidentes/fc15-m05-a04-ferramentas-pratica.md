---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Resposta a Incidentes"
aula: 4
titulo: "Ferramentas & Prática"
duracao: "11:27"
status: transcrita
conteudo_id: 18540
video_id: "ff0586d1-3944-442d-a28f-c38c7e99fd59"
temas: []
---

# Ferramentas & Prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Resposta a Incidentes](fc15-m05-resposta-a-incidentes.md)

← [Deploy do Serviço](../m05-resposta-a-incidentes/fc15-m05-a03-deploy-do-servico.md) · [Ferramentas & Prática (Conectar MCP's)](../m05-resposta-a-incidentes/fc15-m05-a05-ferramentas-pratica-conectar-mcp-s.md) →

## Transcrição

**[00:00]** Então, pessoal, retornamos aqui para a gente falar um pouco das nossas ferramentas e práticas aqui. Vamos passar por algumas teorias e depois vamos fazer o deploy do resto das ferramentas que a gente vai usar para o nosso troubleshoot de ponta a ponta. Na etapa anterior, a gente criou o MCP, que a gente consegue injetar problemas dentro da nossa ferramenta para a gente simular problemas que vão ocorrer. aí dentro do nosso ambiente. Ok? Então agora vamos para os próximos aqui falar de algumas coisas que a gente precisa saber antes de fazer a criação do restante. Ok? Então vamos lá. A RAG sobre os Runbooks. Agora a gente vai entender como o próprio OpenMBI consegue consultar os Runbooks via Keynote Base para fazer um enriquecimento do contexto do Generative AI.

**[00:59]** para montar algumas ações mais assertivas, tá bom? Então, o Key Knowledge Base, ele é padrão do OpenAI, quando você sobe ele, ele já cria para você um ChromeDB por trás, já tem um modelo de open source aí que faz embed da informação e guarda essas informações lá, tá? Basicamente aqui, a gente vai subir quatro arquivos .md de Chromebook, que são eles, né? O primeiro vai ser o OOMKilled, que são os procedimentos para pod com status de OOMKilled, incluindo diagnóstico de uso e de memória e recomendação de resources de limits aqui, tá bom? Vai ter também um runbook de Crashloop Backoff, que são os procedimentos para pods com esse erro, com Crashloop Backoff, cobrindo a verificação de logs, configuração e dependências.

**[02:01]** Um high latency, que tem um procedimento para latência alta, incluindo a verificação de dependências, downstream, conexões com banco de dados e assim por diante. E database connection, que é um procedimento para problemas de conexão com banco de dados, incluindo connection pooling e timeouts com banco de dados. Então o fluxo vai buscar lá dentro do nosso banco de dados, do nosso ChromaDB, por aproximação, de acordo com a pergunta do usuário, de acordo com o contexto do usuário, vai trazer essa informação de volta, tá bom? E vai entender o que o usuário está falando ali e vai tomar ações em cima daquilo. Legal? Então, nós vamos criar uma RAG aí, uma Keynote Base com esses Runbooks que eu comentei aqui. Legal?

**[02:56]** Para o próximo aqui, o OpenMBA é a nossa interface de chatops. Então, a gente está definindo isso aí desde o modo anterior. Então, toda a interação com o sistema vai acontecer via chat com linguagem natural. A gente já tinha falado disso também. Então, comandos como simula o homenagem, kill it no app, qual o status do meu pod, aprovar ação pendente, gerar pós-morte no incidente de ontem. Todo em português ou em inglês a gente pode mandar lá que o LLM vai conseguir entender. Mas isso pode ter algumas ações aí que exigem confirmação. Então se eu pedir para ele fazer um rollout em alguma coisa, a gente precisa confirmar e assim por diante. Então a gente vai criar também uma parte aí que a gente vai exigir algumas confirmações do usuário que está operando ali o agent para...

**[03:52]** para dar seguimento na ação. Então, por exemplo, quero fazer o rollout restart do pod X. Então, você vai confirmar. Confirmado, você vai reiniciar aquele pod. Ok? Então, a gente tem aqui o serviço que a gente vai fazer o deploy daqui a pouquinho, que a gente vai falar. A roda diagnóstica de tal API. Ele vai te falar aqui qual que é o diagnóstico. Aí você vai mandar o user. Rollout restart API deployment. Ele vai fazer. Ele vai perguntar seu pedido de aprovação, você vai fazer, vai falar que vai aprovar, user approve e o rollout será feito aqui. Legal? Isso tudo através de ferramentas de MCP. Então, uma coisa que é legal do ChatOps, ele vai democratizar o acesso.

**[04:39]** A gente pode liberar o acesso para várias pessoas aí. Qualquer engenheiro pode ir lá, fazer o diagnóstico, testar e assim por diante. Legal? E tudo vai ficar registrado. A gente vai registrar tudo através do LingFuse. A gente vai fazer algumas atualizações naquela pipeline que a gente criou na aula passada para o LingFuse e vamos fazer tudo ser registrado lá. Tudo que ocorrer será registrado lá. Tá bom? Vamos falar aqui agora do pós-mortem automático. Então, o modelo do pós-mortem automático consome múltiplas fontes de dados para gerar rascunho de audit log e de incidentes. Legal? Então, se você aprovou, quem aprovou, por que aprovou e assim por diante. Os três do LingFuse, a AI diagnosticou e sugeriu. Então, a gente consegue pegar basicamente tudo o que foi sugerido. Tudo que foi aprovado, tudo que foi diagnosticado e colocado no nosso pós-mortem. Tá bem?

**[05:39]** Então o resultado é um rascunho completo com esses cinco W's aí, né? Pra fazer os cinco porquês, né? Pra fazer o nosso pós-mortem aí, tá? Então o rascunho vai incluir resumo do incidente, timeline dos eventos com timestamp, análise dos cinco W's com causa raiz, métrica de impacto, duração, os olhos afetados e assim por diante, e as ações de itens sugeridos, tá bom? O LLM vai fazer cerca de 80% do trabalho, que vai te entregar ali 80% do trabalho pronto, e você vai precisar somente refinar e fazer os ajustes humanos ali, com contexto institucional.

**[06:27]** Qual que são os serviços que podem ter parado, qual que foram os impactos no ambiente, na instituição e assim por diante. Ok? Então, a gente consegue adiantar bastante um assunto aí. Então, aqui o pós-mortem vai ser gerado para a gente de maneira automatizada. Ok? Então, temos algumas ferramentas de mercado que fazem tudo isso já prontas. Então, a gente tem aqui o RotoAI. Que faz a summarização de incidentes em tempo real, timeline automática, ação sugerida e assim por diante. Então, a gente consegue integrar com OpenUI, etc, PGDurry e assim por diante. Temos Incidente.io AI, que a gente consegue fazer agrupamento de alertas, correlacionados, resumo em linguagem natural e um pós-mortem gerando também automaticamente.

**[07:20]** E a gente tem o PGDurry AIOps, que também... A gente consegue fazer um agrupamento inteligente de alertas, supressão de ruídos, se tiver algum problema, tiver algum texto errado, etc., ele consegue ajudar isso com a gente. Porém, na nossa demo, a gente vai construir o nosso próprio sistema, com o OpenWebWire, FastMCP, com os quatro MCPs que a gente está colocando, mais a Knowledge Base, sem depender de um SaaS, sem precisar, em teoria, pagar. Um SaaS para isso. Então, que é isso que a gente está construindo aqui, umas ferramentas de monitoramento diagnóstico com AI, AIOps ali por trás. Legal? Então, agora a gente vai fazer o deploy, a configuração da nossa stack aqui. Legal? Então, faltam algumas coisas para a gente fazer o deploy. Então, a gente vai iniciar aqui no número 1 do Incidentes MCP.

**[08:12]** O que é o Incidentes MCP? Basicamente, a gente vai ter algumas ferramentas aqui. Approve Action. Reject Action, Registrando Action, Queue Switch, Check Queue Switch e Get Audit Logs. Tá bom? Então, basicamente, a gente vai ter essas ferramentas para fazer a aprovação de uma ação, alguma coisa ali, se pedir para fazer um rollout, restart, etc. A gente vai fazer o deploy desse cara agora. Depois a gente volta aqui para fazer o restante dos nossos serviços, da nossa stack, né? Então... Primeira coisa, a gente vai fazer o deploy igual a gente fez lá do inject fault. Então vem aqui observabilidade, observability. Aqui a gente tem um fault inject.

**[08:57]** E a gente vai agora inserir aqui o nosso incident MCP. Ok? Vai ficar aqui dentro de referência. Coloquei no lugar errado aqui. Referência. Ok. Temos aqui o incident MCP. Temos aqui um deploy .sh, basicamente igual ao do outro. Tô trocando os nomes aqui. Temos aqui um Dockerfile, simples também, só simplesmente fazer a instalação, subir no arquivo .py ali. Os requirements, a gente precisa só de um FirstMCP aqui e as tools que a gente tem aqui. Então aqui a gente tem definição de todas as tools que eu falei lá dentro do slide, tá? Então registro -present -actions, a gente tem aqui approve -actions, a gente tem um reject -actions.

**[09:52]** QSuite, CheckQSuite e um GetAuditLog, tá bom? Então a gente consegue fazer toda essa parte aqui com esse serviço MCP que a gente vai ter disponibilizado lá dentro do OpenMPUI, tá? Aqui a gente tem o deployment dele, bem simples também, né? O arquivo manifesto Kubernetes deployment aqui pra gente colocar, vai dentro do MSP de observability e aqui a gente tem o serviço dele, é um service lá que vai se chamar incident-mcp dentro também do Observability, ok? Então vamos fazer agora o deploy dele. Vamos dar um ponto barra, referência, vou deletar aqui que eu aproveitei o comando, então a gente vai chamar esse cara aqui de incident-deploy.sh. Então, bora fazer esse deploy. Build da imagem, vamos subir a imagem aqui para o nosso Docker Desktop.

**[10:51]** Feito isso, ele vai exportar a imagem agora lá para o cluster Kubernetes nosso, nosso cluster K3D, que está rodando. Ok, temos o nosso serviço pronto lá. Teoria, se a gente vier aqui no Kubernetes, temos o nosso serviço deployado aqui. Então vamos aqui no serviço, namespace, Observability, temos o nosso serviço aqui de... Incidentes MCT em funcionamento 100%. Combinado? Então temos o serviço pronto.

---

← [Deploy do Serviço](../m05-resposta-a-incidentes/fc15-m05-a03-deploy-do-servico.md) · [Ferramentas & Prática (Conectar MCP's)](../m05-resposta-a-incidentes/fc15-m05-a05-ferramentas-pratica-conectar-mcp-s.md) →
