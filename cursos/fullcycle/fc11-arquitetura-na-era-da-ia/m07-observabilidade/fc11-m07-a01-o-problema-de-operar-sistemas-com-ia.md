---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 1
titulo: "O problema de operar sistemas com IA"
duracao: "06:05"
status: transcrita
conteudo_id: 18748
video_id: "cded1207-1ccc-41cc-9f8f-5dee5ef6e221"
temas: []
---

# O problema de operar sistemas com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [Checklist arquitetural de RAG](../m06-rag/fc11-m06-a35-checklist-arquitetural-de-rag.md) · [Logs, métricas, traces e spans em aplicações com IA](../m07-observabilidade/fc11-m07-a02-logs-metricas-traces-e-spans-em-aplicacoes-com-ia.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No módulo anterior a gente fechou a parte de RAG, a gente construiu um pipeline bem completo, com gestão, chunks, metadados, query planner, re-ranking e etc. Agora a gente vai dar um passo importante, entender como que a gente opera tudo isso em produção. Porque uma coisa é fazer a aplicação funcionar. Outra coisa é saber o que está acontecendo quando ela está rodando de verdade. Em sistemas tradicionais, quando a gente fala de operação, normalmente olhamos para coisas como erro 500, tempo de resposta, consumo de CPU, memória, logs, chamada ao banco de dados, filas, APIs externas e assim por diante. E isso continua existindo. A IA não remove nada disso. Só que ela adiciona uma nova camada de incerteza.

**[00:52]** Agora, uma requisição pode responder com status 200 e ainda assim... ter dado problema. Ela pode ter custado caro demais, pode ter demorado mais, pode ter usado o modelo errado, ou consumido o token demais. A gente pode ter recuperado o contexto errado no RAG, a gente pode ter chamado um re-ranker sem nenhuma necessidade. Ou seja, a gente pode até inclusive ter recusado quando ela deveria responder alguma coisa. E no final das contas... ter respondido com uma confiança, mas sem evidência suficiente. Então, o problema, ele muda. Não basta perguntar, a API respondeu, e a pergunta passa a ser, como ela respondeu? Qual modelo foi usado?

**[01:40]** Quantos tokens entraram? Quantos tokens saíram? Quanto custou aquela chamada? Qual foi a latência da geração? Teve cache hit? Teve fallback? Reg foi usado? Quantos chunks foram recuperados? Quantos entraram no contexto final? A resposta teve fonte. Então, se você começa a perceber, a operação da aplicação começa a se misturar com a qualidade da experiência e com o custo do negócio. E esse é o ponto central desse módulo. Quando colocamos a IA dentro de uma aplicação, a observabilidade deixa de ser apenas uma preocupação de infraestrutura, ela vira, na realidade... Parte da arquitetura da solução. Se você não observa bem, você não consegue responder perguntas simples. Por exemplo, qual feature está consumindo mais tokens?

**[02:30]** Qual tenant está gerando mais custo? Qual modelo está mais lento? Qual query planner está pedindo esclarecimento demais? O reg está retornando chunks ruins? Então, o que acontece é o seguinte. Isso aí são sinais. que a aplicação acaba virando uma espécie de uma caixa preta. E quando a aplicação com IA vira uma caixa preta, o time começa a tomar decisões no escuro. Troca de modelo sem saber se o problema era retrieval. Aumenta o top case sem saber se o problema era chunking. Ele diminui o custo sem saber qual feature está gastando. Muda o prompt sem saber se o prompt era realmente o gargalo. Então a observabilidade... Ela serve justamente para evitar isso. Só que aqui a gente precisa tomar cuidado.

**[03:20]** Observar não significa simplesmente logar tudo. Em aplicações com IA, logar tudo pode ser perigoso. O prompt pode ter dado sensível, por exemplo. Um contexto de um RAG pode conter informação interna. Então, as respostas, inclusive, às vezes têm dados ali do usuário. A gente tem que tomar muito cuidado com essa parte de informação privada. Então, no final das contas, o desafio acaba sendo duplo. De um lado, a gente precisa enxergar, por exemplo, um pipeline. De outro lado, a gente tem que conseguir controlar o que é enviado para as ferramentas de observabilidade. E isso sim... envolve, no final das contas, a arquitetura. A aplicação precisa decidir quais dados vão para os logs, quais viram atributos de trace, quais ficam só ali em ambiente de desenvolvimento, quais precisam ser mascarados, quais podem ser agregados e quais nunca devem sair ali do runtime.

**[04:18]** Então, ao longo desse módulo, a gente vai organizar isso em algumas camadas. Primeiro, a gente vai revisar fundamentos de observabilidade, logs, métricas, traces e spans. Depois, a gente vai falar sobre OpenTelemetry, não como uma ferramenta final, mas como um padrão para instrumentar e transportar a telemetria. Em seguida, a gente vai usar uma ferramenta real para visualizar o que está acontecendo no nosso pipeline de IA, por exemplo. A ideia é olhar para o nosso projeto, e a gente vai usar ali como exemplo o nosso de RAG, e transformar aquele fluxo em algo observável. Então, a gente quer enxergar as etapas como query plane, retrieval, re-ranking e answer generation, por exemplo. Então a gente quer ver o tempo de tokens, o modelo, o custo estimado, as fontes, a quantidade de chunks e decisões que são tomadas ali pelo pipeline.

**[05:13]** E depois a gente vai ampliar um pouco a discussão para mercado, porque a gente tem ferramentas e empresas como Datadog, New Relic, AWS, o Google Cloud, a Azure, a gente tem o Phoenix, a gente tem o Langsmith e outras ferramentas. Então, não dá para só decorar nomes, mas a gente precisa entender um pouquinho onde cada tipo de solução entra numa arquitetura real. Então, nesse primeiro vídeo, guarda essa ideia. Em sistemas com IA, observabilidade não é só saber se o sistema está no ar. Conseguir reconstruir o comportamento da aplicação, entender custo, latência, contexto, modelo, resposta, e tudo isso é decisão arquitetural. Então, se a gente não consegue observar, a gente não consegue operar. E se a gente não consegue operar, a gente não consegue confiar no sistema ali em produção.

---

← [Checklist arquitetural de RAG](../m06-rag/fc11-m06-a35-checklist-arquitetural-de-rag.md) · [Logs, métricas, traces e spans em aplicações com IA](../m07-observabilidade/fc11-m07-a02-logs-metricas-traces-e-spans-em-aplicacoes-com-ia.md) →
