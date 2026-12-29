---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Engenharia de Prompt Mais a Fundo"
aula: 6
titulo: "Self-Consistency"
duracao: "11:39"
status: transcrita
conteudo_id: 1291
video_id: "f8b06661-f696-4301-bbe9-2147b111775e"
temas: []
---

# Self-Consistency

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Engenharia de Prompt Mais a Fundo](dp20-m03-engenharia-de-prompt-mais-a-fundo.md)

← [Tree of Thoughts (ToT)](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a05-tree-of-thoughts-tot.md) · [Introdução](../m04-model-context-protocol/dp20-m04-a01-introducao.md) →

## Material complementar

### Resumo da aula

<https://devfullcycle.notion.site/ebd/24a1423c038880e585ceda3e95501fe1>

###### Post-Mortem Black Friday com Dados Reais

**CENÁRIO:** Sistema de e-commerce ficou completamente fora do ar por 45 minutos durante a Black Friday (14:15-15:00), causando prejuízo de R$ 500 mil. Sistema atende 15k usuários simultâneos no pico.

**CONTEXTO:** Deploy realizado 16h antes do incident com otimizações de performance e nova feature de recomendações. Tráfego subiu de 1,200 para 4,100 RPS antes da falha.

###### Tree of Thoughts

```markdown
**CENÁRIO:** Sistema de e-commerce ficou completamente fora do ar por 45 minutos durante a Black Friday (14:15-15:00), causando prejuízo de R$ 500 mil. Sistema atende 15k usuários simultâneos no pico.

**CONTEXTO:** Deploy realizado 16h antes do incident com otimizações de performance e nova feature de recomendações. Tráfego subiu de 1,200 para 4,100 RPS antes da falha.

**DADOS DISPONÍVEIS:** 
TIMELINE DO INCIDENT
13:45 - Tráfego começa a subir (normal para Black Friday)
14:10 - Primeiros alerts de latência alta
14:15 - Sistema começa a retornar 502/503 errors
14:18 - Complete outage - todos os serviços indisponíveis
14:25 - Equipe declara incident P0
14:45 - Primeiro rollback tentado (falhou)
15:00 - Rollback para versão estável bem-sucedido
15:15 - Sistema 100% operacional

MÉTRICAS DE INFRAESTRUTURA

# Load Balancer Stats (14:00-15:00)
requests_per_second:
  13:45: 1,200 RPS
  14:10: 2,800 RPS  
  14:15: 4,100 RPS (pico antes da falha)
  14:18: 0 RPS (complete outage)

response_times_p95:
  13:45: 180ms
  14:10: 890ms
  14:15: 5,200ms
  14:18: timeout

error_rates:
  13:45: 0.1%
  14:10: 2.3%
  14:15: 15.7%
  14:18: 100%

# Kubernetes Cluster Metrics
cpu_usage_percentage:
  api-pods: 95% (normal: 30-40%)
  database-pods: 78% (normal: 20-25%)
  redis-pods: 45% (normal: 10-15%)

memory_usage_percentage:
  api-pods: 92% (normal: 40-50%)
  database-pods: 88% (normal: 35-45%)
  redis-pods: 67% (normal: 25-30%)

pod_restarts:
  api-deployment: 23 restarts entre 14:10-14:18
  payment-service: 8 restarts entre 14:12-14:16
  user-service: 12 restarts entre 14:15-14:20

LOGS DE APLICAÇÃO
# API Gateway Logs
[2024-11-24 14:10:23] ERROR - Database connection pool exhausted
[2024-11-24 14:10:45] WARN - Redis connection timeout after 5000ms
[2024-11-24 14:11:12] ERROR - Payment service circuit breaker OPEN
[2024-11-24 14:12:33] FATAL - OutOfMemoryError in product-catalog service
[2024-11-24 14:13:01] ERROR - Database query timeout: SELECT * FROM products WHERE category_id = ?
[2024-11-24 14:14:22] ERROR - Unable to acquire database connection from pool
[2024-11-24 14:15:11] FATAL - Too many open files (errno: 24)
[2024-11-24 14:15:45] ERROR - Kubernetes pod killed: OOMKilled

# Database Logs (PostgreSQL)
[2024-11-24 14:09:15] LOG - Active connections: 195/200 (max_connections limit)
[2024-11-24 14:10:01] ERROR - Could not receive data from client: Connection reset by peer
[2024-11-24 14:11:33] FATAL - remaining connection slots are reserved for superuser
[2024-11-24 14:12:12] ERROR - Lock wait timeout exceeded for query: UPDATE inventory SET quantity = ?
[2024-11-24 14:13:44] WARNING - Checkpoint sync took 15.2 seconds (normal: 2-3s)
[2024-11-24 14:14:01] ERROR - Temporary file size exceeds temp_file_limit (2GB)

# Redis Logs
[2024-11-24 14:08:55] WARNING - Memory usage: 4.2GB/4GB (used_memory_rss)
[2024-11-24 14:10:12] ERROR - Background save failed: Cannot allocate memory
[2024-11-24 14:11:30] WARNING - Client connection timeout: id=8472 addr=10.0.1.23:45123
[2024-11-24 14:12:45] CRITICAL - maxmemory limit reached, evicting keys

DEPENDÊNCIAS EXTERNAS
# Payment Gateway (PagSeguro)
response_times:
  14:00-14:10: 150ms avg
  14:10-14:15: 450ms avg  
  14:15-14:20: 1,200ms avg
success_rate:
  14:00-14:10: 99.8%
  14:10-14:15: 97.2%
  14:15-14:20: 89.5%

# CDN (CloudFlare)
cache_hit_rate:
  13:45: 85%
  14:10: 92% 
  14:15: 45% (unusual drop)
origin_requests:
  13:45: 180/min
  14:10: 420/min
  14:15: 1,100/min (cache miss spike)

# Email Service (SendGrid)
queue_size:
  14:00: 150 emails
  14:10: 2,300 emails
  14:15: 8,900 emails (notification flood)

MUDANÇAS RECENTES
# Deploy realizado 23/11 às 22:30 (16h antes do incident)
changes_deployed:
  - "Otimização de query na busca de produtos"
  - "Cache de sessão migrado para Redis Cluster"  
  - "Aumento de timeout do payment service: 5s → 10s"
  - "Nova feature: recomendações personalizadas"
  - "Database connection pool: 150 → 200 connections"

# Configurações alteradas
kubernetes_resources:
  api_pods:
    requests: "500m CPU, 1Gi RAM" → "300m CPU, 800Mi RAM"
    limits: "1 CPU, 2Gi RAM" → "800m CPU, 1.5Gi RAM"
  
database_config:
  shared_buffers: "2GB" → "3GB"
  max_connections: "150" → "200"
  work_mem: "50MB" → "100MB"
  
**OBJETIVO:** Identificar a causa raiz do incident explorando múltiplas hipóteses de falha.

**Etapa 1 – Exploração de hipóteses de root cause:**

Analise, de forma independente, as seguintes hipóteses de falha:

- **Hipótese 1: Infrastructure Overload**
- **Hipótese 2: Database Bottleneck** 
- **Hipótese 3: Application Memory Leak**
- **Hipótese 4: External Dependencies Failure**

Para cada hipótese, siga este raciocínio passo a passo:

1. **Evidências que suportam esta hipótese:** Quais logs, métricas e dados específicos confirmam esta teoria?
2. **Timeline de falha:** Como esta root cause explica a sequência de eventos de 14:10 até 14:18?
3. **Mecanismo de cascade failure:** Como esta causa inicial levou ao complete outage?
4. **Correlação com o deploy:** Como as mudanças realizadas 16h antes contribuíram para esta falha?
5. **Explicação das anomalias:** Como esta hipótese explica métricas anômalas (ex: CDN cache miss spike)?
6. **Fatores que contradizem:** Quais dados NÃO se alinham perfeitamente com esta teoria?

**Etapa 2 – Avaliação comparativa das hipóteses:**

Compare as quatro hipóteses com base nos critérios:

- **Consistência com dados:** Qual hipótese explica melhor todas as evidências?
- **Simplicidade da explicação:** Qual requer menos suposições?
- **Timeline alignment:** Qual se alinha melhor com a sequência temporal?
- **Correlation strength:** Qual tem correlação mais forte com o deploy recente?
- **Cascade mechanism:** Qual explica melhor o complete system failure?
- **Anomaly explanation:** Qual explica melhor as métricas inesperadas?

Classifique cada hipótese como Alta/Média/Baixa probabilidade para cada critério.

**Etapa 3 – Determinação da root cause definitiva:**

- Com base na análise das etapas anteriores, determine a root cause mais provável
- Justifique detalhadamente por que esta hipótese é a mais consistente com os dados
- Identifique fatores contribuintes secundários que amplificaram o impact
- Proponha um plano de prevenção específico baseado na root cause identificada
- Sugira melhorias de monitoramento para detectar este tipo de falha mais cedo  

```

