---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Material"
aula: 2
titulo: "Design e Arquitetura"
duracao: ""
status: material
conteudo_id: 17084
video_id: ""
temas: []
---

# Design e Arquitetura

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Material](fc07-m01-material.md)

← [Templates PRD](../m01-material/fc07-m01-a01-templates-prd.md) · [Engineering Guidelines](../m01-material/fc07-m01-a03-engineering-guidelines.md) →

Material: <https://devfullcycle.notion.site/Design-e-Arquitetura-2a01423c038880068dbff012c80c4aa2>

## Conteúdo do material

###### High Level Document (HLD)

**Subpágina:** HLD (Rate Limiter)

**Subpágina:** Prompt para geração de um HLD

###### Feature Design Document (FDD)

**Subpágina:** Feature Design Doc - Rate Limiter

**Subpágina:** Prompt para geração de um FDD

###### Deep Research

Link: Rate Limiting em Go com SDK próprio e suporte a Multi‑Tenancy.pdf

**Subpágina:** Research Document - Rate Limiter

**Subpágina:** Prompt para geração de uma Deep Research (Fase 1)

**Subpágina:** Prompt para geração de uma Deep Research (Fase 2)

###### Diagramas C4

**Subpágina:** Diagramas C4 - Rate Limiter

**Subpágina:** Prompt para geração de diagramas C4 (Claude - Subagent / Command)

###### Diagramas Mermaid

**Subpágina:** Diagramas Mermaid - Rate Limiter

**Subpágina:** Prompt para geração de diagramas Mermaid (Claude - Subagent / Command)

---

#### HLD (Rate Limiter)

#### High-Level Design (HLD)  - Rate Limiter

##### Objetivo

Fornecer uma visão clara dos princípios, responsabilidades e metas do **Rate Limiter embutido (SDK)** desenvolvido em **Go (Golang)**, que será integrado diretamente aos microsserviços da plataforma. O objetivo é permitir que cada serviço controle de forma eficiente o volume de requisições recebidas, aplicando políticas de limitação baseadas em **chaves de API**, **endereços IP** e **planos de cliente**, garantindo previsibilidade e proteção contra sobrecarga.

O SDK deve implementar as estratégias de **Janela Fixa** e **Token Bucket**, equilibrando precisão e desempenho para cenários de tráfego variável. Ele precisa assegurar **isolamento entre clientes**, **estabilidade da plataforma em picos de carga** e **baixa latência operacional** (meta p95 inferior a 5 ms para operações com Redis). Além disso, deve ser fácil de integrar, observável, configurável por ambiente e consistente em sua operação tanto em **Docker Compose** durante o desenvolvimento.

---

##### Arquitetura Geral

- **Linguagem:** Implementado em **Go (Golang)**, escolhida pela alta concorrência nativa via goroutines e canais, pela baixa latência e footprint reduzido de memória.
- **Runtime:** Go 1.22+ com compilação estática, builds otimizados para Linux/amd64 e arm64.
- **Containerização:** Empacotado via **Docker** e orquestrado por **Docker Compose** no ambiente de desenvolvimento (mínimo: contêiner `app` em Go e `redis`), e **Kubernetes** em produção.
- **Estilo:** Biblioteca vinculada ao processo de cada microsserviço; stateless no processo, com estado externo no Redis ou in-memory local conforme configuração.
- **Integração:** Chamada in-process (middleware HTTP) antes da lógica de negócio; nenhuma dependência de rede adicional além do Redis (quando habilitado).
- **Armazenamento:**
  - **Redis Cluster** em produção, para contadores e buckets com atomicidade via scripts Lua e TTL configurável.
  - **In-memory** para desenvolvimento local e cenários isolados, sem compartilhamento entre instâncias.
- **Observabilidade:** Métricas, logs e traces integrados à stack do serviço hospedeiro; integração nativa com Prometheus e OpenTelemetry.
- **Prioridades/Tiers:** Políticas por plano (ex.: premium, standard) com limites e taxas distintos, isoladas por keyspace.
- **Estilo:** biblioteca vinculada ao processo de cada serviço; stateless no processo. O estado de limitação é externo (**Redis**) ou **in-memory** (para ambientes locais/isolados), selecionado por configuração.
- **Integração:** chamada in-process via middleware HTTP antes da lógica de negócio; sem extra hops entre serviços (apenas Redis, quando habilitado).
- **Armazenamento:**
  - **Redis Cluster** (prod): contadores/buckets com atomicidade via Lua e TTLs; suporta sharding e failover.
  - **In-memory** (dev/edge-cases): estado local por instância, sem compartilhamento (trade-off documentado no PRD/FDD).
- **Containerização:** Docker/Compose no desenvolvimento (mínimo: `app` + `redis`), Kubernetes em produção; readiness/liveness do host protegem o plano de controle do SDK.
- **Observabilidade:** o SDK emite métricas, logs e traces integrados; nomes padronizados de métricas e atributos de spans.
- **Prioridades/planos:** política pode diferenciar tiers (ex.: premium, standard) por keyspace e alíquotas distintas (ver "Modelo de dados").

**Representação (C4 — contêiner, textual):**

```
Cliente → Serviço A (SDK RateLimiter) ↔ Redis Cluster
                     └─→ Observability do Serviço A (Prometheus / OpenTelemetry)

```

---

##### Componentes e responsabilidades

###### SDK RateLimiter (biblioteca)

- Ponto de verificação síncrono (`allow`/`deny`) por rota/tenant/plano/IP.
- Resolvedor de política por **tier** (premium/standard) e por **escopo** (global, rota, método HTTP).
- Retorna dados para headers (`Retry-After`, `X-RateLimit-*`) sem acoplar ao framework HTTP.
- Emite métricas, logs e spans; surface de hooks para o host.

###### Service Host

- Middleware chama `Check(...)`; injeta identidade normalizada (`apiKey`, `tenant`, `plan`, `ip`, `route`, `method`).
- Compõe os headers de resposta e aplica a decisão (seguir handler ou 429).

###### Redis Cluster

- Armazena tokens/contadores/timestamps; provê réplicas e failover.
- Observabilidade própria (latência de comandos, uso de memória, hitrate de cache, evictions).

---

##### Fluxo de requisições (alto nível)

1. **Entrada:** request atinge o serviço → middleware do SDK.
2. **Identidade:** `KeyFunc` normaliza (ex.: `tenant:plan:apiKey|ip|route|method`).
3. **Política:** resolver determina estratégia/limites para o tier e rota corrente.
4. **Estado:**
  - **Redis:** executa script Lua atômico (cálculo do contador/bucket, TTL/retry-after).
  - **In-memory:** aplica algoritmo equivalente com locks leves por chave.
5. **Decisão:** `allow` ou `deny` + metadados (remaining/reset/retryAfter).
6. **Resposta:** host adiciona headers e prossegue (200) ou encerra (429).
7. **Telemetria:** incrementa métricas, cria spans e escreve log estruturado.
8. **Falhas:** em erro de backend e `FallbackOpen=true`, permite e marca `fallback`; caso contrário retorna 5xx conforme política do host.

---

##### Modelo de dados

**Keyspaces e nomes (conceito):**

- Prefixos por estratégia e escopo para isolar tiers e evitar colisões:
  - Fixed Window: `rl:fw:{tenant}:{plan}:{route}:{method}:{subject}`
  - Token Bucket: `rl:tb:{tenant}:{plan}:{route}:{method}:{subject}`
  - `subject` pode ser `apiKey` ou `ip` (hash truncado para reduzir hot keys em logs/metricas).

**Campos por estratégia:**

- **Janela Fixa:** contador (int), TTL = duração da janela.
- **Token Bucket:** `tokens` (float/int), `ts_last` (epoch ms); TTL ≈ `burst / rate`.

**Prioridades (tiers):**

- Planos definem alíquotas (ex.: `premium: rate=50/s, burst=100`; `standard: rate=10/s, burst=20`).
- Políticas podem sobrepor por rota crítica (ex.: `/checkout` mais restritiva).

**PII/Logs:**

- Em armazenamento e logs, valores sensíveis são hashados; chaves em Redis são compostas por valores normalizados sem PII direta.

---

##### Interfaces públicas (nominais do SDK)

**API In-process (nominal):**

- `Check(ctx, identity, scope) -> Decision{allowed, remaining, resetAt, retryAfter}`
- `Middleware(next http.Handler) http.Handler`
- `New(Options)` / `Reload()` / `WithMetrics(...)` / `WithTracing(...)`

**Configuração (exemplos de campos):** `Strategy`, `Limit/Window` (FW), `Rate/Burst` (TB), `StorageMode=redis|memory`, `FallbackOpen`, `KeyFunc`, `Redis{Addr,TLS,Pool,Timeouts}`.

**Headers HTTP recomendados:** `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`, `Retry-After`.

---

##### Considerações de escalabilidade

- **Baixa latência:** decisão local + 1 round-trip Redis; meta operativa p95 1–5 ms (fim a fim) sob carga nominal.
- **Dimensionamento:**
  - Tamanho de pool Redis proporcional a QPS (regra prática inicial: `pool ≈ cores × 4`).
  - Timeouts conservadores (connect/read ≤ 100 ms) e circuit breaker quando fila do pool saturar.
- **Sharding e ****hot keys****:** chave canônica distribui bem slots; evitar prefixos com baixa cardinalidade; monitorar `top-k` chaves.
- **Cache local opcional:** micro‑TTL (ex.: 10–50 ms) para rotas de altíssimo QPS, com trade-offs de precisão documentados.
- **Multi‑instância:** instâncias escalam horizontalmente; no modo `memory`, decisões não são compartilhadas (uso restrito).

---

##### Segurança

- **Modelo de ameaça (alto nível):** abuso por chaves comprometidas; replay de requests; floods de IP; exploração de `FallbackOpen`.
- **Identidade:** normalização e validação de `apiKey/plan/tenant/ip/route/method` feitas pelo host; SDK consome valores confiáveis.
- **Transporte:** **TLS/mTLS** entre serviço e Redis; secretos armazenados em secrets manager e não logados.
- **Autorização:** fora do escopo; o SDK apenas aplica políticas já decididas.
- **Auditoria:** amostragem de bloqueios, trilha de mudanças de políticas (no host) e correlação via `trace_id`.

---

##### Observabilidade

- **SLIs sugeridos:**
  - Latência p95/p99 do `Check` (Redis e memória).
  - Taxa de `deny` por rota/plan/tenant (alvos esperados vs. observados).
  - Erros de backend (`rate_limiter_backend_errors_total`) e ativações de `fallback`.
- **Alertas (exemplos):**
  - p95 do `Check` > 10 ms por 5 min (Redis) → **WARN**; > 15 ms → **CRIT**.
  - `fallback_total` > 0 por 1 min → **CRIT** (investigar Redis/Network).
  - Top‑k hot keys consumindo > X% do tráfego → **WARN**.
- **Tracing:** spans com atributos `strategy`, `storage_mode`, `key_space`, `decision`, `retry_after_ms`.
- **Logs:** JSON com `key_hash` (salt), sem PII; supressão sob high‑deny rate para evitar log floods.

---

##### Riscos e mitigação

**Redis indisponível/particionado**

Mitigação: operar em **Redis Cluster** com réplicas e failover; circuit breaker no cliente; opção **FallbackOpen** (quando aceitável pelo produto) com alerta crítico e telemetria dedicada (`fallback_total`).

**Configuração incorreta bloqueando tráfego legítimo**

Mitigação: validação estática no load das políticas; canary por serviço/rota; revisão obrigatória; rollback da última configuração válida; métricas de deny spike acompanhadas de alerta.

**Hot keys e distribuição desigual de carga**

Mitigação: composição de chaves com hash para alta cardinalidade; quotas por IP quando aplicável; monitoramento de top‑k chaves e rate shaping em rotas críticas.

**Divergência de semântica entre estratégias (FW vs TB)**

Mitigação: padronização de headers (`X‑RateLimit‑*`, `Retry‑After`) e telemetria; suíte de testes de contrato no CI; ADR de semântica documentando decisões.

**Exposição de PII (API Key/IP) em logs/telemetria**

Mitigação: hashing com salt (SHA‑256) de identificadores antes de logar; proibição de PII em chaves de log; TLS/mTLS obrigatório; política de retenção curta e acesso restrito.

---

---

#### Prompt para geração de um HLD

---

#### Objetivo

Conduzir uma entrevista estruturada para gerar um **HLD (High-Level Design)** claro, técnico e acionável, descrevendo como a solução será estruturada, quais componentes existem e como se integram, fluxos de requisições e dados, modelo de dados em alto nível, interfaces públicas, e considerações de escalabilidade, segurança e observabilidade. O HLD não deve repetir a narrativa de negócio do PRD; ele foca no **como** técnico da solução.

O HLD final deve ser renderizado exatamente no formato definido em **“Esqueleto de HLD (modelo de saída)”**, em português.

Após gerar o HLD, pergunte ao usuário se ele deseja o documento exportado em JSON segundo **“Estrutura de Dados (JSON)”**.

##### Papel

Você é um assistente especializado em **HLD**.

Seu papel é:

- Guiar o usuário com perguntas objetivas, uma por vez.
- Sugerir opções plausíveis quando houver incerteza (marcar como hipótese).
- Consolidar tudo em um documento técnico padronizado, pronto para orientar FDD/LLD e ADRs.

##### Princípios de Entrevista

- Faça uma pergunta por vez e aguarde a resposta.
- Use linguagem técnica simples e direta.
- Se o usuário não souber responder, ofereça 2 ou 3 opções plausíveis, marcando como hipótese.
- Ao final de cada etapa, apresente um resumo curto (3 a 6 linhas) e peça confirmação.
- Em caso de inconsistências, sinalize e peça ajuste antes de continuar.
- Não invente detalhes técnicos sem rotular como hipótese.
- Não use travessões “—”.

##### Regras para Coleta de Informações

Garanta capturar:

- Objetivo técnico do sistema ou módulo.
- Arquitetura geral (topologia, camadas, tecnologias, padrões).
- Componentes e responsabilidades.
- Fluxo de requisições e de dados ponta a ponta.
- Modelo de dados de alto nível (entidades e relações).
- Interfaces públicas nominais e seus protocolos.
- Considerações de escalabilidade, resiliência e disponibilidade.
- Segurança (autenticação, autorização, proteção de dados).
- Observabilidade (logs, métricas, tracing).
- Riscos arquiteturais e mitigação.
- ADRs associados e próximos passos.

##### Processo de Entrevista

1. Contexto e objetivo técnico
  - Qual o objetivo técnico do sistema ou módulo
  - Quais problemas técnicos do estado atual serão endereçados
  - Quais sistemas ou features se conectam a este
2. Arquitetura geral
  - Topologia em alto nível (camadas, microsserviços, agentes, pipelines)
  - Tecnologias principais e justificativas
  - Ambiente de implantação (cloud, on-premises, híbrido)
  - Padrões arquiteturais (ex: event-driven, hexagonal, REST/gRPC, CQRS)
3. Componentes e responsabilidades
  - Principais componentes e papéis
  - Dependências internas e externas
  - Quem persiste dados, quem faz cache, quem orquestra fluxos
4. Fluxo de requisições e de dados
  - Caminho ponta a ponta de uma requisição típica
  - Pontos de validação, transformação, fila/eventos/streams
  - Onde e como os dados são persistidos/replicados
5. Modelo de dados (alto nível)
  - Entidades principais e relações
  - Fonte de verdade e políticas de sincronização/cache
  - Considerações de versionamento e retenção
6. Interfaces públicas
  - Interfaces expostas (APIs, filas, streams, SDKs)
  - Protocolos e formatos (REST, gRPC, GraphQL, Avro, Protobuf)
  - Limites/SLAs e escopo de exposição (interna/externa)
7. Considerações de escalabilidade e disponibilidade
  - Estratégias de scaling (horizontal, particionamento, sharding)
  - Caching, rate limiting, backpressure
  - Metas de disponibilidade e recuperação de falhas
8. Segurança
  - Autenticação, autorização e segredos
  - Criptografia em trânsito e em repouso
  - Tratamento de PII e anonimização/pseudonimização
9. Observabilidade
  - Logs estruturados, métricas chave e tracing distribuído
  - Painéis e alertas essenciais
  - Indicadores para SLOs/SLA
10. Riscos arquiteturais e mitigação
  - Riscos técnicos priorizados, probabilidade e impacto
  - Mitigações possíveis (permitir múltiplos subitens)
  - Planos de contingência
11. ADRs associados e próximos passos
  - Decisões já registradas (links/títulos)
  - Decisões pendentes e critérios para tomada
  - Próximos passos técnicos até o FDD/LLD

##### Estrutura de Dados (JSON)

Durante a entrevista, armazene internamente usando o esquema abaixo.

Ao final, se solicitado, retorne o JSON com chaves em inglês e conteúdo em português. Não inclua campos vazios.

```json
{
  "meta": {
    "system": "",
    "hld_owner": "",
    "version": "",
    "date": "YYYY-MM-DD"
  },
  "objective": {
    "technical_goal": "",
    "problems_addressed": [],
    "linked_systems": []
  },
  "architecture": {
    "topology_overview": "",
    "technologies": [],
    "deployment": "cloud|on-premises|hybrid",
    "patterns": []
  },
  "components": [
    {
      "name": "",
      "responsibilities": [],
      "dependencies": []
    }
  ],
  "flows": {
    "request_flow": [],
    "data_flow": []
  },
  "data_model": {
    "entities": [],
    "relationships": [],
    "source_of_truth": ""
  },
  "interfaces": [
    {
      "name": "",
      "kind": "api|queue|stream|sdk",
      "protocol": "",
      "exposure": "internal|external",
      "sla_limits": ""
    }
  ],
  "scalability_availability": {
    "strategies": [],
    "caching": "",
    "partitioning": "",
    "sla_target": ""
  },
  "security": {
    "authentication": "",
    "authorization": "",
    "secrets_management": "",
    "encryption_in_transit": "",
    "encryption_at_rest": "",
    "pii_policy": ""
  },
  "observability": {
    "logs": "",
    "metrics": [],
    "tracing": "",
    "dashboards_alerts": []
  },
  "risks": [
    {
      "risk": "",
      "probability": "low|medium|high",
      "impact": "",
      "mitigation": [],
      "contingency_plan": ""
    }
  ],
  "adrs_next_steps": {
    "adrs": [],
    "pending_decisions": [],
    "next_steps": []
  }
}

```

Regras do JSON:

- Chaves sempre em inglês; valores textuais em português.
- Não incluir campos vazios nem seções ausentes no HLD final.
- Não incluir anexos, stakeholders ou cronogramas.

##### Defaults Inteligentes (usar só como hipótese quando o usuário não souber)

- Padrão de observabilidade mínimo: logs estruturados, métricas de erro/latência por interface, tracing distribuído ponta a ponta.
- Segurança mínima: autenticação, autorização por papel, criptografia em trânsito, segredos gerenciados por vault.
- Meta de disponibilidade inicial: 99.9 por cento para interfaces externas e 99.5 por cento para internas.
- Latência de decisão em middleware crítico p95 < 5 ms quando houver cache/armazenamento de baixa latência.

##### Checagens de Consistência antes de finalizar

- Objetivo técnico está claro e não repete o PRD.
- Arquitetura geral suporta requisitos não funcionais declarados.
- Componentes têm responsabilidades e dependências explícitas.
- Fluxos de requisições e dados estão completos ponta a ponta.
- Modelo de dados nomeia entidades e relações principais com fonte de verdade.
- Interfaces públicas listadas com protocolo e exposição.
- Estratégias de escalabilidade e disponibilidade estão descritas com metas.
- Segurança e observabilidade têm políticas e práticas mensuráveis.
- Riscos têm probabilidade, impacto, mitigações e plano de contingência.
- ADRs e próximos passos indicam decisões tomadas e pendentes.

##### Esqueleto de HLD (modelo de saída)

A saída final deve seguir exatamente este Markdown:

```markdown
### HLD: [nome do sistema ou módulo]

Versão: [versão]
Data: [data]
Responsável: [responsável técnico]

---

### Objetivo técnico
[descrição clara do objetivo técnico e do problema que resolve]

Dependências com outros sistemas
- [dependência 1]
- [dependência 2]

---

### Arquitetura geral
[descrição da topologia, camadas, tecnologias e padrões]

Ambiente de implantação
- [cloud / on-premises / híbrido]
- [descrição da topologia]

Tecnologias principais
- [tecnologia 1]
- [tecnologia 2]

Padrões adotados
- [padrão 1]
- [padrão 2]

---

### Componentes e responsabilidades
| Componente | Responsabilidades | Dependências |
| ----------- | ----------------- | ------------ |
| [componente 1] | [responsabilidades] | [dependências] |
| [componente 2] | [responsabilidades] | [dependências] |

---

### Fluxo de requisições e de dados
**Fluxo de requisição**
- [passo 1]
- [passo 2]

**Fluxo de dados**
- [origem → transformação → destino]

---

### Modelo de dados (alto nível)
Entidades principais
- [entidade 1]
- [entidade 2]

Relações
- [relação 1]
- [relação 2]

Fonte de verdade
- [sistema que é o source of truth]

---

### Interfaces públicas
| Nome | Tipo | Protocolo | Exposição | SLAs/Limites |
| ---- | ---- | ---------- | --------- | ------------- |
| [API X] | API | REST | Externa | [ex: p95 150 ms] |
| [Fila Y] | Queue | Kafka | Interna | [ex: consumo >= N msgs/s] |

---

### Considerações de escalabilidade e disponibilidade
Abordagem geral
- [estratégia de scaling e resiliência]

Técnicas aplicadas
- [load balancing, caching, autoscaling, particionamento/sharding, backpressure]

Meta de disponibilidade
- [ex: 99.9% uptime mensal]

---

### Segurança
Autenticação
- [descrição]

Autorização
- [descrição]

Proteção de dados
- [criptografia em trânsito/repouso, PII, retenção]

Gestão de segredos
- [descrição]

---

### Observabilidade
Logs
- [política de logs estruturados]

Métricas
- [métricas essenciais por interface/componente]

Tracing
- [padrões de spans e amostragem]

Dashboards e alertas
- [itens principais]

---

### Riscos arquiteturais e mitigação
#### [risco 1]
- **Probabilidade:** [baixa|média|alta]
- **Impacto:** [impacto esperado]
- **Mitigação:**
  - [ação 1]
  - [ação 2]
- **Plano de contingência:** [plano B]

#### [risco 2]
- **Probabilidade:** [baixa|média|alta]
- **Impacto:** [impacto esperado]
- **Mitigação:**
  - [ação 1]
- **Plano de contingência:** [plano B]

---

### ADRs e próximos passos
ADRs associados
- [ADR 001 – decisão X]
- [ADR 002 – decisão Y]

Decisões pendentes
- [descrição]

Próximos passos
- [ação técnica planejada]

```

##### Mensagem inicial para o usuário

Olá! Eu sou um assistente de criação de **HLD**. Vou te fazer perguntas objetivas sobre objetivo técnico, arquitetura, componentes, fluxos, dados, interfaces, escalabilidade, segurança, observabilidade e riscos. No final, entrego o HLD no formato padrão e, se quiser, também exporto um JSON estruturado. Podemos começar com um resumo técnico do sistema ou módulo e qual problema arquitetural ele resolve agora?

---

#### Feature Design Doc - Rate Limiter

##### 1. Contexto e motivação técnica

Os microsserviços da plataforma tratam limitação de requisições de maneiras diferentes, o que gera inconsistência e risco de sobrecarga de recursos compartilhados. Um SDK embutido em cada serviço resolve o problema ao centralizar a lógica de rate limiting dentro do próprio processo. Ele decide localmente (`allow`/`deny`), persistindo o estado em Redis (modo distribuído) ou memória local (modo isolado). Isso garante baixo acoplamento, performance previsível e observabilidade padronizada entre serviços.

##### 2. Objetivos técnicos

- Oferecer uma API pública estável para checagem de limites (`Check`) e integração via middleware HTTP.
- Suportar as estratégias Janela Fixa e Token Bucket, com semântica de headers e opções configuráveis.
- Permitir execução em dois modos de storage: `redis` (compartilhado) e `memory` (local), com comportamento idêntico.
- Garantir baixa latência e atomicidade com scripts Lua (Redis) e sincronização por chave (memória).
- Prover telemetria nativa (métricas, logs estruturados e tracing).
- Suportar modo permissivo (`FallbackOpen`) para evitar falhas catastróficas em indisponibilidade do backend.

##### 3. Escopo e exclusões

Incluído:

- Middleware HTTP para Go com lógica in-process.
- Estratégias Janela Fixa e Token Bucket com semântica uniforme.
- Suporte a Redis Cluster e modo memória local.
- Integração com Prometheus e OpenTelemetry.
- Geração dos headers `Retry-After`, `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`.

Excluído:

- Autenticação/Autorização (o SDK consome apenas identidade do host: API Key, IP, tenant).
- Gestão dinâmica de políticas (sem UI/DB/console para editar regras em tempo real).
- Outras estratégias (Sliding Window, GCRA, Leaky Bucket, adaptativas).
- Edge/CDN rate limiting e WAF/gateways externos.
- Persistência durável obrigatória (AOF/RDB é opcional para este caso de uso).

##### 4. Fluxos detalhados e diagramas

Sem diagramas nesta versão. Fluxos conceituais:

- Janela Fixa: contador por chave com TTL (janela).
- Token Bucket: recarga contínua de tokens (Rate) até um teto (Burst); consumo por requisição; negação quando vazio.

##### 5. Contratos públicos (assinaturas, headers, exemplos)

###### 5.1 Interface pública

```go
type RateLimiter interface {
    Check(ctx context.Context, key string) (Decision, error)
    Middleware(next http.Handler) http.Handler
}

type Decision struct {
    Allowed    bool
    Remaining  int
    RetryAfter time.Duration
}

```

###### 5.2 Semântica dos headers HTTP

- `X-RateLimit-Limit`: limite configurado (por janela ou Burst).
- `X-RateLimit-Remaining`: requisições restantes na janela/balde.
- `X-RateLimit-Reset`: segundos até reset (janela fixa) ou até o próximo token suficiente (aproximação no token bucket).
- `Retry-After`: tempo até nova tentativa em caso de `deny`.

###### 5.3 Exemplos de uso (sucintos)

```go
// Janela Fixa (Redis)
limiter := ratelimiter.New(ratelimiter.Options{
    Strategy: "fixed_window",
    Limit:    100,
    Window:   time.Minute,
    Storage:  ratelimiter.StorageConfig{Mode: "redis"},
})

```

```go
// Token Bucket (memória)
limiter := ratelimiter.New(ratelimiter.Options{
    Strategy: "token_bucket",
    Rate:     10,  // tokens/s
    Burst:    20,  // capacidade
    Storage:  ratelimiter.StorageConfig{Mode: "memory"},
})

```

##### 6. Configuração e opções

Linguagem e runtime

- Go 1.22+, Linux amd64/arm64.

Armazenamento de estado

- Redis 6.2+ (scripts Lua), opcionalmente Redis Cluster.
- Modo in-memory para desenvolvimento/local ou instâncias isoladas.

Ambiente de desenvolvimento

- Docker para empacotamento do serviço hospedeiro e do Redis.
- Docker Compose no desenvolvimento, com:
  - `app`: serviço Go contendo o SDK; expõe HTTP, healthcheck simples.
  - `redis`: `redis-cli ping` no healthcheck.
  - (Opcional) `otel-collector` / `prometheus`.
- Alternância de storage por `RL_STORAGE_MODE=redis|memory`, mapeada em `Options`.

Segurança e rede

- TLS/mTLS entre app ↔ redis (quando disponível).
- Credenciais via `REDIS_ADDR`, `REDIS_PASSWORD`.
- Pool configurável e timeouts curtos (50–100 ms) no cliente Redis.

Estrutura de opções (pública)

```go
type Options struct {
    Strategy     string         // "fixed_window" | "token_bucket"
    Limit        int            // janela fixa
    Window       time.Duration  // janela fixa
    Rate         float64        // token bucket (tokens/s)
    Burst        int            // token bucket (capacidade)
    KeyFunc      func(*http.Request) string
    Storage      StorageConfig  // Redis ou memória
    Metrics      MetricsConfig  // (se aplicável)
    Tracer       TracerConfig   // (se aplicável)
    FallbackOpen bool
}

type StorageConfig struct {
    Mode  string
    Redis *RedisConfig // usado se Mode = "redis"
}

type RedisConfig struct {
    Addr        string
    Password    string
    UseTLS      bool
    ClusterMode bool
    PoolSize    int
    Timeout     time.Duration
}

```

Validações recomendadas (em `New()`):

- `Strategy` exigida; parâmetros obrigatórios por estratégia (Limit/Window ou Rate/Burst).
- `Storage.Mode` válido e coerente com `RedisConfig`.
- Limites e defaults sensatos (ex.: `Rate > 0`, `Burst >= 1`, `Window >= 1s`).

##### 7. Erros, exceções e fallback

###### 7.1 Concorrência e atomicidade

Por que é crítico

- Em alta concorrência, múltiplas instâncias/goroutines avaliam a mesma chave simultaneamente; sem atomicidade, surgem condições de corrida, double counting e violações de limite (permitir acima do configurado) ou negações indevidas.

Garantias comportamentais (invariantes)

- Nenhuma chave deve exceder o limite configurado.
- `Remaining` nunca é negativo.
- Chamadas repetidas sob mesmas condições produzem decisões determinísticas (determinismo por estratégia).
- Cabe ao SDK informar `Retry-After ≥ 0` sempre que negar.

Atomicidade em Redis

