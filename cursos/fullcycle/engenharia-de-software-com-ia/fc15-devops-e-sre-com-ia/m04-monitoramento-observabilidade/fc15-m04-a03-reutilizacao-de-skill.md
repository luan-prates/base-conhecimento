---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 3
titulo: "Reutilização de Skill"
duracao: "07:25"
status: transcrita
conteudo_id: 18532
video_id: "2c466a8e-806d-4b05-8731-6feb83e8a577"
temas: []
---

# Reutilização de Skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [Four Golden Signals](../m04-monitoramento-observabilidade/fc15-m04-a02-four-golden-signals.md) · [Instrumentação e Consultas pt1](../m04-monitoramento-observabilidade/fc15-m04-a04-instrumentacao-e-consultas-pt1.md) →

## Transcrição

**[00:00]** Então, vamos para o próximo aqui, que é a nossa skill que a gente criou lá no módulo 1. Então, basicamente, a gente vai reutilizar a skill do módulo 1, que a gente fez a criação dela, com mapeamento de SLI e SLO. E essa skill, ela recebe o input da descrição textual do serviço. Por exemplo, REST API. com endpoint CRUD, database Postgres SQL, com cache Redis e assim por diante. E ela vai retornar o SLI organizado com os four golden signals, com latência, tráfego, erros e saturação. O SLO com os targets porcentuais de conceitos específicos, como o 99,9% de disponibilidade, latência de P99 de menos de 500 milissegundos.

**[00:54]** Então o cálculo do erro budget mensal e diário de cada SLO, a gente vai ter isso também, e os troubleshooting de alerta recomendado, que vai falar para a gente quais são os alertas recomendados para essa aplicação. Então aqui, Vamos tentar aqui usar a nossa skill que a gente criou lá no módulo 1. Só dar um barra skills, já está criado aqui. E a gente tem um SLI, SLI mapping aqui. Vamos dar um enter. Basicamente, ele vai definir que já tem toda a descrição que a gente já tinha criado do serviço e assim por diante. Legal? Deixa ele gerar aqui, que eu vou lá na nossa pastinha.

**[01:42]** Dos nossos serviços. Vamos achar aqui a pastinha do serviço. Está aqui. Legal? Ele está aqui dentro de... AppNow. Agent GitHub. Deixa eu voltar aqui e ver onde ele está gerando. Está gerando ainda. Por isso que não apareceu lá. Vou dar um pause aqui. Assim que terminar de gerar, eu já volto com vocês. Estou de volta. Terminou de gerar aqui. Então, a gente tem aqui exatamente todo o planejamento de erro budget gerado. Então, o que levava bastante tempo antes, a gente consegue fazer agora em minutos. Que demorou alguns minutos aqui. Tá bom? Então, vamos lá.

**[02:30]** Minutos por mês. A gente tem 43.830 minutos por mês. De 30,42 dias vezes minuto por mês aqui. Então, a gente tem 86.400 segundos por dia. Então, o nosso budget mensal aqui é basicamente 1, que vai representar o 100%, menos 0,9999. Então, a gente vezes os 43.830 minutos. Então, a gente tem no final aqui mais ou menos 43 minutos de budget mensal. Budget diário, 1 minuto e 26 segundos, que a gente pode ficar indisponível. Então, com esse prompt da skill 1, a gente consegue definir exatamente os pontos aqui dos erros de budget.

**[03:17]** Legal? E definir todas as partes aqui de saturação, de tráfego, etc. Como vocês têm um prompt, eu não vou passar um por um aqui, mas ele serve para a gente. fazer isso. Já demonstrei isso no módulo 1, só estou demonstrando de novo aqui que ele vai funcionar e você pode reutilizar para vários outros serviços que você tem no seu ambiente. Legal? Então, voltando aqui, a gente consegue fazer essa geração de maneira mais fácil, Que demorava antes bastante tempo. A gente consegue usar a nossa AI para fazer isso. Continuando, a gente vai falar aqui um pouco dos For Golden Signals SLI e a gente chega aqui Finalmente na stack que a Gente vai fazer nesse módulo, Ok? Então a nossa stack acompanhando aqui o Diagrama, a gente vai começar aqui pela latência, tráfego, Erros e saturação, legal? O que a gente vai ter aqui embaixo aqui?

**[04:21]** Aqui são nossos Golden Signals, a gente vai ter tudo Isso aqui que vai se derivar do OpenTelemetry, O nosso app vai mandar tudo para o Hotel Collector. Através do Hotel .tk, Ele vai mandar tudo para o OpenTelemetry. Entenda que Hotel é OpenTelemetry, Tá? Só para ficar claro aí. Então, O Hotel Collector aqui vai receber tudo e Vai mandar essas métricas para o Prometheus, Que vai trabalhar com as métricas, Para o Tempo, que vai trabalhar com os traces, E para o Loki, que vai trabalhar com os logs. Através dessas três ferramentas, a gente consegue extrair. Com AI, a parte aqui do For Golden Signals, ok? Aqui tem uma representação do Grafana, Que vai consumir todas essas informações, e o LangFuse, Que aqui acabou que ficou um pouco errado, mas a diferença é, O OpenMBI vai mandar os prompts de tudo que ocorrer para o LangFuse, tá?

**[05:17]** Ele só está na camada aqui mesmo do Grafana, Porque ele é uma camada de observabilidade. Mas quem manda para ele as informações é o OpenMBI. Então a gente vai ter aqui alguns MCPs, então a gente vai ter um Prometheus MCP, Um K8S MCP, onde a gente consegue tirar algumas informações também, E a gente vai ter também o Loki MCP, que ficou oculto aqui, Mas a gente vai ter o Loki MCP, que vai se conectar aqui no OpenMBI, tá bom? Então a gente vai construir todas essas partes, Desde o app aqui, onde a gente vai criar através de um prompt, Eu já tenho o prompt pronto aqui, vou mostrar para vocês, Que a gente vai criar aqui a stack do OpenTelemetry, Ok? A gente vai criar aqui o HotelCollector, A gente vai subir uma infraestrutura local para criar ele.

**[06:05]** O Prometheus, o Tempo, o Loki, o Langfuse, o Grafana, O OpenMBI e os MCPs também vão subir todos nessa stack que eu tenho aqui. Basicamente, é um Docker Compose que eu vou disponibilizar para você. A gente tem um prompt aqui para gerar esse Docker Compose, Porém, eu vou disponibilizar ele completo para vocês também Fazerem uns testes aí e subir isso. Legal? Então, nesse primeiro momento aqui, a gente falou um pouco da teoria. A gente viu uns conceitos aqui de SLI, de SLO e SLA, ok? Do Golden Signals, erro budget, a gente viu aqui um pouco falando deles, E da nossa stack de observabilidade que a gente vai montar nos próximos slides aí, Nas próximas demos, legal? Então, qual que é o próximo bloco?

**[06:54]** Instrumentação e consultas. O que a gente vai fazer? A gente vai gerar o código do Otel via prompt. e validar os tracers, e vai conseguir fazer a detecção de anomalia com linguagem natural, Natural Language, que é o NL, que vai fazer umas queries através de MCP dentro dos nossos serviços, ok? Então a gente, nós nos vemos no próximo bloco aí, onde a gente vai falar dessas stacks aí e dessas atividades. Obrigado pessoal, abraço.

---

← [Four Golden Signals](../m04-monitoramento-observabilidade/fc15-m04-a02-four-golden-signals.md) · [Instrumentação e Consultas pt1](../m04-monitoramento-observabilidade/fc15-m04-a04-instrumentacao-e-consultas-pt1.md) →