###### Self-Consistency

```markdown
**CENÁRIO:** Sistema de e-commerce ficou completamente fora do ar por 45 minutos durante a Black Friday (14:15-15:00), causando prejuízo de R$ 500 mil. Sistema atende 15k usuários simultâneos no pico.

**CONTEXTO:** Deploy realizado 16h antes do incident com otimizações de performance e nova feature de recomendações. Tráfego subiu de 1,200 para 4,100 RPS antes da falha.

**DADOS DISPONÍVEIS:** 
TIMELINE DO INCIDENT
13:45 - Tráfego começa a subir (normal para Black Friday)
14:10 - Primeiros alerts de latência alta
14:15 - Sistema começa a retornar 502/503 errors
14:18 - Complete outage - todos os serviços indisponíveis
14:25 - Equipe declara incident P0
14:45 - Primeiro rollback tentado (falhou)
15:00 - Rollback para versão estável bem-sucedido
15:15 - Sistema 100% operacional

MÉTRICAS DE INFRAESTRUTURA

# Load Balancer Stats (14:00-15:00)
requests_per_second:
  13:45: 1,200 RPS
  14:10: 2,800 RPS  
  14:15: 4,100 RPS (pico antes da falha)
  14:18: 0 RPS (complete outage)

response_times_p95:
  13:45: 180ms
  14:10: 890ms
  14:15: 5,200ms
  14:18: timeout

error_rates:
  13:45: 0.1%
  14:10: 2.3%
  14:15: 15.7%
  14:18: 100%

# Kubernetes Cluster Metrics
cpu_usage_percentage:
  api-pods: 95% (normal: 30-40%)
  database-pods: 78% (normal: 20-25%)
  redis-pods: 45% (normal: 10-15%)

memory_usage_percentage:
  api-pods: 92% (normal: 40-50%)
  database-pods: 88% (normal: 35-45%)
  redis-pods: 67% (normal: 25-30%)

pod_restarts:
  api-deployment: 23 restarts entre 14:10-14:18
  payment-service: 8 restarts entre 14:12-14:16
  user-service: 12 restarts entre 14:15-14:20

LOGS DE APLICAÇÃO
# API Gateway Logs
[2024-11-24 14:10:23] ERROR - Database connection pool exhausted
[2024-11-24 14:10:45] WARN - Redis connection timeout after 5000ms
[2024-11-24 14:11:12] ERROR - Payment service circuit breaker OPEN
[2024-11-24 14:12:33] FATAL - OutOfMemoryError in product-catalog service
[2024-11-24 14:13:01] ERROR - Database query timeout: SELECT * FROM products WHERE category_id = ?
[2024-11-24 14:14:22] ERROR - Unable to acquire database connection from pool
[2024-11-24 14:15:11] FATAL - Too many open files (errno: 24)
[2024-11-24 14:15:45] ERROR - Kubernetes pod killed: OOMKilled

# Database Logs (PostgreSQL)
[2024-11-24 14:09:15] LOG - Active connections: 195/200 (max_connections limit)
[2024-11-24 14:10:01] ERROR - Could not receive data from client: Connection reset by peer
[2024-11-24 14:11:33] FATAL - remaining connection slots are reserved for superuser
[2024-11-24 14:12:12] ERROR - Lock wait timeout exceeded for query: UPDATE inventory SET quantity = ?
[2024-11-24 14:13:44] WARNING - Checkpoint sync took 15.2 seconds (normal: 2-3s)
[2024-11-24 14:14:01] ERROR - Temporary file size exceeds temp_file_limit (2GB)

# Redis Logs
[2024-11-24 14:08:55] WARNING - Memory usage: 4.2GB/4GB (used_memory_rss)
[2024-11-24 14:10:12] ERROR - Background save failed: Cannot allocate memory
[2024-11-24 14:11:30] WARNING - Client connection timeout: id=8472 addr=10.0.1.23:45123
[2024-11-24 14:12:45] CRITICAL - maxmemory limit reached, evicting keys

DEPENDÊNCIAS EXTERNAS
# Payment Gateway (PagSeguro)
response_times:
  14:00-14:10: 150ms avg
  14:10-14:15: 450ms avg  
  14:15-14:20: 1,200ms avg
success_rate:
  14:00-14:10: 99.8%
  14:10-14:15: 97.2%
  14:15-14:20: 89.5%

# CDN (CloudFlare)
cache_hit_rate:
  13:45: 85%
  14:10: 92% 
  14:15: 45% (unusual drop)
origin_requests:
  13:45: 180/min
  14:10: 420/min
  14:15: 1,100/min (cache miss spike)

# Email Service (SendGrid)
queue_size:
  14:00: 150 emails
  14:10: 2,300 emails
  14:15: 8,900 emails (notification flood)

MUDANÇAS RECENTES
# Deploy realizado 23/11 às 22:30 (16h antes do incident)
changes_deployed:
  - "Otimização de query na busca de produtos"
  - "Cache de sessão migrado para Redis Cluster"  
  - "Aumento de timeout do payment service: 5s → 10s"
  - "Nova feature: recomendações personalizadas"
  - "Database connection pool: 150 → 200 connections"

# Configurações alteradas
kubernetes_resources:
  api_pods:
    requests: "500m CPU, 1Gi RAM" → "300m CPU, 800Mi RAM"
    limits: "1 CPU, 2Gi RAM" → "800m CPU, 1.5Gi RAM"
  
database_config:
  shared_buffers: "2GB" → "3GB"
  max_connections: "150" → "200"
  work_mem: "50MB" → "100MB"

**OBJETIVO:** Identificar a causa raiz do incident através de análise multi-perspectiva para evitar recorrência.

Siga uma abordagem de **self-consistency**, executando esta análise 3 vezes com focos diferentes:

**EXECUÇÃO 1 - PERSPECTIVA: Infrastructure & Platform**
Foque em métricas de infraestrutura, Kubernetes, recursos computacionais e rede.
Analise: CPU, memória, conexões de rede, limites de recursos, configuração do cluster.

**EXECUÇÃO 2 - PERSPECTIVA: Application & Database**  
Foque nos logs de aplicação, queries de database, connection pools e lógica de negócio.
Analise: Queries SQL, connection pooling, cache behavior, application errors.

**EXECUÇÃO 3 - PERSPECTIVA: Dependencies & External Services**
Foque em serviços externos, CDN, APIs de terceiros e integrações.
Analise: Payment gateway, CDN performance, external APIs, network dependencies.

**Para cada execução, identifique:**
1. **Causa raiz mais provável** baseada nos dados da sua perspectiva
2. **Sequência de eventos** que levou ao failure completo
3. **Evidências específicas** que suportam sua hipótese (cite logs/métricas)
4. **Fatores contribuintes** secundários identificados
5. **Recomendações** para prevenção baseadas na sua análise

**CONSOLIDAÇÃO FINAL:**
- Compare as 3 análises e identifique pontos de consenso e os pontos divergentes
- Determine qual perspectiva oferece a explicação mais consistente com todos os dados
- Proponha a causa raiz definitiva e plano de ação para prevenção
```

