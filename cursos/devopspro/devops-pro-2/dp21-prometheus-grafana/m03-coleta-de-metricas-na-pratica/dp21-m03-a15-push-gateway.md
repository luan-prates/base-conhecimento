---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 15
titulo: "Push Gateway"
duracao: "09:46"
status: transcrita
conteudo_id: 1341
video_id: "90ca2425-d4fb-4230-95cd-d5b70d97a0ec"
temas: []
---

# Push Gateway

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Implementando no Kubernetes](../m03-coleta-de-metricas-na-pratica/dp21-m03-a14-implementando-no-kubernetes.md) · [Instrumentação para PushGateway](../m03-coleta-de-metricas-na-pratica/dp21-m03-a16-instrumentacao-para-pushgateway.md) →

## Material complementar

### Material Complementar (4 – Push Gateway)


### Resumo da aula

<https://devfullcycle.notion.site/ebd/2851423c03888088b76ced14fe6e118c>

##### 📋 O Terceiro Desafio: Jobs Efêmeros e Métricas Batch

###### A Nova Realidade do Negócio

Após implementar com sucesso as **métricas de aplicação** e **PostgreSQL Exporter**, você recebe uma demanda crítica sobre automatização de relatórios.

**📞 Segunda-feira, 09:00**

> Sara (CTO): "Agora que temos visibilidade em tempo real, precisamos automatizar nossos relatórios de vendas! Queremos um job diário que processe dados e nos dê insights de negócio."

**📞 Segunda-feira, 10:30**

> João (Product Manager): "Preciso de um relatório PDF automático com faturamento, ticket médio, produtos mais vendidos... E quero métricas desse processo! Quanto tempo demora? Quando foi a última execução?"

**📞 Segunda-feira, 14:00**

> Maria (Desenvolvedora): "O problema é que jobs batch são diferentes da aplicação web. Eles executam, processam e finalizam. Como coletar métricas de algo que não fica online?"

---

##### 🎯 O Diagnóstico: Jobs Efêmeros vs Métricas Contínuas

###### ✅ **O Que Já Funciona (Aplicações Long-Running)**

- **Flask App**: Endpoint `/metrics` sempre disponível
- **PostgreSQL**: Exporter coletando métricas constantemente
- **Scraping**: Prometheus faz polling regular
- **Visibilidade**: Métricas em tempo real

###### ❌ **O Problema dos Jobs Batch**

- **Execução Efêmera**: Container inicia → processa → finaliza
- **Sem Endpoint**: Não há `/metrics` para scraping
- **Timing**: Job pode executar e morrer antes do Prometheus coletar
- **Cron/Scheduling**: Execuções em horários específicos
- **Métricas Perdidas**: Dados importantes não chegam ao Prometheus

###### 🔄 **Cenário Típico - O Que Acontece**

```
06:00 → Job Batch inicia container
06:01 → Processa relatório de vendas
06:02 → Gera PDF com 1.2MB
06:03 → Finaliza container
06:05 → Prometheus tenta scraping → 💥 Container já morreu!
```

---

##### 💡 Solução: Push Gateway do Prometheus

###### **Como Funciona o Push Model**

Diferente do **scraping tradicional** (pull), o Push Gateway inverte o fluxo:

1. **Job Batch** conecta no **Push Gateway**
2. **Envia métricas** via HTTP POST
3. **Push Gateway** armazena temporariamente
4. **Prometheus** faz scraping do Push Gateway
5. **Métricas preservadas** mesmo com job finalizado

###### **Arquitetura Completa**

```mermaid
graph TB
    subgraph "E-commerce Stack"
        App[Flask App<br/>:5000/metrics<br/>métricas tempo real]
        DB[(PostgreSQL<br/>Database<br/>:5432)]
        PGExporter[postgres_exporter<br/>:9187/metrics<br/>métricas banco]

        BatchJob[Job Batch<br/>Container Efêmero<br/>relatórios diários]
        PushGW[Push Gateway<br/>:9091/metrics<br/>armazena métricas batch]
    end

    Prometheus[Prometheus<br/>Coleta todas as métricas]

    App --> DB
    PGExporter --> DB

    BatchJob --> PushGW
    BatchJob --> DB

    App --> Prometheus
    PGExporter --> Prometheus
    PushGW --> Prometheus

    style App fill:#e1f5fe
    style DB fill:#f3e5f5
    style PGExporter fill:#e8f5e8
    style BatchJob fill:#fff3e0
    style PushGW fill:#f1f8e9
    style Prometheus fill:#fce4ec

```

