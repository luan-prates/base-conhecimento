---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 1
titulo: "Introdução"
duracao: "10:05"
status: transcrita
conteudo_id: 18536
video_id: "ac2e593d-dfea-42e4-be16-ec287a9561bf"
temas: []
---

# Introdução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [Pipeline de Eval de Prompt pt2](../m03-ci-cd-seguranca/fc15-m03-a12-pipeline-de-eval-de-prompt-pt2.md) · [Four Golden Signals](../m04-monitoramento-observabilidade/fc15-m04-a02-four-golden-signals.md) →

## Transcrição

**[00:00]** Fala pessoal, voltamos aqui com o módulo 3 para a gente Falar um pouco de monitoramento e observabilidade assistidos por AI. Então a gente vai conseguir gerar alguns prompts aqui, gerar alguns arquivos para a gente colocar dentro do nosso app. E além disso, vamos fazer o uso de MCP e algumas ferramentas de observabilidade para conectar. Dentro da nossa interface de LLM e conseguir fazer a observabilidade dos nossos serviços através do uso do LLM. Então, no primeiro módulo, a gente fez a fundação ali, a gente construiu alguns arquivos para subir os serviços localmente. No segundo, a gente falou um pouquinho ali de CICD e segurança para subir os arquivos através de uma esteira.

**[00:52]** Os arquivos são os serviços através de uma esteira, os arquivos que a gente criou do módulo 1. E agora, no módulo 3, a gente vai falar um pouco de monitoramento. Então, vamos conseguir monitorar onde tem essa aplicação, onde ela está lenta, se ela está caindo, quais endpoints estão com mais erros, qual é a latência e assim por diante. Então, sem o monitoramento, a gente fica operando no escuro. Com o monitoramento e observabilidade, a gente consegue entender como que está acontecendo. E, como já disse, vamos conseguir fazer isso com linguagem natural, tá bom? Então, vamos cobrir três camadas aí nesse módulo. A gente vai falar um pouco sobre SLI, SLO e SLA, e o erro e erro budget, e os quatro golden signals do SRE, e depois a implementação com o OpenTelemetry e algumas consultas conversacionais, ok?

**[01:48]** Passando aqui para o próximo slide, a gente vai falar das ferramentas que a gente vai trabalhar nesse módulo. Beleza? Antes da gente trabalhar aí nos conceitos, vamos falar um pouquinho aqui. Uma que vocês já conhecem, que é o Open Code Go, que eu venho falando aí desde o início das nossas aulas. A gente já usou no módulo 1, já usou no módulo 2, e agora a gente vai usar aqui no módulo 3 também, para gerar os nossos artefatos com o LLM. Ok? Vamos usar o LM Studio. A gente já usou no módulo anterior para fazer algumas coisas. Vamos continuar usando ele aqui para fazer algumas consultas, algumas conversas com o LLM de maneira local. Como eu já disse, se vocês tiverem conta OpenAI, outra conta da Anthropic, etc., podem se conectar através desse também.

**[02:35]** Estou usando aqui um local para demonstrar para vocês. Agora, mais uma ferramenta nova que a gente vai trabalhar aqui é o OpenMBI. O Open Web UI vai ser a nossa interface para conversação via MCP. Ao invés de a gente consultar usando o Open Code, nós vamos ter uma interface agora no estilo ChatGPT, onde a gente consegue conversar com os nossos serviços via linguagem natural, ver quais os serviços que estão dentro do Kubernetes, quais são os logs deles e assim por diante. No lado da observabilidade tradicional. Temos uma stack com OpenTelemetry, Collector, Prometheus, Tempo, Loki e o Grafana. Ok?

**[03:23]** O Grafana a gente vai ver os gráficos ali dos nossos serviços, etc. No OTSDK a gente vai instrumentar a nossa aplicação. Então a gente vai usar o OpenCollector para instrumentar. O collector, que vai rodar através de um serviço, vai rotear os dados, ou seja, ele vai pegar esses dados e vai entregar nos três backends que armazenam as métricas, os traces e os logs, respectivamente. Ou seja, as métricas vão ficar no Prometheus, os traces vão ficar no Tempo e os logs no Loki. O Grafana unifica tudo e coloca isso em dashboards onde a gente consegue ver. Então a gente vai ter três backends, a gente vai ter a instrumentação através do OpenTelemetry, que vai mandar isso para um coletor OpenTelemetry, o coletor OpenTelemetry vai mandar isso para o Prometheus, para o Tempo e para o Loki, e o Grafana, a gente vai conseguir visualizar isso tudo através de dashboards, etc. Então vai funcionar mais ou menos assim.