## Transcrição

**[00:00]** Nós utilizamos aqui o Chain of Thoughts e o Tree of Thoughts para criar a nossa cadeia de raciocínio, a nossa cadeia de análise. O Chain of Thoughts de uma forma mais sequencial e o Tree of Thoughts criando a nossa árvore de processamento, certo? Mas o que aconteceu aqui? Todas essas análises elas foram feitas em uma só perspectiva. Eu executei uma vez com múltiplas possibilidades, mas numa só perspectiva. É aí que entra aqui uma outra técnica de engenharia de prompt, que é o self-consistence. O self-consistence é uma técnica que vai melhorar a confiabilidade das suas respostas, executando o mesmo prompt múltiplas vezes e comparando os resultados. Então você, com o Self-Consistency, você consegue executar um prompt que vai fazer ali uma análise, um raciocínio, mas você consegue criar várias perspectivas, você consegue criar vários perfis diferentes para você executar aquele prompt e ter resultados diferentes. Então ele vai te ajudar a validar as respostas e identificar inconsistências ou erros nos raciocínios. Então, algumas características aqui do self-consistence é você executar várias vezes o mesmo prompt, você vai executar ali múltiplas vezes, você vai conseguir fazer essa comparação de resultados, fazer validação cruzada, porque quando você consegue executar O mesmo prompt, com várias perspectivas, você consegue validar e cruzar os resultados e detectar inconsistências. Então, deixa eu dar um exemplo aqui. Digamos que eu tenha aqui um troubleshoot para fazer ou uma análise de detecção de problema. Tenho que resolver um problema.

