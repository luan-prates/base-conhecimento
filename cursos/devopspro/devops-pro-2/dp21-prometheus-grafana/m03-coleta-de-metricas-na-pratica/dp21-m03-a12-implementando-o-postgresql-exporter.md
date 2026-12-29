---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 12
titulo: "Implementando o PostgreSQL Exporter"
duracao: "09:06"
status: transcrita
conteudo_id: 1338
video_id: "df16cd6e-4b25-46dc-b2e3-ffacce2686cd"
temas: []
---

# Implementando o PostgreSQL Exporter

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Summary](../m03-coleta-de-metricas-na-pratica/dp21-m03-a11-summary.md) · [Implementando no Docker](../m03-coleta-de-metricas-na-pratica/dp21-m03-a13-implementando-no-docker.md) →

## Material complementar

### Material Complementar (3 – PostgreSQL Exporter)


### Resumo da aula

<https://devfullcycle.notion.site/ebd/25a1423c038880f3a6a4c72b77c040d3>

#### 🐘 Monitoramento PostgreSQL na TechCommerce

##### 📋 O Novo Desafio: Visibilidade do Banco de Dados

###### A Evolução do Problema

Após implementar com sucesso as **métricas de aplicação** (Counter, Gauge, Histogram), você recebe uma nova demanda crítica da Sara (CTO).

**📞 Quinta-feira, 10:15**

> Sara (CTO): "Parabéns pelas métricas da aplicação! Agora temos visibilidade do Flask, mas ainda estamos no escuro sobre o PostgreSQL. Quando a aplicação fica lenta, não sabemos se é código Python ou banco de dados."

**📞 Quinta-feira, 11:30**

> João (Product Manager): "As métricas do carrinho são fantásticas! Mas quero entender: quando um usuário adiciona um produto, o que acontece no banco? Quantas inserções? Como isso afeta o cache? Por que algumas consultas são mais lentas que outras?"

**📞 Quinta-feira, 14:45**

> Maria (Desenvolvedora): "Percebi que nossa aplicação tem ecommerce_cart_additions_total incrementando, mas não vemos os INSERTs correspondentes na tabela order_items. Precisamos correlacionar app e banco! E entender por que o catálogo é rápido mas o carrinho é mais lento."

---

##### 🎯 O Diagnóstico Atual

###### ✅ **O Que Já Temos (Métricas de Aplicação)**

- **Counter**: `ecommerce_cart_additions_total` - Adições ao carrinho
- **Counter**: `ecommerce_errors_total` - Erros no sistema
- **Gauge**: `ecommerce_active_sessions` - Sessões ativas
- **Histogram**: `ecommerce_request_duration_seconds` - Tempo de resposta HTTP

###### ❌ **O Que Está Faltando (Métricas de Banco)**

- **Cache Performance**: Hit ratio por tabela (por que products é rápida vs order_items?)
- **Operações CRUD**: INSERTs/UPDATEs rastreados diretamente no banco
- **Correlação Direta**: 1 adição carrinho = 1 INSERT na tabela order_items
- **Impacto no Cache**: Como operações write-heavy afetam performance
- **Padrões de Acesso**: Read-heavy vs Write-heavy workloads

---

##### 🐘 Solução: PostgreSQL Exporter

###### **Por Que Usar um Exporter?**

Diferente do Flask (onde adicionamos código Python), o **PostgreSQL não tem suporte nativo ao Prometheus**. A solução é usar um **exporter externo** que:

1. **Conecta no PostgreSQL** via connection string
2. **Executa queries** em views do sistema (`pg_stat_*`)
3. **Expõe métricas** no formato Prometheus
4. **Roda como serviço separado** (container independente)

###### **Arquitetura Completa**

```mermaid
graph TB
    subgraph "E-commerce Stack"
        App[Flask App<br/>:5000/metrics<br/>app metrics]
        DB[(PostgreSQL<br/>Database<br/>:5432)]
        Exporter[postgres_exporter<br/>:9187/metrics<br/>database metrics]
    end

    Prometheus[Prometheus<br/>Metrics Collection]

    App --> DB
    Exporter --> DB
    App --> Prometheus
    Exporter --> Prometheus

    style App fill:#e1f5fe
    style DB fill:#f3e5f5
    style Exporter fill:#e8f5e8
    style Prometheus fill:#fff3e0

```

---

##### 📊 As 3 Métricas Integradas para E-commerce

###### **1. 💽 Hit Ratio por Tabela - O Indicador de Performance**

**Conceito:** Percentual de dados encontrados em cache (memória) vs disco para cada tabela específica.

**Fórmula:**