---

##### 📊 As 5 Categorias de Métricas Push Gateway

###### **1. 💰 Métricas de Negócio - KPIs Automáticos**

```
# Faturamento total do dia processado
daily_sales_revenue_total{date="2025-09-22"} 15420.50

# Quantidade de pedidos processados
daily_sales_orders_count{date="2025-09-22"} 87

# Ticket médio calculado
daily_sales_avg_ticket_amount{date="2025-09-22"} 177.13

# Receita do produto mais vendido
daily_sales_top_product_revenue{date="2025-09-22", product="iPhone 15"} 8900.00

```

**Por Que São Importantes?**

- **Automação**: KPIs calculados sem intervenção manual
- **Histórico**: Métricas preservadas por semanas/meses
- **Alertas**: Notificação se vendas caírem abaixo do esperado

---

###### **2. 🚀 Métricas de Performance do Job**

```
# Duração total da geração do relatório
report_generation_duration_seconds{job="daily-sales"} 45.32

# Duração das queries no banco
report_database_query_duration_seconds{job="daily-sales"} 12.45

# Duração da geração do PDF
report_pdf_generation_duration_seconds{job="daily-sales"} 28.67

# Tamanho do PDF gerado (KB)
report_pdf_size_kilobytes{job="daily-sales"} 1203.45

```

**Por Que São Importantes?**

- **SLA Monitoring**: Job deve executar em menos de 2 minutos
- **Debugging**: Identificar se lentidão é query ou PDF
- **Capacity Planning**: PDF crescendo = mais dados processados

---

###### **3. ⏰ Métricas de Controle de Execução**

```
# Timestamp da última execução bem-sucedida
batch_job_last_success_timestamp{job="daily-sales"} 1727241600

# Contador de execuções (sucesso vs falha)
batch_job_executions_total{job="daily-sales", status="success"} 127
batch_job_executions_total{job="daily-sales", status="failure"} 3

# Status atual: 1=rodando, 0=parado
batch_job_running{job="daily-sales"} 0

```

**Por Que São Importantes?**

- **Alerting**: Job não executou nas últimas 25 horas
- **Confiabilidade**: Taxa de sucesso deve ser > 95%
- **Debugging**: Identificar padrões de falha

---

###### **4. 💾 Métricas de Sistema Durante Execução**

```
# CPU utilizada durante processamento (%)
batch_job_cpu_usage_percent{job="daily-sales"} 23.5

# Memória utilizada em MB
batch_job_memory_usage_mb{job="daily-sales"} 245.8

# Conexões de banco abertas simultaneamente
batch_job_database_connections{job="daily-sales"} 5

# Taxa de processamento (registros/segundo)
batch_job_data_throughput_records_per_second{job="daily-sales"} 156.2

```

**Por Que São Importantes?**

- **Resource Planning**: Dimensionar recursos do container
- **Performance**: Identificar gargalos de sistema
- **Capacity**: Projetar crescimento de dados

---

###### **5. 🚨 Métricas de Erro e Retry**

```
# Contadores de erro por tipo
batch_job_errors_total{job="daily-sales", error_type="database"} 1
batch_job_errors_total{job="daily-sales", error_type="pdf"} 0
batch_job_errors_total{job="daily-sales", error_type="network"} 2

# Tentativas de retry por operação
batch_job_retries_total{job="daily-sales", operation="push_metrics"} 3
batch_job_retries_total{job="daily-sales", operation="database_query"} 1

```

**Por Que São Importantes?**

- **Debugging**: Identificar causa raiz de falhas
- **Resilência**: Monitorar efetividade dos retries
- **Infrastructure**: Detectar problemas de rede/banco

---

##### 🔄 Integração Completa: Batch + Real-Time

###### **Correlação de Métricas Cross-Stack**

```
# Correlação 1:1: Adições carrinho vs Dados no relatório
rate(ecommerce_cart_additions_total[24h])
vs
daily_sales_orders_count

# Performance: App tempo real vs Batch histórico
histogram_quantile(0.95, ecommerce_request_duration_seconds_bucket)
vs
report_generation_duration_seconds

# Sistema: Conexões live vs Conexões batch
pg_stat_activity_count
vs
batch_job_database_connections

```