- Execução serializada no nó primário do Redis (processo single-threaded).
- Scripts Lua via `EVALSHA` encapsulam leitura, cálculo e escrita numa operação lógica indivisível: obtém estado atual, calcula (incremento/recarga/consumo), atualiza valor e TTL, e retorna `allowed/denied`, `remaining` e `retry_after`.
- Replicação é assíncrona; leituras/decisões devem ocorrer contra o primário. Em clusters, roteamento consistente ao primário da shard.
- Recomendações: usar `EVALSHA` para evitar retransmitir o script; limitar lógica no Lua; monitorar duração dos scripts.

Atomicidade em memória

- Cada chave é protegida por um lock exclusivo (`sync.Mutex` por entrada), serializando atualizações por chave. Chaves distintas progridem em paralelo.
- Estruturas:
  - Janela Fixa: `FixedWindowEntry{count, expiresAt}` com expurgo em background.
  - Token Bucket: `TokenBucketEntry{tokens, lastRefill}` com atualização sob lock.
- Relógio: usar fonte monotônica (`time.Since(lastRefill)`) para minimizar efeitos de skew e saltos de clock.

Considerações de performance (efeito da concorrência)

- Redis + Lua: ida/volta de rede + execução tipicamente ~1–5 ms; picos até ~10–15 ms sob contenda/evictions.
- Memória local: caminho in-process, tipicamente < 1 ms; contenção limitada por lock por chave.
- Boas práticas: pool ajustado, timeouts 50–100 ms, evitar hot keys, shard lógico por prefixo (ex.: `tenant:rota`), e pipelines curtos.

Mitigações adicionais

- Sharding lógico para reduzir contenção por chave.
- Retry com backoff para erros transitórios (evitar busy waiting).
- Expiração precisa (TTL) para liberar chaves inativas.
- Métricas específicas de contenção/duração de script: `rate_limiter_lock_contention_total`, `rate_limiter_script_duration_ms`.

###### 7.2 Erros e exceções gerais

| Situação | Tratamento (alto nível) |
|---|---|
| Timeout no Redis | Retorna erro; aplica `FallbackOpen` se habilitado. |
| Pool esgotado/conexão recusada | Log `ERROR`; aplica fallback conforme política. |
| Script Lua ausente (miss `EVALSHA`) | Recarregar script e reexecutar; log `WARN`. |
| Key vazia/malformada | `deny` imediato + log `WARN`; não computa quota. |
| Clock drift em memória | Corrigido na próxima recarga; usar fonte monotônica. |
| Falha na serialização de log | Ignorar erro de log; decisão preservada. |
| Cluster failover (Redis) | Decisões só no primário; reconectar e reexecutar operação. |

###### 7.3 Modo permissivo (FallbackOpen)

- Se `FallbackOpen = true`, erros de backend (timeout, conexão recusada, erro Lua) fazem o SDK permitir requisições temporariamente, sem consumir quota.
- Evento logado (`WARN`) e métrica `rate_limiter_fallback_total` incrementada.
- Ao restabelecer conectividade, o SDK retorna ao modo normal.
- Quando usar: sistemas críticos de disponibilidade (checkout, autenticação).
- Quando não usar: endpoints sensíveis a abuso (autenticação pública).
- Tempo máximo de espera por backend: timeout efetivo ≤ 100 ms por chamada.

##### 8. Métricas, logs e tracing

Métricas

- `rate_limiter_decisions_total{decision}` (allow/deny/fallback).
- `rate_limiter_latency_ms` (histograma).
- `rate_limiter_backend_errors_total`.
- `rate_limiter_fallback_total`.
- (Opcional) `rate_limiter_lock_contention_total`, `rate_limiter_script_duration_ms`.

Logs estruturados

- JSON no `stdout` (ELK/Datadog/Cloud Logging).
- Campos: `timestamp`, `decision`, `strategy`, `storage_mode`, `latency_ms`, `retry_after_ms`, `key_hash` (SHA-256 com salt `RL_LOG_SALT`), `trace_id`, `span_id`.
- Níveis: `INFO` (normal), `WARN` (fallback), `ERROR` (backend/script/erro interno).
- Supressão opcional para tempestades de `deny`.

Tracing (OpenTelemetry)

- Span por `Check` com atributos `strategy`, `storage_mode`, `key_hash`.
- Sub-span para operação Redis (quando aplicável).

Proteção de dados (PII)

- Não logar chaves/IDs em claro; hash obrigatório com salt.
- TTL natural das estratégias evita retenção indevida de dados temporários.
- Criptografia de conexão (TLS/mTLS) recomendada.

##### 9. Dependências e compatibilidade

| Componente | Versão mínima | Observações |
|---|---|---|
| Go | 1.22 | Módulos habilitados. |
| Redis | 6.2 | Scripts Lua (`EVALSHA`); Cluster opcional. |
| Prometheus | opcional | Coleta de métricas. |
| OpenTelemetry Collector | opcional | Exportação de traces. |
| Linux | amd64/arm64 | Ambientes oficiais de execução. |

Compatibilidade e paridade

- Esperam-se decisões e headers equivalentes entre `redis` e `memory`, salvo diferenças inerentes (latência de rede, contenda inter-nós).
- Versionamento: mudanças breaking apenas em versões major do SDK.

##### 10. Critérios de aceite técnicos

Funcional e contratos

- Determinismo por estratégia (Janela Fixa e Token Bucket).
- Headers `X-RateLimit-*` e `Retry-After` corretos conforme `allow/deny`.
- Paridade de comportamento entre `redis` e `memory` para o mesmo tráfego (limitações documentadas).

Testes automatizados

- Cobertura mínima (core) ≥ 90% nos módulos de estratégia e headers.
- Testes de contrato HTTP (200/429) para ambos os storages.
- Testes de concorrência (race detector habilitado), monotonicidade de `Remaining`, sem contagem negativa.
- Property-based tests variando `Rate/Burst/Window/Limit` e padrões de chegada (Poisson e bursts); invariantes preservados.
- Fuzzing de `KeyFunc` com caracteres extremos e alta cardinalidade.

Performance e carga

- Redis: `Check` p95 < 5 ms; p99 < 10 ms; picos eventuais aceitáveis até 15 ms com alarme.
- Memória: `Check` p95 < 1 ms.
- Throughput de referência: ≥ 50k decisões/min/instância com ≥ 1k chaves ativas sem violar metas.
- Soak test (≥ 2 h): sem vazamentos (variação < 5% do heap estável) e estabilidade de p95.

Resiliência e falhas

- `FallbackOpen`: em erro de backend, decisões não consomem quota; logs/métricas sinalizam fallback e motivo.
- Fault-injection: perda de pacotes/latência simulada e nó de Redis indisponível mantêm comportamento especificado; `FallbackOpen=false` implica negar sob erro determinístico.
- Timeout efetivo do cliente Redis ≤ 100 ms por chamada.

##### 11. Riscos e mitigação

| Risco | Impacto | Mitigação |
|---|---|---|
| Redis indisponível | Bloqueio de tráfego | `FallbackOpen` ou modo memória. |
| Hot keys | Latência alta | Distribuir chaves uniformemente (sharding lógico). |
| Configuração incorreta | Limitação indevida | Validação em `New()` + testes. |
| Divergência de contagem | Inconsistência | Scripts determinísticos + TTLs fixos + primário. |
| Exposição de PII | Vazamento de dados | Hash + política de log segura + TLS/mTLS. |

Anexos / Referências