```
# Hit Ratio = (blocos em cache / (blocos em cache + blocos do disco)) × 100
(
  pg_statio_user_tables_heap_blks_hit{relname="products"} /
  (pg_statio_user_tables_heap_blks_hit{relname="products"} + pg_statio_user_tables_heap_blks_read{relname="products"})
) * 100

```

**Padrões Esperados por Tipo de Workload:**

- **🟢 Read-Heavy (products)**: 90-95% - Dados estáticos, muitas consultas
- **🟡 Write-Heavy (order_items)**: 60-80% - Dados novos constantemente (INSERTs)
- **🟡 Mixed (orders)**: 70-90% - Mix de consulta histórico + novos pedidos

**Por Que Varia?**

- **INSERTs frequentes**: Dados novos = cache miss inicial
- **Tabelas estáticas**: Dados permanecem em cache mais tempo
- **Pressure no buffer pool**: Muita atividade remove dados antigos

---

###### **2. 📥 INSERTs por Tabela - Correlação Perfeita**

**Métrica:** `pg_stat_user_tables_n_tup_ins{relname="order_items"}`

**Correlação Direta com App:**

```
# Correlação 1:1 perfeita
rate(ecommerce_cart_additions_total[5m])
vs
rate(pg_stat_user_tables_n_tup_ins{relname="order_items"}[5m])

```

**Impacto no Hit Ratio:**

- **Cada INSERT**: Novo bloco de dados → cache miss inicial
- **Muitos INSERTs**: Hit ratio da tabela diminui temporariamente
- **Contraste**: Tabela `products` mantém hit ratio alto (só SELECTs)

**Cenário Prático:**

```
Usuário adiciona produto → INSERT em order_items → Hit ratio order_items cai
Usuário navega catálogo → SELECT em products → Hit ratio products mantém alto

```

---

###### **3. ✏️ UPDATEs por Tabela - Finalização do Processo**

**Métrica:** `pg_stat_user_tables_n_tup_upd{relname="orders"}`

**Correlação com Checkout:**

```
# Checkout = UPDATE na tabela orders (is_open=false)
rate(pg_stat_user_tables_n_tup_upd{relname="orders"}[5m])

```

**Impacto no Cache:**

- **UPDATEs**: Podem invalidar cache da linha atualizada
- **Menor impacto**: Comparado a INSERTs (dados já existem)
- **Transação**: Finaliza sessão ativa do usuário

**Cenário Completo:**

```
1. Navegação → products hit ratio: 95%
2. Adicionar carrinho → INSERT order_items → hit ratio cai
3. Checkout → UPDATE orders → finalização

```

---

###### **💡 Métrica Bonus: DELETEs (Opcional)**

**Métrica:** `pg_stat_user_tables_n_tup_del{relname="order_items"}`

**Cenário:** Remover item do carrinho
**Conceito:** Cria "dead tuples" que precisam ser limpos pelo VACUUM
**Uso:** Complementa o ciclo CRUD completo

---

##### 🔄 Sinergia das Métricas no E-commerce

###### **Ciclo Completo do Carrinho:**

```
🔄 Jornada Completa do Usuário:

1. 📖 Navegação (Read-Heavy)
   → SELECTs em products
   → Hit ratio products: 95%+
   → Nenhum INSERT/UPDATE

2. 🛒 Adicionar ao Carrinho (Write-Heavy)
   → INSERT em order_items
   → Hit ratio order_items diminui (dados novos)
   → Correlação: 1 cart_addition = 1 INSERT

3. ✏️ Alterar Quantidade
   → UPDATE em order_items
   → Hit ratio continua baixo
   → Cache invalidation localizada

4. 💳 Finalizar Checkout
   → UPDATE em orders (is_open=false)
   → Correlação: checkout = UPDATE
   → Transação completa

5. 📊 Análise Final
   → products: Hit ratio alto (só leitura)
   → order_items: Hit ratio baixo (write-heavy)
   → orders: Hit ratio médio (mix read/write)

```

###### **Por Que Essas Métricas Se Complementam?**

- **Hit Ratio**: Mostra o **IMPACTO** das operações no cache
- **INSERTs**: Correlação **PERFEITA** com ações do usuário
- **UPDATEs**: Correlação **CLARA** com finalização
- **Juntas**: Narrativa **COMPLETA** do e-commerce

##### 🎉 Critérios de Sucesso

###### ✅ **Implementação Completa**

- [ ] postgres_exporter rodando na porta 9187
- [ ] Métricas expostas nos endpoints /metrics
- [ ] Aplicação funcionando em Docker Compose e Kubernetes
- [ ] Prometheus pode coletar as métricas automaticamente

###### ✅ **Métricas Expostas**