###### **Jornada Completa do Usuário + Relatórios**

```
🔄 Ciclo E-commerce + Business Intelligence:

1. 🛒 Cliente usa site (tempo real)
   → ecommerce_cart_additions_total++
   → pg_stat_user_tables_n_tup_ins{table="orders"}++

2. 📊 Job batch processa (diário 06:00)
   → daily_sales_revenue_total = SUM(orders.total_price)
   → report_generation_duration_seconds = tempo_execução
   → Push Gateway ← métricas

3. 🎯 Business tem dados completos
   → Real-time: métricas operacionais
   → Batch: métricas de negócio consolidadas
   → Alertas: tanto técnicos quanto comerciais

```

---

##### 🎯 Sua Missão

Implementar **Push Gateway** para coletar métricas de jobs batch na TechCommerce.

##### 🎯 O Que Deve Ser Feito

> Sara (CTO): "Precisamos de um job diário que processe vendas, gere relatórios PDF e nos envie métricas de negócio via Push Gateway."

###### **Implementação Necessária**

**1. Push Gateway Setup:**

- Container Push Gateway rodando na porta 9091
- Configuração para persistir métricas entre reinicializações

**2. Job Batch com Métricas:**

- Processamento diário de dados de vendas
- Geração de relatório PDF com KPIs
- Envio de 5 categorias de métricas ao Push Gateway

**3. Integração Completa:**

- Job roda como container efêmero
- Métricas persistem no Push Gateway após job finalizar
- Prometheus coleta do Push Gateway via scraping

###### **Resultado Esperado**

✅ Push Gateway rodando e acessível
✅ Job batch executando e gerando relatórios PDF
✅ Métricas de negócio e técnicas enviadas via push
✅ Dados disponíveis no Prometheus após job finalizar
✅ Correlação entre métricas real-time e batch

---

##### 🎉 Critérios de Sucesso

###### ✅ **Push Gateway Funcionando**

- [ ] Serviço rodando na porta 9091
- [ ] Interface web acessível
- [ ] Endpoint /metrics respondendo
- [ ] Persistência configurada entre reinicializações

###### ✅ **Job Batch Operacional**

- [ ] Container executa e finaliza corretamente
- [ ] Relatório PDF gerado no diretório apropriado
- [ ] Conexão com PostgreSQL funcionando
- [ ] Logs informativos durante execução

###### ✅ **Métricas Push Implementadas**

- [ ] **Negócio**: daily_sales_revenue_total, daily_sales_orders_count
- [ ] **Performance**: report_generation_duration_seconds, report_pdf_size_kilobytes
- [ ] **Controle**: batch_job_last_success_timestamp, batch_job_executions_total
- [ ] **Sistema**: batch_job_cpu_usage_percent, batch_job_memory_usage_mb
- [ ] **Erro**: batch_job_errors_total, batch_job_retries_total

###### ✅ **Integração Completa**

- [ ] Métricas visíveis no Push Gateway após job executar
- [ ] Job pode executar múltiplas vezes sem conflito
- [ ] Diferentes datas de relatório funcionam (hoje, ontem, data específica)
- [ ] Push Gateway mantém histórico de execuções

---

##### 💡 Dicas de Validação

###### **🧪 Testando o Push Gateway**

```bash
# Verificar se Push Gateway está rodando
curl <http://localhost:9091/metrics>

# Interface web para visualizar métricas
open <http://localhost:9091>

# Executar job batch manualmente
docker-compose run --rm batch

# Executar para data específica
REPORT_DATE=yesterday docker-compose run --rm batch

```

###### **📊 Métricas Esperadas**

Após executar o job, você deve ver no Push Gateway:

```
# Métricas de negócio com data
daily_sales_revenue_total{date="2025-09-22"}
daily_sales_orders_count{date="2025-09-22"}

# Métricas técnicas com labels de job
report_generation_duration_seconds{job="daily-sales-report"}
batch_job_last_success_timestamp{job="daily-sales-report"}

```

###### **🔍 Debugging e Troubleshooting**

**Job falha - sem dados:**

```bash
# Primeiro, gerar dados na aplicação
curl -X POST <http://localhost:5000/add_to_cart> -d '{"product_id": 1, "quantity": 2}'

```

**Push Gateway não acessível:**

