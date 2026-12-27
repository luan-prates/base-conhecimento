---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 2
titulo: "Logs, métricas, traces e spans em aplicações com IA"
duracao: "07:07"
status: transcrita
conteudo_id: 18749
video_id: "81183295-74f8-43e9-a65a-9e4548755791"
temas: []
---

# Logs, métricas, traces e spans em aplicações com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [O problema de operar sistemas com IA](../m07-observabilidade/fc11-m07-a01-o-problema-de-operar-sistemas-com-ia.md) · [OpenTelemetry como padrão e não como destino](../m07-observabilidade/fc11-m07-a03-opentelemetry-como-padrao-e-nao-como-destino.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente começou falando sobre O problema de operar sistemas com IA. A ideia principal foi entender que não basta saber se a aplicação respondeu, Em sistemas com IA a gente também precisa entender como ela respondeu, Quanto custou, quanto demorou, Qual modelo foi usado e quais decisões aconteceram ali no caminho. Agora, antes de a gente falar sobre OpenTelemetry, LangFuse ou qualquer ferramenta específica, A gente precisa alinhar alguns conceitos básicos, Que são logs, métricas, traces, spans e eventos. Esses conceitos não nasceram com a IA, Eles já fazem parte da observabilidade de sistemas há muito tempo. O que muda agora é que as aplicações com a IA adicionam novos sinais que a gente precisa observar.

**[00:50]** Então, vamos começar ali pelos logs. O log é um registro de que algo aconteceu. A aplicação pode registrar que recebeu uma requisição, Chama um modelo, recebeu uma resposta, aplicou um fallback, Teve erro de estrutura de output, Recusou uma resposta ou atingiu algum limite de custo. Então, O log é muito útil quando você quer investigar um caso específico. Por exemplo, Um usuário reclamou que recebeu uma resposta ruim. Se você tem um request ID, Você consegue procurar os logs daquela execução e entender o que aconteceu. Mas o log tem um perigo grande em aplicações com IA, que é logar demais. Prompt, ele pode ter dado sensível. O contexto, ele pode ter informação interna.

**[01:40]** As respostas podem conter dados do usuário. O resultado de ferramenta, Uma tool calling, pode trazer informação privada. Então, o log precisa ser útil, Mas também precisa ser totalmente controlado. Agora, Vamos para métricas. Métrica é um número medido ao longo do tempo. Quantas chamadas foram feitas? Qual foi a latência? Qual foi o P95? Quantos tokens de input foram usados? Quantos tokens de output? Qual foi o custo estimado? Quantas respostas ali foram recusadas? Quantas chamadas usaram o fallback? Quantas falharam ali por output inválido? Então, a métrica é ótima para acompanhar uma determinada... Então, se o custo de uma feature começou a subir, uma métrica vai mostrar.

**[02:28]** Se a latência piorou demais depois de trocar um modelo, A métrica também vai mostrar. Se a taxa de recusa aumentou muito, Essa métrica também, se a gente tiver tudo organizado, Ela também mostra, tá? Mas ela não explica tudo sozinha, Mas ela mostra que algo necessariamente mudou. Agora, já o trace, ele é diferente, tá? A trace é um caminho de execução dentro do sistema. Ele ajuda a gente a enxergar a história de uma requisição. Numa aplicação tradicional, o trace pode mostrar que a API recebeu a requisição, Consultou o banco, chamou outro serviço e retornou. Numa aplicação com IA, Esse caminho pode mudar bastante dependendo da arquitetura. Em um chatbot simples, por exemplo, o trace pode ter só a entrada do usuário, A chamada ao modelo, e a resposta final. Numa aplicação com RAG, Pode ter o query planning, pode ter o retrieval, O re-ranking, a montagem de contexto, chamar o modelo e ter ali as respostas como fonte.

**[03:32]** Numa aplicação com tool calling, a gente pode ter decisão do modelo, a chamada de uma ferramenta, o retorno da ferramenta e uma nova chamada ao modelo para responder. Num agente, a gente pode ter vários passos. Planejamento, chamadas de ferramenta, observação, nova decisão, outra ferramenta, condição de parada para a resposta final. Então, percebe que o trace mostra o fluxo, não apenas o resultado. E dentro de um trace, a gente tem spans. Então, um span representa uma etapa daquele fluxo. Se o trace é a história completa da execução... O span é um capítulo dessa história, vamos dizer assim. Por exemplo, em uma aplicação com IA, você pode ter um span chamado model call, um outro chamado tool call, outro chamado retrieval, outro chamado re-ranking, outro chamado answer generation.

**[04:25]** Cada span pode ter duração, status e os seus atributos. E é aí que a gente começa a registrar as informações importantes sem transformar, tudo num log com texto solto. No span de uma chamada a um modelo, por exemplo, a gente pode registrar o modelo usado, os providers, token de entrada, token de saída e a latência. No span de uma ferramenta, a gente pode registrar o nome da ferramenta, o tempo de execução, o status, se houve erro. Por exemplo, no expand de um reg, a gente pode registrar quantos chunks foram recuperados, quantos foram selecionados e se a resposta veio com fontes. E a gente também tem, então, os eventos. Evento é algo pontual que aconteceu dentro de uma execução. Por exemplo, cache miss, fallback used, clarification requested, structure output failed, no context found.

**[05:23]** Tool Timeout. Então, o evento não precisa virar um span próprio, mas ele marca algo importante que aconteceu no meio do caminho. Então, simplificando, log registra acontecimentos, qualquer coisa que está no passado. A métrica, ela mede o comportamento ao longo do tempo. O trace mostra o caminho de uma requisição e o span representa uma etapa desse caminho. E o evento marca algo relevante dentro dessa execução. O ponto principal é que esses conceitos ajudam a gente a sair dessa caixa preta. Sem eles, a aplicação com IA vira um bloco... Vamos dizer assim, totalmente misterioso. O usuário perguntou, alguma coisa aconteceu, o modelo respondeu. Já com observabilidade, a gente começa a enxergar o caminho.

**[06:11]** Qual etapa rodou, quanto tempo demorou, quanto custou, qual modelo foi usado, se houve ferramentas, se houve RAG, se houve uma recusa, se teve fallback ou qualquer tipo desses tipos de coisa. Então, vamos dizer assim que no nosso laboratório a gente vai usar o projeto do RAG porque ele teve várias etapas bem legais para a gente conseguir observar. Mas o conceito não é exclusivo de RAG. A mesma lógica vale para chamadas diretas a modelos. Classificadores, geradores de relatório, tool calling, Workflows assíncronos e agentes, tá? Então no próximo vídeo a gente vai falar sobre OpenTelemetry, tá? A ideia vai ser entender como que a gente consegue padronizar essa instrumentação para depois enviar esses dados para uma ferramenta onde a gente consiga visualizar e investigar o comportamento ali da aplicação.

**[07:03]** Fechou? Então vamos nessa

---

← [O problema de operar sistemas com IA](../m07-observabilidade/fc11-m07-a01-o-problema-de-operar-sistemas-com-ia.md) · [OpenTelemetry como padrão e não como destino](../m07-observabilidade/fc11-m07-a03-opentelemetry-como-padrao-e-nao-como-destino.md) →