**[01:52]** E quando a gente fala em problemas relacionados à aplicação, eu posso analisar numa perspectiva de desenvolvedor de software ou numa perspectiva de analista cloud. As análises vão ser feitas basicamente com a mesma estrutura, com o mesmo passo a passo, mas você vai dar uma home, você vai dar uma função, você vai dar uma persona diferente para cada uma dessas análises. E aí você consegue cruzar depois esses dados e ver o resultado. Deixa eu mostrar pra você aqui um diagrama que fica melhor da gente visualizar isso. Aqui ó, por exemplo, utilizando, opa aqui eu não tô no self-consistency já, mas utilizando aqui o train of thought, aquela nossa análise, eu mostrei pra você a execução com árvores de possibilidades, certo?

**[02:43]** Agora, com o Self-Consistency, olha só o que eu vou fazer. Eu não vou fazer uma árvore de execução. Eu vou criar realmente múltiplas execuções. Então aqui, eu vou ter o meu prompt com o mesmo cenário. Aqui, aplicação web com alta latência, CPU em 90%, como otimizar. E aí ele vai fazer aqui a execução com foco em infraestrutura. estrutura, o foco em aplicação e o foco em dados, como se fosse um DBA ali analisando. E aí cada um deles vai fazer a análise passo a passo. Pô Fabrício, mas isso parece muito com o Tree of Thoughts. Parece! Mas não é, porque novamente, aqui você vê que a execução é justamente com a abordagem. O que eu estou fazendo aqui? Vertical scaling, horizontal scaling e performance tanning. Aqui eu estou dando perspectivas diferentes. Análise baseada em outras perspectivas.

