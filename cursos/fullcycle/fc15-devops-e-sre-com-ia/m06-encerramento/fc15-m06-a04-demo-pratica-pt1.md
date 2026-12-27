---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 4
titulo: "Demo Prática pt1"
duracao: "12:09"
status: transcrita
conteudo_id: 18549
video_id: "1fc2ac2c-c740-4463-97d6-a42e79037f66"
temas: []
---

# Demo Prática pt1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Agente SRE Operacional pt2](../m06-encerramento/fc15-m06-a03-agente-sre-operacional-pt2.md) · [Demo Prática pt2](../m06-encerramento/fc15-m06-a05-demo-pratica-pt2.md) →

## Transcrição

**[00:00]** Fala pessoal, tô de volta aí. Vamos para nossas demos aqui agora. Vou executar cada passo, se algo quebrar. E pode quebrar, claro. Sistemas, né? A gente sabe que pode quebrar o tempo todo. Mas vamos debugar juntos, se acontecer alguma coisa. E esta é a realidade da operação aí do dia a dia. Se quebrar algo, você tem que ir lá e operá-lo, e arrumar para voltar a funcionar. Tá bom? E antes de começar a demo, Eu vou deixar dois slides aqui de arquitetura como referência, tá bom? Então, a arquitetura é a mesma que a gente construiu no módulo 4. O Open Web UI vai ser o orquestrador central ali, conectando a três modelos que a gente criou dentro do próprio Open Web UI e quatro MCPs, que a gente criou dois e fizemos a importação de dois que já existiam aí na web, a gente trouxe para dentro para usar junto com o MCP, que faz parte ali do Open Web UI.

**[01:02]** O ChromaDB vai ser o nosso Knowledge Base, que a gente vai guardar nossos dados vetorizados, e o LangFuse vai ser a nossa parte de auditoria. A gente vai conseguir ver tudo o que aconteceu. Então, quem quiser revisar os slides 9 e 10, mostra um diagrama detalhado do que a gente tem de... infraestrutura e do que a gente tem de arquitetura e dos nossos serviços. Ok? Aqui é só a parte mais visual mesmo, que eu estou mostrando aqui para vocês. Legal? Então, antes da gente iniciar, vamos fazer só um checklist rápido aqui do que a gente tem rodando lá dentro do nosso cluster, tá bom? Então, nos dois primeiros pods aqui, temos o nosso serviço de App API.

**[01:51]** Dois pods, o PostgresSQL e o Redis, que são usados dentro do App API. Esses aqui são pods do kube-system, não interessa para a gente. Esses aqui são pods do Prometheus, também não interessa para a gente neste momento. São pods que são criados quando o sistema é colocado aqui dentro. Os pods de observabilidade aqui, do namespace de observabilidade. Então, a gente tem um fault injection, que é o que a gente vai inserir o problema dentro do nosso ambiente. O problema será inserido dentro do App API, ok? Temos o Grafana para fazer o dashboard, essas coisas de monitoramento. Incidentes MCP, que é onde a gente faz as confirmações, onde a gente consegue gerar a confirmação, se o agent for tomar alguma ação, esse cara que vai fazer para a gente. A gente já tinha falado isso no módulo 4.

**[02:38]** Temos o Lock, o Hotel Collect, onde a gente vai coletar os nossos... os nossos dados e enviar para o Prometheus, que está logo aqui abaixo, e o tempo para fazer alguns logs de auditoria. Dentro do OpenMBI, do namespace e do OpenMBI, a gente tem o LinkFuse, os dois LinkFuse estão rodando aqui dentro, temos o MCP e temos o OpenMBI propriamente dito, que está aqui rodando. Legal? Um ponto, tá gente? Essa distribuição foi o que eu achei que fez mais sentido aqui para a construção da nossa aula. Porém, você pode separar de diversas maneiras. Você pode criar um namespace para MCPs, que a gente pode colocar MCPO lá dentro. Você pode criar um MCP só para o OpenMUI, tá bom?

**[03:26]** Vocês podem criar um MCP de observability para colocar as ferramentas de observability lá dentro. Igual a gente tem aqui esse observability, acabou que veio dois MCPs para cá também. tá bom? Então, nome do namespace fica a critério de vocês, se vocês quiserem mudar aí, beleza? Pra testar mesmo, ver se tá funcionando, se tá tudo ok, legal? Então, vamos lá, vamos passar aqui pra nossa primeira demo, que já, opa, já tá aberta aqui já, vamos passar na nossa primeira demo aqui, onde a gente vai fazer uma demo de OOM Killed, dentro do nosso Kubernetes dos nossos serviços lá. Então a gente vai diagnosticar e tomar alguma ação. Tá bom? Primeira parte, a gente vai injetar um problema.

**[04:16]** Então injetamos o problema lá. Segunda parte, a gente vai usar o agent que a gente criou de SRE Troubleshoot para fazer o diagnóstico via K8S MCP e Prometheus MCP. Ah, aqui é troubleshoot. Eu tô falando o Trash World e tem algumas aulas, né? Eu tava lendo errado. Desculpa por esse erro aí, pessoal. O nome do nosso agent é SRE Troubleshooter. Tô falando errado. Então a gente vai ter o Incidentes MCP que vai registrar que aquela action é pendente. Tá bom? O humano vai aprovar via chat. Nós que estamos interagindo com o chat vamos aprovar. E... O K8S vai fazer a execução do rolling restart aí pra restaurar o nosso S ali, ó.