```bash
# Verificar se container está rodando
docker-compose ps pushgateway

# Verificar logs do Push Gateway
docker-compose logs pushgateway

```

**Métricas não aparecem:**

```bash
# Verificar logs do job batch
docker-compose run --rm batch

# Verificar se métricas foram enviadas
curl <http://localhost:9091/api/v1/metrics> | grep daily_sales

```

###### **✅ Validação Funcional Completa**

1. **Gerar dados**: Use a aplicação para criar pedidos
2. **Executar job**: `docker-compose run --rm batch`
3. **Verificar PDF**: Arquivo gerado em `.docker_volumes/batch_reports/`
4. **Verificar métricas**: Push Gateway mostra todas as 5 categorias
5. **Teste múltiplas execuções**: Job deve funcionar repetidamente
6. **Teste datas diferentes**: `REPORT_DATE=yesterday` deve funcionar

## Transcrição

**[00:00]** Bom, então agora que nós já conseguimos coletar as métricas da nossa aplicação e também do nosso PostgreSQL utilizando o exporter, tem mais um desafio que nós precisamos resolver aqui em um cenário de coleta de métricas e monitoramento de aplicações. O que acontece? Até agora, nós trabalhamos com aplicações que estão sendo executadas de forma contínua. Eu tenho aqui a minha aplicação web, eu tenho aqui o banco de dados, o Postgre, utilizando aqui o exporter. Deixa eu até deixar ele aqui, utilizando aqui o exporter. Mas o que acontece agora? A nossa aplicação, a aplicação web e também o Postgre, todos eles são executados aqui de forma contínua. O que significa isso? Significa que a minha aplicação web e também o exporter, eles vão ficar aí executando, ele vai fornecer aqui o endpoint, o barra matrix, constantemente para eu coletar as métricas da minha aplicação, aqui da minha solução. Mas, Cara, tem casos que isso não é possível, que a aplicação ou o processo que eu quero monitorar, ele é executado por um período muito pequeno de tempo, e aí não dá tempo pro Prometheus ele coletar ali as métricas.

**[01:38]** são processos de curta duração, como por exemplo, rotinas que eu executo ali em batch, que eu vou por exemplo, criar um documento, que eu vou exportar um dado, que eu vou transformar ali em determinado dado, e aí esse processo ele roda de uma maneira tão rápida que ele acaba que não expõe as métricas para o Prometheus coletar. Para cenários como esse eu tenho um componente da arquitetura do Prometheus que a gente já viu ali quando falamos sobre a arquitetura que é o Push gateway certo o post gateway ele é um processo que vai servir ali como um cache das métricas desse tipo de aplicação e aí a aplicação em batch ela vai enviar as métricas pro post gateway e aí o Prometheus ele vai coletar as métricas desse post gateway ele vai pegar esses dados ali do meu PostGateway. Então, rotinas em batch, qualquer rotina que você executa por um curto período de tempo, que não dá para você monitorar com o Prometheus, você vai utilizar um PostGateway. Mas tem um ponto muito importante aqui. O PostGateway, ele só deve ser utilizado para esse tipo de cenário, para os cenários em que você não tem como expor o barra metrics para que o Prometheus faça o scrap. É muito comum a galera que está começando com Prometheus, que está começando a trabalhar com métricas utilizando Prometheus, utilizar o PostGator como um coringa, como um saco de gato para colocar as métricas de diversas aplicações e o Prometheus coletar em um ponto único.

**[03:36]** Não faça isso. Você vai perder métricas, você vai perder em escala. Você deve utilizar o PostGateway só para aplicações de curta duração. Beleza? Então é dado aqui o recado para que você não utilize ele da maneira errada. Quando nós vamos trabalhar com o PostGateway, eu tenho aqui algumas etapas de utilização. O que acontece? Eu tenho aqui o meu processo, que vai ser a minha aplicação, e eu tenho aqui o Push Gateway. Então, para trabalhar com ele, eu tenho primeiro que criar aqui o Push Gateway. Eu tenho que ter aqui o Push Gateway rodando na minha arquitetura, certo? Para ele ser esse ponto único de envio das métricas.