**[03:43]** a perspectiva de infraestrutura, de aplicação e de dados. Eu posso, inclusive, fazer o seguinte, eu posso pegar o self-consistency e combinar aqui com o Tree of Thoughts para que cada uma dessas personas, para cada uma dessas execuções de prompt, execute pensando aqui nessas três possibilidades. É claro que, putz, processamento gigante e por aí vai. Mas aqui, o Tree of Thoughts entraria logo aqui embaixo e aí faria aquela quebra. E aí é claro que depois eu posso fazer uma comparação de resultado, fazer uma análise de consistência e também as inconsistências, verificar denominadores comuns e que não tem em comum para ter o meu resultado final. Então o Self-Consistency está relacionado a múltiplas execuções de prompt. Você vai utilizar principalmente quando você quer ter uma análise sendo feita por várias perspectivas diferentes e aí trabalhar depois essas informações. Então agora Vamos ver aqui um exemplo prático de como fazer isso. Eu tenho aqui, de novo, o meu GitHub Models, utilizando aqui o Nano, e eu tenho aqui alguns prontos para isso. O primeiro exemplo vai ser um pós-mortem. Vou fazer aqui uma análise de problema, de erro que teve depois de uma Black Friday.

**[05:08]** E aí eu coloco aqui ó, cenário, sistema de e-commerce ficou completamente fora do ar por 45 minutos durante a Black Friday, bota aqui o período, causando um prejuízo de 500 mil. E aí, isso aqui é o meu problema e o contexto, o deploy foi realizado 16 horas antes do incidente, vai me dar aqui as informações. E aí, aqui, deixa eu até pegar aqui também, eu vou ter os dados desse incidente, aí eu preciso dar o contexto aqui do que aconteceu. Vou colocar aqui. Beleza, e aí aqui eu tenho todas as informações, o dado do incidente, métrica, o que aconteceu no cluster Kubernetes e por aí vai. E aí o objetivo, deixa eu colocar aqui, deixa eu botar aqui no final, o objetivo vai ser identificar a causa raiz do incidente explorando as múltiplas hipóteses de falha. Então aqui eu vou fazer a análise baseada em múltiplas hipóteses.

**[06:11]** E aí eu vou colocar aqui essas hipóteses. Então percebe que aqui eu estou trabalhando com o Tree of Thoughts. Aqui eu ainda não estou trabalhando com o Self-Consistency. Eu estou pedindo para ele fazer uma análise, aqui, baseada nas hipóteses. A etapa 1, a etapa 2, que é aqui a avaliação das hipóteses. Aqui, eu tenho aqui a hipótese de infraestrutura, de banco de dados, aplicação. E aí eu quero que para cada hipótese ele faça esse raciocínio. Mas eu estou utilizando uma única persona, certo? E aí eu vou executar e vamos ver aqui o que aconteceu. Até está mal formatado aqui o Markdown. Depois eu, quando deixar disponível para vocês, eu dou uma formatada melhor. E aí vamos ver aqui a resposta. Aí vai fazer a análise trabalhando baseado nessas hipóteses, baseado nessas informações.

