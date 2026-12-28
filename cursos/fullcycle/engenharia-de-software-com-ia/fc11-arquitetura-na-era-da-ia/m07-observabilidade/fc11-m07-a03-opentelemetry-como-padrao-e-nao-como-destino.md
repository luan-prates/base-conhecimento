---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 3
titulo: "OpenTelemetry como padrão e não como destino"
duracao: "05:49"
status: transcrita
conteudo_id: 18750
video_id: "ab30d60f-4078-4e70-bdf2-7a3671e3e036"
temas: []
---

# OpenTelemetry como padrão e não como destino

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Logs, métricas, traces e spans em aplicações com IA](../m07-observabilidade/fc11-m07-a02-logs-metricas-traces-e-spans-em-aplicacoes-com-ia.md) · [Instrumentando o pipeline com OpenTelemetry](../m07-observabilidade/fc11-m07-a04-instrumentando-o-pipeline-com-opentelemetry.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente alinhou os conceitos de logs, métricas, traces, spam e eventos. A gente viu que esses conceitos não nasceram com IA, mas que em aplicações com IA eles passaram a carregar informações totalmente novas, como modelo usado, tokens, custo, contexto, ferramentas e tudo mais. Agora, a gente vai falar sobre OpenTelemetry. E a primeira coisa importante é entender o que o OpenTelemetry não é. O OpenTelemetry não é... uma tela de um dashboard, ele não é um Datadog, ele não é um New Relic, ele não é um Langfuse. Na realidade, ele não é a ferramenta final onde você necessariamente vai entrar para investigar uma resposta.

**[00:47]** O OpenTelemetry é um padrão e um conjunto de ferramentas para instrumentar, coletar e exportar... Então, em outras palavras, ele ajuda a sua aplicação a produzir dados de observabilidade num formato mais padronizado. E por que isso é importante? Porque sem um padrão, cada biblioteca, cada framework, cada provider e cada time acabam registrando telemetria de um jeito diferente. Um time chama de model, o outro time chama de LLM model, o outro chama de deployment, o outro chama de engine. Então, um time registra um token, por exemplo, sei lá, com input tokens, o outro como prompt tokens. Então, parece detalhe isso aí no começo, mas quando a aplicação cresce, fica muito difícil de fazer a correlação de tudo isso, tá? Então, o OpenTelemetry, ele tenta organizar essa história.

**[01:38]** A ideia básica é, a aplicação gera traces, métricas e logs usando um SDK e as convenções ali conhecidas. Depois, esses dados podem ser enviados para diferentes destinos. Pode ser um LangFuse, o Phoenix, o Datadog, o New Relic, o Azure Monitor, o Google Cloud Observability, o CloudWatch, o Grafana Tempo, o Jaeger e outras soluções por aí. Então, pensa nele como uma chamada de instrumentação e transporte. A aplicação não deveria ficar totalmente presa a uma ferramenta específica desde o primeiro dia. Se o instrumento, tudo... apenas com uma API proprietária, talvez funcione bem naquele momento, mas depois de trocar ou combinar ferramentas, pode ficar mais difícil. Com OpenTelemetry, eu consigo ter uma base muito mais aberta.

**[02:28]** A arquitetura típica fica mais ou menos assim. A aplicação executa uma requisição. Dentro dela, a gente cria spans para etapas importantes. Por exemplo, como chamada ao modelo, retrieval, call, re-ranking, geração de resposta ou qualquer outro passo que a gente ache relevante. Esses spans carregam atributos, por exemplo, nome do modelo, provider, quantidade de tokens, tempo da chamada, se houve erro, se houve fallback, a quantidade de chunks recuperados e por aí vai. Depois, esses dados são exportados. Às vezes a aplicação exporta direto para uma ferramenta. Em outros cenários, ela manda para um OpenTelemetry Collector. O Collector funciona como um intermediário. Ele recebe a telemetria, pode processar, filtrar, transformar e encaminhar para um ou mais destinos, no final das contas. E isso é útil em arquitetura, porque separa completamente essa parte de responsabilidades.

**[03:26]** A aplicação fica responsável por instrumentar o que importa. O Collector pode cuidar... de roteamento, transformação, enriquecimento e inclusive a exportação dos dados. A ferramenta final, ela fica apenas para visualização, busca, dashboards, alertas e toda a parte de análise. Agora, um cuidado, tá? O OpenTelemetry não decide sozinho o que é importante observar. Quem decide isso é a arquitetura da aplicação. No nosso caso, não basta criar um span genérico chamado chat, porque isso não vai ajudar muito. A gente precisa pensar nas etapas que realmente explicam o comportamento do sistema. Em uma chamada simples do modelo, talvez um span de model call seja suficiente.

**[04:12]** Num workflow com ferramentas, talvez faça sentido ter span para cada tool call. Em um agente, talvez cada ciclo de decisão e execução precise aparecer. Por exemplo, no nosso lab de RAG, a gente vai usar os spans como... query planning, retrieval, re-ranking, answer generation. Porque essas etapas são importantes e explicam por que uma resposta foi gerada. Então, o OpenTelemetry não é o objetivo, vamos dizer assim, final da aula. O objetivo final é... Observabilidade. O OpenTelemetry entra como um meio para gerar dados de forma mais padronizada e permitir que a gente envie esses dados para uma ferramenta onde seja possível investigar ali o sistema.

**[04:59]** Então, nesse módulo, a ferramenta principal, provavelmente, a gente vai trabalhar com uma LangChain da vida. A gente vai usar o LangChain como um destino visual para enxergar o pipeline. Vamos dizer assim. Mas o conceito por trás, ele vale para outras ferramentas também. A mensagem principal dessa aula é... O OpenTelemetry é a camada que ajuda a aplicação a falar a linguagem da observabilidade, mas o valor ele aparece quando essa telemetria é bem pensada, bem filtrada e enviada para uma ferramenta onde o time consegue investigar o comportamento, custo, latência e qualidade, tá? Então, no próximo vídeo, a gente vai começar ali essa parte mais prática. Vamos instrumentar ali o nosso pipeline com o Spence, preparar o projeto para enxergar essas etapas de execução ali de forma mais... Mais clara.

---

← [Logs, métricas, traces e spans em aplicações com IA](../m07-observabilidade/fc11-m07-a02-logs-metricas-traces-e-spans-em-aplicacoes-com-ia.md) · [Instrumentando o pipeline com OpenTelemetry](../m07-observabilidade/fc11-m07-a04-instrumentando-o-pipeline-com-opentelemetry.md) →
