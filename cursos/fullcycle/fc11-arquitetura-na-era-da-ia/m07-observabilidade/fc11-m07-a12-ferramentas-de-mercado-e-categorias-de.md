---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 12
titulo: "Ferramentas de mercado e categorias de observabilidade"
duracao: "07:13"
status: transcrita
conteudo_id: 18759
video_id: "a3c5fa89-368a-4314-9744-8691b6b947ad"
temas: []
---

# Ferramentas de mercado e categorias de observabilidade

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Controlando captura de conteúdo por ambiente](../m07-observabilidade/fc11-m07-a11-controlando-captura-de-conteudo-por-ambiente.md) · [Custos, budgets e governança operacional](../m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Até aqui a gente trabalhou com uma ideia importante, a nossa aplicação não deve ficar presa diretamente a uma ferramenta específica de observabilidade. A gente instrumentou utilizando o OpenTelemetry, a gente conseguiu exportar via o OTLP e a gente conseguiu mostrar o destino mudando, quando a gente trabalhou entre o Jaeger e o Langfuse. Agora, eu queria organizar melhor, vamos dizer, o mercado, somente para você ter uma visão geral mesmo do que acontece. Porque quando a gente fala de observabilidade para aplicações com IA, existem várias ferramentas, mas elas não estão todas resolvendo exatamente o mesmo problema. Algumas são mais focadas em tracing tradicional, outras são mais focadas em aplicações com LLM, outras fazem...

**[00:51]** parte de plataformas grandes de APM e outras ali vêm integradas ao próprio Cloud Provider. Então, ao invés de a gente ficar decorando nomes, eu acho que é melhor a gente pensar em categorias e talvez isso acabe ajudando melhor. Lembrando que eu estou categorizando aqui de uma forma como eu acho. Vamos dizer como eu acredito, não existe uma documentação formal, mas eu acho que fica meio que simples de você ter um esqueminha para ficar mais tranquilo de você entender. Então, não necessariamente eu preciso e eu quero que você concorde comigo em 100% do que eu vou colocar. Beleza? Então é o seguinte, a primeira categoria é a de ferramentas de tracing tradicional. Aqui entram ferramentas como Jaeger, Grafana Tempo, e elas são muito boas para visualizar traces, spans, latência, fluxo entre serviços e dependências, se você quer entender o caminho de uma requisição, quanto tempo cada etapa levou e onde aconteceu um erro, e esse tipo de ferramenta vai realmente ajudar muito.

**[01:55]** O ponto é que elas não nasceram especificamente para LLMs, então elas enxergam bem o tracing, mas talvez não tragam por padrão uma experiência tão rica para prompts, gerações, custo, tokens, avaliação de respostas e datasets. Mesmo assim, são extremamente úteis, principalmente quando a empresa já tem uma stack de observabilidade mais tradicional. A segunda categoria é a de ferramenta AI-first ou LLM-first. Aqui entram LangFuse, Phoenix, LangSmith e outras soluções focadas em aplicações com modelos de linguagem. O LangFuse, por exemplo, pode receber os traces via... OpenTelemetry, e também oferece recursos específicos para LLM, como token usage, cost tracking, prompt linking e scoring também.

**[02:47]** O Phoenix é uma opção também open source bem forte nesse espaço. A documentação dele posiciona traces como uma forma de capturar model calls, retrieval tool e uso de lógicas customizadas, além de aceitar traces via OpenTelemetry. E a gente tem, por exemplo, a LangSmith, por outro lado. Ela fica muito natural quando o projeto já usa LangChain. Ele faz tracing, debugging, avaliação, monitoramento de aplicações com LLM e a vantagem é a integração do ecossistema do Land Chain. Quando eu estou falando isso, eu estou falando também, por exemplo, do LandGraph. A desvantagem arquitetural é o cuidado para não confundir framework com estratégia de observabilidade.

**[03:37]** A terceira categoria é o famoso APM corporativo. Então, vamos dizer assim, aí entram Datadog e New Relic, por exemplo. A gente tem Splunk. Essas ferramentas são fortes quando as empresas querem olhar e ir junto com o resto do ambiente. E aí eu estou falando da aplicação, da infraestrutura, do banco de dados, das APIs, das filas, dos logs, dos traits e agora também as chamadas de LLM. O Datadog, por exemplo, ele tem recurso de LLM observability para custo estimado, token usage, breakdown por provider, modelo e prompt version também. O New Relic também posiciona AI Monitoring como uma forma de observar performance, custo, qualidade em aplicações com IA, incluindo suporte a frameworks como o próprio LangChain.

**[04:32]** E a quarta categoria é a dos Cloud Providers. Por exemplo, a AWS, o Google Cloud e a Azure estão trazendo ali observabilidade de IA para dentro das suas próprias plataformas. A AWS tem o GNI Observability no CloudWatch, um dashboard de consumo de tokens, logs e traces, inclusive com suporte a frameworks também, como o LangChain e o LangGraph. O Google Cloud também documenta a instrumentação de aplicações generativas com OpenTelemetry e também com exemplos, com o LangChain e também o LangGraph, enviando telemetria para o Google Cloud Observability. A gente também tem o Azure Foundry, que também utiliza OpenTelemetry e as... Application Insights, para observar os agentes com tracings, telemetria de produção também. Então, a decisão arquitetural, ela não é simplesmente escolher a ferramenta mais famosa.

**[05:29]** A pergunta correta é, qual o tipo de visibilidade que eu preciso? Se eu quero tracing abertos e simples, o Jaeger já pode ser o suficiente. Se eu quero observar uma aplicação LLM com prompt, token, custo, traces, etc., o Langfuse, o Phoenix ou o próprio LangSmith, eles podem fazer mais sentido. Agora, se a minha empresa já usa um Datadog, um New Relic da vida, talvez seja melhor integrar e ir dentro da stack que o time já está operando. Então, se eu estou também profundamente dentro de uma AWS, Google, Azure e etc., utilizando as ferramentas dele, talvez já valha a pena utilizar e aproveitar esses recursos nativos de observabilidade. E aí, isso volta para o ponto principal desse módulo. OpenTelemetry ajuda a manter a instrumentação mais aberta, a aplicação emite a telemetria de forma padronizada e O back-end pode ser escolhido conforme a maturidade, custo, governança e o ecossistema da empresa. Então, no nosso curso, a gente usou o Langfuse e o Jaeger porque isso mostra dois mundos.

**[06:32]** Uma ferramenta mais voltada para aplicações com IA e uma ferramenta mais tradicional de tracing. Mas, numa arquitetura real... A escolha precisa considerar o que o time já usa, quais dados podem sair da aplicação, quanto tempo os tracings vão ficar guardados e etc. Além de toda a parte de governança, custos, contratos e tudo mais. Então a mensagem principal dessa aula é... Ferramenta de observabilidade não é apenas uma escolha técnica, é uma decisão arquitetural, também é uma decisão de negócio e vai definir muito como o time investiga os problemas, acompanha o custo, entende o comportamento e opera as aplicações com IA ali em produção.

---

← [Controlando captura de conteúdo por ambiente](../m07-observabilidade/fc11-m07-a11-controlando-captura-de-conteudo-por-ambiente.md) · [Custos, budgets e governança operacional](../m07-observabilidade/fc11-m07-a13-custos-budgets-e-governanca-operacional.md) →