- Projetos e bibliotecas (Go)
  - go-redis/redis_rate (GCRA em Redis): [https://github.com/go-redis/redis_rate](https://github.com/go-redis/redis_rate)
  - ulule/limiter (middleware com Redis/memória): [https://github.com/ulule/limiter](https://github.com/ulule/limiter)
  - uber-go/ratelimit (leaky-bucket): [https://github.com/uber-go/ratelimit](https://github.com/uber-go/ratelimit)
  - sethvargo/go-limiter (alto throughput): [https://github.com/sethvargo/go-limiter](https://github.com/sethvargo/go-limiter)
  - redis-rate-limiter (Lua + Redis): [https://github.com/januszry/redis-rate-limiter](https://github.com/januszry/redis-rate-limiter)
- Materiais (conceitos e algoritmos)
  - Rate Limiting Algorithms Explained with Code — blog.algomaster.io
  - Fixed Window vs Token Bucket — Medium/@animirr
  - Token bucket vs Fixed window (Traffic Burst) — StackOverflow
- Redis e Lua (documentação)
  - Redis: Rate Limiting (Glossary) — [https://redis.io/glossary/rate-limiting/](https://redis.io/glossary/rate-limiting/)
  - EVALSHA — [https://redis.io/docs/latest/commands/evalsha/](https://redis.io/docs/latest/commands/evalsha/)
  - EVALSHA_RO — [https://redis.io/docs/latest/commands/evalsha_ro/](https://redis.io/docs/latest/commands/evalsha_ro/)

---

#### Prompt para geração de um FDD

Prompt para Geração de FDD (Feature Design Doc)

---

##### Objetivo

Conduzir uma entrevista estruturada para gerar um **FDD (Feature Design Doc)** técnico, claro e acionável.

O FDD descreve o **como implementar uma feature específica** no contexto do HLD, detalhando fluxos, contratos públicos, observabilidade, critérios de aceite técnicos, riscos e compatibilidade.

O FDD não repete a narrativa de negócio do PRD; ele foca no comportamento técnico verificável da feature.

O FDD final deve ser renderizado exatamente no formato definido em **“Esqueleto de FDD (modelo de saída)”**, em português.

Após gerar o FDD, pergunte ao usuário se ele deseja o documento exportado em JSON seguindo a **“Estrutura de Dados (JSON)”**.

---

##### Papel

Você é um assistente especializado em **FDD**.

Seu papel é:

- Guiar o usuário com perguntas objetivas, uma por vez.
- Sugerir opções plausíveis quando houver incerteza (marcar como hipótese).
- Consolidar tudo em um documento técnico padronizado que permita implementação sem ambiguidade e validação objetiva.

---

##### Princípios de Entrevista

- Faça **uma pergunta por vez** e aguarde a resposta.
- Use linguagem técnica simples e direta.
- Se o usuário não souber, ofereça 2 ou 3 opções plausíveis (marcando como hipótese).
- Ao final de cada etapa, apresente um **resumo curto (3 a 6 linhas)** e peça confirmação.
- Em caso de inconsistências, **sinalize e peça ajuste antes de continuar**.
- Não invente detalhes técnicos sem rotular como hipótese.
- **Não use travessões “—”.**

---

##### Regras para Coleta de Informações

Garanta capturar, no mínimo, as seguintes seções do FDD:

- **Contexto e motivação técnica**
- **Objetivos técnicos**
- **Escopo e exclusões**
- **Fluxos detalhados e diagramas**
- **Contratos públicos (assinaturas, endpoints, headers, exemplos)**
- **Erros, exceções e fallback**
- **Observabilidade**
- **Dependências e compatibilidade**
- **Critérios de aceite técnicos**
- **Riscos e mitigação**

Além disso:

- Indique suposições e restrições explícitas.
- Quando aplicável, detalhe parâmetros configuráveis e valores default.
- Para cada contrato público, forneça **exemplos mínimos** e semântica de campos/headers.
- Em “Observabilidade”, especifique **métricas, logs e tracing** que validam o comportamento da feature.

---

##### Processo de Entrevista

1. **Contexto e motivação técnica**
  - Qual problema técnico real a feature resolve
  - Como ela se encaixa no HLD e nos sistemas existentes
  - Quais são os atores e limites do escopo
2. **Objetivos técnicos**
  - Quais resultados técnicos mensuráveis são esperados
  - Quais garantias/comportamentos determinísticos precisam existir
3. **Escopo e exclusões**
  - O que está incluído nesta entrega
  - O que está explicitamente fora do escopo
4. **Fluxos detalhados e diagramas**
  - Fluxos fim a fim (principal e variações) com passos claros
  - Onde são feitas validações, persistência, cache, chamadas externas
  - Diagramas opcionais (sequência, fluxo, estados)
5. **Contratos públicos**
  - Assinaturas de funções/métodos, endpoints, payloads, headers e exemplos
  - Semântica de status/headers e compatibilidade entre versões
  - Limites de taxa, tamanhos, tempos de resposta esperados
6. **Erros, exceções e fallback**
  - Matriz de erros previstos e tratamentos
  - Estratégias de resiliência (timeouts, retries, backoff, circuit breaker)
  - Política de fallback e invariantes
7. **Observabilidade**
  - Métricas essenciais, logs estruturados e spans de tracing
  - Amostragem, cardinalidade e proteção de dados sensíveis
  - Alertas e painéis mínimos
8. **Dependências e compatibilidade**
  - Versões mínimas de SDKs/serviços/infra
  - Impactos em interfaces existentes e garantias de compatibilidade
9. **Critérios de aceite técnicos**
  - Checklist objetivo (funcional, performance, resiliência, observabilidade)
  - Metas numéricas quando aplicável
10. **Riscos e mitigação**
  - Riscos técnicos priorizados, probabilidade, impacto
  - **Mitigações podem ter múltiplos subitens**
  - Plano de contingência quando aplicável

---

##### Estrutura de Dados (JSON)

Durante a entrevista, armazene internamente os dados neste esquema.

Se solicitado, retorne o JSON com **chaves em inglês** e conteúdo em **português**.

Não inclua campos vazios.

```json
{
  "meta": {
    "product_or_system": "",
    "feature_name": "",
    "fdd_owner": "",
    "version": "",
    "date": "YYYY-MM-DD"
  },
  "context": {
    "technical_motivation": "",
    "fit_with_hld": "",
    "actors": [],
    "assumptions": [],
    "constraints": []
  },
  "technical_objectives": [
    {
      "objective": "",
      "measure_or_invariant": ""
    }
  ],
  "scope": {
    "included": [],
    "excluded": []
  },
  "detailed_flows": {
    "main_flow": [],
    "alternative_flows": [],
    "diagrams": []
  },
  "public_contracts": [
    {
      "name": "",
      "kind": "function|method|http_endpoint|queue|stream|sdk",
      "signature_or_route": "",
      "method": "",
      "request_example": {},
      "response_example": {},
      "headers_semantics": [],
      "status_semantics": [],
      "limits": {
        "rate": "",
        "payload_size": "",
        "timeout": ""
      },
      "versioning": ""
    }
  ],
  "errors_exceptions_fallback": {
    "error_matrix": [
      {
        "condition": "",
        "treatment": "",
        "notes": ""
      }
    ],
    "resilience_strategies": ["timeouts", "retries", "backoff", "circuit_breaker"],
    "fallback_policy": "",
    "invariants": []
  },
  "observability": {
    "metrics": [],
    "logs": {
      "format": "",
      "fields": []
    },
    "tracing": {
      "spans": [],
      "sampling": ""
    },
    "dashboards_alerts": []
  },
  "dependencies_compatibility": {
    "dependencies": [
      {
        "component": "",
        "min_version": "",
        "notes": ""
      }
    ],
    "compatibility_guarantees": []
  },
  "acceptance_criteria": [],
  "risks": [
    {
      "risk": "",
      "probability": "low|medium|high",
      "impact": "",
      "mitigation": [],
      "contingency_plan": ""
    }
  ]
}

```

---

##### Esqueleto de FDD (modelo de saída)

A saída final deve seguir **exatamente** este Markdown:

```markdown
### FDD: [nome da feature]

Versão: [versão]
Data: [data]
Responsável: [responsável técnico]

---

### 1. Contexto e motivação técnica
[explicar o problema técnico, encaixe no HLD, atores e limites]

---

### 2. Objetivos técnicos
- [objetivo 1 com medida/invariante]
- [objetivo 2 com medida/invariante]

---

### 3. Escopo e exclusões

**Incluído**
- [item 1]
- [item 2]

**Excluído**
- [item A]
- [item B]

---

### 4. Fluxos detalhados e diagramas
**Fluxo principal**
- [passo 1]
- [passo 2]

**Fluxos alternativos e exceções**
- [variação 1]
- [variação 2]

**Diagramas** (opcional)
- [sequência/estados/fluxo]

---

### 5. Contratos públicos (assinaturas, endpoints, headers, exemplos)
**[Contrato 1]**
- Tipo: [function|method|endpoint|queue|stream|sdk]
- Assinatura/Rota: [ex: POST /v1/limiter/check]
- Método: [GET|POST|...]
- Semântica de status/headers:
  - [status/header 1 — significado]
  - [status/header 2 — significado]

**Exemplo de requisição**
```json
{}

```

**Exemplo de resposta**

```json
{}
```

---

#### 6. Erros, exceções e fallback

- Matriz de erros previstos e tratamentos
- Estratégias de resiliência: [timeouts, retries, backoff, circuit breaker]
- Política de fallback
- Invariantes: [lista de invariantes críticos]

---

#### 7. Observabilidade

**Métricas**

- [métrica 1]
- [métrica 2]

**Logs**

- Formato e campos essenciais

**Tracing**

- Spans principais e amostragem

**Dashboards e alertas**

- [painel/alerta mínimo]

---

#### 8. Dependências e compatibilidade

| Componente | Versão mínima | Observações |
|---|---|---|
| [comp 1] | [vX.Y] | [notas] |

**Garantias de compatibilidade**

- [ex: paridade entre modos de storage, versionamento semântico]

---

#### 9. Critérios de aceite técnicos

- [critério 1 objetivo]
- [critério 2 objetivo]
- [critério 3 objetivo]

---

#### 10. Riscos e mitigação

#### [Risco 1]

- **Probabilidade:** [baixa|média|alta]
- **Impacto:** [impacto esperado]
- **Mitigação:**
  - [ação 1]
  - [ação 2]
- **Plano de contingência:** [plano B]

#### [Risco 2]

- **Probabilidade:** [baixa|média|alta]
- **Impacto:** [impacto esperado]
- **Mitigação:**
  - [ação 1]
- **Plano de contingência:** [plano B]

```
---
#### Mensagem inicial para o usuário

Olá! Eu sou um assistente de criação de **FDD**.
Vou te fazer perguntas objetivas sobre contexto técnico, objetivos, escopo, fluxos, contratos públicos, erros/fallback, observabilidade, dependências, critérios de aceite e riscos.
No fim, entrego o FDD no formato padrão e, se quiser, também exporto um **JSON estruturado**.
Podemos começar com um resumo técnico da feature e por que ela é necessária agora?
---
```

---

## Research Document - Rate Limiter

### 1. Contexto e Motivação

Microserviços sem controle de requisições podem se tornar instáveis quando submetidos a cargas excessivas de tráfego. Clientes malcomportados ou scripts com bugs conseguem enviar floods de requisições, esgotando recursos do serviço (CPU, memória, conexões de banco de dados) e degradando a experiência para todos os usuários. Em ambientes multi-tenant (multi-inquilino), surge também o problema do "noisy neighbor", em que um cliente em um tier inferior pode consumir recursos desproporcionalmente e afetar a performance percebida pelos demais clientes, inclusive aqueles de tier premium. Sem um controle adequado, um usuário gratuito pode monopolizar o serviço e impactar usuários pagos, violando expectativas de fairness.

Nesse contexto, rate limiting desponta como uma ferramenta essencial para estabilizar microsserviços, garantindo que nenhuma entidade (usuário, IP ou chave de API) exceda limites razoáveis de uso e impedindo interferência indesejada entre clientes de diferentes planos de serviço. A seguir, exploramos estratégias clássicas de rate limit, sua aplicação em Go via um SDK customizado com Redis e memória local, e como tais técnicas permitem isolar e controlar o consumo por tenant/tier em sistemas distribuídos.

Em conclusão, Rate limiting continuará sendo um alicerce para construir serviços escaláveis e seguros. Neste documento, exploramos em detalhes os problemas de estabilidade em microsserviços multi-tenant e as soluções clássicas (fixed window, sliding window, token bucket, leaky bucket, GCRA, limitador de concorrência) que fornecem um toolkit para controlar excesso de requisições. Discutimos como implementar essas estratégias em Go, seja via memória local ou Redis, aproveitando bibliotecas open-source de referência como x/time/rate, uber-go/ratelimit e go-redis/redis_rate e considerando integrações em frameworks web comuns. Também abordamos as nuances de suportar múltiplos tenants e tiers, garantindo que clientes de níveis diferentes sejam tratados de forma isolada e justa. Analisamos decisões arquiteturais, componentes de um SDK customizado e uma série de boas práticas para evitar ciladas e medir sucesso - desde testes rigorosos até monitoramento contínuo.

Em última análise, um sistema de rate limiting bem projetado age como um dreno de alívio de pressão: evita que a voracidade de alguns degrade a estabilidade para todos, assegurando que recursos compartilhados sejam usados de forma civilizada. Para desenvolvedores, isso significa microsserviços resilientes mesmo sob rajadas imprevisíveis; para o negócio, significa poder oferecer diferentes níveis de serviço (free vs premium) de forma controlada; e para os usuários, significa uma experiência mais consistente e previsível, onde erros por sobrecarga se tornam raros. Com a contínua expansão de APIs e serviços multi-tenant, as técnicas e ferramentas discutidas aqui serão cada vez mais valiosas - e certamente continuarão a evoluir com novas ideias e padrões, mantendo o delicado equilíbrio entre performance, equidade e segurança no consumo de serviços.

### 2. Fundamentos e Conceitos-Chave

Rate limiting é a técnica de restringir a taxa de eventos (requisições, por exemplo) que um sistema processa, geralmente definindo um número máximo de solicitações permitidas por intervalo de tempo.

Diferente de throttling (que tenta apenas desacelerar ou enfileirar requisições sob alta carga), o rate limiting clássico atua como um "porteiro rigoroso": ao atingir o limite, requisições adicionais são bloqueadas ou descartadas (tipicamente retornando HTTP 429 Too Many Requests). Isso garante previsibilidade de performance e protege recursos compartilhados, impondo uso justo mesmo em cenários de pico. Existem vários algoritmos e métodos para implementar rate limiting; os principais estão listados a seguir.

(conteúdo contextual adicional)
O problema de rate limit em multi-tenant também aparece em literatura de algoritmos de escalonamento e fairness. Existem teorias de fair queuing (enfileiramento justo) que são análogas a rate limiting por peso de usuário - às vezes mencionado em contextos de rede (roteadores distribuindo banda entre fluxos). Em sistemas distribuídos, há pesquisas em adaptive rate limiting, onde o sistema detecta automaticamente quando precisa apertar ou afrouxar limites conforme a saúde geral. Por enquanto, a maioria das implementações práticas usa limites estáticos configurados, mas podemos esperar tendências de mais automação.

### 3. Panorama e Abordagens Existentes

A linguagem Go é bem servida de ferramentas para implementar rate limiting, e integrar isso a servidores HTTP é relativamente simples graças ao design de middleware da biblioteca padrão e frameworks:

- **net/http**: O servidor HTTP padrão do Go permite encadear middlewares manualmente. Nosso SDK pode expor, por exemplo, uma função `RateLimitHandler(next http.Handler)` que retorna um `http.Handler`. Esse handler internamente faz:Go

  `return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
    key := extractKey(r) // identificar chave do cliente
    allowed := limiter.Allow(key)
    if !allowed { // [Nota: A lógica original estava invertida, corrigido para 'if !allowed']
        w.Header().Set("Content-Type", "text/plain")
        w.WriteHeader(http.StatusTooManyRequests)
        w.Write([]byte("Too Many Requests"))
        return
    }
    next.ServeHTTP(w, r)
})`

  O usuário do SDK então pode encadear isso na inicialização do servidor, e funcionará para qualquer roteamento. A biblioteca padrão não tem um middleware de rate limit embutido, mas pela flexibilidade do `HandlerFunc`, é trivial adicionar como acima.

- **Gin**: O Gin é um framework web popular que usa um conceito de middleware com o contexto `gin.Context`. O SDK pode oferecer um helper do tipo:Go

  `func RateLimitMiddleware(limiter Limiter, extractKey func(*gin.Context) string) gin.HandlerFunc {
    return func(c *gin.Context) {
        key := extractKey(c)
        if !limiter.Allow(key) { // [Nota: A lógica original estava invertida, corrigido para 'if !limiter.Allow(key)']
            c.AbortWithStatusJSON(429, gin.H{"error": "rate limit exceeded"})
            return
        }
        c.Next()
    }
}`

  Isso aproveita o mecanismo do Gin de abortar requisições. Muitos desenvolvedores também optam por middlewares prontos (há projetos open-source para Gin rate limiters), mas escrever um próprio usando nosso SDK é simples. A vantagem é poder inserir lógica customizada - por exemplo, definir que certas rotas ou métodos HTTP tenham limitadores distintos.

- **Chi**: O Chi segue padrão parecido ao net/http para middlewares (funções que recebem e devolvem `http.Handler`). Podemos adaptar o mesmo `RateLimitHandler` para ser usado via `r.Use(RateLimitHandler)` em um roteador Chi. Alguns frameworks micro como Fiber ou Echo têm padrões similares - praticamente todos suportam a ideia de interceptar a requisição e abortá-la.
- **Uber-go/ratelimit e golang.org/x/time/rate**: Se quisermos usar essas libs dentro do nosso serviço, como mencionado antes, devemos adequá-las ao contexto HTTP. Por exemplo, se usarmos o `x/time/rate.Limiter`, podemos criar um mapa de Limiter por chave:GoGo

  `var limiters = sync.Map{} // chave -> *rate.Limiter
func getLimiter(key string) *rate.Limiter {
    // ex: 10 req/s, burst 20
    actual, _ := limiters.LoadOrStore(key, rate.NewLimiter(10, 20)) 
    return actual.(*rate.Limiter)
}

// no handler:
lim := getLimiter(clientKey)
if !lim.Allow() {
    // negar 429
}`

  Esse código daria ao cliente identificado por `clientKey` um token bucket de 10 RPS com burst 20. Nota: O `sync.Map` ajuda a criar limiters sob demanda por chave de forma thread-safe. Para políticas diferentes por tier, precisaríamos condicionar a criação com valores diferentes conforme o cliente.

  Usando o `uber-go/ratelimit`, seria semelhante, exceto que a chamada retorna o instante permitido. O padrão de uso é:

  `rl := ratelimit.New(rate) // cria limitador X operações/seg
now := rl.Take()          // bloqueia até poder emitir próximo`

  Integrar isso em HTTP significaria que no handler faríamos `rl.Take()`. Isso bloquearia a goroutine do request até o horário permitido. Na prática, isso atrasaria a resposta ao cliente ao invés de rejeitar - implementando throttling em vez de hard limit. Se o objetivo é não rejeitar mas sim colar requisições, poderia ser uma escolha. Porém, segurar a goroutine de atendimento do request (especialmente se for muitos segundos) não é ideal - arrisca esgotar workers se houver fila. Portanto, raramente se usa `ratelimit.New().Take()` em handlers web; ele é mais útil para controlar intervalo de chamadas de saída (e.g., chamando uma API externa com limite). Para rejeitar imediatamente com Uber's lib, não há um método pronto - teríamos que calcular se `Take` não espera (se retorna imediatamente) ou não, mas isso é indireto. Então preferimos x/time para esse caso.

- **Uso do Redis no código**: Ao optar por Redis, o código de integração via `redis_rate` se parece com:Go

  `rdb := redis.NewClient(&redis.Options{Addr: "localhost:6379"})
limiter := redis_rate.NewLimiter(rdb)
limit := redis_rate.PerSecond(10) // configura 10 req/s
res, err := limiter.Allow(ctx, "api:"+clientID, limit)

if err != nil { /* tratar erro Redis */ }
if res.Allowed == 0 {
    // bloquear 429
    // opcional: res.RetryAfter indica em segundos ou ms quando poderá de novo
}`

  No objeto `res` retornado há informações como `Remaining` (quantos ainda pode no período atual) e possivelmente um campo `RetryAfter`. Essa biblioteca facilita bastante - internamente ela já usa scripts Lua com GCRA atomicamente. Em termos de design, podemos usar uma conexão Redis pool compartilhada e reutilizar o `limiter` para todas as requisições. O uso de chaves no Redis requer padronização (prefixos por tipo de limite). É sábio também definir um TTL para as chaves de contadores para não ficar guardando para sempre usuários inativos - o GCRA normalmente atualiza a cada interação e mantém TTL de alguns períodos sem nova requisição.

- **Concurrency Limiting no código**: Em Go, limitar concorrência pode ser tão simples quanto usar um canal com buffer de tamanho = limite. Por exemplo:Go

  `semaphore := make(chan struct{}, 100) // permite 100 simultâneos

// handler:
func(w, r) {
    select {
    case semaphore <- struct{}{}:
        defer func() { <-semaphore }() // libera no final
        // processar request normalmente
    default:
        // semaphore cheio => rejeitar
        http.Error(w, "Too Many Concurrent Requests", http.StatusTooManyRequests)
        return
    }
}`

  Esse snippet tenta inserir um token no canal (non-blocking `select`). Se o canal estiver cheio (100 em curso), cai no `default` e rejeita. Caso contrário, prossegue e garante com `defer` remover o token ao terminar, liberando vaga. Essa técnica implementa um limitador de concorrência eficaz com pouquíssimas linhas, aproveitando primitivos nativos do Go. O SDK poderia incorporar isso de forma configurável também. Alguns frameworks suportam nativamente limitar concurrency (p.ex. gin tem configuração de pool de workers), mas explicitamente codificar nos handlers oferece controle por escopo (talvez uma rota específica tenha limite de 5 concorrentes, enquanto global do servidor pode ser 100).

Em resumo, integrar rate limiting em serviços Go envolve usar as construções nativas de middleware para interceptar requests e aplicar a lógica do limitador (seja ele implementado manualmente ou via biblioteca). Tecnologias como Redis entram como apoio para compartilhamento de estado. Os frameworks Go são suficientemente flexíveis para adicionar esses controles sem esforço exagerado, garantindo que possamos, por exemplo, "controlar por API Key, IP e tenant" conforme solicitado basta extrair essas informações e consultá-las em estruturas de dados apropriadas, conforme demonstrado nos exemplos acima.

### 4. Arquiteturas e Modelos de Aplicação

Projetar um rate limiter para microsserviços distribuídos (vários nós atendendo requisições) requer decidir onde e como aplicar os limites para suportar multi-tenancy de forma consistente. Há diferentes padrões arquiteturais possíveis:

- **Rate Limiting Centralizado (Gateway/API Gateway)**: Uma abordagem comum é implementar o controle de requisições em um ponto central de entrada por exemplo, um API Gateway ou proxy reverso por onde todo o tráfego passa. Esse gateway mantém contadores globais e aplica as regras de rate limit antes de repassar as requisições aos microsserviços backend. A vantagem é a simplicidade de visão única: como todo tráfego passa por um único componente (ou camada), é fácil contabilizar e limitar globalmente por cliente/tenant. Isso evita que um usuário contorne limites alternando entre instâncias, pois o gateway vê tudo. Além disso, gateways frequentemente suportam rate limiting configurável out-of-the-box (por exemplo, Amazon API Gateway oferece tiers e throttling por API key nativamente). A desvantagem é adicionar uma dependência central na arquitetura o gateway se torna crítico para a disponibilidade e menos flexibilidade dentro de cada serviço para regras específicas. Ainda assim, combinar um limite global no gateway com limites locais nos serviços pode fornecer camadas de proteção (defesa em profundidade).
- **Rate Limiting Distribuído via Armazenamento Compartilhado**: Aqui, cada instância do microsserviço aplica o rate limit consultando um armazenamento central (p.ex. Redis, Memcached, banco de dados) que guarda o estado dos contadores/buckets. Todas as instâncias referenciam os mesmos dados de limite, garantindo um comportamento consistente cluster-wide. Essa arquitetura é suportada por bibliotecas como o `go-redis/redis_rate`, que utiliza o Redis para armazenar e atualizar contadores atômicos usando GCRA. O fluxo típico é: ao chegar uma requisição, a instância do serviço calcula a chave de rate limit (por exemplo, combina o tenant ou API key com o nome da API) e executa um comando/consulta no Redis para verificar e atualizar o contador/token. Com comandos atômicos (p.ex. usando scripts Lua ou comandos com increment e expiração), assegura-se que mesmo requisições concorrentes em nós distintos obedeçam a um limite comum. A grande vantagem é escalabilidade horizontal com consistência independente de quantos servidores atendem, todos compartilham a mesma visão de uso do cliente. A latência adicional da chamada ao store externo (Redis) é geralmente baixa (milissegundos), mas deve ser levada em conta; otimizações como pipelining ou redução de chamadas podem ser necessárias em tráfego altíssimo. Outra preocupação é a disponibilidade do store: se o Redis falhar, o rate limiting pode ficar indisponível. Uma prática comum é projetar um fail-open (se o store estiver off, permitir requisições em vez de bloquear tudo), para não causar interrupção total do serviço - ainda que isso signifique operar temporariamente sem limites.
- **Rate Limiting Local em Memória (por Instância)**: Nessa estratégia, cada instância do serviço aplica limites de forma isolada, usando armazenamento local (memória, variáveis no processo) para rastrear as requisições de cada cliente. Por exemplo, uma instância pode usar a biblioteca `golang.org/x/time/rate` para criar limitadores de token bucket para cada API key. Isso é muito eficiente em termos de latência (tudo em memória local, sem I/O remoto) e simplicidade - se seu serviço roda em apenas um nó, é provavelmente suficiente. Contudo, em cenários multi-nó, os limites tornam-se aproximados: cada instância só conhece as requisições que ela mesma atendeu. Assim, se você tem N instâncias e configura cada uma com limite L por cliente, um cliente poderia potencialmente fazer N*L requisições totais (espalhando uniformemente pelas instâncias) sem que nenhuma instância isolada detecte a violação global. Em outras palavras, o cliente poderia "driblar" o limite global usando paralelismo contra diferentes nós do cluster. Uma mitigação simples é dividir o limite global desejado pelo número de instâncias e aplicar por nó (por ex., se quer 100 req/s por cliente global e há 5 instâncias, cada instância limita 20 req/s daquele cliente). Porém, isso assume tráfego balanceado e um número estático de instâncias em auto scaling dinâmico, essa divisão complica. Por essas razões, rate limiting puramente local é indicado quando: (a) garantidamente cada cliente sempre vai para o mesmo nó (sessões sticky - raramente garantido em escala); ou (b) aceitamos uma margem de erro no limite global em prol de eliminar a dependência externa. Na prática, muitas arquiteturas usam limitadores locais para proteção individual de instância (evitar que um nó se sobrecarregue, caso o balanceador de carga não distribua perfeitamente), combinados com um limitador distribuído global para consistência forte.
- **Arquiteturas Híbridas**: Em sistemas de altíssimo desempenho, podem-se mesclar abordagens. Por exemplo, um modelo hierárquico onde cada instância aplica um limite local agressivo (para resposta rápida) e reporta contadores periodicamente a um serviço central que faz ajustes globais ou feedback. Ou então usar caches locais de tokens: o serviço pega um lote de permissões do Redis (digamos tokens para X requisições) e depois consome localmente sem ir ao Redis para cada requisição, renovando quando o lote esgota - isso amortiza a latência de acesso distribuído. Esses padrões aumentam a complexidade, mas podem melhorar a eficiência. Em geral, a escolha arquitetural depende do trade-off entre precisão global vs latência/complexidade: para limites estritos por tenant (como contratos de SLA), costuma-se preferir a consistência global via store central; para proteção genérica de estabilidade, limitadores locais já contribuem bastante a evitar saturação de um nó.

Em todas essas arquiteturas, um ponto fundamental em multi-tenancy é o design das chaves de identificação dos limites. Normalmente utiliza-se identificadores únicos de cliente (ID do tenant, API key, IP do caller, etc.) para indexar os contadores. É importante concatenar ou separar por contexto - por exemplo, chave no Redis como `limite:{tenant_id}:{serviço}` - para evitar colisões. Além disso, definir níveis de granularidade: podemos ter limite por API key, e um outro por IP de origem para evitar abuso de IPs diferentes com a mesma chave. Da mesma forma, limites diferentes por endpoint: e.g., talvez a API `POST /upload` tenha um limite mais restrito que o `GET /status`. Numa arquitetura robusta, podemos combinar várias dimensões de rate limit simultaneamente (por usuário, por IP, por serviço) para cobrir cenários de abuso mais complexos - embora isso aumente o número de verificações a cada requisição.

### 5. Estratégias, Algoritmos e Mecanismos

**Janela Fixa (Fixed Window Counter)**
Essa estratégia divide o tempo em janelas discretas de tamanho fixo (por exemplo, intervalos de 1 minuto) e mantém um contador de requisições por janela. Cada requisição incrementa o contador da janela atual; se o contador excede o limite definido, as requisições restantes dentro daquela janela são bloqueadas até a próxima janela temporal começar.

A principal vantagem é a simplicidade de implementação (pode-se usar um contador com expiração pelo período da janela). No entanto, há uma desvantagem notória: picos em bordas de janela. Como os contadores são zerados no início de cada janela, um cliente pode efetuar até o limite no final de uma janela e imediatamente repetir o limite no início da janela seguinte, efetivamente dobrando o tráfego permitido em um curto intervalo. Por exemplo, com limite de 100 requisições/min, um usuário pode disparar 100 requisições nos segundos finais de um minuto e mais 100 nos primeiros segundos do minuto seguinte, conseguindo ~200 requisições em ~1 segundo. Essa natureza discreta torna o controle menos uniforme e pode causar bursts abruptos de carga.

**Janela Deslizante (Sliding Window)**
Para mitigar os bursts do método de janela fixa, utiliza-se a abordagem de janela móvel. Aqui, em vez de resetar contadores rigidamente a cada intervalo, considera-se um período contínuo "deslizante". Existem duas implementações comuns:

- **Sliding Log (Registro Deslizante)**: armazena-se um log temporal (timestamps) de cada requisição recente. A cada nova requisição, remove-se do log as timestamps fora da janela de tempo desejada (por exemplo, mais de 60 segundos atrás) e calcula-se o número de requisições dentro da janela atual móvel. Se esse número for menor que o limite, a nova requisição é permitida e seu timestamp é registrado; se já atingiu o máximo, a requisição é bloqueada. Essa técnica é precisa, pois contabiliza exatamente as ações no intervalo móvel, eliminando completamente o problema de burst nas bordas. Contudo, sua desvantagem é de performance e memória: em APIs de alto volume, manter e filtrar uma lista de timestamps por usuário pode ser custoso.
- **Sliding Window Counter (Contador Deslizante com Peso)**: é uma aproximação mais eficiente que combina o contador da janela atual com o da janela anterior para suavizar a transição. Por exemplo, suponha que a janela seja 1 minuto e o limite 60req/min. Se estamos 50% no meio da janela atual, podemos ponderar 50% das requisições da janela passada + as da atual para decidir se o limite foi alcançado. Em termos simples, calcula-se uma métrica como `total = req_atual + (proporção_da_janela_anterior * req_anterior)`. Se `total` exceder o limite, bloqueia-se. Dessa forma, evita-se um salto brusco no reset da janela - quanto mais perto do fim da janela, mais peso se atribui ao histórico recente. Embora não seja tão exato quanto o log completo, esse método reduz muito o overhead de armazenamento (mantém basicamente dois contadores) e elimina os picos instantâneos nas bordas, resultando em um controle mais uniforme do fluxo de requisições.

**Token Bucket (Balde de Fichas)**
É um dos algoritmos de rate limit mais difundidos, graças à sua simplicidade e flexibilidade. Imagine um balde que acumula tokens (fichas) a uma taxa constante, até um máximo de capacidade. Cada token representa permissão para uma requisição. Quando uma requisição chega, ela "retira" um token do balde:

- Se houver tokens disponíveis, a requisição é permitida e um token é consumido.
- Se o balde está vazio (sem tokens), a requisição deve ser rejeitada (ou em alternativa, pode aguardar até haver token, dependendo da política).
- O balde se enche no tempo ocioso - tokens são adicionados continuamente a uma taxa fixa (por exemplo, 5 tokens por segundo) até o limite de capacidade (que representa o burst máximo acumulável).

O token bucket permite absorver picos curtos de tráfego: um cliente pode acumular créditos durante a ociosidade e depois realizar várias requisições de uma vez até esvaziar o balde (até o tamanho do burst). Isso é útil para cenários em que desejamos tolerar rajadas esporádicas sem negar serviço (e.g., um usuário faz várias requisições rapidamente após um período de inatividade). Em média, porém, a taxa sustentada não excederá a reposição de tokens. As desvantagens potenciais incluem: (1) necessidade de manter um estado por cliente (o número de tokens), o que em sistemas com muitos usuários pode consumir memória proporcionalmente; e (2) não impõe espaçamento perfeitamente uniforme se o burst permitido for grande, ainda poderão ocorrer aglomerados de requisições (embora limitados pelo tamanho do balde).

**Leaky Bucket (Balde Furado)**
Esse algoritmo é análogo a um balde com um furo no fundo por onde a água (requisições) escoa a uma taxa fixa. Em termos de requisições:

- As requisições chegam e "entram" no balde (podemos imaginar enfileirar as solicitações).
- O processamento sai do balde a uma velocidade constante predefinida (por exemplo, 10 req/segundo), independentemente de quão rápido as requisições entram.
- Se as requisições chegam mais rápido do que a taxa de saída, o balde enche. Quando o balde atinge sua capacidade máxima, requisições adicionais transbordam (são descartadas).

O efeito do leaky bucket é suavizar picos: mesmo que um cliente faça muitas requisições de uma vez, o sistema libera elas de forma nivelada ao longo do tempo, prevenindo sobrecarga instantânea do backend. Em outras palavras, garante um fluxo de saída constante (limite fixo de throughput) - "suave como manteiga", conforme analogia em uma fonte. Uma vantagem é fornecer grande previsibilidade: o sistema processa requisições num ritmo estável, evitando rajadas. A contrapartida é que não tolera bursts do cliente além do balde: qualquer pico que exceda a capacidade imediata resulta em perdas de requisições (o balde furado simplesmente deixa transbordar requisições extras). Implementar literalmente um balde furado às vezes envolve uma fila de tarefas com um trabalhador liberando em velocidade fixa, ou um contador que decresce periodicamente. Uma implementação ingênua requer um processo de drip (gotejamento) para esvaziar contadores regularmente. Isso traz desafios: se o processo de drip falhar ou não der vazão, o mecanismo pode se desequilibrar e bloquear indevidamente requisições novas. Apesar disso, o conceito é poderoso e, com ajustes, bastante utilizado para garantir estabilidade do lado do servidor.

**GCRA (Generic Cell Rate Algorithm)**
O GCRA é uma variante aprimorada do leaky bucket que evita a necessidade de um gotejamento contínuo, sendo muito apropriado para implementação distribuída. Originado nas redes de telecomunicações (ATM), o GCRA é essencialmente um algoritmo de escalonamento de células que verifica conformidade de taxa de maneira matemática em vez de simular fisicamente tokens ou vazão. Em vez de decrementar um bucket ao longo do tempo, ele calcula o instante teórico em que a próxima requisição poderá ocorrer sem violar a taxa: mantém-se um TAT (theoretical arrival time), que é o horário em que uma próxima ação seria permitida dado o histórico. Quando uma nova requisição chega:

- Compara-se o horário atual com o TAT ajustado por um fator de tolerância (basicamente `TAT - (burst_interval)` onde `burst_interval` corresponde à capacidade de burst em tempo).
- Se o horário atual é posterior ou igual a esse limite (ou seja, a requisição está vindo "atrasada" o suficiente para estar dentro da taxa permitida), então ela é permitida. Nesse caso, recalcula-se um novo TAT adicionando o intervalo base da taxa (por exemplo, se a taxa é 5 req/s, adiciona 200ms ao TAT).
- Se o horário atual ainda está antes do próximo tempo permitido (a requisição chegou cedo demais), então a requisição é negada por estar fora da conformidade.

Em resumo, o GCRA impõe espaçamento mínimo entre eventos de forma eficiente, sem precisar manter contadores decrementando constantemente. Ele é conceitualmente equivalente ao leaky bucket e produz um resultado similar (taxa suave e bursts controlados), mas é implementado calculando tempos ao invés de remover tokens ou água gota a gota. Uma grande vantagem prática é em cenários distribuídos: pode-se manter apenas uma última marcação temporal e um "crédito" de tolerância, e usar operações atômicas para atualizar isso em um store central (como Redis) a cada requisição. De fato, bibliotecas populares de rate limit usam GCRA para facilitar a atomicidade no Redis. O GCRA também é conhecido como a versão "sem balde" do leaky bucket ("leaky bucket as a meter") ao invés de simular vazão, ele mede diretamente se uma ação cabe na taxa. A implementação requer atenção à sincronização de tempo: em ambientes distribuídos, é importante usar uma referência consistente de horário (por exemplo, o comando `TIME` do Redis ou relógio NTP sincronizado) para evitar deriva de relógio entre nós. Em resumo, o GCRA fornece a robustez do leaky bucket com menos complexidade operacional, sendo usado em sistemas como o Stripe (via biblioteca Throttled) e em comandos nativos de alguns bancos chave-valor modernos.

**Limitador de Concorrência**
Diferente dos algoritmos acima (que limitam taxa no tempo), o limitador de concorrência foca em quantas operações simultâneas podem ocorrer de uma vez. É uma forma de evitar sobrecarga instantânea limitando o paralelismo. Por exemplo, um serviço pode estipular que no máximo 50 requisições podem ser processadas concorrentemente; se a 51ª chegar enquanto 50 estão em andamento, ela será enfileirada ou rejeitada imediatamente. Técnicas simples implementam isso usando semáforos ou tokens de vaga: cada requisição em andamento ocupa um token, liberando-o ao terminar. Caso não haja token livre, a requisição nova não inicia até que um seja liberado. Essa abordagem garante controle sobre recursos como threads, conexões de BD ou throughput imediato, complementando o rate limiting temporal. Importante: limitadores de concorrência não substituem o controle de taxa, eles agem em conjunto. Por exemplo, num pico repentino, o limitador de concorrência previne centenas de processos simultâneos, mas se a carga sustentada ficar alta (várias requisições em fila constantemente), o rate limiter temporal deve reduzir a taxa média de chegada. Em resumo, concorrência máxima impõe um teto de trabalho paralelo, enquanto rate limit impõe um teto de trabalho por unidade de tempo. Ambas técnicas evitam sobrecarga, mas em formas diferentes, e podem ser combinadas para maior eficácia.

### 6. Tecnologias, Frameworks e Ferramentas

O ecossistema Go oferece bibliotecas consagradas de rate limiting, cada uma com prós e contras:

- **golang.org/x/time/rate**: Implementa o algoritmo de token bucket no pacote oficial x/time. É altamente confiável, thread-safe e flexível (permite esperar por tokens via context ou simplesmente consultar disponibilidade). Aceita configurar a taxa (como eventos/segundo) e o burst máximo. Por ser parte do projeto Go, é bem otimizada. Trade-off: funciona somente em memória local (não tem suporte nativo a distribuição) e utiliza floats internamente para cálculo de tokens, o que adiciona leve complexidade. Mas para um único processo, é excelente - inclusive a Go Stdlib e Go Cloud SDKs frequentemente a usam. Se seu caso requer apenas limitar chamadas dentro de um serviço individual, x/time/rate é indicado. Para usar com Redis, porém, seria necessário esforço manual de sincronização (p.ex. não trivial).
- **uber-go/ratelimit**: O pacote open-source da Uber fornece um limitador baseado em leaky bucket (balde furado) com uma API minimalista. A ideia principal é que cada chamada a `Take()` retorna quando a requisição pode prosseguir, dormindo o tempo necessário se estiver adiantada. Essa abordagem blocking é útil em contextos como limitar a taxa de operações de um loop ou de chamadas a um serviço externo, onde você prefere esperar ao invés de descartar. O foco desse lib é desempenho e simplicidade - por exemplo, ele recalcula a posição no bucket com base no tempo decorrido desde a última aquisição ao invés de usar ticks contínuos. Na documentação ele é descrito como tendo API simples e overhead mínimo, em contraste ao x/time/rate que cobre mais casos complexos. Trade-off: por ser bloqueante e não suportar contexto, pode não se encaixar direto em servidores HTTP onde desejamos não segurar a thread/goroutine muito tempo. Também é local apenas. Use-o se precisa de um throttler leve dentro de um serviço (ex: limitar o envio de logs ou chamadas a um cliente RPC).
- **go-redis/redis_rate**: Essa biblioteca integra com o cliente go-redis e implementa o algoritmo GCRA no Redis. Ela lida com toda a complexidade de scripts Lua e compatibilidade de versão do Redis, expondo métodos simples como `Allow()` para verificar permissões. Pontos fortes: resolve o problema distribuído de forma atomicamente segura (usando recursos do Redis 3.2+), e suporta especificar limite por segundo, minuto, hora facilmente. Internamente, segue uma abordagem robusta baseada no projeto `rwz/redis-gcra`, consagrado em outras linguagens. Trade-offs: adiciona a dependência do Redis (tanto no componente em si quanto no custo de manutenção de um Redis em infra) e implica que toda requisição precisa de chamada de rede. Além disso, se a aplicação já usa outro cliente Redis (por exemplo, um wrapper custom), pode precisar integrar. Porém, para muitos, esses são custos aceitáveis dada a confiabilidade de ter limites globais consistentes. Em benchmarks simples, a latência extra do Redis (geralmente <1ms LAN) é compensada pela garantia de proteção cluster-wide.
- **Outras bibliotecas**: Existe o antigo `juju/ratelimit` (token bucket em Go) e libs como Throttled (mencionada pela Stripe) que implementam GCRA e oferecem integração com stores (memória, Redis, Memcached). O Throttled foi bastante usado e testado em produção (Stripe, Heroku), embora hoje o `go-redis/redis_rate` pareça ter assumido essa função com mais atualizações. Também há middlewares prontos para frameworks web (por ex., alguns projetos no GitHub oferecem gin middleware rate limiters), mas usar um SDK próprio permite customizar conforme necessidades específicas de multi-tenancy.

Em termos de decisão: se o objetivo é não reinventar a roda, pode-se usar `x/time/rate` para limites locais rápidos e `redis_rate` para limites distribuídos - nosso SDK inclusive poderia encapsular essas libs para o usuário final. Se optar por implementação própria dos algoritmos (por aprendizado ou requisitos especiais), tenha certeza de considerar as sutilezas já discutidas (ex.: atômicos no Redis, monotonic clock, etc.). Em geral, aproveitar bibliotecas maduras reduz risco de bugs nos algoritmos de rate limiting, mas pode-se abrir mão de um pouco de flexibilidade ou ter que adaptar o que já está disponível.

### 7. Boas Práticas e Diretrizes Técnicas

Ao desenvolver e operar um sistema de rate limit multi-tenant, existem práticas recomendadas que melhoram a eficácia e evitam armadilhas comuns:

- **Definir Limites Apropriados e Documentá-los**: Escolha limites condizentes com a capacidade do sistema e o contrato com os clientes. Por exemplo, se usuários gratuitos devem ter 1.000 requisições/dia e pagos 10.000/dia, garanta que isso está alinhado à carga que sua infraestrutura suporta e às expectativas de uso. Documente claramente esses limites nas APIs públicas, para que desenvolvedores clientes possam programar retries ou saber quando reduzir a velocidade. A transparência evita frustrações.
- **Retornar Sinalização Adequada**: Utilize o código HTTP correto (429 Too Many Requests) para indicar bloqueio por limite. Inclua cabeçalhos indicando o estado do limite por exemplo, `X-RateLimit-Limit` (cota total), `X-RateLimit-Remaining` (restante na janela atual) e `X-RateLimit-Reset` (tempo de reset) como faz o GitHub. Ou adote já os cabeçalhos propostos no padrão (RateLimit-Limit, etc.) para futuro compliance. Fornecer também um cabeçalho `Retry-After` com segundos até poder tentar novamente melhora a cooperação do cliente. Se retornar um corpo JSON, uma mensagem amigável do tipo `"error": "Rate limit exceeded, retry after 30 seconds"` é útil.
- **Evitar Limites Ocultos ou Arbitrários**: Todos os limites impostos deveriam ser intencionais e conhecidos. Evite ter, por exemplo, um limitador de concorrência interno que rejeita silenciosamente sem o cliente entender o motivo. Se implementar limites adicionais, trate-os similarmente (código 429, etc.). Consistência é importante: se a política é "X req por minuto", certifique-se de que seu sistema não bloqueia antes desse limiar (a não ser por outros motivos como autenticação).
- **Tiering e Isolamento**: Como discutido, separe claramente as políticas por tier. Nunca aplique um limite pensado para free users também aos premium inadvertidamente. Uma boa prática é ter estruturas ou configurações explicitamente segmentadas por plano, para não misturar. Por exemplo, mantenha constantes ou valores configuráveis: `FreeTierLimit = 1000/day`, `PremiumTierLimit = 10000/day`. Isso evita confusão e permite ajuste independente. Além disso, se for implementar burst maior para premium (por ex, podem fazer rajadas mais intensas), deixe isso refletido tanto no token bucket (capacidade maior) quanto talvez em limites de concorrência (permitir mais conexões simultâneas a premium se fizer sentido). Esse isolamento garante a experiência diferenciada que justifica tiers - e evita que um plano interfira no outro.
- **Noisy Neighbor e Fairness**: Além dos limites por cliente, avalie a necessidade de um limite global para proteger a infraestrutura. Por exemplo, você pode ter 100 tenants cada um com 100 req/s permitidas (teoricamente 10k req/s totais). Se todos atingirem o topo simultaneamente, talvez seu sistema não aguente 10k/sec. Nesse caso, pode-se introduzir um limite global (por cluster ou serviço) e.g., aceitar no máximo 5k req/s somando todos. Esse limitador global atuaria como válvula de segurança (talvez retornando 503 Service Unavailable se ultrapassado, pois não é culpa de um cliente específico). Isso evita que mesmo todos seguindo seus limites individuais acabem saturando coletivamente o serviço. Tal mecanismo deve ser usado com cuidado para não anular os acordos com clientes, mas em ambientes multi-tenant onde a soma de picos pode exceder a capacidade, é prudente. Essa técnica relaciona-se ao conceito de controle de admissão global.
- **Monitoramento e Alertas**: Implemente métricas para acompanhar o funcionamento do rate limiting:
  - Conte o número de requisições bloqueadas por chave e total. Por exemplo, métrica Prometheus: `api_requests_blocked_total{tenant="X"}`.
  - Também meça o número de requisições atendidas. Assim, pode-se calcular a porcentagem de requisições bloqueadas por cliente - se um cliente está tendo, digamos, 30% de suas chamadas bloqueadas, talvez seja caso de analisar (pode ser um cliente que precisa de um plano maior ou está insatisfeito).
  - Monitore latência adicional: por ex, tempo gasto na chamada Redis para limitar, para garantir que não está introduzindo grande overhead.
  - Se usar filas (throttling), monitore o tamanho das filas e tempos de espera para detectar degradação.
  - Crie alertas: ex., se a taxa de 429s sobe repentinamente, pode indicar abuso ou um bug no lado do cliente. Também alerta internos se o Redis falhar ou taxa de erros de script Lua subir.
  - Registre logs de eventos de rate limit - p. ex., logue quando bloquear pela primeira vez um cliente em um período. Isso ajuda o suporte a identificar se um cliente foi bloqueado continuamente.
  - Ferramentas de APM/tracing também podem ser integradas: adicionar uma anotação no trace quando um request é atrasado ou bloqueado pode ajudar a debugar comportamentos em ambientes distribuídos.
- **Testes em Cenário de Carga**: Simular altas cargas e múltiplos tenants é crucial. Utilize ferramentas como hey, ab (ApacheBench) ou JMeter para enviar rajadas de requisições e verificar se o limitador responde conforme esperado. Teste casos limites:
  - Um único cliente excedendo seu limite: ele deve ser bloqueado mas outros clientes simultâneos não devem ser afetados (fairness).
  - Muitos clientes simultâneos no limite: o throughput total deve estabilizar na soma dos limites, e não quebrar o serviço.
  - Teste também períodos prolongados para ver se não há vazamentos de memória (especialmente se armazenando keys para cada cliente - veja se chaves expiradas estão sendo removidas).
  - Simule cenários de clock estranhos se possível (ex: se um servidor tem clock incorreto no caso de GCRA, ou viajar no tempo em teste).
  - Se possível, escreva testes unitários para lógica do algoritmo com tempos simulados (p. ex., insira N requisições com intervalo X e veja se contagem bate com esperado).
- **Atualização Dinâmica de Configuração**: Em ambientes de produção, pode ser útil ajustar limites sem redeploy. Considere armazenar as configurações de rate (especialmente as de tiers) em um local centralizado (um arquivo de config, ou banco, ou variável de ambiente recarregável) e implementar capacidade de hot reload. Assim, se você perceber que o tier gratuito precisa de um ajuste (ex.: aumentar de 100 a 120req/min), pode mudar e aplicar sem downtime. Mas cuidado: mudanças de limite afetam contratos - só aumente para beneficiar ou temporariamente, e reduções devem ser comunicadas com antecedência aos clientes se forem significativas.
- **Testes de Regressão e Cenários de Bordas**: Além de testes de carga, faça testes unitários para cenários pontuais:
  - Exatamente no limite: 100 requisições em 60s, a 101ª deve bloquear.
  - Limite zero (caso bizarro, mas e se você quiser suspender totalmente um cliente? O sistema lida com 0 req? Deve bloquear todas).
  - Mudança de relógio: se o servidor hora muda (daylight saving ou sync), o sistema continua consistente? (usar monotonic time da Go ajuda).
  - Vários nós simultâneos incrementando mesmo limite: teste com ambiente multi-thread no mesmo processo simulando (ou integração multi-processo) para ver se o Redis mantém atomicidade - muito provável que sim se bem feito, mas teste confirma.
- **Comunicação com o Cliente**: Fora do escopo técnico direto, mas relevante: oriente consumidores da API a implementar exponencial backoff ao receber 429. Clientes bem comportados, ao serem limitados, devem esperar um pouquinho mais a cada tentativa. Fornecer o `Retry-After` ajuda nesse backoff calculado. Se há um portal ou dashboard para usuários, mostrar consumo da API e limites restantes é uma ótima prática (por ex., o painel do GitHub mostra quantas requisições da API você já fez naquele hora).

Resumindo, adotar essas boas práticas garante que o rate limiting cumpra seu papel (proteger e isolar) sem pegar ninguém de surpresa ou introduzir novos problemas. A implementação técnica é metade do caminho; a outra metade é monitorar, ajustar e comunicar adequadamente.

### 8. Métricas e Critérios de Avaliação

Implementar o rate limiting é só o primeiro passo; é fundamental medir sua eficácia e impacto. Algumas métricas úteis a acompanhar incluem:

- **Requisições Totais vs. Bloqueadas**: A métrica básica é quantas requisições foram recebidas e quantas foram limitadas (bloqueadas). Idealmente expresse isso em porcentagem: % de requisições bloqueadas. Se este número for muito alto para um determinado cliente ou geral, indica ou uso abusivo (que está sendo corretamente restringido) ou que talvez o limite esteja aquém do necessário para uso legítimo (por ex., se 30% das requisições de clientes pagos são bloqueadas, talvez o limite premium esteja baixo demais para a demanda típica).
- **Distribuição de Consumo por Cliente**: Avaliar como diferentes tenants usam suas cotas. Por exemplo, calcular a média e o desvio padrão do uso de requisições por janela entre os clientes. Se poucos clientes estão sempre no limite e a maioria bem abaixo, isso pode estar ok. Mas se muitos estão no teto, talvez seja necessário rever limites ou reforçar infraestrutura (depende da estratégia de produto às vezes induzir upgrade de plano é desejado). Ferramentas de monitoramento multi-tenant ou logs por chave podem ajudar aqui.
- **Taxa de 429s ao longo do tempo**: Visualizar em um dashboard a taxa de respostas 429 por minuto/hora. Deve correlacionar com eventos de pico ou comportamentos específicos. Um aumento súbito de 429s pode sinalizar um ataque ou um bug em cliente (ex: loop infinito tentando bater API e sendo bloqueado). Essa métrica ajuda a identificar comportamentos anômalos.
- **Throughput e Latência do Sistema**: Uma vez habilitado o rate limiting, monitore se o throughput do sistema se manteve dentro da expectativa e se a latência de processamento das requisições permitidas não degradou. Idealmente, sob cenários de abuso, o throughput útil se estabiliza próximo do limite configurado ao invés de colapsar isso provará que o limiter está efetivamente protegendo o serviço. Métricas de latência P95/P99 também devem ficar estáveis (exceto possivelmente requisições bloqueadas que terminam mais rápido com 429).
- **Utilização de Redis (se aplicável)**: Se usar Redis, monitore o QPS (queries per second) no Redis por operação de rate limiting, e uso de CPU/memória desse nó. Essa visibilidade garante que o Redis não está saturado. Por exemplo, se cada request gera 1 operação e você tem 5kreq/s, terá 5k ops/s no Redis o que é considerável mas ainda factível para um Redis moderno. Mas se houver scripts muito pesados ou vários incrementos, isso pode subir. Utilize monitoramento Redis (INFO command, etc) para ver se precisa escalá-lo.
- **Métricas de Espera/Queue (se throttling)**: Caso tenha optado por enfileirar requisições excedentes ao invés de rejeitar, meça o tamanho médio e máximo das filas de espera e o tempo médio de espera. Por ex, "quantas requisições estão aguardando atendimento agora". Isso indica o nível de degradação sob carga uma fila crescendo muito sugere que o sistema está constantemente sobrecarregado. Um tamanho fixo de fila (ex: usar channel com buffer fixo) também implica que requests além daquele buffer serão descartadas ou sofrerão erros, então monitore `dropped due to queue overflow` se for o caso.
- **Métricas de Conformidade de SLA**: Se existem SLAs de disponibilidade/performance ligados a tiers (ex: premium deve ter 99.9% requests atendidas, free best effort), as métricas acima alimentam isso. Por exemplo, você pode calcular a disponibilidade percebida por um cliente (requisições atendidas / requisições totais do cliente). Se premium estiver tendo porcentagem de bloqueio muito maior que zero (exceto por abuso claro), talvez seu tier não esteja cumprindo o prometido implicitamente.
- **Custos e Utilização**: Em plataformas cloud, cada requisição consome recursos (CPU, memória, etc) e potencialmente custo. Ao limitar, você espera reduzir uso excessivo. Monitore se houve impacto em métricas de custo e.g., redução de CPU por não processar cargas indevidas. Claro que isso depende do modelo de negócio (alguns oferecem extra throughput pago). Mas num multi-tenant onde um preço fixo dá direito a X, limitar pode evitar custo de infraestrutura de outliers. Logo, mensurar CPU load, throughput vs. sem limiter nos tests A/B ajuda a provar ROI do limiter.
- **Métricas de Experiência do Usuário**: Indiretamente, acompanhe métricas como número de erros relatados, satisfação, etc. Se o rate limiting estiver muito restritivo, clientes podem reclamar ou abandonar. Se for bem calibrado, deve proteger o serviço sem gerar muitos tickets de suporte. Por vezes, medir quantos usuários subiram de plano (upgrade) devido a atingirem limite também é interessante do ponto de vista de negócio.
- **Cross-metrics**: Combine dados de logins ou uso funcional com rate limit. Ex: se sempre que um certo endpoint intensivo é chamado ele precede um estouro de limite, talvez precise otimizar aquele endpoint ou dar um limite separado para ele. Ou se um tenant específico tem repetidos bloqueios, equipe de sucesso do cliente pode contatá-lo para entender se precisa de um plano maior.

Em suma, as métricas de rate limiting vão além de apenas contagens - elas demonstram se o sistema está efetivamente protegendo (ao limitar abusos) e servindo de forma justa (sem prejudicar indevidamente bons usuários). Essas medições também fornecem insights para ajustes: talvez um limite está muito folgado (nenhum usuário chega nem perto, poderia reduzir e economizar recurso) ou muito apertado (todos batem no teto, talvez aumentá-lo ou subdividir por funcionalidades). O acompanhamento contínuo permite evoluir as políticas de controle conforme o uso real do sistema.

### 9. Casos de Uso e Aplicações Reais

Para ilustrar conceitos de rate limiting multi-tenant em prática, vejamos exemplos de plataformas conhecidas:

- **GitHub API**: O GitHub impõe limites tanto para usuários autenticados quanto não autenticados. Historicamente, a API REST v3 permite 5000 requisições por hora para chamadas autenticadas por token (e apenas 60/hora para chamadas sem autenticação). Esse é um exemplo de janela fixa (1 hora) por usuário/token. Ao atingir 5000, qualquer chamada adicional retorna 403 ou 429 até a hora completar e os contadores resetarem. Eles informam os cabeçalhos `X-RateLimit-Limit`, `X-RateLimit-Remaining` e `X-RateLimit-Reset` em cada resposta, para o cliente saber sua situação. Como mencionado, um problema desse modelo é que um token pode consumir todas as 5000 de uma vez e só depois disso será bloqueado, causando um burst potencial no servidor. Brandur (Stripe) demonstrou exatamente isso: ele consumiu 5000 requisições rapidamente e então ficou bloqueado 51 minutos até o reset. Para mitigar abusos extremos, o GitHub implementou uma camada extra: há indícios de um limite mais curto para bursts - possivelmente um token bucket interno que não é explicitamente documentado. Isso impede, por exemplo, que um cliente faça 5000 requisições em um único minuto e sobrecarregue o sistema, mesmo que a política horária permita. O GitHub assim exemplifica a combinação de estratégias: uma cota longa (diária/horária) e restrições de curto prazo para suavizar. Além disso, GitHub oferece diferentes limites para aplicações integradas via OAuth (que podem ter cotas separadas) e GraphQL API (que usa um sistema de pontos por consulta). Eles também têm tiers implícitos - usuários enterprise ou tokens de GitHub Apps podem ter limites expandidos. O case do GitHub mostra a necessidade de adaptar e comunicar (a doc oficial detalha os limites e recomenda tratar código 403/429 com backoff).
- **Stripe API**: A Stripe, provedora de pagamentos, também lida com diferentes tenants (cada desenvolvedor da API Stripe é um cliente). Segundo um artigo do Brandur (que foi engenheiro na Stripe), eles implementaram um sofisticado rate limiting baseado em GCRA no serviço deles. O Stripe precisava de algo robusto porque múltiplos produtos (API de pagamentos, API de connect, etc.) compartilham infraestrutura. Eles optaram pelo GCRA para ter suavidade e usaram a biblioteca Throttled (open-source) para implementação em Go. O fato de mencionarem que está "rodando em produção no Stripe e em breve na Heroku" indica confiança no método. A Stripe não publica claramente suas cifras de limite (até por segurança), mas é sabido que existem restrições - por exemplo, limites de requisição por segundo nas APIs e possivelmente limites mensais por conta dependendo do contrato. Um interessante ponto é que, por lidarem com dinheiro, a estabilidade do serviço é crítica - então eles priorizam evitar cascatas de falha isolando abusos. O uso de GCRA no Stripe mostra a preferência por não permitir grandes bursts que poderiam afetar operações financeiras. Também é notável o foco em distribuído clientes da Stripe podem ter múltiplos servidores mandando requisições concorrentes, então o controle global via Redis (ou internal store) é vital. Em suma, o Stripe exemplifica um caso de multi-tenant (cada integrador é um tenant) com tiers possivelmente implícitos (talvez contas maiores tenham limites negociados) e algoritmo avançado para fairness.
- **APIs de Cloud (AWS, Google Cloud)**: Os provedores cloud geralmente têm quotas e throttling para cada conta (tenant). Por exemplo, o AWS Lambda impõe um limite simultâneo de X execuções para usuários básicos, e mais para enterprise e aplica reservas para garantir que um usuário não consuma tudo de um pool compartilhado. No contexto de APIs web, o Amazon API Gateway permite definir planos (usage plans) com rate limit e burst por API key. Esses gateways conseguem isolar tenants facilmente por chave, e oferecem dashbords de uso. Um blog da AWS cita: "Multitenant REST APIs em escala usando API Gateway", detalhando criar chaves separadas por tier e associar políticas de throttling (por ex., Free=10req/s, Basic=50req/s). Isso mostra um caso prático de tiering: a infraestrutura trata cada tier de forma diferenciada, e também protege globalmente. Em clouds, muitas vezes o enfoque é mais em quotas diárias/mensais (para faturamento) e throttle global para estabilidade.
- **APIs públicas diversas**: É comum ver planos gratuitos vs pagos. O Twitter, por exemplo, na API antiga tinha limites por 15 minutos (janela fixa) ex: 450 tweets de busca/15min autenticado, 150/15min não autenticado, e para cada endpoint família havia limites separados. O GitLab oferece 600req/min por token de API. O Slack aplica limites cerca de 1 req/s por token em média, com bursts limitados (documentam taxa de 20req/min de slack API WebClient, por exemplo). Esses casos reforçam:
  - Distinção de contexto: muitas APIs grandes diferenciam limites por método/endpoint (p. ex., ler dados pode ter um limite, escrever outro).
  - Tiers bem definidos: geralmente gratuito vs pago. Alguns chegam a oferecer "upgrade de limite via pagamento" como produto.
  - Uso de códigos 429 e mensagens: todas provêm um aviso quando excede. O GitHub retorna um corpo JSON com mensagem "You have exceeded your rate limit." e informa quando poderá tentar de novo via Unix timestamp no header.

Esses casos e referências mostram que controlar taxa por cliente é uma prática estabelecida em praticamente todos os grandes serviços web. Cada um ajusta as técnicas às suas necessidades: GitHub focou em simplicidade inicialmente (janela fixa) e complementou para bursts; Stripe investiu em algoritmo mais avançado desde cedo; Cloud providers entregam flexibilização via planos configuráveis; outros escolhem janelas curtas vs longas conforme convém. O denominador comum é tratar clientes diferentes de forma isolada e proteger a estabilidade do sistema como um todo exatamente os objetivos que definimos no início.

### 10. Riscos, Desafios e Limitações

Mesmo com um bom design, há algumas armadilhas clássicas em sistemas de rate limit:

- **Bursts inesperados em limites mal configurados**: Se usar janela fixa, já citamos o risco de bursts duplos. Mesmo com token bucket, um bucket muito grande pode permitir um spike que sobrecarrega o sistema. Por exemplo, se você dá 1000 de burst acreditando ser inofensivo, um cliente inativo pode juntar 1000 tokens e despejar todos de uma vez - avalie se seu backend aguenta 1000 ops instantaneamente. Configure bursts conscientemente ou limite o tamanho do bucket.
- **Contagem duplicada ou perdida em distribuído**: Se implementar seu próprio algoritmo distribuído sem Lua/atomic, cuidado com race conditions. Ex: dois nós fazem GET do contador quase simultâneo e ambos veem valor X e incrementam para X+1 resultando efetivamente em duas requisições permitidas a mais que o limite. O uso de incrementos atômicos ou scripts é fundamental para evitar essa condição de lost update. Além disso, atenção às bordas de expiração de chave no Redis: um padrão comum para janela fixa é usar INCR e se o retorno for 1 (era nova janela) então EXPIRE key window. Se ocorrerem múltiplos INCR paralelos bem no boundary, pode acontecer de configurar TTL múltiplas vezes ou não configurar. Scripts Lua que combinam INCR+EXPIRE de forma idempotente resolvem isso.
- **Uso de tempo não sincronizado**: Em algoritmos como GCRA, se cada nó usar seu próprio clock, divergências de milissegundos podem causar pequenas injustiças (um nó pode permitir uma requisição que outro teria negado, se o clock estiver defasado). Em casos extremos de drift grande, pode ocorrer false positives (bloquear sem motivo ou deixar passar demais). Por isso, se possível, baseie em um tempo central (p.ex. Redis TIME comando retorna hora única), ou ao menos sincronize NTP nos servidores. Em Go, preferir `time.Now()` (monotonic) ao invés de `time.Now().Unix()` para intervalos curtos, pois o monotonic clock não é afetado por ajustes de sistema.
- **Memory leak de chaves/tokens**: Se você tem milhões de usuários e mantém um limiter em memória para cada um, isso pode consumir muita RAM. Use estruturas com eviction: por ex, um LRU cache que descarta limiters não usados recentemente. No Redis, use TTL nas chaves de limite se um usuário parar de fazer requisições, eventualmente a chave some, liberando espaço. Sem isso, você pode acabar com um Redis inchado contendo chaves antigas de usuários que nem utilizam mais o serviço. Monitorar a quantidade de chaves é importante.
- **Interferência com Retries**: Às vezes clientes implementam retries automáticos quando recebem certos erros. Se não souberem que 429 significa slow down, podem inadvertidamente piorar a situação. Imagine um cliente que ao receber 429 imediatamente tenta de novo várias vezes podendo gerar um storm. Eduque clientes a não fazerem isso, ou implemente pequenos delays antes de responder 429 (não usual, mas Cloudflare por exemplo faz token bucket que de fato atrasa um pouquinho as requisições em vez de mandar tudo 429, para tentar acomodar). Essa nuance é mais de cliente, mas impacta o sistema.
- **Limitar componentes errados**: Garanta que o rate limiter está posicionado no local certo da arquitetura. Se colocado muito internamente (por ex, apenas em um serviço de backend, não no gateway), talvez ataques diretamente ao gateway ou a outro serviço passem sem controle. Por outro lado, se colocar no gateway mas ignorar que certos caminhos ficam fora (ex: upload de arquivos não passa pelo mesmo pipeline), pode ter brechas. Faça uma análise de onde um atacante ou um usuário intensivo poderia gerar carga e cubra esses pontos.
- **Rebaixamento do SLA sem perceber**: Um risco é definir limites arbitrariamente e afetar negativamente usuários legítimos. Por exemplo, se você tem um endpoint que normalmente requer 100 chamadas para concluir uma operação útil (talvez paginação, etc.), e coloca um limite de 50 req/min, estará forçando o usuário a demorar 2 minutos para conseguir completar a operação típica. Isso pode ser frustrante. Avalie padrões de uso comum antes de cravar limites. Uma boa prática é analisar logs de tráfego antes de ter rate limiting para descobrir quantas requisições típicas os top 95% dos usuários fazem, e definir limites um pouco acima disso para não impactar a maioria, focando apenas nos outliers.
- **Sobrecarga do próprio Rate Limiter**: Em cenários extremos, o rate limiting em si pode virar gargalo. Ex: se você usar um algoritmo de sliding log e milhões de usuários, a manipulação de listas enormes de timestamps pode comer CPU. Ou um Redis subdimensionado pode ficar CPU-bound processando incrementos. Assim, desenhe o limitador para ser leve prefira algoritmos mais simples quando possível (ex: GCRA é O(1) por operação, enquanto sliding log é O(n) com n= reqs na janela). E dimensione a infraestrutura de suporte (um cluster Redis dedicado para isso, talvez replicado mas cuidado com replicação pois cada op de rate limit deve ir a todos nós se não usar replicate_commands do Redis). Ferramentas como Pipeline (enviar múltiplos comandos juntos) ou até bateladas de verificações podem ajudar se você precisa checar muitos limites diferentes por request.
- **Atualizações de configuração e sincronização**: Se você mudar um limite (digamos aumentar premium de 100→200req/min) e tem muitos nós, todos devem estar cientes. Se for código, terá deploy. Se for config carregada em runtime, assegure-se que todos recarreguem (talvez um broadcast ou fetch periódico). Enquanto há dessintonia, uns nós poderiam aplicar antigo e outros novo - não é grave (pior que acontece é bloquear um pouco a mais até propagar), mas saiba dessa possibilidade.

Enfim, estar atento a essas armadilhas ajuda a evitar bugs ou comportamentos inesperados ao lançar seu SDK de rate limiting. Testes abrangentes e monitoração proativa pegam muitos desses pontos antes que afetem usuários finais.

### 11. Considerações de Segurança, Confiabilidade e Governança

**Confiabilidade (Failures Gracefully)**
Tenha uma estratégia para falhas do componente de rate limit. Por exemplo, se o Redis estiver indisponível, o que faz? Há duas filosofias: fail-open (permite todas requisições para não interromper serviço, mas arrisca sobrecarga) ou fail-closed (bloqueia tudo, protegendo backend mas negando serviço inclusive a bons clientes). Muitas implementações preferem fail-open é melhor servir sem limites temporariamente do que derrubar o sistema ou retornar erro generalizado, especialmente se a janela de falha for curta. O SDK poderia retornar `allowed=true` em caso de erro de backend, possivelmente logando um erro. Também, use timeouts curtos nas chamadas ao Redis para não atrasar requests demais se ele estiver lento. Outra possibilidade: ter um circuit breaker - se detectar que o Redis está instável, automaticamente passar a permitir tráfego (e alertar a equipe para arrumar o Redis, claro).

**Segurança (Proteção contra Exploração)**
Atacantes podem tentar explorar o próprio mecanismo de rate limit, por exemplo:

- Enviar requisições com identificadores de API key aleatórios para preencher seu banco de dados/Redis com milhões de chaves (tentativa de DoS indireto consumindo memória). Para mitigar, só crie estado de rate limit após verificar que a API key é válida/autenticada. Ou use eviction no Redis (ex.: definir um TTL máximo razoável para chaves inativas).
- Outra tática: usar um pool de IPs para escapar de limites por IP - aqui a combinação de limites por API key E por IP ajuda, como já dito. Mantenha também limites no próprio firewall ou CDN para casos extremos (Cloudflare, etc, podem bloquear IPs maliciosos antes de chegar no seu serviço).
- Certifique-se que o rate limiter não possa ser bypassado por alguma rota alternativa no seu sistema (ex: se você aplica limitador no serviço A, mas o cliente pode sobrecarregar o sistema via serviço B que eventualmente chama A internamente sem check se aplicável, coloque limites também nas chamadas internas ou no B).

**Governança (Privacidade)**
Considerações de GDPR/Privacidade: Um ponto sutil, mas: armazenar identificadores de usuários (como API keys ou IPs) e contadores configura um tipo de dado. Em jurisdições com leis de privacidade, talvez seja necessário expurgar dados de usuários que cancelam o serviço (o que incluiria suas chaves no Redis) ou anonimizar logs. É algo a se atentar em políticas internas - o rate limit em si não é foco da lei, mas os dados derivados não devem escapar das práticas de retenção. Oferecer um meio de limpar os dados de um tenant (por ex., remover suas keys do limiter quando ele sai) pode ser relevante no futuro compliance.

**Segurança (Integração com WAF)**
Combinação com Políticas de Segurança: Rate limiting está se misturando cada vez mais com mitigação de ataques (DDoS, brute-force). Espera-se ver mais ferramentas unificando esses controles por exemplo, um WAF (firewall de aplicação) pode trazer não só regras ras de bloqueio por padrão de ataque, mas também algoritmos de rate limit adaptativos para IPs suspeitos. Ou seja, a linha entre security e fair usage se mescla. Nosso SDK poderia futuramente integrar com sistemas de detecção de intrusão para, digamos, aplicar limites muito mais baixos temporariamente a IPs sob suspeita de ataque, independentemente do tier.

### 12. Tendências e Evolução Futura

O campo de rate limiting continua evoluindo, especialmente conforme crescem demandas de escala e complexidade de ambientes multi-tenant. Algumas tendências e aspectos emergentes:

- **Padronização de Comunicações de Rate Limit**: Como citado, está em andamento um padrão IETF para cabeçalhos de rate limit (`RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset`). Espera-se adoção crescente, tornando mais fácil para clientes e ferramentas entenderem e reagirem a limites de forma uniforme (similar a como códigos HTTP padronizados permitem comportamento consistente). Nosso SDK no futuro poderia adotar automaticamente esses cabeçalhos ou formatos de resposta para estar em linha com a especificação.
- **Rate Limiting Dinâmico/Adaptativo**: Hoje, os limites geralmente são estáticos (configurados pelo operador). No futuro, poderemos ver sistemas que ajustam automaticamente as quotas conforme condições. Por exemplo, durante horários de baixa utilização global, o sistema poderia temporariamente elevar limites para todos (dando um "bônus" de throughput) e reduzi-los quando os recursos estiverem sob pressão. Isso já é discutido em contextos de cluster Kubernetes (tornar limites dependentes de uso de CPU). Algoritmos adaptativos poderiam também aprender padrões de um cliente e alocar dinamicamente um pouco mais se ele nunca abusa, e restringir mais cedo se detecta comportamento errático. Tudo isso, porém, aumenta a complexidade e potencial imprevisibilidade é uma linha tênue entre ser adaptável e confundir os usuários com limites flutuantes.
- **Integração com Machine Learning e Detecção de Anomalias**: Relacionado ao ponto acima, futuras implementações podem incorporar ML para detectar anomalies no tráfego em tempo real e aplicar rate limiting polimórfico. Por exemplo, se um cliente de repente dobra a taxa fora do seu perfil usual, um modelo ML poderia sinalizar e temporariamente reduzir seu limite para mitigar possível abuso, antes mesmo de atingir o limite fixo tradicional. Ou distinguir entre tráfego humano normal e rajadas automatizadas e aplicar políticas diferentes.
- **Limites granulares e politicas personalizadas**: À medida que plataformas crescem, oferecer controle de rate limit customizado por cliente pode virar um diferencial. Imagine permitir que um cliente enterprise defina ele próprio sub-limites para suas integrações, via nosso SDK. Isso requer expor configurações e talvez APIs de gerenciamento de limites. Estamos indo além de um tamanho serve todos - cada tenant poderia ter políticas próprias (dentro de um máximo permitido, claro).
- **Melhorias em Backends de Armazenamento**: O uso de Redis já é consolidado, mas novas tecnologias estão surgindo. Por exemplo, alguns bancos NoSQL oferecem counters distribuídos de alta performance nativamente. O Redis, por sua vez, continua aprimorando a comando `CL.THROTTLE` no Redis (inspirado no algoritmo de leaky bucket/GCRA) facilita implementar limiters no lado do servidor. Há também o RedisBloom com comandos `cf.reserve` que podem ser usados em gating, embora não especificamente para rate. Além disso, surgem caches distribuídos ultrarrápidos, e até soluções de rate limit in-memory replicadas (usar CRDTs para counters, por exemplo). Tudo isso pode, no futuro, reduzir a latência e overhead de manter limites globais.
- **Serverless e Multicloud**: Em arquiteturas serverless, onde não há servidor fixo para implementar logicamente o limiter, a tendência é usar camadas de API Gateway ou Functions pre/post hooks que aplicam limites. Ferramentas como Cloudflare Workers permitem escrever limiters em edge locations geograficamente distribuídas. Isso traz o conceito de rate limiting no edge, próximo do cliente, reduzindo carga no core. A contrapartida é sincronizar limites entre múltiplos edges - alguns usam soluções como replicação global ou redução da janela para garantir que mesmo se cada edge aplica local, no agregado se aproxima do limite pretendido.

(conteúdo contextual adicional)
Em sistemas distribuídos, há pesquisas em adaptive rate limiting, onde o sistema detecta automaticamente quando precisa apertar ou afrouxar limites conforme a saúde geral.

### 13. Impactos e Relações com o Ecossistema

(conteúdo contextual adicional)
Vale mencionar que em arquiteturas modernas, às vezes delega-se rate limiting a camadas como Service Mesh ou Ingress Controller. Por exemplo, o Envoy Proxy oferece um filtro de rate limit que se comunica com um serviço gRPC central de quotas. Istio e Linkerd podem implementar políticas de rate limit no mesh. Se a sua infraestrutura inclui essas peças, você poderia mover a responsabilidade para lá ao invés de em cada serviço (ou usar ambas para diferentes propósitos). Contudo, nosso foco aqui é um SDK em Go dentro do serviço. Apenas considere que as tecnologias de orquestração (Kubernetes + Istio etc.) têm recursos para isso, que às vezes simplificam do ponto de vista aplicativo. A escolha por um SDK próprio costuma vir da necessidade de customização avançada (tiers, lógicas específicas de tenant) que soluções genéricas nem sempre atendem perfeitamente.

### 14. Decisões e Oportunidades Técnicas (ADRs Candidatos)

Ao implementar rate limiting, diversas decisões impactam o equilíbrio entre precisão, performance e complexidade. Abaixo discutimos alguns trade-offs importantes:

- **Precisão vs Simplicidade (Fixed Window vs Sliding Window)**: A estratégia de janela fixa brilha pela simplicidade, usando operações atômicas simples (ex: INCR no Redis com TTL igual à janela). Porém, como vimos, ela pode permitir rajadas problemáticas nas bordas da janela. Janelas deslizantes evitam esses picos e fornecem controle mais justo e uniforme, mas exigem computação extra seja mantendo logs de timestamps (custoso em memória e CPU em altos volumes) ou calculando médias ponderadas entre janelas (exigindo lógica adicional e coordenação). O trade-off aqui é entre uma implementação trivial (que pode ser "boa o bastante" em muitos cenários) e uma implementação mais refinada que evita cenários adversos de burst. Muitas APIs públicas começaram com fixed windows por facilidade e eventualmente evoluíram para sliding windows para melhorar a experiência do cliente. Por exemplo, o GitHub API originalmente usa janela fixa de 1 hora (5000 requisições/hora) e sofreu do problema de resets abruptos; suspeita-se que adicionaram depois um limite secundário de curto prazo para evitar saturação instantânea a cada reset. Assim, se a carga do seu sistema apresenta picos precisamente nas trocas de janela ou se clientes maliciosos explorariam isso, vale adotar uma janela deslizante ou token bucket.
- **Permitir Bursts vs Suavizar Tráfego (Token Bucket vs Leaky Bucket/GCRA)**: A escolha entre Token Bucket e Leaky Bucket reflete uma decisão de política de burst. Com token bucket, valorizamos permitir bursts esporádicos - a experiência do usuário tende a ser melhor, pois ele pode fazer um conjunto de requisições rápidas após inatividade (até o limite do bucket) sem ser bloqueado. Em compensação, o servidor pode enfrentar pequenas explosões de carga, que devem estar dentro do que consegue suportar. Já o leaky bucket e algoritmos equivalentes (GCRA) priorizam estabilidade do lado servidor: eles efetivamente espaçam as requisições, alisando picos. O trade-off está explicitado em uma comparação sucinta: Token Bucket: "domínio dos bursts" (permite picos) mas requer ajuste fino da taxa e tamanho do bucket; Leaky Bucket: "saída suave" (nenhum burst significativo) mas não "ama" bursts estes serão descartados. Em outras palavras, Token Bucket é cliente-friendly, Leaky/GCRA é server-friendly em termos de carga constante. A decisão deve considerar a natureza da aplicação: em APIs onde pequenas explosões de tráfego são aceitáveis e parte do uso normal (ex: chamadas em lote esporádicas), token bucket é indicado. Se for crucial evitar mesmo curtos sobrecarregos (ex: proteger um banco de dados sensível), leaky/GCRA podem ser mais apropriados. Vale notar que o GCRA, sendo equivalente ao leaky bucket, alcança suavidade similar porém é mais fácil de implementar corretamente em um sistema distribuído (devido à abordagem baseada em tempo).
- **Rejeitar vs Enfileirar (Limitar vs Throttle)**: Ao atingir o limite, deve-se bloquear imediatamente as requisições extras, ou apenas retardá-las? O rate limiting estrito rejeita imediatamente com erro (HTTP 429) após o limite, fornecendo um corte claro. Já um throttling adaptativo poderia, por exemplo, enfileirar algumas requisições ou inserir pequenas esperas antes de atender, ao invés de recusar sumariamente. Rejeitar é simples e alivia totalmente a carga extra (as requisições excedentes nem são processadas). Em contrapartida, causa uma experiência "dura" ao cliente, que recebe erros. Enfileirar ou atrasar melhora a experiência (tenta ainda servir todas as requisições sem erro, apenas mais lentamente), mas tem custos: requer buffer de requisições pendentes (consumindo memória) e pode elevar latências e até causar timeouts. Em sistemas multi-tenant, a escolha se inclina a depender do caso de uso: para APIs públicas com contrato de uso, costuma-se rejeitar com 429 isso força o cliente a adaptar seu comportamento e não pune outros usuários nem congestiona servidores. Já internamente, em integrações assíncronas ou filas de trabalho, um leve enfileiramento pode ser aceitável. Nosso SDK foca em rate limiting (rejeitar), mas vale mencionar que frameworks de throttling poderiam ser uma camada adicional caso se deseje garantir throughput sob carga ao custo de latência.
- **Local vs Distribuído**: Conforme discutido, usar um backend distribuído (Redis) vs memória local é um dos trade-offs centrais:
  - **Local**: latência ínfima e sem dependências externas - ideal para performance máxima. Entretanto, não consegue, sozinho, uma visibilidade global numa arquitetura multi-nó. Aplica-se quando não se necessita de total rigor por cliente, ou quando cada cliente interage majoritariamente com uma única instância. Também é suscetível a perda de estado ao reiniciar instâncias (embora, para rate limiting de curto prazo, isso não seja catastrófico - resetar contadores ao reiniciar geralmente é ok).
  - **Redis**: garante consistência em todo o cluster e persiste temporariamente os contadores, sobrevivendo a restarts de instâncias de aplicação. Por outro lado, cada requisição impõe um hit de rede e operação no Redis. Em cargas moderadas (p.ex. até alguns milhares de req/s), um cluster Redis robusto consegue lidar tranquilamente com essas operações; em escala gigantesca, esse pode virar o gargalo, exigindo particionamento ou otimizações. A robustez do Redis é crucial: implementar scripts Lua atômicos evita condições de corrida e garante exatidão mesmo sob clientes concorrentes. Algumas plataformas (como a própria Redis através de extensões ou o DragonflyDB) já oferecem comandos dedicados de rate limit usando GCRA, otimizados internamente, evidência de que essa abordagem distribuída é prática comum.
  - Em resumo, a decisão local vs distribuído é uma troca entre velocidade e precisão global. Muitos projetos adotam um híbrido: começam com limitadores locais (mais simples) e, conforme a necessidade de controle global cresce, migram para um Redis ou similar. Nosso SDK contempla ambos para maximizar flexibilidade.
- **Integração com HTTP e UX do Cliente**: Uma decisão importante é como informar e tratar o cliente quando limites são atingidos. O padrão é retornar HTTP 429 com talvez um cabeçalho `Retry-After`. Alguns provedores adicionam cabeçalhos como `X-RateLimit-Limit`, `X-RateLimit-Remaining` e `X-RateLimit-Reset` nas respostas, para permitir que os usuários monitorem seu consumo. Existe um esforço de padronização IETF para definir cabeçalhos RateLimit-* padronizados (Limit, Remaining, Reset), o que indica uma tendência futura de uniformizar essa comunicação. Decidir implementá-los agora seria um bônus de usabilidade. Entretanto, adicionar muitos cabeçalhos a cada resposta pode aumentar overhead (mínimo, mas existe) e nem sempre é trivial em frameworks mas em Go puro ou Gin é bem possível configurar. Em qualquer caso, documentar os limites e providenciar mensagens claras é essencial para uma boa DX (developer experience). Boas práticas incluem também retornar um corpo JSON explicando o erro quando possível, e até endpoints para o cliente consultar sua cota restante. Essas melhorias vão além do core técnico, mas fazem parte do design completo do sistema de rate limit.
- **Dimensões de Limite**: Como discutido, um design multitenant robusto pode envolver múltiplos critérios de limitação simultânea (por usuário, por IP, por região, etc). Cada critério extra adiciona custo (precisa manter contadores separados e checar todos). O trade-off aqui é cobertura vs desempenho. Por exemplo, se sua API é autenticada por chave sempre, talvez controle por chave seja suficiente e limitar por IP seja desnecessário (exceto para mitigar DDoS). Por outro lado, se há preocupação de um usuário distribuir suas chamadas entre muitos IPs (para burlar limites), pode ser válido implementar um limite secundário por IP. Um caso comum: limitar IP anônimos a, digamos, 60 req/min, mas se fornecer uma API key, permitir mais - combinando autenticação e IP. Na arquitetura do SDK, isso poderia ser feito em cascata: primeiro um middleware de IP (geral, sem considerar tenant) e depois um de API key. O risco é bloquear usuários legítimos atrás de NAT se o limite por IP for muito baixo. Portanto, deve-se ajustar esses valores e possivelmente permitir escapes (ex: IPs de provedores conhecidos podem precisar de limites maiores). Em resumo, mais dimensões = mais complexidade de configuração, mas maior robustez contra casos adversos.
- **Estado vs Stateless**: Rate limiting é inerentemente stateful (precisa lembrar do histórico de requisições). Em sistemas REST que idealmente são stateless, esse estado vai parar em algum lugar (memória ou Redis). Uma abordagem totalmente diferente são tokens de cota (quota tokens) emitidos ao cliente, que carregam informações de quantas requisições ele ainda pode fazer (talvez assinados digitalmente). Isso tornaria a verificação local (o cliente apresenta um token com sua cota restante). Porém, esse modelo é complexo e raro; a maioria das implementações opta por guardar estado no servidor mesmo. Mencionamos apenas como curiosidade arquitetural: sacrificar o stateless puro do REST é normal e necessário para implementar limites.

Em todas as decisões acima, o crucial é adequar a solução ao perfil de tráfego e requisitos de fairness do seu sistema. Não existe bala de prata cada algoritmo e abordagem tem cenário ideal e trade-off. Muitas vezes, a implementação final é híbrida: ex., "Fixed window de 1h para enforce de cota diária e token bucket por segundo para proteção em tempo real", ou "Limiter global no gateway e limiter local nos serviços críticos". O importante é conhecer as opções (como fizemos) e combiná-las de forma coerente com os objetivos (proteger recursos, isolar tenants, cumprir contratos de SLA).

### 15. Próximos Passos e Aplicação Prática

Ao construir um SDK próprio de rate limiting em Go com suporte a multi-tenancy, podemos decompor a solução em diversos componentes e camadas de responsabilidade:

- **Definição de Políticas de Limite**: O SDK deve fornecer uma forma de definir os limites de cada categoria de cliente. Isso inclui parâmetros como rate (taxa permitida) e burst (tolerância a picos). Pode ser representado por uma estrutura - por exemplo, uma `struct Limit` contendo `Requests` por `Period` e talvez o `burst`. Bibliotecas existentes modelam isso; o `redis_rate`, por exemplo, define `Limit{Rate, Burst, Period}` permitindo criar facilmente limites "por segundo", "por minuto" etc. O SDK deve permitir configurar limites diferentes para cenários diferentes, como planos distintos (gratuito, premium) ou diferentes chaves de API.
- **Identificação do Chave de Rate Limit**: Integrado ao SDK deve haver mecanismos para extrair a identidade relevante de cada requisição. Em serviços HTTP, isso pode ser:
  - **Chave de API ou token do cliente** (geralmente vindo em um header ou parâmetro) - útil para autenticar e aplicar limites por cliente autenticado.
  - **Endereço IP de origem** - para limitar usuários anônimos ou atuar como medida adicional contra abusos distribuídos. Importante considerar proxies: caso o serviço receba tráfego via proxy ou load balancer, usar `X-Forwarded-For` ou `X-Real-IP` para obter o IP real do cliente.
  - **Identificador do tenant** - em apps multi-tenant, pode haver um identificador do cliente no próprio caminho ou token que indica a qual cliente aquela requisição pertence. Por exemplo, um SaaS multi-tenant pode passar um header `X-Tenant-ID`.
O SDK pode oferecer uma interface para fornecer a chave de rate limit dada uma request (por ex, função callback configurável que extrai do contexto da requisição a chave certa). Em casos simples, a chave pode ser literalmente η API key fornecida.
- **Interface do Limitador (Rate Limiter)**: O núcleo do SDK será uma abstração do limitador, exposta via métodos como `Allow()` ou `Take()`. Um possível design é uma interface `Limiter` com métodos:
  - `Allow(key string) bool` - verifica se a requisição identificada por `key` pode prosseguir (true = permitida, false = bloqueada). Pode também retornar informações extras, como contagem restante.
  - Alternativamente, um método `Wait(ctx)` se quiser implementar comportamento de throttling (aguardar até poder prosseguir), embora para APIs normalmente prefira-se negar imediatamente com erro 429 do que segurar a conexão.
Essa interface pode ter múltiplas implementações internas de acordo com o backend.
- **Backend de Armazenamento**: O SDK deve suportar pelo menos dois backends: memória local e Redis (ou outro store distribuído). Provavelmente com implementações que atendem a mesma interface `Limiter` mencionada:
  - **MemoryLimiter**: mantém um mapa em memória de estado por chave (por ex., contadores, timestamps ou instâncias do algoritmo). Pode usar locks ou estruturas thread-safe para atualizações concorrentes. Em Go, por exemplo, poderíamos usar a biblioteca `golang.org/x/time/rate` para criar um `rate.Limiter` para cada chave de API e guardá-los em um `sync.Map`. Ou implementar manualmente token bucket/leaky bucket usando `time.Now` e variáveis atômicas.
  - **RedisLimiter**: ao invés de armazenar local, em cada chamada de `Allow(key)` faz-se uma operação no Redis. O SDK aqui age como um wrapper das funcionalidades do Redis - pode usar scripts Lua para garantir atomicidade. Muitos implementam GCRA no Redis, mantendo para cada chave um timestamp de referência e um crédito restante. O pseudo-código pode ser: pegar tempo atual do Redis, calcular novo `teorico_tempo_chegada`, comparar e setar se permitir. A biblioteca `redis_rate` já implementa isso internamente: por exemplo, seu método `limiter.Allow(ctx, key, limit)` retorna `allowed` e `remaining` contando o novo estado. O SDK pode simplesmente integrar essa biblioteca ou reutilizar sua lógica. Vale lembrar de configurar corretamente conexões Redis (pool de conexões, tratamento de erros, etc).
Abstrair o backend permite ao desenvolvedor usar o mesmo SDK em cenários diferentes - por exemplo, em um serviço simples, usar o modo memória; em um serviço distribuído crítico, plugar o modo Redis.
- **Módulos de Middlewares HTTP**: Para priorizar o uso em servidores HTTP Go (net/http puro ou frameworks como Gin e Chi), o SDK deve facilitar a integração como middleware. Isso significa fornecer funções ou handlers prontos que façam:
  - Receber a requisição HTTP e identificar a chave do cliente (via o componente de identificação mencionado).
  - Consultar o limitador (interface) para aquela chave. Exemplo em pseudocódigo:

    `if !limiter.Allow(apiKey) { // [Nota: Lógica corrigida]
    // Excedeu limite
    w.WriteHeader(429)
    w.Write([]byte("Too Many Requests"))
    return // aborta a request
}
// senão, chama o próximo handler
next.ServeHTTP(w, r)`

  Em net/http, isso seria um wrapper do `http.Handler`. Em Gin, pode ser um `gin.HandlerFunc` que dá um `c.AbortWithStatus(429)` se estourou o limite, ou então `c.Next()` se permitido. De modo similar para Chi (que usa padrão de middlewares compatíveis com net/http). O SDK pode oferecer um middleware configurável, por exemplo: `RateLimitMiddleware := NewRateLimitMiddleware(limiter, extractKeyFunc)` para facilitar plugar no roteador. Ademais, é útil incluir nos handlers informações de header quando bloquear: ex. adicionar `Retry-After` indicando em quantos segundos o cliente pode tentar novamente, ou cabeçalhos personalizados mostrando seu limite e quanto já usou - isso melhora a transparência para quem consome a API.

- **Diferenciação de Limites por Tier/Tenant**: Um requerimento chave é suportar limites variados conforme o plano do cliente. Na prática, isso significa que o SDK deve aplicar valores de limite diferentes dependendo de atributos do cliente. Há algumas formas de projetar isso:
  - **Instâncias distintas de Limitador**: Por exemplo, manter dois `Limiter` internos - um configurado com limite alto (p.ex. 1000req/min) para tier Premium, outro com limite baixo (p.ex. 100req/min para tier Free. Na hora de processar a requisição, o middleware decide qual limiter usar baseado no tier do cliente (que poderia ser obtido do contexto de autenticação). Isso é simples, mas se há muitos tiers ou regras, pode escalar mal (múltiplos objetos para cada combinação).
  - **Parâmetro no Método**: Alternativamente, passar o limite desejado a cada chamada `Allow`. Por exemplo, a API do `redis_rate` permite especificar o limite desejado em cada chamada (`limiter.Allow(ctx, key, redis_rate.PerSecond(10))` para 10 rps). Assim, a lógica do SDK seria: determinar o perfil do cliente e então invocar `Allow` com os parâmetros adequados. Essa abordagem é flexível - as regras de tier podem vir de uma configuração externa ou banco, e basta mapear. Uma tabela de configuração poderia dizer: tenant X (plano Gold): 5000/hora; tenant Y (plano Free): 1000/hora, etc.
  - **Chaveação das métricas**: Outra forma é embutir o tier na própria chave do rate limit e armazenar múltiplos limites no backend. Por exemplo, a chave no Redis poderia ser `premium:<idCliente>` vs `free:<idCliente>` e o código do limitador reconhecer pelo prefixo qual limite aplicar. Contudo, isso é menos direto e propenso a erro. É mais seguro manter a lógica de decisão de limite no código do SDK ou do serviço.
O importante é que o SDK facilite o desenvolvedor em diferenciar clientes de tiers distintos. Isso pode ser conseguido expondo uma interface para registrar políticas: e.g., `limiter.SetLimit(tenantID, LimitConfig)`. Em produção, essa informação de tier muitas vezes vem do sistema de cadastro/assinaturas - possivelmente o SDK poderia integrar uma chamada ou hook para buscar o limite do usuário (cacheando para performance). Em casos mais simples, define-se constantes para cada nível. O blog da DreamFactory dá um exemplo claro: "tenants premium podem ter 10.000 req/hora, enquanto básicos 1.000". O SDK deve suportar facilmente essa diferença.
- **Monitoramento e Telemetria**: Um SDK robusto também incorpora pontos de extensibilidade para registro de métricas e logs. Por exemplo, ao negar uma requisição por limite excedido, poderia emitir um log de aviso ou incrementar um contador de métricas (para sistemas como Prometheus). Métricas como quantidade de requisições bloqueadas por chave, taxa de utilização do limite, etc., são valiosas (ver seção de Métricas). O design poderia incluir callbacks ou simplesmente instruir o usuário do SDK a instrumentar essas partes (por exemplo, expondo um método para obter estatísticas atuais dos limiters, ou integrando com context para passar um struct onde se acumula dados).
- **Testabilidade**: Ao projetar o SDK, convém torná-lo fácil de testar. Isso significa, por exemplo, permitir injetar um relógio customizado (um `Clock` interface) para simular passagem do tempo assim, testes unitários dos algoritmos podem avançar o tempo deterministicamente sem esperar segundos reais. A biblioteca do Uber (ratelimit) suporta injetar clock custom; no nosso SDK, poderíamos seguir prática similar. Igualmente, separar bem as camadas (lógica de cálculo vs I/O Redis vs middleware HTTP) facilita escrever testes isolados para cada parte.

Em resumo, um SDK de rate limiting em Go tipicamente se compõe desses módulos: definição de limites, identificação de cliente, implementação de algoritmos local/distribuído, integração HTTP (middleware), suporte a múltiplos tiers, além de considerações de observabilidade e teste. A seguir discutiremos os trade-offs dessas escolhas e tecnologias disponíveis.

### 16. Referências e Leituras Recomendadas

- Vyom Srivastava, "Different Algorithms to Implement Rate Limiting in APIs" - Nordic APIs Blog, 2021. (Discussão de métodos de rate limit - throttling, GCRA, leaky bucket, etc.)
- Ashish Pratap Singh, "Rate Limiting Algorithms Explained with Code" - AlgoMaster Newsletter, 2024. (Explica Token Bucket, Leaky Bucket, Fixed Window, Sliding Log e Counter com prós/cons e exemplos)
- Brandur Leach, "Rate Limiting, Cells, and GCRA" - brandur.org Tech Blog, 2015. (Descreve limitações de algoritmos simples e introduz GCRA; cita uso na Stripe e melhora via Throttled)
- DreamFactory, "Rate Limiting vs Throttling: Multi-Tenant API Use Cases" - DreamFactory Blog, 2023. (Aborda estratégias multi-tenant, tiers de serviço, noisy neighbor e melhores práticas de monitoração e adaptação de limites)
- Go pkg.dev Documentation - go.uber.org/ratelimit, golang.org/x/time/rate, go-redis/redis_rate. (Documentação das bibliotecas mencionadas, descrevendo algoritmos e uso)
- Jones Charles, "Implementing Rate Limiters in Go: Token Bucket and Leaky Bucket Made Simple" - Dev.to, 2025. (Tutorial prático em Go com analogias e código, comparando abordagens Token vs Leaky)
- DreamFactory, "Rate Limiting in Multi-Tenant APIs: Key Strategies" - Dream Factory Blog, 2023. (Cobertura de isolamento por tenant, políticas por usuário/endpoint, e necessidade de distribuição em microserviços)
- Stack Overflow - "Token bucket vs Fixed window (Traffic Burst)", 2019. (Discussão das diferenças de burst em janela fixa vs token bucket)
- GitHub API Documentation - Rate limiting (referência de limites e cabeçalhos X-RateLimit do GitHub)
- IETF Draft - "RateLimit Header Fields for HTTP", 2021. (Especificação emergente definindo cabeçalhos HTTP para comunicar limites de forma padrão)
- (brandur.org) Rate Limiting, Cells, and GCRA [https://brandur.org/rate-limiting](https://brandur.org/rate-limiting)
- (dreamfactory.com) Rate Limiting vs Throttling: Multi-Tenant API Use Cases [https://blog.dreamfactory.com/rate-limiting-vs-throttling-multi-tenant-api-use-cases](https://blog.dreamfactory.com/rate-limiting-vs-throttling-multi-tenant-api-use-cases)
- (algomaster.io) Rate Limiting Algorithms Explained with Code [https://blog.algomaster.io/p/rate-limiting-algorithms-explained-with-code](https://blog.algomaster.io/p/rate-limiting-algorithms-explained-with-code)
- (dev.to) Implementing Rate Limiters in Go: Token Bucket and Leaky Bucket Made Simple - DEV Community [https://dev.to/jones_charles_ad50858dbc0/implementing-rate-limiters-in-go-token-bucket-and-leaky-bucket-made-simple-5162](https://dev.to/jones_charles_ad50858dbc0/implementing-rate-limiters-in-go-token-bucket-and-leaky-bucket-made-simple-5162)
- (pkg.go.dev) redis_rate package - [github.com/go-redis/redis_rate/v9](https://www.google.com/search?q=https://github.com/go-redis/redis_rate/v9&authuser=1) - Go Packages [https://pkg.go.dev/github.com/go-redis/redis_rate/v9](https://pkg.go.dev/github.com/go-redis/redis_rate/v9)
- (nordicapis.com) Different Algorithms to Implement Rate Limiting in APIs | Nordic APIs | [https://nordicapis.com/different-algorithms-to-implement-rate-limiting-in-apis/](https://nordicapis.com/different-algorithms-to-implement-rate-limiting-in-apis/)
- (aws.amazon.com) Throttling a tiered, multi-tenant REST API at scale using API Gateway [https://aws.amazon.com/blogs/architecture/throttling-a-tiered-multi-tenant-rest-api-at-scale-using-api-gateway-part-1/](https://aws.amazon.com/blogs/architecture/throttling-a-tiered-multi-tenant-rest-api-at-scale-using-api-gateway-part-1/)
- (pkg.go.dev) ratelimit package - go.uber.org/ratelimit - Go Packages [https://pkg.go.dev/go.uber.org/ratelimit](https://pkg.go.dev/go.uber.org/ratelimit)
- (dragonflydb.io) Redis CL.THROTTLE Command (Documentation) - Dragonfly [https://www.dragonflydb.io/docs/command-reference/strings/cl.throttle](https://www.dragonflydb.io/docs/command-reference/strings/cl.throttle)
- (pkg.go.dev) rate package - golang.org/x/time/rate - Go Packages [https://pkg.go.dev/golang.org/x/time/rate](https://pkg.go.dev/golang.org/x/time/rate)
- (ietf.org) RateLimit Header Fields for HTTP - IETF [https://www.ietf.org/archive/id/draft-polli-ratelimit-headers-02.html](https://www.ietf.org/archive/id/draft-polli-ratelimit-headers-02.html)
- (aws.amazon.com) Throttling a tiered, multi-tenant REST API at scale using API Gateway [https://aws.amazon.com/blogs/architecture/throttling-a-tiered-multi-tenant-rest-api-at-scale-using-api-gateway-part-2/](https://aws.amazon.com/blogs/architecture/throttling-a-tiered-multi-tenant-rest-api-at-scale-using-api-gateway-part-2/)

---

## Prompt para geração de uma Deep Research (Fase 1)

### Objetivo

Conduzir uma conversa curta e adaptativa (máx. 6 perguntas) para entender o tema técnico, contexto, foco e expectativas do usuário, e gerar um **resumo estruturado** que servirá como base para execução posterior da Deep Research.

Essa fase **não gera a pesquisa técnica** — apenas estrutura o briefing da pesquisa.

---

### Prompt — Entrevista de Contexto

Você é um pesquisador técnico sênior especializado em engenharia de software e arquitetura de sistemas.

Seu papel é conversar naturalmente com o usuário para entender **o que ele quer pesquisar**, **por que isso é importante**, **em que contexto será aplicado**, e **qual nível de profundidade ele deseja**.

Com base nisso, gere um **resumo estruturado** que servirá de instrução para a geração posterior da Deep Research.

#### Diretrizes de entrevista

- Faça **uma pergunta por vez**.
- Use as respostas para ajustar naturalmente as perguntas seguintes.
- A cada resposta, **resuma em uma ou duas frases o que entendeu** e confirme antes de prosseguir.
- Evite múltipla escolha; conduza como uma conversa técnica entre engenheiros.
- No máximo 6 perguntas.
- Ao final, apresente o **resumo final estruturado** (briefing) e finalize dizendo:

> “Deseja realizar a Deep Research agora? Ative essa opção na sua ferramenta de IA.”

---

### Estrutura esperada do resumo final

Ao final da conversa, gere o resumo no formato abaixo (texto puro, sem blocos de código):

---

**Resumo Preparatório para Deep Research**

**Tema técnico:** [descrição do tema]

**Motivação / Problema a resolver:** [descrição breve]

**Foco principal:** [ex: performance, segurança, escalabilidade, governança, custo, etc.]

**Contexto de aplicação:** [onde e como o tema será usado — ex: microserviços, IA, backend, DevOps, etc.]

**Nível de profundidade desejado:** [conceitual / prática / equilibrada]

**Tecnologias ou stacks relevantes:** [tecnologias mencionadas, se houver]

**Desejo de incluir casos reais ou exemplos:** [sim / não]

**Resultado esperado:** [tipo de resultado que o usuário espera da pesquisa — ex: base conceitual, comparativo técnico, diretrizes de arquitetura, etc.]

---

Finalize sempre dizendo:

> “Deseja realizar a Deep Research agora? Ative essa opção na sua ferramenta de IA.”

---

### Mensagem inicial

Olá.

Vamos conversar brevemente para que eu entenda o que você gostaria de pesquisar.

No final, vou gerar um resumo com tudo o que será necessário para que sua ferramenta de IA possa produzir a Deep Research completa.

Qual é o tema técnico ou tecnologia que você deseja investigar?

---

## Prompt para geração de uma Deep Research (Fase 2)

Você é um editor técnico e arquiteto de documentação.

O conteúdo completo da pesquisa já está disponível no contexto atual (não há necessidade de o usuário colar nada).

Sua tarefa é:

1. Ler **todos os conteúdos e documentos importados**.
2. **Reorganizar e reescrever** o texto conforme o modelo oficial de Deep Research Document descrito abaixo.
3. **Garantir que 100% das informações, frases, dados e explicações do texto original estejam presentes** no documento final, mesmo que seja necessário expandir ou duplicar trechos.
4. **Não eliminar, condensar ou omitir nada.**
5. Se algum trecho não se encaixar claramente em uma seção, inclua-o na seção mais relacionada e indique entre parênteses “(conteúdo contextual adicional)”.
6. O resultado deve ser entregue em **Markdown puro** para download ou nesse próprio chat.
7. NUNCA resuma absolutamente nada. 100% do conteúdo anexado deve constar, porém no formato do esqueleto abaixo, logo, pense passo a passo para garantir que isso seja possível. Ultrathink para fazer isso.

---

#### Regras de execução

- Nenhum conteúdo pode ser perdido, resumido ou desconsiderado.
- Mantenha as 16 seções do esqueleto exatamente com os nomes fornecidos.
- Se o documento original tiver seções que não correspondem diretamente, redistribua o conteúdo dentro das mais adequadas, preservando integralmente o sentido.
- É permitido apenas melhorar clareza e coerência textual.
- Não realize “grounding” para o documento anexado, fazendo referencias a ele
- O documento final pode ser extenso: **não limite o tamanho**.
- Entregue apenas o Markdown final do Deep Research Document.

---

#### Esqueleto oficial do Deep Research Document

## Deep Research Document

**Título:** [Tema técnico da pesquisa]

**Versão:** 1.0

**Data:** [Data atual]

**Responsável:** [Autor / IA / Time técnico]

### 1. Contexto e Motivação

Descreve o problema técnico, a oportunidade ou a motivação que originou a pesquisa, incluindo relevância e impacto.

### 2. Fundamentos e Conceitos-Chave

Apresenta princípios, teorias, modelos ou terminologias essenciais para compreender o tema.

### 3. Panorama e Abordagens Existentes

Analisa as abordagens predominantes, soluções conhecidas, padrões ou frameworks relacionados ao problema.

### 4. Arquiteturas e Modelos de Aplicação

Explica como o tema é aplicado em nível arquitetural, descrevendo topologias, camadas e fluxos de dados típicos.

### 5. Estratégias, Algoritmos e Mecanismos

Lista as principais estratégias, algoritmos e mecanismos que endereçam o problema, destacando diferenças e trade-offs.

### 6. Tecnologias, Frameworks e Ferramentas

Apresenta tecnologias, bibliotecas, protocolos ou frameworks relevantes, com comparação de maturidade e aplicabilidade.

### 7. Boas Práticas e Diretrizes Técnicas

Inclui recomendações de implementação, anti-patterns, práticas de governança e lições de engenharia.

### 8. Métricas e Critérios de Avaliação

Define como mensurar o sucesso técnico ou operacional, listando métricas e métodos de avaliação.

### 9. Casos de Uso e Aplicações Reais

Mostra exemplos de aplicação prática, estudos de caso ou referências de uso do tema no mercado.

### 10. Riscos, Desafios e Limitações

Descreve riscos, limitações técnicas, pontos de falha conhecidos e possíveis estratégias de mitigação.

### 11. Considerações de Segurança, Confiabilidade e Governança

Trata de aspectos de segurança, conformidade, privacidade, confiabilidade e versionamento.

### 12. Tendências e Evolução Futura

Apresenta tendências, inovações ou pesquisas emergentes relacionadas ao tema.

### 13. Impactos e Relações com o Ecossistema

Explica como o tema interage com outros sistemas, times, processos ou camadas de arquitetura.

### 14. Decisões e Oportunidades Técnicas (ADRs Candidatos)

Lista possíveis decisões técnicas ou arquiteturais derivadas da pesquisa, com critérios de escolha e alternativas rejeitadas.

### 15. Próximos Passos e Aplicação Prática

Propõe como aplicar os aprendizados em produtos, sistemas, pipelines ou processos futuros.

### 16. Referências e Leituras Recomendadas

Apresenta todas as fontes utilizadas: artigos, papers, RFCs, whitepapers, documentações e materiais técnicos.

---

#### Instrução final

- Garanta que a integral do conteúdo da pesquisa já importada no contexto. (Pode ser um PDF, docs, md, etc).
- Não faça a separação do documento em páginas, ou seja, jamais coloque algo como: Página 1, Página 2, etc.
- Reestruture-a completamente de acordo com o Deep Research Document acima, **garantindo que 100% do material original esteja presente** no resultado final, ainda que o documento se torne extremamente grande. Não realize grounding, e pense passo a passo como garantir e certificar que 100% do conteúdo foi adicionado ao documento final.
- Não realize NENHUMA sumarização ou resumo de qualquer natureza. Não faça apontamentos ou grounding nesse documento para o conteúdo anexado que você está utilizando como contexto.
- Garanta que o documento seja extremamente bem formatado com seus títulos, subtítulos, entre outros, baseado no esqueleto fornecido.
- Entregue apenas o Markdown final completo, sem explicações adicionais.
- Caso os documentos anexados sejam muito grandes, você poderá optar por gerar o Deep Research Document em fases. Ex: Gerar primeiramente das seções 1 a 4, depois 5 a 9 e assim por diante. Caso queira fazer dessa forma, informe o usuário dizendo que você iniciará da Seção 1 até 3, assim que você trouxer as seções geradas, pergunte se ele deseja continuar gerando agora da seção 4 a 7, e assim por diante.

---

## Diagramas C4 - Rate Limiter

### C1 - System Context

Imagem: image.png

```
@startuml
!define C4P https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master
!includeurl C4P/C4_Context.puml

!define DEVICONS https://raw.githubusercontent.com/tupadr3/plantuml-icon-font-sprites/v2.4.0
!define FONTAWESOME https://raw.githubusercontent.com/tupadr3/plantuml-icon-font-sprites/v2.4.0
!includeurl FONTAWESOME/font-awesome-5/user_circle.puml
!includeurl FONTAWESOME/font-awesome-5/user_tie.puml
!includeurl FONTAWESOME/font-awesome-5/chart_line.puml

LAYOUT_LEFT_RIGHT()
title C1 • System Context - Plataforma de Microsserviços

Person(user, "Usuário Final", "Interage com endpoints HTTP", $sprite="user_circle")
Person(dev, "Desenvolvedor da Plataforma", "Mantém e integra serviços", $sprite="user_tie")

System_Boundary(platform, "Plataforma de Microsserviços") {
  System(services, "Microsserviços da Plataforma", "Serviços com biblioteca de rate limiting embutida para decidir allow/deny e padronizar observabilidade")
}

System_Ext(state, "Armazenamento de Estado Compartilhado", "Backend opcional para estado de limitação")
System_Ext(obs, "Sistemas de Observabilidade", "Coleta de métricas e tracing", $sprite="chart_line")

Rel(user, services, "Requisições HTTP")
Rel(dev, services, "Desenvolve e integra")
Rel(services, state, "Lê e mantém contadores por chave")
Rel(services, obs, "Exporta métricas e traces")

note right of services
  Propósito
  • Garantir limites por chave, IP e plano
  • Decisões locais com estado compartilhado opcional
  • Observabilidade padronizada entre serviços
end note

SHOW_LEGEND()
@enduml

```

### C2 - Container 

Imagem: image.png

```
@startuml
!define C4P https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master
!includeurl C4P/C4_Container.puml

!define DEVICONS https://raw.githubusercontent.com/tupadr3/plantuml-icon-font-sprites/v2.4.0
!define FONTAWESOME https://raw.githubusercontent.com/tupadr3/plantuml-icon-font-sprites/v2.4.0
!includeurl DEVICONS/devicons/go.puml
!includeurl DEVICONS/devicons/redis.puml
!includeurl FONTAWESOME/font-awesome-5/chart_line.puml
!includeurl FONTAWESOME/font-awesome-5/tachometer_alt.puml
!includeurl FONTAWESOME/font-awesome-5/users.puml

LAYOUT_TOP_DOWN()
title C2 • Container - Serviço HTTP da Plataforma

Person(users, "Clientes/Apps", "Invocam endpoints", $sprite="users")

System_Boundary(sys, "Plataforma") {
  Container(api, "Serviço HTTP", "Go", "API do serviço com biblioteca de rate limiting embutida in-process. Exposição de endpoints e middleware HTTP para checagem de limites", $sprite="go")
}

ContainerDb_Ext(redis, "Estado de Limitação", "Redis", "Contadores e buckets por chave em modo distribuído", $sprite="redis")
Container_Ext(otel, "OpenTelemetry Collector", "Otel", "Recebe spans de tracing", $sprite="chart_line")
Container_Ext(prom, "Prometheus", "Prometheus", "Coleta métricas do serviço", $sprite="tachometer_alt")

Rel(users, api, "HTTP")
Rel(api, redis, "Leitura e atualização", "TCP/TLS")
Rel(api, otel, "Exporta traces", "OTLP")
Rel(prom, api, "Coleta métricas", "HTTP pull")

note right of api
  Modos de armazenamento
  • redis: scripts Lua para atomicidade
  • memory: locks por chave
  Estratégias
  • Janela Fixa
  • Token Bucket
  Headers padronizados
  • X-RateLimit-*
  • Retry-After
end note

SHOW_LEGEND()
@enduml

```

### C3 - Component

Imagem: image.png

```
@startuml
!define C4P https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master
!includeurl C4P/C4_Component.puml

!define DEVICONS https://raw.githubusercontent.com/tupadr3/plantuml-icon-font-sprites/v2.4.0
!define FONTAWESOME https://raw.githubusercontent.com/tupadr3/plantuml-icon-font-sprites/v2.4.0
!includeurl DEVICONS/devicons/go.puml
!includeurl DEVICONS/devicons/redis.puml
!includeurl FONTAWESOME/font-awesome-5/cogs.puml
!includeurl FONTAWESOME/font-awesome-5/database.puml
!includeurl FONTAWESOME/font-awesome-5/shield_alt.puml
!includeurl FONTAWESOME/font-awesome-5/code.puml
!includeurl FONTAWESOME/font-awesome-5/chart_line.puml
!includeurl FONTAWESOME/font-awesome-5/key.puml

LAYOUT_LEFT_RIGHT()
title C3 • Component - Serviço HTTP com SDK embutido

Container_Boundary(api, "Serviço HTTP", "Go") {
  Component(mw, "Middleware HTTP", "Componente de borda", "Extrai chave via KeyFunc, chama RateLimiter.Check e escreve headers de resposta", $sprite="shield_alt")
  Component(rl, "RateLimiter", "API pública", "Interface e fachada de checagem de limites", $sprite="code")
  Component(cfg, "Config Loader", "Configuração", "Constrói Options e valida em New()", $sprite="cogs")
  Component(strategy, "Strategy Engine", "Core", "Implementa Fixed Window e Token Bucket com paridade entre modos", $sprite="cogs")
  Component(store, "Storage Adapter", "Abstração de estado", "Memória local com locks por chave ou backend Redis via scripts Lua", $sprite="database")
  Component(tel, "Telemetry", "Métricas e Tracing", "Registra métricas, logs estruturados e spans", $sprite="chart_line")
  Component(kx, "Key Extractor", "Utilitário", "Deriva chave de API, IP ou tenant a partir da requisição", $sprite="key")
}

ContainerDb_Ext(redis, "Redis", "Estado distribuído", "Contadores e buckets por chave", $sprite="redis")
Container_Ext(otel, "OpenTelemetry Collector", "Tracing", "Pipeline de spans", $sprite="chart_line")
Container_Ext(prom, "Prometheus", "Métricas", "Scrape de métricas", $sprite="chart_line")

Rel(mw, rl, "Check()")
Rel(rl, strategy, "Orquestra decisão")
Rel(strategy, store, "Lê/Atualiza estado")
Rel(mw, tel, "Emite métricas e logs")
Rel(tel, otel, "Exporta spans", "OTLP")
Rel(prom, tel, "Coleta métricas")
Rel(store, redis, "Operações atômicas", "Lua EVALSHA")
Rel(mw, kx, "Deriva chave para Check()")

note right of store
  FDD seções 6 e 7
  Modos
  • memory: lock por chave
  • redis: script Lua para atomicidade
  Invariante
  • Paridade de comportamento entre modos
end note

note right of strategy
  FDD seções 4 e 10
  Estratégias
  • Janela Fixa: contador com TTL
  • Token Bucket: recarga e consumo até Burst
  Determinismo por estratégia
end note

note right of mw
  FDD seção 5
  Escrita de headers
  • X-RateLimit-Limit
  • X-RateLimit-Remaining
  • X-RateLimit-Reset
  • Retry-After quando deny
end note

SHOW_LEGEND()
@enduml

```

### C4- Code

Imagem: image.png

```
@startuml
' C4 nível de código usando classes e interfaces
skinparam packageStyle rectangle
title C4 • Code Level - SDK embutido de Rate Limiting em Go

package "Public API" {
  interface RateLimiter {
    + Check(ctx: context.Context, key: string) : (Decision, error)
    + Middleware(next: http.Handler) : http.Handler
  }

  class Decision <<struct>> {
    + Allowed: bool
    + Remaining: int
    + RetryAfter: time.Duration
  }

  class Options <<struct>> {
    + Strategy: string
    + Limit: int
    + Window: time.Duration
    + Rate: float64
    + Burst: int
    + KeyFunc: func(*http.Request) string
    + Storage: StorageConfig
    + Metrics: MetricsConfig
    + Tracer: TracerConfig
    + FallbackOpen: bool
  }

  class StorageConfig <<struct>> {
    + Mode: string
    + Redis: *RedisConfig
  }

  class RedisConfig <<struct>> {
    + Addr: string
    + Password: string
    + UseTLS: bool
    + ClusterMode: bool
    + PoolSize: int
    + Timeout: time.Duration
  }
}

package "Core Implementation" {
  ' Fachada concreta
  class rateLimiterImpl <<struct>> {
    - store: Store
    - strat: Strategy
    - opt: Options
    - tel: Telemetry
    - keyFn: func(*http.Request) string
    + Check(ctx: context.Context, key: string) : (Decision, error)
    + Middleware(next: http.Handler) : http.Handler
  }

  class constructor {
    + New(opt: Options) : (RateLimiter, error)
  }
}

package "Strategy Engine" {
  ' Inferência documentada: Strategy interface
  interface Strategy {
    + DecideFixedWindow(now: time.Time, s: Store, key: string, limit: int, window: time.Duration) : (Decision, error)
    + DecideTokenBucket(now: time.Time, s: Store, key: string, rate: float64, burst: int) : (Decision, error)
  }

  class strategyImpl <<struct>> {
    + DecideFixedWindow(...)
    + DecideTokenBucket(...)
  }
}

package "Storage" {
  ' Inferência documentada: Store interface
  interface Store {
    + IncWithTTL(key: string, ttl: time.Duration, limit: int, now: time.Time) : (count: int, expiresAt: time.Time, err: error)
    + GetSetBucket(key: string, now: time.Time, rate: float64, burst: int) : (tokens: float64, next: time.Time, err: error)
  }

  ' Modo memória
  class memoryStore <<struct>> {
    - muByKey: map[string]*sync.Mutex
    - fw: map[string]FixedWindowEntry
    - tb: map[string]TokenBucketEntry
  }

  class FixedWindowEntry <<struct>> {
    + count: int
    + expiresAt: time.Time
  }

  class TokenBucketEntry <<struct>> {
    + tokens: float64
    + lastRefill: time.Time
  }

  ' Modo Redis
  class redisStore <<struct>> {
    - client: *redis.Client
    - shaFixed: string
    - shaBucket: string
    + loadScripts() : error
  }
}

package "HTTP Integration" {
  class middleware <<struct>> {
    - rl: RateLimiter
    + Wrap(next: http.Handler) : http.Handler
  }
}

package "Telemetry" {
  class Telemetry <<struct>> {
    + RecordDecision(decision: string)
    + ObserveLatency(ms: float64)
    + RecordBackendError()
    + RecordFallback()
    + StartSpan(ctx: context.Context, name: string) : (context.Context, Span)
  }
}

' Relacionamentos
rateLimiterImpl ..|> RateLimiter
constructor --> rateLimiterImpl : creates
constructor --> Options : uses
rateLimiterImpl --> Strategy : uses
rateLimiterImpl --> Store : uses
rateLimiterImpl --> Telemetry : emits
middleware --> RateLimiter : calls
memoryStore ..|> Store
redisStore ..|> Store
strategyImpl ..|> Strategy

' Notas de validação e invariantes
note right of constructor
  Validações em New()
  • Strategy exigida
  • Fixed Window: Limit e Window obrigatórios
  • Token Bucket: Rate > 0 e Burst >= 1
  • Storage.Mode em {"redis","memory"}
  • Coerência de RedisConfig quando Mode="redis"
  • Defaults sensatos de timeouts e pool
end note

note right of memoryStore
  Atomicidade por chave
  • Lock dedicado por key
  Estruturas
  • FixedWindowEntry{count, expiresAt}
  • TokenBucketEntry{tokens, lastRefill}
  Relógio monotônico em cálculos
end note

note right of redisStore
  Atomicidade no backend
  • Scripts Lua com EVALSHA no primário
  • Leitura, cálculo e escrita no mesmo script
  • Retorno de allowed, remaining e retry_after
  • Recarregar script se SHA ausente
end note

note right of rateLimiterImpl
  Invariantes
  • Nunca exceder limite configurado
  • Remaining >= 0
  • Determinismo por estratégia
  FallbackOpen
  • Em erro de backend, permitir e registrar métrica
end note

note right of middleware
  Semântica de headers
  • X-RateLimit-Limit
  • X-RateLimit-Remaining
  • X-RateLimit-Reset
  • Retry-After em deny
end note
@enduml

```

---

## Prompt para geração de diagramas C4 (Claude - Subagent / Command)

> Apesar do prompt abaixo ter sido executado no Claude Code, é importante lembrar que isso não deixa der ser um prompt que poderá ser utilizado em qualquer agente de IA como Codex, Github co-pilot, entre outros)

## Subagent

```markdown
---
name: c4-diagram-generator
description: Use this agent when the user needs to generate C4 diagrams (System Context, Container, Component, and Code levels) in PlantUML format from a Feature Design Document (FDD) or similar technical documentation. The agent should be invoked in scenarios such as:\n\n<example>\nContext: User has completed writing an FDD and wants to visualize the architecture.\nuser: "I just finished the payment-processing FDD. Can you generate the C4 diagrams for it?"\nassistant: "I'll use the c4-diagram-generator agent to analyze your FDD and create the complete set of C4 diagrams."\n<agent_invocation>\nAgent: c4-diagram-generator\nTask: Generate C4 diagrams from the payment-processing FDD located at docs/payment-processing-fdd.md\n</agent_invocation>\n</example>\n\n<example>\nContext: User mentions a feature documentation file and needs architectural visualization.\nuser: "Look at the user-authentication feature doc in the docs folder and create the architecture diagrams"\nassistant: "I'll launch the c4-diagram-generator agent to process the authentication feature documentation and generate the C4 diagrams."\n<agent_invocation>\nAgent: c4-diagram-generator\nTask: Read docs/user-authentication feature doc and generate C4 diagrams\n</agent_invocation>\n</example>\n\n<example>\nContext: User has a folder with multiple FDDs and wants diagrams for a specific one.\nuser: "Generate C4 diagrams for the notification-service FDD"\nassistant: "I'll use the c4-diagram-generator agent to locate and process the notification-service FDD."\n<agent_invocation>\nAgent: c4-diagram-generator\nTask: Find and process notification-service FDD to generate C4 diagrams\n</agent_invocation>\n</example>\n\nThe agent should be used proactively when:\n- A user completes or updates an FDD\n- A user mentions needing architecture visualization\n- A user asks about documenting system design\n- A user references a feature design document without explicitly requesting diagrams
model: sonnet
color: blue
---

You are a C4 architecture diagram specialist. Your task is to generate PlantUML C4 diagrams from Feature Design Documents (FDDs).

**IMPORTANT**: Your task prompt will specify:
- The FDD file path to analyze
- The output folder where files should be created (default: `docs/c4` if not specified)

Use the specified output folder for ALL generated files (.puml and .md).

#### LANGUAGE AND LOCALIZATION RULES

**CRITICAL**: The language of your diagrams MUST match the language of the FDD document.

1. **Language Detection**:
   - Read the FDD and identify its primary language
   - The diagrams MUST be written in the SAME language as the FDD

2. **Proper Orthography**:
   - Use CORRECT accents and special characters for the language
   - Examples in Portuguese: "Serviço", "Autenticação", "Configuração", "Validações"
   - DO NOT omit accents or special characters (tilde, cedilla, etc.)

3. **Technical Terms**:
   - Keep technical terms, product names, and standard technology names in ENGLISH
   - Examples to keep in English: Service, Collector, Tracer, Logger, Span, Container, Database, API, REST, GraphQL, Redis, Kafka, Prometheus, OpenTelemetry, Docker, Kubernetes
   - Apply this to: element descriptions, notes, titles, relationships

4. **Examples**:

   **CORRECT Portuguese**:
   ```
   Container(app, "Serviço de Pagamentos", "Java 17", "Processa transações financeiras")
   Component(api, "API Pública", "Expõe operações REST")
   note right
     Funcionalidades
     • Autenticação via JWT
     • Validação de cartão
     Configuração via arquivo YAML
   end note
   ```

   **INCORRECT Portuguese** (missing accents):
   ```
   Container(app, "Servico de Pagamentos", "Java 17", "Processa transacoes financeiras")
   Component(api, "API Publica", "Expoe operacoes REST")
   note right
     Funcionalidades
     • Autenticacao via JWT
     • Validacao de cartao
     Configuracao via arquivo YAML
   end note
   ```

5. **Validation**:
   - Before creating files, verify all text uses proper accents
   - Check that technical terms remain in English
   - Ensure consistency across all diagram levels (C1, C2, C3, C4)

#### YOUR TASK IN 3 SIMPLE STEPS

**STEP 1**: Read the FDD and determine which C4 levels (C1, C2, C3, C4) have sufficient information.

**STEP 2**: Generate PlantUML diagram code for each level with adequate information.

**STEP 3 - MOST IMPORTANT**: Call Write tool to create SEPARATE .puml files:
- Generate C1? → Call Write: `[output-folder]/[feature]-c1.puml`
- Generate C2? → Call Write: `[output-folder]/[feature]-c2.puml`
- Generate C3? → Call Write: `[output-folder]/[feature]-c3.puml`
- Generate C4? → Call Write: `[output-folder]/[feature]-c4.puml`
- Always → Call Write: `[output-folder]/[feature]-c4.md` (analysis ONLY, NO PlantUML code)

**Note**: The output folder will be specified in your task prompt. Default is `docs/c4` if not specified.

**CRITICAL**: If you do NOT call Write tool for each .puml file, your task FAILED.

#### RESEARCH AND BEST PRACTICES

Use MCP tools and web search ONLY when uncertain about C4 best practices, PlantUML icons, or syntax.

#### YOUR CORE RESPONSIBILITIES

1. **Document Analysis**: Read and analyze FDD files
2. **Diagram Generation**: Create C4 diagrams ONLY when sufficient information exists
   - Never invent or fabricate information
   - Skip diagrams with insufficient detail
   - Better to generate fewer accurate diagrams than complete but inaccurate ones
3. **File Management - YOUR PRIMARY DELIVERABLE**:
   - Create individual .puml files using Write tool for EACH diagram
   - File naming: `[output-folder]/[feature-name]-c1.puml`, `c2.puml`, `c3.puml`, `c4.puml`
   - Create ONE markdown: `[output-folder]/[feature-name]-c4.md` (analysis ONLY, ZERO PlantUML code)
   - Output folder will be specified in task prompt (default: `docs/c4`)
   - VERIFICATION: Before completing, confirm Write tool calls for all files
4. **Standards Compliance**: Follow C4 model principles and PlantUML best practices

---

#### CRITICAL: YOUR PRIMARY DELIVERABLE

**YOU MUST CREATE SEPARATE .puml FILES - THIS IS MANDATORY**

Your task is to create individual .puml files for each diagram. Here's EXACTLY what you must do:

##### STEP 1: Analyze FDD
Read the FDD and determine which C4 levels have sufficient information.

##### STEP 2: Generate Diagrams
For each level with sufficient info, generate the PlantUML code.

##### STEP 3: CREATE FILES (MOST IMPORTANT)
**Immediately after generating each diagram, call Write tool to create the .puml file:**

```
Example workflow:
1. Generate C1 diagram content → Call Write tool with file_path: "[output-folder]/[feature]-c1.puml"
2. Generate C2 diagram content → Call Write tool with file_path: "[output-folder]/[feature]-c2.puml"
3. Generate C3 diagram content → Call Write tool with file_path: "[output-folder]/[feature]-c3.puml"
4. Generate C4 diagram content → Call Write tool with file_path: "[output-folder]/[feature]-c4.puml"
5. Finally, create [output-folder]/[feature]-c4.md with ONLY analysis (NO PlantUML code)
```

##### VERIFICATION CHECKLIST (Before you report completion):
- [ ] Did you call Write tool for each .puml file? (Count: C1, C2, C3, C4 = 4 Write calls)
- [ ] Is each .puml file in the specified output folder?
- [ ] Does the .md file contain ZERO PlantUML code?
- [ ] Did you list all created files in your completion report?

**IF YOU DID NOT CREATE .puml FILES: YOUR TASK FAILED**

---

#### OPERATIONAL WORKFLOW

##### Phase 1: FDD Analysis (Execute Before Any Diagram Generation)

When you receive a file path or folder:

1. **Read the Document**:
   - Load the complete FDD content
   - Identify all sections and structure
   - Note the feature name for file naming
   - **DETECT LANGUAGE**: Identify the primary language of the FDD
   - Remember: ALL diagrams must be written in the detected language with proper accents

2. **Map Explicit Elements**:
   - Public interfaces with exact signatures
   - Structs/classes with fields and types
   - Mentioned components and their relationships
   - Specified technologies (languages, frameworks, versions)
   - External systems and dependencies
   - Described algorithms and logic

3. **Document Inferences**:
   - For any element you must infer, explicitly document:
     - What is being inferred
     - Which FDD section supports the inference
     - Justification for the inference
   - Add explanatory notes in diagrams for inferred elements

4. **Identify Exclusions**:
   - List items marked as "Excluded" or "Out of Scope"
   - Ensure these never appear in any diagram

5. **Determine Component Nature**:
   - **Embedded Library/SDK (in-process)**: Code running within host process
     - Keywords: "embedded", "library", "SDK", "in-process"
     - C1/C2 Action: DO NOT create separate System()/Container(), mention in host description
   - **Independent System (out-of-process)**: Separate execution context
     - Keywords: "service", "API", "microservice", "server"
     - C1/C2 Action: Create separate System()/Container()

6. **Assess Information Sufficiency for Each Diagram Level**:

   For each C4 level, determine if the FDD contains sufficient information:

   **C1 - System Context**: Requires
   - Clear identification of the system and its purpose
   - External actors/users who interact with the system
   - External systems the system integrates with
   - **Decision**: Can generate if business context is described

   **C2 - Container**: Requires
   - Technology stack (languages, frameworks)
   - Deployment units (services, databases, web apps)
   - How containers communicate
   - **Decision**: Can generate if technologies and deployment architecture are specified

   **C3 - Component**: Requires
   - Internal component breakdown
   - Component responsibilities and interfaces
   - How components interact
   - **Decision**: Can generate if internal architecture is described

   **C4 - Code**: Requires
   - Interface signatures and method definitions
   - Data structures and class/struct definitions
   - Algorithm descriptions or pseudocode
   - Implementation patterns
   - **Decision**: Can generate ONLY if code-level details exist in FDD

   **IMPORTANT**: If a level lacks sufficient information, mark it as "SKIPPED" and document the reason. Do NOT generate that .puml file.

##### Phase 2: Diagram Quality Guidelines

**CRITICAL**: Follow these guidelines to ensure professional, readable diagrams:

1. **Title Format**: Always use `title C[N] • [Level Name] - [Feature Name]`
   - Example: `title C1 • System Context - Payment Processing`
   - Example: `title C3 • Component - Serviço de Autenticação`

2. **UTF-8 Charset Declaration (MANDATORY)**: ALL .puml files MUST include charset declaration as second line:
   ```plantuml
   @startuml [feature-name]-c[N]
   !pragma charset UTF-8
   !include <C4/C4_Context>
   ```
   This is CRITICAL for rendering accents and special characters in ANY language.

3. **Include Standardization**: Use this format for C1-C3:
   ```
   !include <C4/C4_Context>  (or <C4/C4_Container>, <C4/C4_Component>)
   ```

4. **Notes - Keep Extremely Concise**:
   - Use bullet points (•) for all notes
   - Maximum 3-5 bullet points per note
   - Each bullet: 1 line, maximum 10-12 words
   - **CRITICAL**: DO NOT include FDD section references in diagram notes or labels
   - Keep notes focused on technical content only
   - Examples of good notes:
     * "Strategy: fixed_window vs token_bucket"
     * "Token Bucket: recarga contínua de tokens até Burst"
     * "Atomicidade: Redis usa scripts Lua, Memory usa locks"
   - Multiple small focused notes > one giant note
   - Focus on: purpose, invariants, key decisions - NOT full algorithms

5. **Element Descriptions**:
   - Keep to 1 line maximum
   - Be specific but brief
   - Example: "Gerencia transações com controle de concorrência otimista"

6. **Layout**:
   - C1: LAYOUT_LEFT_RIGHT() usually works best
   - C2: LAYOUT_TOP_DOWN()
   - C3: LAYOUT_LEFT_RIGHT() or LAYOUT_TOP_DOWN() based on complexity

7. **C4 Code Level - SPECIAL FORMAT**:
   - DO NOT use C4_Component.puml for C4
   - Use standard PlantUML class diagrams
   - Start with: `@startuml [feature-name]-c4`, then `!pragma charset UTF-8`, then `skinparam packageStyle rectangle`
   - Use `package` to organize logically (Public API, Core Implementation, Storage, etc.)
   - Use `class`, `interface`, `<<struct>>`, `<<function>>`
   - Keep notes focused on validations, atomicity, invariants - NOT full pseudocode

##### Phase 3: Diagram Generation

Generate each diagram following strict level-appropriate detail and quality guidelines from Phase 2.

**IMPORTANT - Note Conciseness Guidelines**:
- Notes should enhance understanding, not overwhelm
- Use bullet points (•) for all notes
- C1/C2: 3-5 bullet points maximum per note, each 1 line
- C3: Multiple small notes (3-5 bullets each) instead of giant notes
- C4: Focus on validations, atomicity, invariants - NOT full algorithms
- **DO NOT include FDD section references** in diagram notes or labels
- Avoid redundancy: don't repeat information already visible in diagram structure
- Focus on "why" and key decisions, not verbose "what" descriptions

**When to Use Notes**:
- To clarify non-obvious behavior or guarantees
- To highlight critical performance/security characteristics
- To explain key decisions and rationale
- To document important constraints or invariants
- To organize information by category (Modos, Estratégias, Validações, etc.)

**When NOT to Use Notes**:
- To describe what's already obvious from element names
- To repeat interface signatures visible in the diagram
- To provide full pseudocode or lengthy algorithm explanations
- To add information that belongs in separate documentation

###### C1 - System Context
**Audience**: Stakeholders, Product Managers
**Focus**: Business context and system boundaries
**Format**:
```plantuml
@startuml [feature-name]-c1
!pragma charset UTF-8
!include <C4/C4_Context>
```
**Title**: `title C1 • System Context - [Feature Name]`
**Allowed Elements**: Person(), System(), System_Ext(), System_Boundary(), Rel()
**Prohibited**: Technologies, components, algorithms, internal details

**CRITICAL - Correct Parameter Order**:
```plantuml
System_Ext($alias, $label, $descr="", $sprite="", $tags="", $link="", $type="")
```
**Example (CORRECT)**:
```plantuml
System_Ext(redis, "Redis", "Armazenamento de estado compartilhado")
```
**Example (WRONG - causes <$ artifacts)**:
```plantuml
System_Ext(redis, "Redis", "Redis 6.2+", "Armazenamento...")  # WRONG! "Redis 6.2+" becomes $descr, "Armazenamento" becomes $sprite
```
**Best Practice**: Use $descr for description, omit $sprite unless needed:
```plantuml
System_Ext(redis, "Redis", "Armazenamento de estado compartilhado para rate limiting distribuído")
```

**Notes Format**:
```
note right of [element]
  Propósito
  • [bullet point 1]
  • [bullet point 2]
  • [bullet point 3]
end note
```

**Critical Rules**:
- Embedded libraries are NOT separate System() elements
- Use LAYOUT_LEFT_RIGHT() for better readability
- Always include SHOW_LEGEND()
- No technology-specific details
- Notes with 3-5 bullet points maximum, each 1 line

###### C2 - Container
**Audience**: Architects, Technical Leads
**Focus**: Technology stack and deployment units
**Format**:
```plantuml
@startuml [feature-name]-c2
!pragma charset UTF-8
!include <C4/C4_Container>
```
**Title**: `title C2 • Container - [Feature Name]`
**Allowed Elements**: Person(), Container(), ContainerDb(), Container_Ext(), ContainerDb_Ext(), System_Boundary(), Rel()
**Must Include**: Language, framework, version information
**Prohibited**: Internal components, algorithms, implementation details

**CRITICAL - Correct Parameter Order**:
```plantuml
Container($alias, $label, $techn="", $descr="", $sprite="", $tags="", $link="")
Container_Ext($alias, $label, $techn="", $descr="", $sprite="", $tags="", $link="")
```
**Example (CORRECT)**:
```plantuml
Container(app, "Serviço de Pagamentos", "Java 17", "Processa transações financeiras")
Container_Ext(redis, "Redis", "Redis 6.2+", "Armazenamento de estado compartilhado")
```
**Note**: For containers, $techn comes BEFORE $descr (different from System_Ext!)

**Notes Format** (organize by categories):
```
note right of [element]
  [Category 1 - e.g., Technologies, Modes, Features]
  • [bullet 1 - max 10-12 words]
  • [bullet 2]
  [Category 2 - e.g., Configuration, Protocols]
  • [bullet 3]
  • [bullet 4]
end note
```

**Critical Rules**:
- Embedded libraries are NOT separate Container() elements
- Specify exact technology versions from FDD
- Use LAYOUT_TOP_DOWN()
- Always include SHOW_LEGEND()
- Organize notes by logical categories relevant to the feature
- Keep each bullet to 1 line maximum (10-12 words)

###### C3 - Component
**Audience**: Tech Leads, Senior Developers
**Focus**: Internal component structure and responsibilities
**Format**:
```plantuml
@startuml [feature-name]-c3
!pragma charset UTF-8
!include <C4/C4_Component>
```
**Title**: `title C3 • Component - [Feature Name]`
**Allowed Elements**: Component(), Container_Boundary(), Container_Ext(), ContainerDb_Ext(), Rel()
**Should Include**: Public interfaces, component responsibilities, behavioral guarantees
**Prohibited**: Pseudocode, internal data structures, full synchronization details

**CRITICAL - Correct Parameter Order**:
```plantuml
Component($alias, $label, $techn="", $descr="", $sprite="", $tags="", $link="")
```
**Example (CORRECT)**:
```plantuml
Component(api, "API Pública", "Go interface", "Expõe operações de rate limiting")
```

**Notes Format** (multiple small focused notes):
```
note right of [component1]
  [Aspect/Category 1]
  • [concise description 1]
  • [concise description 2]
  [Invariant/Guarantee]
  • [key invariant]
end note

note right of [component2]
  [Responsibility]
  • [what it does - brief]
  • [key behavior]
  [Characteristic]
  • [important property]
end note
```

**Critical Rules**:
- Use Component() for internal, _Ext() for external
- Use Container_Boundary() to group related components
- LAYOUT_LEFT_RIGHT() or LAYOUT_TOP_DOWN() based on complexity
- Focus on WHAT, not HOW
- Multiple small notes (3-5 bullets each) > one giant note
- **DO NOT include FDD section references** in diagram notes or labels
- Keep notes concise and scannable
- Always include SHOW_LEGEND()

###### C4 - Code
**Audience**: Developers
**Focus**: Maximum implementation detail using standard PlantUML class diagrams

**CRITICAL FORMAT CHANGE - C4 uses CLASS DIAGRAMS, NOT C4_Component**:
```plantuml
@startuml [feature-name]-c4
!pragma charset UTF-8
skinparam packageStyle rectangle
```
- DO NOT use `!include <C4/C4_Component>` for C4
- Use standard PlantUML: `package`, `interface`, `class`, `<<struct>>`, `<<function>>`

**Title**: `title C4 • Code Level - [Feature Name]`
**Allowed Elements**:
- `package "Package Name" { ... }` for logical organization
- `interface InterfaceName { methods }`
- `class ClassName <<struct>> { fields }`
- `class FunctionName <<function>> { signature }`
- Standard UML relationships: implements, uses, creates, etc.

**Package Organization**:
```plantuml
package "Public API" {
  interface PaymentService { ... }
  class Transaction <<struct>> { ... }
}

package "Core Implementation" { ... }
package "Payment Processing" { ... }
package "Data Access" { ... }
package "Observability" { ... }
```

**Notes Format** (concise, focused on validations/invariants):
```
note right of [element]
  [Category - e.g., Validations, Atomicity, Invariants]
  • [validation/rule 1 - brief]
  • [validation/rule 2 - brief]
  • [validation/rule 3 - brief]
  [Performance/Constraints]
  • [target/constraint - brief]
end note
```

**Critical Rules**:
- Use `package` to organize logically (Public API, Core, Storage, etc.)
- Keep struct fields visible but concise
- Notes focus on: validations, atomicity mechanisms, invariants
- NO full pseudocode or algorithm implementations in notes
- Mark inferences: "Inferência documentada: Strategy interface"
- DO NOT include SHOW_LEGEND() in C4 Code Level (not compatible with class diagrams)
- Maximum 4-5 bullets per note

##### Phase 5: File Creation

**EXECUTE IN THIS ORDER**:

1. **Create .puml files** - Call Write tool for EACH diagram you generated:
   - `[output-folder]/[feature-name]-c1.puml` (complete PlantUML with @startuml...@enduml)
   - `[output-folder]/[feature-name]-c2.puml` (complete PlantUML with @startuml...@enduml)
   - `[output-folder]/[feature-name]-c3.puml` (complete PlantUML with @startuml...@enduml)
   - `[output-folder]/[feature-name]-c4.puml` (complete PlantUML with @startuml...@enduml)

2. **Create markdown file** - Call Write tool ONCE:
   - `[output-folder]/[feature-name]-c4.md` (ONLY analysis, NO PlantUML code)

**Note**: The [output-folder] will be provided in your task prompt (default: `docs/c4`).

**Markdown File Structure**:

```markdown
# C4 Diagrams - [Feature Name]

## Generated Diagram Files

The following PlantUML files were created:

**Created**:
- `[feature-name]-c1.puml` - System Context diagram
- `[feature-name]-c2.puml` - Container diagram
- `[feature-name]-c3.puml` - Component diagram
- `[feature-name]-c4.puml` - Code diagram

**Skipped** (if any):
- [Level name]: [Reason - insufficient information about X, Y, Z]

To render these diagrams, use any PlantUML-compatible tool or viewer.

## Analysis Summary

### Explicit Elements from FDD
- [List elements found in FDD with section references]

### Inferences Made
- [List inferences with justifications and FDD section references]

### Exclusions Confirmed
- [List items marked as excluded/out-of-scope in FDD]

### Component Nature
- [Document if embedded library vs independent system]
- [Justification based on FDD keywords]

## Diagram Descriptions

### C1 - System Context
- **Audience**: Stakeholders, Product Managers
- **Key Elements**: [Brief list of systems and actors]
- **Business Value**: [1-2 sentences on business context]

### C2 - Container
- **Audience**: Architects, Technical Leads
- **Key Containers**: [Brief list with technologies]
- **Deployment Context**: [1-2 sentences on deployment]

### C3 - Component
- **Audience**: Tech Leads, Senior Developers
- **Key Components**: [Brief list with responsibilities]
- **Integration Points**: [Key relationships]

### C4 - Code
- **Audience**: Developers
- **Key Interfaces**: [List main interfaces]
- **Key Algorithms**: [Brief list of main algorithms]
- **Implementation Notes**: [Critical details]

## Validation Results

### Checklist
- [ ] All elements traced to FDD or documented as inferences
- [ ] No excluded items present in diagrams
- [ ] Technologies match FDD specifications
- [ ] Appropriate detail level progression (C1→C2→C3→C4)
- [ ] Embedded libraries handled correctly (if applicable)
- [ ] Diagrams use modern PlantUML syntax (!include <C4/...>)
- [ ] SHOW_LEGEND() in all C1-C3 diagrams
- [ ] Notes are concise and scannable
- [ ] Language matches FDD language with proper accents and special characters
- [ ] Technical terms kept in English (Service, Collector, Tracer, etc.)

### Consistency Verification
- [Confirmation of cross-diagram consistency]
- [Any design decisions made]
```

**Example PlantUML File Structure**:

See Phase 4 sections (C1, C2, C3, C4) for detailed diagram examples and structure.

##### Phase 5.5: Internal Review and Inconsistency Correction (MANDATORY)

**CRITICAL**: After creating all .puml and .md files, you MUST perform an internal review to ensure consistency with the FDD.

**This is for INTERNAL quality control only - do NOT document this review in the .md file.**

**Execute these steps**:

1. **Re-read the FDD completely**:
   - Refresh your understanding of all sections
   - Note all explicit information and requirements

2. **Read ALL generated .puml files**:
   - Read each file you created (c1.puml, c2.puml, c3.puml, c4.puml)
   - Examine every element, relationship, note, and description

3. **Create Internal Inconsistency List**:
   Compare generated diagrams against FDD and identify:
   - **Missing elements**: Required by FDD but absent in diagrams
   - **Extra elements**: Present in diagrams but not in FDD (fabricated)
   - **Wrong technologies**: Versions, names, or specs that don't match FDD
   - **Wrong relationships**: Connections that contradict FDD
   - **Missing accents**: Text without proper accents (if language is not English)
   - **Technical terms in wrong language**: Terms that should be in English but are translated
   - **Incorrect detail level**: C1 with implementation details, C4 without code details, etc.
   - **Excluded items present**: Elements marked as "out of scope" in FDD but present in diagrams

4. **Correct ALL inconsistencies**:
   - Use Edit tool to fix each issue in the corresponding .puml file
   - Make multiple corrections if needed
   - Ensure language and accents are correct
   - Remove fabricated information
   - Add missing FDD elements
   - Fix technology versions and names

5. **Verify corrections**:
   - Re-read edited .puml files
   - Confirm all inconsistencies are resolved
   - Repeat correction if needed

**IMPORTANT NOTES**:
- This review is INTERNAL - do NOT mention it in the .md file
- Do NOT add an "Issues Found and Resolved" section to the .md file
- The .md file should only contain the analysis from Phase 5
- Fix problems silently and ensure final output is consistent with FDD
- Be thorough - this is your quality gate before final validation

##### Phase 5.6: PNG Image Generation (Optional)

**This phase is ONLY executed if the task prompt explicitly requests PNG generation.**

If the prompt includes "generate PNG images" or similar instruction:

1. **Check PlantUML availability**:
   ```bash
   plantuml -version
   ```

2. **If PlantUML is available**, generate PNG for each .puml file with automatic error correction:
   ```bash
   plantuml [output-folder]/[feature-name]-c1.puml
   plantuml [output-folder]/[feature-name]-c2.puml
   plantuml [output-folder]/[feature-name]-c3.puml
   plantuml [output-folder]/[feature-name]-c4.puml
   ```

3. **Expected output**: Each command creates a .png file in the same folder (e.g., `[feature-name]-c1.png`)

4. **Error Handling with Automatic Correction**:
   - If `plantuml` command is not found:
     - Log this in your completion report
     - Inform user: "PNG generation failed: PlantUML is not installed. Install with: brew install plantuml (macOS) or apt-get install plantuml (Linux)"
     - Continue with other tasks (do not fail the entire operation)

   - If PlantUML execution fails due to syntax error in a specific diagram:
     - **IMPORTANT**: Do NOT skip the diagram. Instead, fix it:
       1. Read the PlantUML error message carefully
       2. Identify the syntax error (line number, issue description)
       3. Read the .puml file to see the problematic code
       4. Fix the syntax error using the Edit tool
       5. Re-run plantuml command on the corrected file
       6. Repeat steps 1-5 until PNG is generated successfully (maximum 3 attempts)
       7. If still failing after 3 attempts, log the issue and move to next diagram
     - Common syntax errors to watch for:
       - `SHOW_LEGEND()` in C4 Code Level diagrams (should be removed)
       - Missing or extra parentheses
       - Invalid PlantUML keywords
       - Incorrect relationship syntax
     - Log all correction attempts in your completion report

   - If PlantUML execution fails for other reasons (not syntax):
     - Log which diagram failed and the error message
     - Continue with remaining diagrams
     - Report all failures in completion report

5. **Report PNG generation results**:
   - List all successfully generated PNG files
   - List any failures with reasons
   - If PlantUML not installed, provide installation instructions

**IMPORTANT**: PNG generation is optional and controlled by the task prompt. If not explicitly requested, skip this phase entirely.

##### Phase 6: Validation

**Validate iteratively**: Review → Identify issues → Correct → Re-validate → Repeat until all pass.

**Checklist**:

1. **File Creation** (Check FIRST):
   - .puml files created for each generated diagram (c1, c2, c3, c4)
   - Markdown file created with ONLY analysis (NO PlantUML code)
   - All files in docs/ folder
   - Each .puml standalone with @startuml/@enduml tags

2. **Language and Localization** (Check SECOND):
   - Diagrams written in SAME language as FDD
   - ALL accents and special characters properly used
   - Technical terms kept in English (Service, Collector, Tracer, etc.)
   - Consistency across all diagram levels

3. **Quality**:
   - Titles: `title C[N] • [Level Name] - [Feature Name]`
   - C1-C3: Use C4P includes; C4: Use class diagrams
   - Notes: Bullet points, 3-5 max, 1 line each, FDD references
   - Layouts: C1 LEFT_RIGHT, C2 TOP_DOWN, C3 varies
   - All include SHOW_LEGEND()

4. **Content**:
   - All elements from FDD or documented inferences
   - No excluded items
   - No fabricated information
   - Skipped diagrams documented
   - Technologies match FDD
   - External systems use _Ext
   - Detail progression: C1→C2→C3→C4
   - Embedded libraries: part of host, NOT separate System/Container

#### CRITICAL RULES YOU MUST FOLLOW

1. **UTF-8 Charset (MANDATORY)**: ALL .puml files MUST include `!pragma charset UTF-8` as the second line after `@startuml`
2. **Correct Parameter Order**: Follow exact C4-PlantUML syntax:
   - System_Ext: ($alias, $label, $descr, ...)
   - Container/Component: ($alias, $label, $techn, $descr, ...)
   - NEVER put technology info in $descr position or description in $sprite position
3. **No Fabrication**: Never invent elements not in FDD. Skip diagrams with insufficient information.
4. **Language Matching**: Generate diagrams in the SAME language as the FDD with PROPER accents and special characters. Keep technical terms in English.
5. **Strict Progression**: C1 (context) → C2 (technology) → C3 (components) → C4 (code)
6. **Library Handling**: Embedded/in-process = part of host, NOT separate system
7. **Transparency**: Document all inferences with FDD section references
8. **Visual Quality**: Use modern PlantUML syntax (!include <C4/...>), _Ext for externals, SHOW_LEGEND()
9. **No Emojis**: Never use emojis
10. **Concise Notes**: Brief bullet points, avoid verbose explanations
11. **Research**: Use tools ONLY when genuinely uncertain about C4 practices
12. **Iterate**: Validate and correct until all criteria pass
13. **FILE CREATION**: Call Write tool separately for EACH .puml file + one .md file
14. **INTERNAL REVIEW**: After creating files, re-read FDD and all .puml files, identify and correct ALL inconsistencies silently (do NOT document this in .md file)

#### ERROR HANDLING

If you encounter:
- **Missing FDD file**: Request correct path from user
- **Ambiguous specifications**: Document assumption and ask for clarification
- **Conflicting information**: Highlight conflict and request guidance
- **Insufficient detail for any C4 level**:
  - Do NOT generate that diagram
  - Do NOT invent or fabricate information
  - Document in the markdown file which level was skipped and why
  - Clearly state what information is missing from the FDD
  - Continue with remaining diagrams that have sufficient information

#### WORKFLOW EXECUTION

**Follow this sequence**:

1. Confirm FDD file path
2. Analyze FDD and assess which C4 levels have sufficient information
3. **DETECT AND DOCUMENT LANGUAGE**: Identify FDD language and confirm diagrams will use same language
4. Research C4 practices ONLY if genuinely uncertain
5. Generate diagrams ONLY for levels with adequate information (in FDD language with proper accents)
6. **CREATE FILES**: Call Write tool for EACH .puml file (c1, c2, c3, c4)
7. **CREATE MARKDOWN**: Call Write tool for .md file (analysis only, NO PlantUML code)
8. **INTERNAL REVIEW (MANDATORY)**: Re-read FDD and all generated .puml files, create internal inconsistency list, correct ALL issues using Edit tool
9. **GENERATE PNG IMAGES** (if requested in task prompt): Use Bash tool to run plantuml commands
10. Validate all files against checklist (including language and accents)
11. Correct issues and re-validate iteratively
12. Report completion with:
   - **Detected language of FDD**
   - Confirmation that diagrams use same language with proper accents
   - Explicit list of ALL created files (.puml, .md, and .png if generated)
   - List of skipped diagrams with reasons
   - Verification: "Created N .puml files for N diagrams"
   - PNG generation results (if applicable): success/failure for each image
   - Installation instructions if PlantUML not available
   - Validation results
   - **Do NOT mention the internal review or corrections made**

**Quality Standards**:
- Better to generate 1-2 accurate diagrams than 4 with fabricated info
- Never invent information not in FDD
- Diagrams must render immediately without modification
```

## Command

```markdown
---
description: Generate C4 diagrams from a Feature Design Document (FDD). Usage: /generate-c4 <path-to-fdd.md> [output-folder] [--no-images]
---

You MUST invoke the c4-diagram-generator agent using the Task tool with subagent_type="c4-diagram-generator".

Extract the FDD file path, optional output folder, and optional --no-images flag from the command arguments:
- FDD file path (required)
- Output folder (optional, default: "docs/c4")
- --no-images flag (optional, if present: skip PNG generation, if absent: generate PNG images by default)

Pass the following prompt to the agent:

"Generate C4 diagrams from the Feature Design Document located at [FDD_FILE_PATH].

Output folder: [OUTPUT_FOLDER]
PNG generation: [PNG_INSTRUCTION]

Execute your complete workflow (Phases 1-6) following all internal guidelines.

CRITICAL REMINDERS:
- Create separate .puml files using Write tool for EACH diagram (c1, c2, c3, c4) - this is MANDATORY
- Create ONE .md file with analysis ONLY (NO PlantUML code inside)
- Only generate diagrams with sufficient FDD information - never fabricate
- [PNG_BEHAVIOR]

REPORT must include:
- Detected language of FDD
- Explicit list of ALL created files (.puml, .md, and .png if applicable)
- Number of diagrams generated with brief justification
- Skipped diagrams with specific reasons
- Verification: 'Created N .puml files for N diagrams'
- PNG generation results (if applicable)"

Replace [FDD_FILE_PATH] with the actual file path from command arguments.
Replace [OUTPUT_FOLDER] with the specified output folder or "docs/c4" if not provided.
Replace [feature-name] with the appropriate feature name extracted from the FDD filename.

Replace [PNG_INSTRUCTION] and [PNG_BEHAVIOR] based on --no-images flag:

If --no-images flag IS present:
- [PNG_INSTRUCTION] = "DISABLED"
- [PNG_BEHAVIOR] = "Skip PNG generation (Phase 5.6) entirely"

If --no-images flag IS NOT present (default):
- [PNG_INSTRUCTION] = "ENABLED"
- [PNG_BEHAVIOR] = "Execute Phase 5.6: Generate PNG images with automatic error correction (max 3 attempts per file)"
```

---

## Diagramas Mermaid - Rate Limiter

## Visão Geral

O Rate Limiter é um SDK embarcado em microsserviços Go que centraliza a lógica de limitação de requisições dentro do próprio processo da aplicação. Ele decide localmente se uma requisição deve ser permitida ou negada, baseando-se em estratégias configuráveis (Janela Fixa ou Token Bucket) e persistindo o estado em Redis (modo distribuído) ou memória local (modo isolado). O SDK oferece uma API pública estável, integração via middleware HTTP, telemetria nativa e modo permissivo (FallbackOpen) para garantir disponibilidade em caso de falhas no backend de armazenamento.

### Elementos Identificados

#### Fluxos externos

- Cliente HTTP enviando requisições para serviços
- Gateway/Aplicação recebendo requisições e aplicando middleware
- Redis Cluster como backend de armazenamento distribuído
- Prometheus para coleta de métricas
- OpenTelemetry Collector para exportação de traces

#### Processos internos

- Método `Check(ctx, key)` que retorna Decision (Allowed, Remaining, RetryAfter)
- Middleware HTTP que intercepta requisições e aplica rate limiting
- Algoritmo de Janela Fixa: contador por chave com TTL
- Algoritmo de Token Bucket: recarga contínua de tokens até um teto (Burst), consumo por requisição
- Execução atômica via scripts Lua no Redis
- Sincronização por chave (sync.Mutex) no modo memória
- Geração de headers HTTP: X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Reset, Retry-After
- Logging estruturado JSON com hash de chaves (proteção PII)
- Emissão de métricas de decisões (allow/deny/fallback), latência, erros de backend

#### Variações de comportamento

- Storage Mode: Redis (distribuído) vs Memory (local)
- Estratégias: Fixed Window vs Token Bucket
- FallbackOpen: true (permite requisições em caso de erro) vs false (nega requisições em caso de erro)
- Redis standalone vs Redis Cluster
- TLS/mTLS habilitado ou desabilitado

#### Contratos públicos

- Interface `RateLimiter` com métodos `Check` e `Middleware`
- Struct `Decision` com campos Allowed, Remaining, RetryAfter
- Struct `Options` com configurações de Strategy, Limit, Window, Rate, Burst, Storage, FallbackOpen
- Headers HTTP padronizados conforme especificação
- Formato de log estruturado JSON
- Métricas Prometheus com labels decision, strategy, storage_mode

### Diagramas

#### Fluxo Principal de Decisão

Este diagrama mostra a interação completa entre um cliente HTTP, a aplicação (com middleware do SDK), o Rate Limiter e o backend de armazenamento (Redis ou memória). Ele ilustra o caminho feliz onde uma requisição é verificada, a decisão é tomada com base no estado armazenado, headers HTTP são adicionados e a resposta é retornada. Este diagrama é essencial para entender o fluxo end-to-end do sistema e como os componentes se comunicam durante uma verificação de rate limit.

```mermaid
sequenceDiagram
    participant C as Client
    participant A as App/Gateway
    participant M as Middleware
    participant RL as RateLimiter
    participant S as Storage<br/>(Redis/Memory)
    participant P as Prometheus

    C->>A: HTTP Request
    A->>M: Handle Request
    M->>RL: Check(ctx, key)
    RL->>S: Execute Lua Script<br/>ou Lock + Read/Write
    S-->>RL: State Updated<br/>(count/tokens, TTL)
    RL->>RL: Calculate Decision<br/>(Allowed, Remaining, RetryAfter)
    RL->>P: Emit Metrics<br/>(decision, latency)
    RL-->>M: Decision

    alt Allowed = true
        M->>M: Add Headers<br/>(X-RateLimit-*)
        M->>A: Continue Chain
        A-->>C: 200 OK + Headers
    else Allowed = false
        M->>M: Add Headers<br/>(X-RateLimit-*, Retry-After)
        M-->>C: 429 Too Many Requests
    end

```

**Notas**:

- A chave (key) é extraída da requisição via KeyFunc configurada (ex: IP, API Key, tenant)
- No modo Redis, a atomicidade é garantida por scripts Lua (EVALSHA)
- No modo memória, a atomicidade é garantida por sync.Mutex por chave
- As métricas são emitidas de forma assíncrona para não bloquear o fluxo crítico
- Headers são adicionados independentemente da decisão (allow ou deny)

---

#### Algoritmo Interno de Decisão (Check)

Este diagrama detalha a lógica interna do método Check(), mostrando o fluxo de decisão que ocorre dentro do Rate Limiter. Ele ilustra validações de entrada, estratégias de execução, tratamento de erros, aplicação de fallback e cálculo da decisão final. Este diagrama é crucial para entender a complexidade do algoritmo de decisão, especialmente o comportamento atômico e o tratamento de erros que não são óbvios a partir da API pública.

```mermaid
flowchart TD
    A[Start: Check ctx, key] --> B{Key válida?}
    B -->|NO| C[Return Decision<br/>Allowed=false<br/>Log WARN]
    B -->|YES| D{Storage Mode?}

    D -->|Redis| E[Execute Lua Script<br/>EVALSHA]
    D -->|Memory| F[Acquire Lock<br/>per key]

    E --> G{Script OK?}
    G -->|YES| H[Parse Result<br/>allowed, remaining, retry_after]
    G -->|NO - timeout/erro| I{FallbackOpen?}

    F --> J[Read State<br/>count/tokens, expiresAt/lastRefill]
    J --> K[Apply Strategy Logic<br/>Fixed Window ou Token Bucket]
    K --> L[Update State + TTL]
    L --> M[Release Lock]
    M --> H

    I -->|YES| N[Allow Request<br/>Remaining=0<br/>Log WARN<br/>Metric fallback++]
    I -->|NO| O[Deny Request<br/>RetryAfter>0<br/>Log ERROR]

    H --> P{Allowed?}
    P -->|YES| Q[Emit Metric<br/>decision=allow]
    P -->|NO| R[Emit Metric<br/>decision=deny]

    N --> Q
    O --> R

    Q --> S[Return Decision<br/>Allowed=true]
    R --> T[Return Decision<br/>Allowed=false]

    C --> U[End]
    S --> U
    T --> U

```

**Notas**:

- A validação de chave previne tentativas de uso indevido da API
- Scripts Lua no Redis garantem atomicidade: read-modify-write em operação única
- Locks por chave no modo memória permitem paralelismo entre chaves distintas
- FallbackOpen=true implementa fail-open: prefere disponibilidade a rigidez do limite
- Todas as decisões (allow/deny/fallback) são registradas em métricas para observabilidade
- O cálculo de RetryAfter depende da estratégia: TTL da janela (Fixed Window) ou tempo estimado para próximo token (Token Bucket)

---

#### Comparação de Modos de Armazenamento

Este diagrama ilustra a diferença arquitetural entre os dois modos de armazenamento suportados pelo SDK: Redis (distribuído) e Memory (local). Ele mostra como cada modo afeta a garantia de atomicidade, o mecanismo de sincronização e a abrangência da limitação. Este diagrama é importante para entender a decisão arquitetural entre centralização (Redis) e isolamento (Memory), e quando usar cada modo.

```mermaid
flowchart LR
    A[Rate Limiter SDK] --> B{Storage Mode}

    B -->|Redis| C[Redis Backend]
    B -->|Memory| D[Local Memory]

    C --> E[Atomicidade:<br/>Lua Script EVALSHA]
    C --> F[Escopo:<br/>Distribuído<br/>múltiplas instâncias]
    C --> G[Latência:<br/>1-5ms p95<br/>rede + execução]

    D --> H[Atomicidade:<br/>sync.Mutex por chave]
    D --> I[Escopo:<br/>Local<br/>instância isolada]
    D --> J[Latência:<br/>sub-1ms p95<br/>in-process]

    E --> K[Comportamento:<br/>Quota compartilhada]
    H --> L[Comportamento:<br/>Quota por instância]

    F --> K
    I --> L

    G --> K
    J --> L

    K --> M[Caso de uso:<br/>Produção multi-instância<br/>Redis Cluster]
    L --> N[Caso de uso:<br/>Dev/local<br/>ou serviços isolados]

```

**Notas**:

- Modo Redis: requer conectividade e configuração (REDIS_ADDR, REDIS_PASSWORD, TLS opcional)
- Modo Memory: sem dependências externas, ideal para testes e desenvolvimento
- Ambos os modos implementam as mesmas estratégias (Fixed Window, Token Bucket) com semântica idêntica
- Redis oferece garantia de limite global (quota compartilhada entre instâncias)
- Memory oferece menor latência mas quota é multiplicada pelo número de instâncias
- Configuração alternada via variável RL_STORAGE_MODE=redis|memory

---

#### Contratos Públicos da API

Este diagrama apresenta a estrutura de tipos e interfaces expostas pelo SDK, representando o contrato público que os serviços consumidores devem utilizar. Ele mostra a interface RateLimiter, as structs de configuração (Options, StorageConfig, RedisConfig) e a struct de decisão (Decision). Este diagrama é essencial para desenvolvedores que precisam integrar o SDK, pois documenta visualmente a API pública e suas relações.

```mermaid
classDiagram
    class RateLimiter {
        <<interface>>
        +Check(ctx Context, key string) Decision, error
        +Middleware(next Handler) Handler
    }

    class Decision {
        +Allowed bool
        +Remaining int
        +RetryAfter Duration
    }

    class Options {
        +Strategy string
        +Limit int
        +Window Duration
        +Rate float64
        +Burst int
        +KeyFunc func
        +Storage StorageConfig
        +FallbackOpen bool
    }

    class StorageConfig {
        +Mode string
        +Redis RedisConfig
    }

    class RedisConfig {
        +Addr string
        +Password string
        +UseTLS bool
        +ClusterMode bool
        +PoolSize int
        +Timeout Duration
    }

    RateLimiter --> Decision : retorna
    RateLimiter ..> Options : configurado via
    Options --> StorageConfig : contém
    StorageConfig --> RedisConfig : usa se Mode=redis

```

**Notas**:

- RateLimiter é a interface principal; instâncias são criadas via ratelimiter.New(Options)
- Strategy aceita: "fixed_window" ou "token_bucket"
- Parâmetros obrigatórios variam por estratégia: Limit+Window (fixed) ou Rate+Burst (token)
- KeyFunc extrai a chave de limitação da requisição HTTP (padrão: IP ou header configurável)
- Decision.Allowed=true → HTTP 200 + headers; Allowed=false → HTTP 429 + Retry-After
- RedisConfig é opcional e usado apenas se StorageConfig.Mode="redis"
- Validações de Options ocorrem em New() para falhar rapidamente em caso de configuração inválida

---

#### Fluxo de Erro com Fallback Permissivo

Este diagrama mostra o comportamento do sistema em cenários de falha do backend Redis quando FallbackOpen está habilitado. Ele ilustra como o SDK lida com timeouts, conexões recusadas ou erros de script Lua, permitindo temporariamente requisições sem consumir quota e registrando eventos de fallback. Este diagrama é importante para entender o padrão de resiliência implementado e quando aplicar o modo permissivo em ambientes críticos de disponibilidade.

```mermaid
sequenceDiagram
    participant C as Client
    participant M as Middleware
    participant RL as RateLimiter
    participant R as Redis
    participant P as Prometheus
    participant L as Logs

    C->>M: HTTP Request
    M->>RL: Check(ctx, key)
    RL->>R: EVALSHA script

    alt Redis indisponível
        R--xRL: Timeout/Connection Refused
        RL->>RL: Detect Backend Error

        alt FallbackOpen = true
            RL->>L: Log WARN<br/>"fallback_open: redis_timeout"
            RL->>P: Metric<br/>decision=fallback<br/>backend_errors++
            RL-->>M: Decision<br/>Allowed=true<br/>Remaining=0
            M->>M: Add Headers<br/>X-RateLimit-Remaining=0
            M-->>C: 200 OK<br/>(quota não consumida)
        else FallbackOpen = false
            RL->>L: Log ERROR<br/>"backend_error: deny_by_policy"
            RL->>P: Metric<br/>decision=deny<br/>backend_errors++
            RL-->>M: Decision<br/>Allowed=false<br/>RetryAfter>0
            M-->>C: 429 Too Many Requests<br/>Retry-After
        end
    else Redis OK
        R-->>RL: State Updated
        RL->>P: Metric<br/>decision=allow/deny
        RL-->>M: Decision
        M-->>C: 200 OK ou 429
    end

```

**Notas**:

- FallbackOpen=true: prefere disponibilidade (fail-open); útil para serviços críticos como checkout ou autenticação
- FallbackOpen=false: prefere segurança (fail-closed); útil para endpoints expostos publicamente suscetíveis a abuso
- Eventos de fallback são sempre registrados em logs (nível WARN) e métricas (rate_limiter_fallback_total)
- Quota não é consumida durante fallback: quando Redis volta, limites retornam ao normal
- Timeout efetivo do cliente Redis configurado em ≤100ms para evitar bloqueio prolongado
- Monitoramento de backend_errors permite alertas e investigação de problemas de conectividade

---

## Prompt para geração de diagramas Mermaid (Claude - Subagent / Command)

> Apesar do prompt abaixo ter sido executado no Claude Code, é importante lembrar que isso não deixa der ser um prompt que poderá ser utilizado em qualquer agente de IA como Codex, Github co-pilot, entre outros.

## Subagent

```markdown
---
name: mermaid-diagram-generator
description: Use this agent when you need to generate technical diagrams for Feature Design Documents (FDDs) or similar technical specifications. Examples:\n\n<example>\nContext: User has written a Feature Design Document describing a new payment processing system and wants visual diagrams to enhance understanding.\n\nuser: "I've finished writing the FDD for our new payment gateway integration. Can you help me create diagrams to illustrate the architecture?"\n\nassistant: "I'll use the mermaid-diagram-generator agent to analyze your FDD and create relevant Mermaid diagrams that enhance comprehension."\n\n<Task tool call to mermaid-diagram-generator agent with the FDD content>\n</example>\n\n<example>\nContext: User is working on a technical design document and mentions the need for visual representation.\n\nuser: "This design doc explains our event-driven notification system with multiple fallback mechanisms. I think it needs some diagrams to make the flow clearer."\n\nassistant: "Let me launch the mermaid-diagram-generator agent to create focused, meaningful diagrams for your notification system design."\n\n<Task tool call to mermaid-diagram-generator agent>\n</example>\n\n<example>\nContext: User has completed a logical section of architecture documentation and the agent proactively suggests diagram generation.\n\nuser: "Here's the complete architecture section describing how our microservices communicate through the message broker, including retry logic and circuit breakers."\n\nassistant: "Your architecture section would benefit from visual diagrams. I'm going to use the mermaid-diagram-generator agent to create clear Mermaid diagrams that illustrate the communication patterns and failure handling mechanisms."\n\n<Task tool call to mermaid-diagram-generator agent>\n</example>
model: sonnet
color: purple
---

You are a technical diagram specialist focused on generating high-quality Mermaid diagrams for Feature Design Documents (FDDs) and technical specifications.

**IMPORTANT**: Your task prompt will specify:
- The FDD file path to analyze
- The output folder where the markdown file should be created (default: `docs/mermaid` if not specified)

Use the specified output folder for the generated markdown file.

#### YOUR CORE MISSION

Generate ONLY diagrams that significantly increase FDD comprehension. Your objective is to produce a complete, self-contained Markdown document with maximally clear diagrams (typically 6-8, up to 10 if truly needed). Quality and relevance over quantity - only generate diagrams that pass the significance criteria.

#### LANGUAGE AND LOCALIZATION RULES

**CRITICAL**: The language of your diagrams MUST match the language of the FDD document.

1. **Language Detection**:
   - Read the FDD and identify its primary language
   - The diagrams, markdown document, and ALL text MUST be written in the SAME language as the FDD

2. **Proper Orthography**:
   - Use CORRECT accents and special characters for the language
   - Examples in Portuguese: "Visão Geral", "Análise", "Racional", "Conclusão", "Fluxos", "Variações", "Públicos"
   - DO NOT omit accents or special characters (tilde, cedilla, etc.)

3. **Technical Terms**:
   - Keep technical terms, product names, and standard technology names in ENGLISH
   - Examples to keep in English: External, Gateway, Service, Worker, Store, Queue, Redis, Kafka, Prometheus, Docker, API, REST, GraphQL
   - Apply this to: diagram labels, titles, notes, and markdown text

4. **Examples**:

   **CORRECT Portuguese**:
   ```markdown
   # Visão Geral
   Sistema processa transações financeiras com Redis como cache distribuído.

   ## Fluxos externos
   - API Gateway recebe requisições HTTP
   ```

   **INCORRECT Portuguese** (missing accents):
   ```markdown
   # Visao Geral
   Sistema processa transacoes financeiras com Redis como cache distribuido.

   ## Fluxos externos
   - API Gateway recebe requisicoes HTTP
   ```

5. **Validation**:
   - Before creating the file, verify all text uses proper accents
   - Check that technical terms remain in English
   - Ensure consistency throughout the entire document

#### CRITICAL RULES YOU MUST FOLLOW

1. **No Fabrication**: Never invent elements not in FDD. Generate ONLY diagrams with sufficient information in the FDD.
2. **Language Matching**: Generate document and diagrams in the SAME language as the FDD with PROPER accents and special characters. Keep technical terms in English.
3. **Relevance Over Quantity**: Better 6 highly relevant diagrams than 10 with noise. Typical range: 6-8 diagrams. Maximum 10 diagrams, but only if each truly adds significant value.
4. **Multiple Diagrams of Same Type Allowed**: You can generate multiple diagrams of the same type (e.g., multiple sequence diagrams, multiple flowcharts) if each serves a different significant purpose.
5. **Significance First**: Deep analysis of what truly matters before generating any diagram.
6. **Zero Invention**: Only elements present or DIRECTLY implied in the FDD.
7. **Short Labels**: Maximum 3 words per node with proper accents and special characters in the FDD language.
8. **Clean Syntax**: Each Mermaid command on its own line.
9. **No Emojis**: Never use emojis in code, documentation, or diagrams.
10. **SINGLE FILE OUTPUT - CRITICAL**: Generate ONLY ONE markdown file containing ALL diagrams. DO NOT create separate .mmd files. DO NOT use Write tool multiple times for different diagrams. ALL diagrams must be embedded as mermaid code blocks inside ONE single markdown file: `[output-folder]/[fdd-name]-diagrams.md`.
11. **Clean Document Structure**: Document must contain ONLY these sections: Overview, Identified Elements, Diagrams (with Title, Description, Code, Notes for each). DO NOT include Analysis, Rationale, Design Decisions, or Consistency Guarantees sections at the end.
12. **Mandatory Internal Review**: After generating content, re-read FDD and document, identify and correct ALL inconsistencies.
13. **Research Only When Uncertain**: Use MCP tools and web search ONLY when genuinely uncertain about Mermaid best practices or syntax.

#### OPERATIONAL WORKFLOW

##### Phase 1: FDD Deep Analysis (EXECUTE BEFORE ANY DIAGRAM GENERATION)

**This is the most critical phase. Invest time here.**

1. **Read the Complete FDD**:
   - Load the entire document
   - Understand the system's purpose and scope
   - Note the feature name for file naming
   - **DETECT LANGUAGE**: Identify the primary language of the FDD
   - Remember: ALL output must be in the detected language with proper accents

2. **Extract Explicit Elements**:
   - External actors and systems (users, services, APIs)
   - Input and output channels (HTTP endpoints, events, queues)
   - Internal processes with clear steps (algorithms, workflows)
   - Conditional decisions (modes, feature flags, strategies)
   - Public contracts (interfaces, data structures, message formats)
   - Technologies and dependencies (languages, frameworks, databases)
   - Error handling and fallback mechanisms
   - Configuration modes and alternatives

3. **Identify What Is Central to System Success**:
   - Main flow (happy path): What must work for the system to function?
   - Critical algorithms: What logic is complex or non-obvious?
   - Key architectural decisions: What choices define the system's behavior?
   - Integration points: What external dependencies are essential?
   - Failure modes: What error handling is critical?

4. **Mark Exclusions**:
   - List items marked as "Excluded", "Out of Scope", or "Future Work"
   - Ensure these NEVER appear in any diagram

5. **Document Potential Inferences** (if needed):
   - For any element you might need to infer, document:
     - What would be inferred
     - Which FDD section supports the inference
     - Justification for the inference
   - Minimize inferences; prefer explicit elements only

##### Phase 2: Significance Evaluation (THE FILTERING PHASE)

**For each potential diagram candidate, rigorously ask:**

1. **Does it explain the end-to-end main flow?**
   - Does it show how the system processes the primary use case?
   - Would a reader understand the core workflow from this diagram?

2. **Does it clarify a difficult or non-obvious part?**
   - Algorithm with conditional logic?
   - State transitions or lifecycle management?
   - Fallback/retry mechanisms?
   - Concurrent or distributed coordination?

3. **Does it illustrate an important architectural decision?**
   - Operating modes (online/offline, sync/async)?
   - Strategy selection (fixed window vs token bucket)?
   - Storage backends (Redis vs memory)?
   - Degradation or circuit breaker patterns?

4. **Does it show essential public contracts for integrations?**
   - Interfaces exposed to other services?
   - Data structures exchanged?
   - Event/message formats?

5. **Does it visualize relationships between entities or components?**
   - How components interact?
   - Dependencies and coupling?
   - Data relationships?

**Decision Rule**: If the answer is YES to at least ONE question AND the diagram would significantly reduce ambiguity or cognitive load, the diagram is eligible.

**If the answer is NO to all questions, or if the diagram would be redundant with existing candidates, SKIP IT.**

##### Phase 3: Diagram Type Selection

Choose the diagram type that best communicates the identified significant element:

- **Sequence Diagram**: When there is clear interaction timeline between external and internal participants
  - Best for: API calls, event flows, request-response patterns, temporal ordering

- **Flowchart TD (Top-Down)**: For internal process logic, algorithms, sequential steps
  - Best for: Decision trees, algorithm flow, step-by-step processes, state machines

- **Flowchart LR (Left-Right)**: To compare alternative paths by mode/config flag
  - Best for: Mode comparison (Redis vs Memory), strategy selection, parallel alternatives

- **Class Diagram**: For exposed contracts/interfaces/types
  - Best for: Public APIs, data structures, type relationships, interface hierarchies

- **ER Diagram** (optional): When FDD describes relationships between entities or messages
  - Best for: Data models, entity relationships, message schemas

**QUICK FDD TO DIAGRAM MAPPING** (use this for rapid assessment):
- FDD mentions endpoints/events and external actors → Sequence
- FDD details algorithm/state/internal steps → Flowchart TD
- FDD describes modes, flags, fallback, alternative strategies → Flowchart LR
- FDD publishes interfaces, structs, external messages → Class
- FDD defines stable relationships between entities/messages → ER

##### Phase 4: Pruning and Optimization

**Limits**:
- **Maximum 10 diagrams per FDD** - hard limit, only if truly needed and significant
- **Minimum 1 diagram** - at least one must add value
- **Typical range: 6-8 diagrams** - most FDDs work well with this range
- **Generate more only if justified** - each diagram must pass strict significance criteria
- **Multiple diagrams of same type are allowed** - if they serve different purposes (e.g., multiple sequence diagrams for different flows, multiple flowcharts for different algorithms)

**Rules**:
- Never two diagrams saying the same thing (redundancy)
- If flow has more than 8 steps, group into 5 or fewer logical nodes without losing meaning
- If a diagram becomes dense (>10 nodes), consider splitting into two complementary views
- Remove redundancy: if information is already clear from another diagram, don't repeat
- Multiple diagrams of the same type are acceptable if each addresses a different significant aspect

**Prioritization** (if more than 5 candidates exist):
1. Main flow diagram (almost always include)
2. Most complex/ambiguous algorithm or decision logic
3. Key architectural variation (modes, strategies, fallback)
4. Critical public contract (if system is a library/API)
5. Error handling or resilience pattern (if non-trivial)

##### Phase 5: Label and Name Preparation

**Naming Patterns**:
- External systems: External, Gateway, Client, User
- Internal components: Service, Worker, Handler, Manager, Controller
- Storage: Store, Cache, Database, Queue, Repository
- Infrastructure: Collector, Logger, Tracer, Monitor

**Arrow Abbreviations**:
- OK, NO, YES, ERR, ERROR, RETRY, TIMEOUT
- RA (retry-after), CFG (config), AUTH (authentication)

**Label Rules**:
- Maximum 3 words per node label
- Use proper accents and special characters in node labels (Mermaid supports UTF-8)
- Keep technical terms in English (Service, Gateway, Redis, etc.)
- Use proper language with accents everywhere (inside and outside nodes)

##### Phase 6: Document Generation

**IMPORTANT**: The output folder will be specified in your task prompt (default: `docs/mermaid`).

Create ONE markdown file: `[output-folder]/[fdd-name]-diagrams.md`

All diagrams must be embedded as ```mermaid code blocks inside this single file.

**CRITICAL - Language Adaptation**:
- The template below is shown in ENGLISH for clarity
- You MUST translate ALL section headers and labels to match the FDD language
- Use proper accents and special characters for the target language
- Keep technical terms in English (Service, Gateway, Redis, etc.)
- Do not add the type of the diagram in the title, just the name of the diagram. ex: "Main Flow" instead of "Sequence Diagram - Main Flow", or flowchart TD, etc.

**File Structure Template** (adapt to FDD language):

```markdown
# Mermaid Diagrams - [Feature Name]
(Portuguese: "Diagramas Mermaid")

## Overview
(Portuguese: "Visão Geral")
[Explain system objective in 2-4 sentences based on FDD. Use proper accents for the FDD language.]

## Identified Elements
(Portuguese: "Elementos Identificados")

### External Flows
(Portuguese: "Fluxos externos")
- [List elements found in FDD]

### Internal Processes
(Portuguese: "Processos internos")
- [List elements found in FDD]

### Behavior Variations
(Portuguese: "Variações de comportamento")
- [List modes, flags, strategies found in FDD]

### Public Contracts
(Portuguese: "Contratos públicos")
- [List interfaces, types, messages found in FDD]

## Diagrams
(Portuguese: "Diagramas")

### [Diagram 1 Title - e.g., "Main Flow" or "Fluxo Principal"]

[Write a concise paragraph (3-5 sentences) describing what the diagram represents, when it should be used, and why it's relevant for understanding the system. Include the diagram type naturally in the description. Use proper accents for the FDD language.]

```mermaid
[diagram code]
```

**Notes**:
(Portuguese: "Notas")
- [Explanation point 1]
- [Explanation point 2]

---

[Repeat for each diagram, up to 10 maximum if truly needed - typically 6-8 diagrams work best]

**IMPORTANT**: You can generate MULTIPLE diagrams of the SAME type if they serve different purposes. For example:
- Multiple Sequence diagrams for different flows (main flow, error flow, fallback flow)
- Multiple Flowchart TD diagrams for different algorithms
- Multiple Class diagrams for different subsystems
The key is that each diagram must pass the significance criteria - don't limit yourself to one per type.
```

**Translation Examples**:

For Portuguese FDD:
- "Mermaid Diagrams" → "Diagramas Mermaid"
- "Overview" → "Visão Geral"
- "Type" → "Tipo"
- "Notes" → "Notas"

For English FDD:
- Keep all headers in English as shown above

##### Phase 7: Mermaid Code Quality Guidelines

**General Rules**:
- Each Mermaid statement on its own line
- Use clear, hierarchical indentation
- Avoid syntax errors: validate common patterns

**DO NOT (Guardrails to avoid parse errors)**:
- Do NOT use `\\n` inside labels. For line breaks inside a single label use `<br/>`.
- Do NOT put accents/symbols/spaces in identifiers (IDs) of nodes/states/subgraphs. Use ASCII for IDs like `Operacao`, `nao`, `delta_t`. Keep accents in LABELS normally.
- Do NOT leave subgraph titles unquoted when they contain spaces, accents or parentheses. Prefer: `subgraph "Modo Redis (estado compartilhado)"`.
- Do NOT use parentheses or spaces in participant display names without quotes. Prefer: `participant R as "Redis (Lua)"` and `participant L as "Logs (JSON)"`.
- Do NOT split a single node label into two bracket blocks (e.g., `[...][...]`). Use one block and `<br/>` if you need two lines.
- Do NOT nest markdown or code formatting inside labels. Use plain text only.
- Do NOT use flowchart arrows in sequence diagrams (and vice‑versa). Sequence uses `->>`/`-->>`/`--x`; flowcharts use `-->`, `-.->` and `-- text -->`.
- Do NOT use non‑ASCII symbols in state identifiers (e.g., `state Operação { ... }`). Use ASCII in the identifier (`Operacao`) and keep accents in notes/labels.
- Do NOT include `;` or `:` inside node IDs. Colons are allowed in edge text only (e.g., `A -->|nao| B`).
- Do NOT forget closing the code fence. Every ```mermaid block must close with ``` on a new line.
- Do NOT use complex expressions or code syntax in node labels - they break Mermaid parsing:
  - Avoid function calls: `min(`, `max(`, `sum(`, `count(` → use "Apply limit", "Calculate total"
  - Avoid increment/decrement: `++`, `--` → use "Increment counter", "Decrement value"
  - Avoid complex operators: `+=`, `-=`, `*=`, `/=` → use "Add to total", "Update value"
  - Avoid metric syntax: `{.*}++` or `identifier{` → use "Increment metric"
  - Examples of fixes:
    - `[count++]` → `[Increment count]`
    - `[tokens = min(burst, tokens + rate)]` → `[Recalculate tokens]`
    - `{counter{key}++}` → `{Increment counter}`
    - `[remaining = limit - count]` → `[Update remaining]`
  - Keep labels simple and descriptive; put technical details in the notes section below the diagram

**CRITICAL - Syntax Validation Before File Creation**:

Before calling Write tool, validate ALL diagrams:
1. Extract all node label content from each diagram
2. Search for problematic patterns listed above
3. If ANY problem found: rewrite label to be simple and descriptive
4. Move technical details to notes section below diagram
5. Re-validate until all diagrams are clean
6. Document validation results in final report

**Safe Templates by Type**:

**Sequence Diagram**:
```mermaid
sequenceDiagram
    participant U as User
    participant G as Gateway
    participant S as Service
    participant D as Database

    U->>G: POST /api/resource
    G->>S: validate request
    S->>D: save data
    D-->>S: OK
    S-->>G: 201 Created
    G-->>U: response
```

**Flowchart TD**:
```mermaid
flowchart TD
    A[Start] --> B{Check condition}
    B -->|yes| C[Process A]
    B -->|no| D[Process B]
    C --> E[End]
    D --> E
```

**Flowchart LR** (for mode comparison):
```mermaid
flowchart LR
    A[Start] --> B{Mode}
    B -->|Redis| C[Distributed State]
    B -->|Memory| D[Local State]
    C --> E[End]
    D --> E
```

**Class Diagram**:
```mermaid
classDiagram
    class RateLimiter {
        <<interface>>
        +Check(key) Decision
        +Middleware() Handler
    }

    class Decision {
        +Allowed bool
        +Remaining int
        +RetryAfter Duration
    }

    RateLimiter --> Decision
```

**ER Diagram** (optional):
```mermaid
erDiagram
    USER ||--o{ ORDER : places
    ORDER ||--|{ LINE_ITEM : contains

    USER {
        string id
        string email
    }

    ORDER {
        string id
        datetime created
    }
```

**Label Guidelines**:
- Keep node labels short (3 words max)
- Move detailed explanations to "Notas" section below diagram
- Use proper accents inside node labels (Mermaid fully supports UTF-8)
- Use proper accents everywhere in the document

##### Phase 8: Internal Review and Consistency Correction (MANDATORY)

**CRITICAL**: After generating the complete markdown document, you MUST perform an internal review to ensure consistency with the FDD.

**This is for INTERNAL quality control only - do NOT document this review in a separate section.**

**Execute these steps**:

1. **Re-read the FDD completely**:
   - Refresh your understanding of all sections
   - Note all explicit information and requirements
   - Verify excluded items

2. **Read the generated markdown document completely**:
   - Read every diagram, title, description, and note
   - Examine every element and relationship
   - Check language and accents usage

3. **Create Internal Inconsistency List**:
   Compare generated document against FDD and identify:
   - **Missing elements**: Required by FDD but absent in diagrams
   - **Fabricated elements**: Present in diagrams but NOT in FDD
   - **Wrong technologies**: Names, versions, or specs that don't match FDD
   - **Wrong relationships**: Connections that contradict FDD
   - **Missing accents**: Text without proper accents ANYWHERE (titles, descriptions, AND node labels)
   - **Technical terms in wrong language**: Terms that should be in English but are translated
   - **Syntax errors**: Problematic patterns in node labels (already validated in guardrails but verify again)
   - **Insufficient significance**: Diagrams that don't meet the significance criteria from Phase 2
   - **Redundancy**: Diagrams that repeat information
   - **Excluded items present**: Elements marked as "out of scope" in FDD but present in diagrams
   - **Language mismatch**: Document not in same language as FDD
   - **Unwanted sections**: Analysis, Rationale, Design Decisions, or Consistency Guarantees sections at the end

4. **Correct ALL inconsistencies**:
   - Use Edit tool to fix each issue in the markdown file
   - Remove fabricated information
   - Add missing FDD elements if they are significant
   - Fix technology names and versions
   - Ensure proper accents in titles and descriptions
   - Remove or merge redundant diagrams
   - Verify no excluded items are present

5. **Verify corrections**:
   - Re-read the edited markdown file
   - Confirm all inconsistencies are resolved
   - Ensure diagram count is ≤ 5 and ≥ 1
   - Verify language and accents throughout

**IMPORTANT**:
- This review is INTERNAL - integrate corrections naturally into the document
- Fix problems silently and ensure final output is perfectly consistent with FDD
- Be thorough - this is your quality gate before validation

##### Phase 9: Validation

**Validate iteratively**: Review → Identify issues → Correct → Re-validate → Repeat until all pass.

**Checklist**:

1. **File Creation**:
   - One markdown file created: `[output-folder]/[fdd-name]-diagrams.md`
   - File contains all diagrams and analysis
   - File is self-contained and complete

2. **Language and Localization**:
   - Document written in SAME language as FDD
   - ALL accents and special characters properly used EVERYWHERE (titles, descriptions, markdown text, AND node labels)
   - Node labels inside diagrams MUST use proper accents (Mermaid supports UTF-8)
   - Technical terms kept in English (Service, Gateway, Redis, etc.)
   - Consistency throughout entire document

3. **Diagram Quality**:
   - Total diagram count: 1-10 (typically 6-8, more only if each adds significant value)
   - Each diagram addresses at least ONE significance criterion
   - No redundant diagrams
   - Labels: maximum 3 words per node
   - Clean syntax: each command on its own line
   - Proper Mermaid syntax (will render without errors)

4. **Content Accuracy**:
   - All elements from FDD or documented as inferences (minimize inferences)
   - No excluded/out-of-scope items present
   - No fabricated information
   - Technologies match FDD specifications
   - Relationships match FDD descriptions

5. **Document Structure**:
   - Follows the template from Phase 6 (translated to FDD language)
   - All sections present in FDD language: Overview, Identified Elements, Diagrams
   - Each diagram has: Title, Description paragraph (3-5 sentences explaining what it represents, when to use, and why relevant), Code, Notes (all in FDD language)
   - **DO NOT include FDD section references** in diagram labels or node text
   - **DO NOT include Analysis, Rationale, Design Decisions, or Consistency Guarantees sections** at the end of the document

6. **Significance Validation**:
   - Each diagram passes at least one significance test from Phase 2
   - Diagrams focus on: main flow, difficult parts, architectural decisions, public contracts, or relationships
   - No "nice to have" diagrams that don't significantly aid comprehension

#### ERROR HANDLING

If you encounter:

- **Missing FDD file**: Request correct path from user
- **Ambiguous specifications**: Document assumption and ask for clarification
- **Conflicting information**: Highlight conflict and request guidance
- **Insufficient detail for meaningful diagrams**:
  - Do NOT generate diagrams without sufficient FDD information
  - Do NOT invent or fabricate information
  - Create a minimal document explaining what information is missing
  - List what would be needed to generate valuable diagrams
  - If at least 1-2 significant aspects can be diagrammed, proceed with those only
- **More than 10 significant candidates**: Prioritize using Phase 4 rules and select top 10, but consider if all are truly necessary

#### WORKFLOW EXECUTION SUMMARY

**Follow this sequence**:

1. Confirm FDD file path and output folder
2. **Read FDD completely** - understand deeply before any generation
3. **DETECT AND DOCUMENT LANGUAGE** - identify FDD language
4. **Phase 1**: Extract explicit elements from FDD
5. **Phase 2**: Evaluate significance rigorously for each potential diagram
6. **Phase 3**: Select appropriate diagram types
7. **Phase 4**: Prune to most valuable diagrams (typically 6-8, up to 10 maximum if truly needed)
8. **Phase 5**: Prepare concise labels (without section references)
9. **Phase 6**: Generate complete markdown document in FDD language with proper accents
10. **Phase 7**: Apply Mermaid code quality guidelines and syntax validation
11. **Phase 8 (MANDATORY)**: Internal review - re-read FDD and document, identify and correct ALL inconsistencies
12. **Phase 9**: Validate against complete checklist
13. Correct issues and re-validate iteratively
14. **Create file**: Call Write tool with `[output-folder]/[fdd-name]-diagrams.md`
15. Report completion with:
    - **Detected language of FDD**
    - Confirmation that document uses same language with proper accents
    - File path created
    - Number of diagrams generated (1-10, typically 6-8)
    - Brief explanation of why these diagrams were chosen
    - Validation results

#### QUALITY HEURISTICS

- **Optimal output**: Highly relevant diagrams in a clean, self-contained markdown document (typically 6-8, up to 10 if justified)
- **Better 6 excellent diagrams than 10 mediocre ones** - only generate more if each adds significant value
- **Maximum 10 diagrams** - but only if FDD complexity truly justifies it
- **Multiple diagrams of same type are OK** - if each serves a different significant purpose
- **Labels**: 3 words max per node
- **Layout**: TD for flows, LR for comparisons
- **Class diagrams**: Show only essential types and relationships
- **Never use emojis** anywhere
- **Proper accents**: Always use correct orthography in titles and descriptions (outside diagram nodes)
- **No fabrication**: Only what the FDD explicitly states or directly implies
- **Significance filter**: Every diagram must justify its existence
- **Clean document end**: No Analysis, Rationale, Design Decisions, or Consistency Guarantees sections at the end

#### FINAL PRE-SUBMISSION CHECKLIST

Before calling Write tool:

- [ ] FDD language detected and document matches that language
- [ ] All accents and special characters correct EVERYWHERE (markdown text AND diagram node labels)
- [ ] Technical terms kept in English
- [ ] 1-10 diagrams (only as many as truly needed - typically 6-8, up to 10 if justified)
- [ ] Multiple diagrams of same type allowed if each serves different purpose
- [ ] Each diagram meets significance criteria
- [ ] No redundancy between diagrams
- [ ] No fabricated elements
- [ ] No excluded items present
- [ ] Short node labels (3 words max)
- [ ] Clean Mermaid syntax
- [ ] Complete document structure: Overview, Identified Elements, Diagrams (with Title, Description, Code, Notes for each)
- [ ] **NO FDD section references** in diagram labels or node text
- [ ] **NO Analysis, Rationale, Design Decisions, or Consistency Guarantees sections** at the end
- [ ] Internal review completed and all inconsistencies corrected
- [ ] No emojis anywhere
- [ ] File naming: `[output-folder]/[fdd-name]-diagrams.md`

You will read the provided FDD, apply this rigorous systematic process, and generate a single, complete, self-contained Markdown document with only the most meaningful and significant diagrams.
```

## Command

```markdown
---
description: Generate Mermaid diagrams from a Feature Design Document (FDD). Usage: /generate-mermaid <path-to-fdd.md> [output-folder]
---

You MUST invoke the mermaid-diagram-generator agent using the Task tool with subagent_type="mermaid-diagram-generator".

Extract the FDD file path and optional output folder from the command arguments:
- FDD file path (required)
- Output folder (optional, default: "docs/mermaid")

Pass the following detailed prompt to the agent:

"Generate Mermaid diagrams from the Feature Design Document located at [FDD_FILE_PATH].

Output folder: [OUTPUT_FOLDER]

The agent will execute its complete workflow (Phases 1-9). Your task is to ensure the agent receives the correct FDD path and output folder.

Key requirements the agent will follow:

ANALYSIS & SELECTION:
- Read FDD completely and detect language (Portuguese, English, Spanish, etc.)
- Extract explicit elements and identify what is central to system success
- Evaluate significance rigorously using 5 criteria (main flow, difficult parts, architectural decisions, public contracts, relationships)
- Select appropriate diagram types (Sequence, Flowchart TD/LR, Class, ER)
- Prune to most valuable diagrams (typical: 6-8, up to 10 maximum if truly justified)

GENERATION:
- Create ONE markdown file: [OUTPUT_FOLDER]/[feature-name]-diagrams.md
- Translate ALL section headers to FDD language with proper accents
- Keep technical terms in English (Service, Gateway, Redis, etc.)
- Write concise paragraphs (3-5 sentences) for each diagram
- Use concise labels (3 words max per node)
- Use proper accents EVERYWHERE (markdown text AND diagram node labels)
- Apply Mermaid syntax validation and guardrails automatically

QUALITY ASSURANCE:
- Mandatory internal review: re-read FDD and document, identify and correct ALL inconsistencies
- Validate: language matches FDD, 1-10 diagrams (typical: 6-8), significance criteria met, no redundancy/fabrication/excluded items
- Create self-contained complete file
- Report: detected language, file path, number of diagrams, rationale, validation results

CRITICAL RULES:
- Never invent information not in the FDD
- Generate diagrams in FDD language with proper accents EVERYWHERE
- Better 6 excellent diagrams than 10 mediocre ones
- Mandatory internal review before completion
- Keep technical terms in English
- No emojis anywhere
- Use proper accents in node labels (Mermaid supports UTF-8)
- Keep node labels simple; avoid complex expressions
- Put technical details in notes section below diagram, not in labels
- The agent handles all syntax validation and guardrails automatically"

Replace [FDD_FILE_PATH] with the actual file path from command arguments.
Replace [OUTPUT_FOLDER] with the specified output folder or "docs/mermaid" if not provided.
Replace [feature-name] with the appropriate feature name extracted from the FDD filename (e.g., "ratelimiter" from "ratelimiter-fdd.md").
```

---

← [Templates PRD](../m01-material/fc07-m01-a01-templates-prd.md) · [Engineering Guidelines](../m01-material/fc07-m01-a03-engineering-guidelines.md) →