**[04:28]** E eu tenho também que fazer a instrumentação da aplicação. Pô Fabrício, mas cara, você já mostrou como fazer a instrumentação da aplicação, importando as bibliotecas do Prometheus, colocando o import na minha aplicação e tudo mais. Só que o que acontece? Como eu falei antes, processos em batch que vão utilizar o PostGateway, eles não vão expor o barra metrics, eles vão enviar essas métricas direto para o PostGateway. Então o modo de implementar Ele também é diferente. Você não vai fazer o uso direto da biblioteca do Prometheus. Você vai utilizar ele enviando essas métricas. Então, muda um pouco a instrumentação. Aqui eu tenho a documentação.

**[05:26]** do Prometheus, onde ele explica aqui o passo a passo. Aqui ó, eu tenho a configuração do Postgator, que nada mais é do que um processo a mais. A gente vai ver aqui. E eu tenho aqui ó, a implementação com as bibliotecas oficiais. A biblioteca em Java, a biblioteca em Go e a biblioteca aqui com Python e com Ruby. Se você for também na biblioteca de .NET, PHP, as que não são oficiais, você vai ver que tem uma implementação para o PostGateway também. Pode relaxar em relação a isso. Aqui, eu vou mostrar para vocês como fazer utilizando a biblioteca em Python. Mas é fácil de você implementar em outras linguagens. Inclusive, Fica aí o desafio para você implementar depois também em Java, em PHP e tudo mais. Beleza? Bom, então para continuar aqui, o próximo passo que a gente vai fazer aqui agora é resolver esse próximo desafio aqui da TechCommerce. O desafio de jobs efêmeros e métricas em batch. Certo? Vamos lá. Vamos ler aqui rapidinho o desafio.

**[06:41]** Após implementar com sucesso as métricas da aplicação e o PostgreExporter, o que a gente fez aqui até agora, você recebe uma nova demanda crítica sobre automatização de relatórios. Ou seja, cara, a gente tinha ali a aplicação web, tem ali também o banco de dados, e agora a gente vai ter aí uma rotina, a gente vai ter uma automação de relatório. E aí vamos ver aqui um pouquinho. A Sarah City Oak falou que agora que temos visibilidade em tempo real, precisamos automatizar nossos relatórios de venda. Queremos um job diário que processe esses dados e nos dê insights de negócio. Ou seja, tem um job agora que vai processar os dados e vai gerar um relatório. Eu preciso de um relatório automático com faturamento, ticket médio, produtos mais vendidos e tudo mais. Então agora a gente vai ter essa rotina em batch que vai exportar os dados utilizando o pdf, vai criar ali o pdf. E aí a Maria desenvolvedora falou, o problema é que os jobs de batch são diferentes de aplicações web. Eles executam o processo e finalizam. Como coletar as métricas de algo que não fica online? É exatamente o que eu falei, utilizando o PostGatory. E aí, aqui a gente tem o desafio de implementar as métricas utilizando jobs efêmeros. Ele vai gerar aqui as informações, vai gerar as métricas e nós vamos implementar aqui com o PostGatory. Deixa eu mostrar aqui. Nós temos aqui o gráfico, onde nós temos a nossa solução agora de e-commerce, onde eu vou ter aqui a nossa aplicação em Flash,

**[08:27]** Certo? O PostgreExporter, coletando aqui os dados do PostgreDatabase. E nós vamos ter agora aqui o nosso job, que vai ser um contêiner efêmero que vai coletar os dados e vai criar o relatório. E aí nós vamos ter aqui o PostGateway, coletando aqui as métricas e enviando aqui para o Prometheus. Certo? Deixa eu mostrar aqui para vocês. como um diagrama aqui no próprio SkyDraw. Vou botar aqui. Acho que fica melhor da gente visualizar. O documento vai ficar disponível aí para vocês também. Então aqui nós vamos ter o job, nós vamos ter aqui o postgri, e nós vamos ter aqui o exporter e a aplicação em Flash, ok? E aí, vamos botar aqui o PostGateway e depois o Prometheus vai poder coletar, ok? Então a gente vai fazer isso tanto no Docker quanto também no Kubernetes. Mas antes da gente ir para a implementação no Docker e no Kubernetes, nós precisamos ver como fazer a instrumentação aqui do nosso processo, do nosso job. A gente vai ver agora em seguida.

---

← [Implementando no Kubernetes](../m03-coleta-de-metricas-na-pratica/dp21-m03-a14-implementando-no-kubernetes.md) · [Instrumentação para PushGateway](../m03-coleta-de-metricas-na-pratica/dp21-m03-a16-instrumentacao-para-pushgateway.md) →