**[05:06]** Tá bom? Então, o que você vai ver? Comando de linguagem natural, a gente já sabe. Pods entrando com um crash loop back off, tá bom? Modelos diagnosticados ferramenta MCP. Solicitação de aprovação, a gente vai ter aqui. A gente viu isso aqui um pouquinho na última aula. E aprovação humana e execução da correção, ok? Então, vamos lá. Vamos aqui na primeira parte do nosso problema. Do nosso demo, na verdade. O nosso problema vai acontecer agora. Então, o primeiro passo aqui para a nossa primeira demo, nós vamos selecionar aqui o modelo que a gente criou na última aula, que é o SRE Troubleshooter. Beleza?

**[05:55]** Vamos selecionar ele aqui. A primeira coisa que a gente vai fazer vai ser pedir. para ele verificar como que está a saúde dos nossos pods. Então vamos editar esse prompt. Verifique a saúde do serviço app API no namespace demo app API. Mostre o status dos pods e os SLOs atuais. Então vamos lá. Espera ele responder aqui. Lembrando que eu estou usando o modelo localmente na minha máquina, rodando aqui dentro do meu computador. Então, vocês podem usar modelos além desse também, tá? Vocês podem usar modelos aí de clouds e assim por diante. Que, inclusive, a resposta provavelmente pode ser até mais rápida do que a minha aqui.

**[06:44]** Então, ele já está começando a executar aqui, fazendo a chamada de algumas tools. Fez a chamada de várias aqui, inclusive, juntas. Vamos ver se ele colocou. Os pods com deployment appi não foram encontrados. Vou listar o recurso namespace. Vamos ver aqui. Agora vou obter mais detalhes. Está obtendo alguns detalhes do pod aqui. Ok. Olha, notei que o deployment de ambiente tem um clash loop inject, que indica que é uma falha injetada para demonstração. Vou investigar o pod. Então, ele está investigando aqui. Ficou alguma variável lá solta que está errada, inclusive.

**[07:30]** Essa variável não deveria existir. Mas tudo bem. Ele está verificando. Está vendo, falando aqui que as métricas não estão retornando nenhum dado. Vamos aguardar aqui ele dar o resultado. Ele verificou se o Prometheus está funcionando. Então, ele fez várias chamadas aqui de tools. Está vendo que ele consegue encadear várias tools aqui para fazer essa chamada. Ele fez até um search aqui no Knowledge Base. Que bacana. Ele explorou o search aqui no Knowledge Base. Ok. Ele está respondendo o resto lá agora.

**[08:17]** Deixa eu ver o que ele explorou aqui no log de base. Explorou algumas coisas aqui no log de base. Então, vamos lá. Status, serviço e API. Então, ele retornou aqui os dois pods. Temos aqui running e o criado em. Os dois pods estão rodando com o 2 de sucesso. 2 / 2 com ready. O nome aqui do nosso deployment. As réplicas. Tem duas aqui, duas atualizações, total, algo assim por diante. Strategy. Health check de performance, o log dos pods mostram apenas respostas saudáveis, como latência, excelentes e assim por diante. Alertas de evento, então aqui, third get resource metric horizontal, o pod não consegue obter métrico de CPU, porque o pod não tem request de CPU configurada.

**[09:07]** Interessante, a gente achou algum, podemos achar algum probleminha aqui, nesse caso. Prometheus, health up. Data de scrap, alguma coisa assim, e os SLOs atuais. Então, infelizmente, as métricas do Prometheus não estão retornando dados aqui. Tivemos um problema aqui com as métricas do Prometheus. Provavelmente ele não está enviando os dados lá para dentro do pod. Mas isso aqui não há problema. A gente configura depois e consegue ver isso aqui. Então, algumas recomendações que ele deu aqui. Verificar se o app... exporta métrica, confirmar que a aplicação está exportando as métricas de latência em erro, para o endpoint, métricas, depois a gente pode verificar isso, configurar o request de CPU, adicionar request de CPU e deployment, aqui já deu uma recomendação, e remover a fault injetada aqui, se o crash loop reject true não for necessário, removam, remover das variáveis, ok?

**[10:13]** Deixa eu recarregar o chat aqui, para ver. Ah tá, faltou um pedacinho, o chat não completou. Remova, cadê? Aqui ó. Se for necessário, remova do ambiente. Validar o Cephs Monitor, Verificar se o Cephs Monitor está configurado corretamente para coletar as métricas. Ok? O estado geral operacional pode estar rodando, Com os cheques passando, tudo certinho. Temos o nosso pod rodando, que é o que importa pra gente nesse momento, beleza? Então, na próxima etapa aqui, nós vamos fazer a injeção, Injetar dentro do pod um problema, tá? Então, como que a gente vai fazer isso? Nós vamos pedir para o nosso...

**[11:01]** Deixa eu achar aqui. Na verdade a gente não criou um agent específico para esse cara. Então vamos... Deixa eu dar uma olhada. Vamos dar uma olhada aqui. Porque eu não me lembro, não me recordo. Essa aí é troubleshoot. Vamos ver se ele tem aqui a parte de inject. Fault inject está selecionada. Nós podemos pedir para aquele chat lá mesmo fazer o fault inject. Ok? Vamos voltar aqui naquele chat, está aqui em cima. Então, simule. Vamos lá. Simule um OOMKill LED no app -api. Vamos fazer uma simulação aqui.

**[11:49]** Vamos mandar aqui para ele. Guardar a resposta. Como tem muitas ferramentas aí, ele está demorando um pouquinho para processar e o nosso contexto está ficando bem grande. Tá bom? Então vamos aguardar um pouquinho para ele fazer o processamento.

---

← [Agente SRE Operacional pt2](../m06-encerramento/fc15-m06-a03-agente-sre-operacional-pt2.md) · [Demo Prática pt2](../m06-encerramento/fc15-m06-a05-demo-pratica-pt2.md) →
