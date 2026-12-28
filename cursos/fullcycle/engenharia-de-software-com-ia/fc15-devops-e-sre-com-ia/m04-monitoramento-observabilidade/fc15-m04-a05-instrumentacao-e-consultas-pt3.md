---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 5
titulo: "Instrumentação e Consultas pt3"
duracao: "07:56"
status: transcrita
conteudo_id: 18533
video_id: "eadc83f3-1026-4f77-ab10-d321940d4afe"
temas: []
---

# Instrumentação e Consultas pt3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [Instrumentação e Consultas pt1](../m04-monitoramento-observabilidade/fc15-m04-a04-instrumentacao-e-consultas-pt1.md) · [Instrumentação e Consultas pt2](../m04-monitoramento-observabilidade/fc15-m04-a06-instrumentacao-e-consultas-pt2.md) →

## Transcrição

**[00:01]** Vou fazer o deploy lá, vocês já cansaram de ver essa parte? Então, assim que tiver no jeito, mesmo procedimento, a gente vai fazer o pull request. Então, assim que tiver no jeito, a imagem pronta, eu volto aqui para mostrar para vocês que a gente agora consegue chamar o serviço através de uma URL por causa do Ingress, tá? Essa é uma novidade que eu estou trazendo aqui também para essa aula. Eu não tinha falado na outra aula porque a gente estava chamando direto. o nosso container ali através do service. Mas a partir do momento que a gente colocou mais serviços, começou a fazer sentido a gente dar nome para esses serviços através do Ingress, para a gente conseguir visualizar certinho o que a gente está chamando, entendeu? Então tinha faltado o Ingress aqui para o nosso app API e eu acabei de criá-lo. Combinado? Então vamos lá, vou fazer aqui o merge e já volto, pessoal.

**[00:52]** Ok, pessoal, deploy feito aqui. Vocês podem ver que nesse meio tempo até a minha tela aqui mudou de tema. Já foi para o tema escuro aqui. Virou o horário, né? Foi para o tema escuro. Então, não é que o deploy demorou muito, tá, gente? Porque o horário que eu estou fazendo mudou, tá? Então o deploy foi rapidinho, 2 minutos e 4 segundos aqui. E agora a gente já tem um serviço novo rodando aqui dentro. Ok? O serviço já está rodando aqui. A gente já tem o health check sendo feito. Ok? E lá dentro do Grafana, que a gente tinha visto aquela hora, vamos explorar aqui um pouquinho o Grafana. Aqui a gente tem a parte aqui do Health Check, ok? E aqui dentro do Search, a gente pode fazer aqui um Name, Spam Name.

**[01:41]** Esse Spam Name, a gente pode selecionar qual que é o endpoint que a gente quer ver aqui sendo enviado. Então vamos selecionar esse aqui, que é o do teste que a gente tem lá no slide. Que é esse API v1 items aqui. E dar um refresh. Ok. Feito isso, ele está pegando o limite 20 aqui. E o span limit 3. Tá bom? Então vamos fazer aqui uma chamada. Através lá do nosso curl, né? Vamos aqui no curl. Cadê? Cadê? Perdi. Achei. Não, não é esse não. Aqui. Então a gente já tem o curl montadinho aqui. Agora, como a gente criou o Ingress lá com aquele nome, a gente consegue fazer a chamada aqui através do Curlset. E aqui é o retorno do JSON que a gente tem.

**[02:27]** A gente fez um GET na API de itens e ele retornou a lista de itens para mim vazia. Tendo isso, a gente consegue olhar aqui dentro do Grafana que ele vai trazer as informações aqui para mim. Ele aqui embaixo. Então, basicamente, o que aconteceu aqui? Fiz a chamada. Nossos endpoints estão instrumentados pelo OpenTelemetry. O OpenTelemetry está conectado no tempo e o tempo está recebendo todos esses tracers aqui que estão acontecendo lá dentro do pod. Então, se vocês entrarem ali no pod, vou entrar no meu pod aqui agora. Se vocês entrarem no pod agora, vocês vão ver que um deles... Um deles recebeu um getItem.