- [ ] **Flask**: ecommerce_cart_additions_total, ecommerce_active_sessions, ecommerce_request_duration
- [ ] **PostgreSQL**: pg_stat_user_tables_n_tup_ins, pg_stat_user_tables_n_tup_upd, pg_statio_user_tables_heap_blks_hit
- [ ] **Hit Ratio**: Cache performance por tabela (products vs order_items)
- [ ] **CRUD Operations**: INSERTs, UPDATEs rastreados no banco

---

##### 🧪 Como Testar

```bash
# Verificar métricas da aplicação Flask
curl <http://localhost:5000/metrics>

# Verificar métricas do PostgreSQL
curl <http://localhost:9187/metrics>

```

---

##### 💡 Dicas de Validação

###### **Endpoints para Verificar:**

- **Flask App**: `http://localhost:5000/metrics`
- **PostgreSQL**: `http://localhost:9187/metrics`

###### **Métricas Essenciais:**

- `ecommerce_cart_additions_total` - Adições ao carrinho
- `pg_stat_user_tables_n_tup_ins` - INSERTs por tabela
- `pg_statio_user_tables_heap_blocks_hit` - Hit ratio por tabela

###### **O Que Esperar:**

- Endpoints respondem com métricas no formato Prometheus
- Valores incrementam após usar a aplicação
- Prometheus pode coletar automaticamente

## Transcrição

**[00:00]** Continuando aqui a nossa implementação, até agora nós conseguimos trabalhar com a criação das métricas da nossa aplicação web. Trabalhamos com o Sumari, com o Strogram, com o Gauge, com o Counter. Utilizamos a biblioteca do Prometheus para o Python para instrumentar a nossa aplicação web e criamos também algumas métricas a mais, seguindo os requisitos do projeto. Então, nesse momento, a nossa aplicação web é monitorável. Nós conseguimos monitorá-la utilizando o Prometheus. Temos lá o endpoint e tudo mais. Só que, como é que funciona a nossa aplicação web? A nossa aplicação web, ela tem aqui a parte web feita aqui em Python, certo? E eu também tenho o que? Eu tenho um banco de dados. Eu tenho aqui também um Postgre, o nosso database, que é o PostgreSQL. E o que acontece? Esse cara, até esse momento, não é monitorável. Por quê? Porque eu não comecei a coletar as métricas desse banco de dados. Eu não consigo coletar ainda as métricas desse banco de dados. Então, a próxima fase do nosso desafio de instrumentação é justamente fazer essa coleta de métricas do nosso banco de dados. Só que tem um detalhe muito importante. O Postgre, ele não implementa, por padrão, os endpoints do Prometheus. Ele não disponibiliza um endpoint barra metrics

**[01:49]** para eu poder coletar as métricas do Postgre, isso não é nativo dele. Significa que eu não vou conseguir coletar as métricas do Postgre? De forma nenhuma eu consigo fazer isso, mas o que eu vou ter que fazer? Eu vou ter que adicionar aqui mais um recurso do Prometheus, que a gente já viu nas últimas aulas, que é o Exporter. O Exporter vai ser um processo intermediário entre o PostgreSQL e o Prometheus então aqui ó eu vou ter esse exporter certo coletando aqui as métricas do Postgre e Esse exporter ele vai disponibilizar um barra matrix para que o Prometheus colete ali as métricas. Então nesse cenário aqui nós vamos utilizar o exporter. Então casos como esse em que eu tenho um processo tem uma aplicação que não dá suporte nativo ao Prometheus ali disponibilizando o barra matrix eu vou utilizar um exporter. Então PostgreSQL, MongoDB, Summit, Hub, Jenkins, todos esses casos que não tem esse endpoint você vai utilizar um exporter e eu quero mostrar aqui para você na documentação do próprio Prometheus aqui algumas opções que você tem aqui disponíveis de exporters. Se a gente olhar aqui eu tenho vários exporters hoje disponíveis. Deixa eu dar um zoom aqui maior.

**[03:26]** para vocês conseguirem ver. Então aqui ó eu tenho o exporter para Elasticsearch, eu tenho um exporter aqui para MongoDB, eu tenho para MySQL, OpenTSDB, mas não é só para banco de dados, aqui é específico para banco de dados, eu tenho aqui ó relacionados Então aqui ele mostra para mim aqui também algumas ferramentas de storage que eu consigo ter um exporter. Eu posso colocar aqui para Jenkins, para Jira, para Bitbucket. Tem aqui outros serviços de FinOps, o AWS Cost Exporter, o Azure Cost Exporter, o Kubernetes Cost Exporter. Tem diversas ferramentas aqui disponíveis. Eu tenho aqui o Akamai e Alibaba.