**[07:09]** E aí, vamos ver aqui o resultado. Aqui, ele faz a variação das hipóteses. Cadê? Cadê? Cadê? Cadê? Aqui, a hipótese 1. E aí, ele vai me dar aqui todas as informações. Já é uma informação rica, detalhada, porque eu estou trabalhando com Tree of Thoughts. Certo? Aqui, a hipótese 4. E aí, eu vou ter aqui a análise comparativa, a classificação final, e aí, a causa raiz do problema. Então aqui eu trabalhei com todas essas hipóteses baseado nas informações e no contexto do meu problema. Só que, de novo, baseado em uma única perspectiva, numa única análise aqui do ambiente. Só que, de novo, quando a gente trabalha com aplicações, quando a gente trabalha num ambiente de DevOps, eu não tenho só uma perspectiva. Então agora, vamos colocar aqui o self-consistency. Vou colocar aqui o meu prompt, beleza? E aí, mesma coisa, aqui o topo é a mesma coisa.

**[08:11]** Só que, aqui embaixo, olha só que legal, siga uma abordagem de self-consistency, e aí eu poderia tirar isso aqui, tá? Mas vamos deixar aqui dessa forma. Poderia colocar aqui, executando essa análise três vezes com focos diferentes. E aí eu boto, ó, execução 1, perspectiva. infraestrutura e plataforma, perspectiva, aplicação e banco de dados, perspectiva 3, dependências e serviços externos e aí para cada execução analise, causa raiz, sequência de eventos, evidências e por aí vai fazendo uma consolidação final. Então percebe que Porque agora eu estou executando, analisando os mesmos dados, só que em perspectivas diferentes. E aí você vai ver que eu vou ter aqui uma resposta baseada na perspectiva de cada um. Ele fala sobre a causa raiz mais provável, sobre a carga de recurso de infraestrutura a internet, evidências específicas, fatores secundários e aqui ele dá as recomendações. E aí aqui perspectiva 2 de aplicação, aqui embaixo perspectiva 3 sobre os serviços externos e aí ele fala, olha só que legal, ele fala sobre CDN, ele fala sobre recursos externos à aplicação.

**[09:30]** E aí aqui ele mostra as evidências, e aí eu tenho uma consolidação final. Eu tenho os pontos de consenso, eu tenho os pontos de divergência, e aí causa raiz definitiva. E aí ele fala sobre o plano de ação de prevenção. Então percebe que eu tenho uma análise aqui muito mais detalhada, porque eu estou trabalhando com diversos pontos de vista diferentes. Eu acabo tendo uma análise avaliando infraestrutura, avaliando a aplicação e avaliando também integração com serviços externos. Então, você vai utilizar aqui o Self-Consistency quando você quiser trabalhar com vários pontos de vista. Então, a documentação, Code Review, análise de log, causa-raiz de algum incidente, decisões arquiteturais, como a gente fez também com o Tree of Thoughts, Acaba que os casos de uso são muito semelhantes. A diferença é que você vai ter essas perspectivas diferentes. Agora, você tem que tomar cuidado porque ele vai consumir mais recursos. Ele vai executar o prompt várias vezes. Então, você precisa ter aqui um número máximo de perspectivas que você vai colocar, de execuções que você vai colocar, mas também você...

**[10:51]** precisa ter ali algo que faça sentido. Então coloca ali de 3 a 5. Você precisa também ter uma variação muito bem clara do que são cada uma dessas personas, do que são os pontos de vista que você vai utilizar e pensar aqui no alto custo computacional desse cara. Ele vai consumir aqui bastante recurso. Então não utiliza ele sempre. Utiliza só quando realmente for necessário. Certo? Então é isso. Logo em seguida, aqui no próximo vídeo, vai estar disponível aí um guia com as técnicas de prompts e uma tabela comparativa. Então já dá uma olhada aí. Vai estar disponível para vocês aí no próximo tópico.

---

← [Tree of Thoughts (ToT)](../m03-engenharia-de-prompt-mais-a-fundo/dp20-m03-a05-tree-of-thoughts-tot.md) · [Introdução](../m04-model-context-protocol/dp20-m04-a01-introducao.md) →