**[03:15]** E esse getItem vai ser refletido através do OpenTelemetry lá para o nosso dashboard. Nosso dashboard não, desculpa, para o nosso Grafana. Fui longe no dashboard agora. Para o nosso Grafana. E com isso você consegue criar aqui quando foi mais usado, etc. A gente consegue definir isso através de dashboards aqui no Grafana. Tem um addDashboard aqui. Então, vamos abrir aqui. Ele deu problema. Vamos abrir aqui. Add dashboard. Open dashboards. Então a gente consegue colocar aqui um dashboard para a gente acompanhar as chamadas da API aqui dentro. Legal? Isso é só um exemplo do que a gente pode fazer. Podemos criar gráficos com a quantidade de chamadas, quantidade por endpoint e assim por diante.

**[04:03]** Então assim a gente conseguiu instrumentar a parte de tracings aí do nosso serviço. Ok? Então, voltando aqui para o slide, detecção de anomalia aqui com linguagem natural. Então, a gente subiu o nosso serviço e agora a gente quer saber como que a gente pode descobrir a latência, se está alta, se está baixa, se está dando problema, etc. Então, a gente tem aqui o uso de Datadog, que é uma ferramenta paga. A gente tem uma alternativa aqui para o open source, que a gente pode usar nosso próprio pod. A gente tem um Grafana LLM plugin, a gente pode usar dentro do próprio Grafana um LLM plugin para isso. E o Honey, como aqui é um query assistente, que faz perguntas em linguagem natural, em query estruturadas, e mostra endpoints aqui no heat map, que a gente consegue fazer também com a nossa stack open source que a gente está trabalhando. Tá bom? Então, sempre valide a explicação da AI, tá? Antes de fazer, então, se você pede, por que meu serviço está mais lento?

**[05:07]** Por que ele está fazendo isso? Por que ele está fazendo aquilo? Então, valide o retorno da AI, porque... Como eu sempre digo aí dentro do começo, a AI vai te dar as informações, porém é bom você validar. É sempre bom você validar de onde as informações estão vindo, se estão ok e assim por diante. Combinado, pessoal? Então, consultas conversacionais com linguagem natural query. Então, pergunte em português. Obtenha os dados do Prometheus ou Loki e assim por diante. Qual a latência de P99 do serviço EPI nos últimos 30 minutos? Então a gente consegue, através dos MCPs que a gente vai criar na nossa próxima etapa, fazer essas perguntas. Ele vai conseguir montar algumas queries dentro do Prometheus para a gente conseguir puxar isso.

**[05:59]** Mostre os erros 500 da última hora e assim por diante. Então a regra é sempre validar a query antes de confiar no resultado. Validar a query que gerou antes de confiar no resultado gerado pela AI. E pode inventar. Se ela não conseguir fazer a query e retornar alguma coisa sem pena na cabeça, ela pode ter problemas para a parte de responder. Então, ela pode inventar essa parte aí. Ok? Então, o que a gente conseguiu fazer nessa atividade aqui? A gente criou um Open Terminal de Waypoint lá no começo da nossa instrumentação. Fizemos a demo 1, que a gente gerou um código hotel. OpenTelemetry e validamos no tempo que os caras estão chegando lá, os traces. E a consulta de linguagem natural.

**[06:50]** A gente consegue usar linguagem natural para fazer um PromQL e linguagem natural para o LogQL para validação. E a gente, na próxima etapa, vamos usar MCP e Legfuse para fazer o rastreamento dessas coisas todas. Com MCP, a gente vai criar braços para a nossa AI. Basicamente, o MCP dá a capacidade da EA ir buscar algumas coisas em algum lugar, de forma que ela, tipo assim, ah, eu quero fazer a busca de tal coisa. Quando ela sentir necessidade de precisar disso, ela vai conseguir buscar essas coisas internamente com os MCPs que você definiu. E o LengFuse, a gente vai conseguir ver a observabilidade disso. Quais foram as tools que foram chamadas. Quais foram as tools que retornaram alguma coisa e etc.

**[07:38]** A gente consegue ver essa observabilidade completa dentro do nosso LengFuse. E a chamada de LLM e assim por diante. Então é isso, pessoal, nos vemos aí no próximo bloco para a gente falar um pouco de NCP e observabilidade de LLM com LengFuse.

---

← [Instrumentação e Consultas pt1](../m04-monitoramento-observabilidade/fc15-m04-a04-instrumentacao-e-consultas-pt1.md) · [Instrumentação e Consultas pt2](../m04-monitoramento-observabilidade/fc15-m04-a06-instrumentacao-e-consultas-pt2.md) →