**[04:23]** E a observabilidade GI, a gente vai usar um pouco de LengthFuse, tá bom? O OpenMBY, que eu já falei anteriormente, vai mandar os logs do que está acontecendo com o nosso chat para o LingFuse. Então, chamada de MCP, os prompts gerados e assim por diante. Vai ser tudo documentado dentro do LingFuse e a gente vai conseguir rastrear isso de ponta a ponta. E a infraestrutura a gente continua aí. Com o Kubernetes local, com o K3D, e toda essa stack que eu falei de Prometheus, Tempo, Loki, etc., a gente poderia também subir no K3D, se vocês quiserem, fica um desafio aí para vocês, mas eu vou subir aqui no Docker Compose, só para a gente ganhar um pouco de tempo aqui.

**[05:18]** Então eu não vou instrumentar, não vou criar pipelines para a gente instrumentar essa parte. Eu vou subir em Docker Compose, mas fica o desafio para vocês, se vocês quiserem subir dentro do cluster Kubernetes, é super legal também e vocês podem testar o K3D internamente. Nesse módulo a gente vai contar com três demos, então a gente vai ter a demo para gerar a instrumentação do OpenTelemetry Hotel. Beleza? A gente vai gerar um prompt e um código. Ok? A gente vai gerar também dentro da nossa aplicação, vamos gerar um workflow ali que vai fazer os testes do OpenTelemetry quanto a gente subir na pipeline do nosso serviço. Então a gente sobe a pipeline do serviço e ele vai fazer alguns testes ali se o OpenTelemetry está de pé. Ok?

**[06:06]** Teremos um troubleshoot conversacional com MCP mais linguagem natural, NL, que está descrito ali, e uma observabilidade com LingFuseFilter, que vai fazer o envio das informações para o LingFuse do Open Webinar. Falei sistema errado aqui. Então vamos lá. Começando aqui para a parte de SLI, SLI e SLA, a gente vai falar de algumas definições aqui, só para a gente fazer o alinhamento. Por que esses três conceitos são a base de tudo que vamos falar nesse módulo? O Google SRE... que fez as definições de SRE, etc., define três camadas que precisam estar claras na cabeça de todo o profissional que mexe com SRE. Primeiro é o SLI, que é o Service Level Indicator. Imagine que o SLI é como uma medida bruta, um indicador quantitativo do serviço.

**[06:57]** É o número que diz como as coisas estão. Então, basicamente, por exemplo... A latência de resposta das nossas APIs, a taxa de erro de 500 dela é o número de request por segundo que o sistema consegue processar. O SLI não julga, ele só mede. É um termômetro para saber se essa quantidade de erro versus a quantidade de... de chamadas está ok. A gente consegue tirar o erro, o erro limite disso aí. Ok? O SLO é o Service Level Objective. Basicamente é o julgamento do SLI. Então ali é um objetivo. Por exemplo, eu quero que a minha aplicação ela tenha uma disponibilidade de mais que 99 ,95%.

**[07:51]** Então o SLO é onde a gente vai definir qual que é a métrica, a meta do time daquela aplicação ficar online, ok? Então, a gente define isso no SLO, beleza? Então, basicamente, se a disponibilidade do SLI for 99%, a gente não consegue bater o SLO. Então, acaba que a gente perde a meta do mês, sei lá, a gente pode definir por mês, por semana, por sei lá. Acho que faz mais sentido por mês, né? Então a gente pode definir por mês aí. Então a chave é, o SLO é uma definição interna. Então o Steam está dizendo, esse é o nosso padrão de qualidade. Se violado, precisa de uma ação, ok?

**[08:39]** Então o SLO vai definir o objetivo ali do Service Level, beleza? E o SLO, que é para externo. Então é o Service Level Agreement. É o contrato com o cliente. Se você tem um serviço, que é disponibilizado para cliente, você vai definir um SLA para ele e vai falar, nossos serviços ficam uptime 99 ,9 % das vezes do tempo. Então, se acontecer alguma coisa, tem alguma penalidade, algum crédito financeiro e assim por diante. Se vocês notarem, se vocês dão uma pesquisada na AWS, a disponibilidade da AWS hoje é 99 ,99999%. Então, a gente tem um SLA muito agressivo. Então, SLA interno, o objetivo interno, vocês têm que manter esses serviços tanto tempo de pé, beleza?

**[09:32]** E o SLA é para clientes, ok? A gente vai definir que os serviços ficam esse determinado tempo de pé, sem haver falhas, ok? SLI médio, SLA é a meta e SLA é o contrato. Contrato com os nossos clientes, tá? A GNI vai ajudar a gente a definir e mapear o SLA e o SLA automaticamente, ok? Como a gente está falando só de serviços internos aqui, a gente não vai falar de SLA, mas ele vai ajudar a gente a definir ambos aqui, beleza?

---

← [Pipeline de Eval de Prompt pt2](../m03-ci-cd-seguranca/fc15-m03-a12-pipeline-de-eval-de-prompt-pt2.md) · [Four Golden Signals](../m04-monitoramento-observabilidade/fc15-m04-a02-four-golden-signals.md) →