**[04:12]** e por aí vai. Então, putz cara, você quer monitorar ali um serviço e ele não tem disponibilizado esse endpoint, o barra matrix lá para coletar as métricas. Entra aqui na documentação do Prometheus e verifica se tem já um exporter implementado. Ou na comunidade. Procura lá no GitHub se já existe um projeto para fazer essa coleta. Pô, Fabrício, não tem. Aí você pode implementar. No caso aqui, a gente não vai cobrir no escopo do curso a criação de um exporter. mas é relativamente simples de fazer. E cara, sinceramente, você provavelmente não vai precisar fazer, a não ser que o seu cenário seja muito específico, certo? Então vamos seguir aqui, agora, o nosso próximo desafio no Tech Commerce. Deixa eu abrir aqui, no caso, deixa eu abrir aqui o nosso documento, aqui ó.

**[05:12]** o Oxigri Exporter. Deixa eu só colocar ele aqui, que vai ficar mais fácil de visualizar. Colocar ele aqui, já definido no Notion, onde vai ficar. No caso, vai ficar disponível aí para vocês na plataforma, aqui o desafio. Então aqui ó, é a nossa próxima fase do desafio de instrumentação. A primeira, A gente já concluiu que foi a parte de exposição das métricas e instrumentação da nossa aplicação. E agora a gente tem aqui a parte de visibilidade do banco de dados. E aí tem todo o contexto, a evolução do problema. Após implementar com sucesso as métricas de aplicação com counter, Gauss e Instagram, você recebe uma nova demanda crítica aqui da Sarah, que é a nossa CTO do TechCommerce. Ela falou aqui, Parabéns pelas métricas da aplicação, agora temos visibilidade da aplicação em Flash, mas ainda estamos no escuro sobre o Postgre, que é o que a gente falou agora. Putz, o Postgre tá rodando, mas a gente não tem ali as métricas dele. Quando a aplicação fica lenta, não sabemos se é o código Python ou o banco de dados. Cenário comum, né? Isso aí...

**[06:23]** acontece com a gente com uma certa frequência. A gente não sabe se é a aplicação, não sabe se é o banco de dados. Como é que eu faço para saber realmente onde está o problema? Instrumentando, tendo ali as métricas de todas as pontas da aplicação e do banco de dados. O João, Product Manager, falou aqui, ó, as métricas do carrinho são fantásticas, mas eu quero entender, quando o usuário adiciona um produto, o que acontece no banco? Quantas inserções são feitas? Como isso afeta o cash? Então eu tenho aqui alguns desafios relacionados à parte técnica e ao negócio também, que, cara, o banco de dados, a falta de visibilidade do banco de dados, faz com que a gente acabe não enxergando. E aí, o diagnóstico atual, nós temos aqui as métricas da aplicação. o eCommerce Cart Editions Total, que foi o que a gente implementou, o eCommerce Errors Total, o eCommerce Active Sessions também, para ver as sessões ativas, e o eCommerce Request Duration Seconds, para ter o tempo de resposta HTTP. E o que está faltando?

**[07:26]** as métricas do banco, que é justamente o Cache Performance, que é o Hit Ration por tabela, o QProductsRapid versus o OrderItems. Aqui eu vou saber exatamente a quantidade de chamadas que eu faço, a performance nas chamadas, nas minhas tabelas. as operações de CRUD, o INSERT e o UPDATE e a correlação entre eles diretamente. Quando eu adiciono um item no carrinho, quando eu faço a adição no carrinho, eu tenho um INSERT também na tabela de pedidos, de itens de pedido. Eu preciso ter essa visibilidade. o impacto aqui no cache e também os padrões de acesso. Então, para isso, eu preciso ter aqui implementado o PostgreExporter. E o PostgreExporter vai funcionar da mesma forma que eu coloquei aqui no diagrama. Eu vou ter aqui o Exporter capturando aqui do meu banco de dados as métricas e eu vou expor eles aqui para o Prometheus.

**[08:28]** Beleza? E aí aqui embaixo, cara, eu tenho aqui as métricas que a gente vai trabalhar, que a gente vai utilizar aqui. Aí eu tenho aqui as métricas do PromQR, né? Eu tenho aqui as queries, mas aqui o importante nem é a parte de comandos em si, as consultas do PromQR, exatamente. O importante agora é expor essas métricas. Eu só quero saber agora se eu consigo consultar essas métricas utilizando o exporter, ok? É isso que a gente vai implementar agora. As consultas, pronqueria e tudo mais a gente vai ver no próximo capítulo.

---

← [Summary](../m03-coleta-de-metricas-na-pratica/dp21-m03-a11-summary.md) · [Implementando no Docker](../m03-coleta-de-metricas-na-pratica/dp21-m03-a13-implementando-no-docker.md) →
