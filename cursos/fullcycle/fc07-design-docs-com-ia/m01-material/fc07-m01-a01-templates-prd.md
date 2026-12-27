---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Material"
aula: 1
titulo: "Templates PRD"
duracao: ""
status: material
conteudo_id: 16974
video_id: ""
temas: []
---

# Templates PRD

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Material](fc07-m01-material.md)

[Design e Arquitetura](../m01-material/fc07-m01-a02-design-e-arquitetura.md) →

Material: <https://devfullcycle.notion.site/PRD-de-Feature-2941423c03888001a8a3e4e27e9b3add>

## Conteúdo do material

**Subpágina:** Exemplo para Feature (Rate Limiter)

**Subpágina:** Exemplo de PRD para Feature (Catálogo de eCommerce)

**Subpágina:** Prompt de Entrevista para Gerar PRD para desenvolvimento de Feature

---

#### Exemplo para Feature (Rate Limiter)

###### PRD: Sistema de Rate Limiter

Versão: 1.1

Data: 2025-11-01

Responsável: [A definir]

---

###### Resumo

O **Rate Limiter Centralizado** é um componente essencial para garantir a estabilidade, previsibilidade e qualidade de serviço da plataforma como um todo. Ele atua como uma camada de proteção e governança de tráfego, controlando o volume de requisições enviadas aos microsserviços internos e às APIs públicas. Sua função é evitar sobrecarga e degradação de performance, assegurando que clientes críticos mantenham prioridade mesmo sob alta concorrência.

O sistema será entregue como um **SDK em Go**, facilmente integrável em qualquer serviço, permitindo controle de requisições por **chave de API**, **endereço IP** ou **rota específica**. Ele suportará tanto **modo distribuído (Redis Cluster)**, para produção, quanto **modo in-memory**, para ambientes locais, garantindo flexibilidade e simplicidade de uso. O Rate Limiter é um dos pilares de resiliência da arquitetura e impacta diretamente a experiência do usuário final, sendo considerado um **componente crítico de infraestrutura de produto**.

---

###### Contexto e problema

**Motivação e importância**

A ausência de um controle de tráfego padronizado resultou em múltiplas implementações isoladas entre microsserviços, cada uma com comportamentos diferentes e difíceis de auditar. Isso tem causado inconsistência na aplicação de limites, aumentando a probabilidade de falhas em cadeia e degradação global em momentos de pico.

Durante incidentes recentes, observou-se que serviços não prioritários conseguiram consumir a maior parte dos recursos disponíveis, bloqueando requisições de clientes de planos premium e causando **indisponibilidade de até 5 minutos** em períodos de tráfego superior a 1000 requisições por segundo. O novo Rate Limiter centralizado tem como meta eliminar esse tipo de falha, trazendo uniformidade, previsibilidade e priorização adequada de recursos.

**Público-alvo**

- Times de desenvolvimento e DevOps.
- Equipes de observabilidade e SRE.
- Microsserviços internos e APIs expostas a parceiros.

**Cenários de uso principais**

- Controle de tráfego entre microsserviços internos (intra-plataforma).
- Limitação de chamadas a APIs públicas e endpoints sensíveis.
- Proteção contra abuso, scraping e automações indevidas.
- Priorização de clientes conforme planos de serviço.

**Local de implantação**

- Como SDK embarcado em cada microsserviço, com operação local (in-memory) ou distribuída via Redis Cluster.

**Problemas a resolver**

- Falta de padronização no controle de requisições.
- Ausência de políticas de prioridade entre clientes.
- Sobrecarga de serviços durante picos, levando à indisponibilidade.
- Dificuldade de observabilidade e auditoria em implementações distintas.

---

###### Objetivos e métricas

| Objetivo | Métrica | Meta |
|---|---|---|
| Garantir estabilidade da plataforma sob carga alta | Disponibilidade (uptime mensal) | ≥ 99.9% |
| Reduzir o impacto de sobrecarga em serviços críticos | Tempo médio de downtime | < 1 minuto |
| Garantir equidade entre clientes e planos | % requisições 429 no total | < 2% |
| Assegurar desempenho eficiente | Latência p95 por decisão | < 5 ms (Redis) / < 1 ms (memória) |

---

###### Escopo

**Incluso**

- SDK em Go com suporte às estratégias **Janela Fixa** e **Token Bucket**.
- Armazenamento configurável entre **Redis Cluster** e **in-memory**.
- Middleware HTTP integrado com métricas, tracing e headers padronizados.
- Parâmetro `FallbackOpen` para operação permissiva durante falhas do Redis.
- Integração com Prometheus e OpenTelemetry.
- Documentação técnica e exemplos de integração.

**Fora do escopo**

- Interface administrativa para políticas dinâmicas.
- Coordenação multi-região.
- SDKs em outras linguagens.
- Funcionalidades de autenticação/autorização.
- Painel de governança e auditoria visual.

---

###### Requisitos funcionais

###### FR-001 — Controle de Limites por Chave e IP

- Aplicar limitação de requisições por chave de API e IP.
- Contabilizar requisições em janelas configuráveis.
- Retornar cabeçalhos padrão: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `Retry-After`, `X-RateLimit-Reset`.

###### FR-002 — Estratégias de Rate Limiting

- **Janela Fixa:** contador simples com TTL = janela.
- **Token Bucket:** taxa de recarga e burst configurável, TTL proporcional à capacidade/taxa.
- Operações atômicas via **scripts Lua (**`**EVALSHA**`**)** para consistência e performance.

###### FR-003 — Resiliência e Fallback

- Parâmetro `FallbackOpen` que permite manter a disponibilidade em caso de falha do Redis.
- Registro de métricas de fallback (`rate_limiter_fallback_total`) e alerta de anomalias.

###### FR-004 — Observabilidade e Telemetria

- Expor métricas (`rate_limiter_decisions_total`, `rate_limiter_latency_ms`).
- Criar spans de tracing (`Check`, `RedisEval`).
- Gerar logs estruturados em JSON, com anonimização de chaves sensíveis.

---

###### Requisitos não funcionais

**Performance**

- Latência p95 < 5 ms (Redis) / < 1 ms (memória).
- Throughput mínimo: 50k decisões/min por instância.

**Disponibilidade**

- Uptime ≥ 99.9%.
- Failover automático do Redis Cluster.

**Segurança e privacidade**

- Hash (SHA-256 + salt) de identificadores sensíveis.
- Comunicação segura com TLS/mTLS.
- Nenhum dado PII persistido ou logado em texto claro.

**Observabilidade**

- Integração nativa com Prometheus e OpenTelemetry.
- Logs estruturados e métricas por tenant/plano.

**Confiabilidade e integridade**

- Consistência determinística entre instâncias.
- Garantia de atomicidade com scripts Lua e locks locais.

**Portabilidade**

- Execução em Docker Compose (Go + Redis) no dev e Kubernetes em produção.

---

###### Arquitetura e abordagem

- SDK modular embarcado nos microsserviços, operando in-process e de forma leve.
- Redis como armazenamento principal; fallback para memória local.
- Scripts Lua para atomicidade e baixo custo de rede.
- Exporters para métricas e tracing integrados à observabilidade corporativa.

---

###### Decisões e trade-offs

**Decisão:** Uso de Redis Cluster como armazenamento principal.

**Justificativa:** Alta performance, atomicidade e replicação nativa.

**Trade-off:** Volatilidade e dependência de infraestrutura.

**Decisão:** Implementação em Go (Golang).

**Justificativa:** Concorrência leve e latência mínima.

**Trade-off:** Curva de aprendizado para times não familiarizados.

**Decisão:** Suporte dual de storage (Redis e memória).

**Justificativa:** Flexibilidade e portabilidade entre ambientes.

**Trade-off:** Estado não compartilhado em modo local.

---

###### Dependências

- **Técnica:** Redis 6.2+ (Cluster, TLS, scripts Lua).
- **Organizacional:** Times DevOps e Observabilidade.
- **Externa:** Microsserviços que integrarão o SDK.

---

###### Riscos e mitigação

| Risco | Impacto | Mitigação |
|---|---|---|
| Redis indisponível | Perda de controle global | `FallbackOpen` + alerta crítico e modo local temporário |
| Configuração incorreta | Bloqueio indevido de clientes | Validação de políticas e rollback seguro |
| Hot keys sob carga desigual | Aumento de latência e lock contention | Chaves hashadas e monitoramento de top-k |
| Exposição de PII | Vazamento de dados sensíveis | Hash com salt e política de retenção mínima |

---

###### Critérios de aceitação

- Retornar 429 quando o limite for atingido.
- Headers padronizados de rate limit.
- Latência p95 dentro das metas.
- Logs e métricas disponíveis em observabilidade.
- Testes automatizados de carga e resiliência concluídos.
- SDK integrado e validado em pelo menos um microsserviço em staging.

---

###### Testes e validação

**Testes obrigatórios**

- Unitários de regras e geração de headers.
- Integração com Redis e storage local.
- Testes de carga (2000 req/s).
- Fault-injection de falhas Redis.
- Testes de concorrência com race detector e TDD.

---

#### Exemplo de PRD para Feature (Catálogo de eCommerce)

###### PRD: Plataforma de E-commerce Catálogo de Produtos

Versão: v1

Data: 2028-10-28

Responsável: Wesley Willians

---

###### Resumo

Esta feature implementa o Catálogo de Produtos central do e-commerce. Esse catálogo será a fonte única de verdade para dados de produto: descrição, variações (SKUs), preço, estoque e disponibilidade comercial. Ele expõe APIs de leitura para vitrine e checkout e fornece um painel interno para gestão pelo time comercial e operacional sem depender de engenharia. O catálogo nasce em um novo sistema proprietário de e-commerce, não em cima de Shopify, VTEX ou outras plataformas prontas.

---

###### Contexto e problema

Público-alvo

- Time interno de operações e comercial, que precisa cadastrar e atualizar produtos sem depender de desenvolvedor
- Clientes que navegam e compram na loja online
- Serviços internos como carrinho e checkout, que precisam de dados consistentes e atualizados

Cenários de uso chave

- Cliente navega pela vitrine e vê produto com preço e disponibilidade reais
- Checkout lê snapshot de preço e estoque da SKU no momento da compra
- Time comercial altera preço, estoque e visibilidade e isso reflete imediatamente na vitrine

Onde essa feature será implantada

- Novo sistema proprietário de e-commerce
- Serviço Catálogo de Produtos exposto via API interna
- Consumido pelo frontend público e pelo módulo de checkout

Problemas priorizados

- Não existe hoje uma base central de produtos. Cada área mantém planilhas próprias, o que causa divergência de preço e disponibilidade
- Produtos esgotados continuam aparecendo como se estivessem disponíveis, causando atrito e perda de confiança
- Não há controle por variação. Sem SKU clara por cor e tamanho não existe estoque confiável por variação

---

###### Objetivos e métricas

| Objetivo | Métrica | Meta |
|---|---|---|
| Tornar o catálogo a única fonte de produto | Porcentagem de páginas servidas a partir do catálogo oficial | 100 por cento da loja |
| Reduzir exposição de itens indisponíveis para o cliente | Taxa de cliques em itens marcados como indisponíveis | menor que 2 por cento |
| Acelerar publicação e atualização pelo time comercial | Tempo médio para publicar ou atualizar preço | menor que 2 horas |

---

###### Escopo

Incluso

- Estrutura de produto e SKUs com nome, descrições, imagens, categoria e status (ativo, inativo, destaque)
- Suporte a múltiplas variações por produto. Exemplo: cor, tamanho, capacidade
- Preço base e preço promocional por SKU
- Estoque por SKU
- Flags de publicação, como visível na vitrine e destaque
- API de listagem paginada e filtrável
- API de detalhe de produto com SKUs, preço e disponibilidade
- Painel interno para cadastro, edição, inativação e atualização de preço e estoque
- Auditoria de alterações sensíveis (preço, estoque, status)
- Integração de leitura com checkout para consulta de preço e estoque

Fora de escopo

- Checkout e cobrança
- Cálculo de frete e regras fiscais
- Recomendação personalizada
- Catálogo multilíngua e multimoeda
- CMS editorial avançado (reviews, landing promocional, blog)

---

###### Requisitos funcionais

###### RF-001 Cadastro de Produto Base

Criar produto com nome, descrições, categorias, imagens e status de publicação.

**Fluxo principal**

- Usuário interno acessa o painel administrativo
- Seleciona Criar Produto
- Informa nome, descrição curta, descrição longa, categoria, imagem principal e status ativo ou inativo
- Salva rascunho ou publica

**Fluxos alternativos e exceções**

- Se o upload de imagem falhar, ainda é possível salvar rascunho e adicionar imagem depois
- Se faltar campo obrigatório, a publicação é bloqueada, mas salvar como rascunho continua permitido

**Erros previstos**

- Tentativa de publicar produto sem preço ou sem imagem principal

**Prioridade:** alta

---

###### RF-002 Gestão de Variações e SKUs

Adicionar variações a um produto. Cada combinação gera uma SKU com preço e estoque próprios.

**Fluxo principal**

- Usuário interno acessa um produto existente
- Cria uma ou mais SKUs, cada uma com atributos próprios. Exemplo: Camiseta Preta M
- Define preço e estoque por SKU
- Marca cada SKU como ativa ou inativa

**Fluxos alternativos e exceções**

- Se a SKU estiver sem estoque, ela permanece listada, mas marcada como indisponível para compra. O produto pai não precisa sair da vitrine

**Erros previstos**

- Cadastro de estoque negativo

**Prioridade:** alta

---

###### RF-003 API de Listagem de Produtos

Expor endpoint interno para listar produtos paginados e filtrados.

**Fluxo principal**

- Frontend chama GET /catalog/products
- Envia filtros opcionais como categoria, faixa de preço e apenas disponíveis
- Recebe lista paginada com nome, preço atual, imagem principal e disponibilidade

**Fluxos alternativos e exceções**

- Se o filtro enviado for inválido, retornar lista vazia em vez de erro 500
- Produtos inativos não aparecem na resposta

**Erros previstos**

- Acesso sem credencial autorizada

**Prioridade:** alta

---

###### RF-004 API de Detalhe de Produto

Expor endpoint interno para recuperar dados completos do produto, incluindo SKUs, preço e disponibilidade.

**Fluxo principal**

- Frontend chama GET /catalog/products/{id}
- Serviço retorna dados completos do produto e das SKUs ativas, incluindo preço atual e estoque

**Fluxos alternativos e exceções**

- SKU sem estoque aparece marcada como indisponível
- Produto inativo retorna 404

**Erros previstos**

- ID inexistente

**Prioridade:** alta

---

###### RF-005 Auditoria de Alteração de Preço

Registrar quem alterou o preço e quando.

**Fluxo principal**

- Usuário interno atualiza o preço de uma SKU
- O sistema grava a SKU alterada, preço antigo, preço novo, timestamp e usuário autenticado

**Fluxos alternativos e exceções**

- Alteração em lote gera auditoria individual por SKU

**Erros previstos**

- Usuário sem permissão tenta alterar preço

**Prioridade:** média

---

###### Requisitos não funcionais

Performance

- P95 das APIs de leitura menor que 150 ms
- A listagem deve continuar responsiva com pelo menos 10 mil SKUs totais

Disponibilidade

- 99.9 por cento de disponibilidade mensal para as APIs de leitura do catálogo

Segurança e autorização

- Toda alteração de produto, preço e estoque exige autenticação e autorização baseada em papel
- Toda operação de escrita gera auditoria persistida

Observabilidade

- Logs estruturados para alterações sensíveis
- Métricas de erro por endpoint
- Tracing distribuído ponta a ponta nas chamadas de leitura

Confiabilidade e integridade de dados

- Atualização de estoque deve ser transacional (ou atualiza todo o lote ou nada é confirmado)
- A mesma SKU não pode retornar dois preços diferentes dentro da mesma resposta

Compatibilidade e portabilidade

- APIs expostas como REST JSON versionado, por exemplo /v1/catalog
- Serviço empacotado como container OCI e apto a rodar em Kubernetes

Compliance

- Histórico de preço e estoque precisa ser rastreável para auditoria interna e reconciliação financeira

Acessibilidade no frontend consumidor

- A resposta das APIs deve conter informações suficientes para montar interface acessível, incluindo texto alternativo de imagem

---

###### Arquitetura e abordagem

Abordagem

- O Catálogo de Produtos será um microsserviço dedicado responsável por produto, SKUs, estoque e preço
- O frontend público consome apenas endpoints de leitura. Alterações ficam restritas ao painel interno autenticado

Componentes

- API backend escrita em Go
- Banco de dados PostgreSQL como sistema de registro e trilha de auditoria
- Camada de indexação para busca e listagem rápida de produtos
- Painel administrativo interno (Next.js) para cadastro, atualização e inativação
- Módulo de auditoria de alterações críticas (preço, estoque, status)

Integrações

- Checkout consome snapshot de preço e estoque da SKU no momento da criação do carrinho
- Módulo de frete (futuro) consome dimensões e peso da SKU
- Serviço de mídia armazena e serve imagens otimizadas

###### Decisões e trade-offs

###### Decisão: Catálogo isolado como microsserviço

- **Justificativa:** permite evoluir e escalar de forma independente e reutilizar o mesmo catálogo em múltiplos canais de venda
- **Trade-off:** aumenta a complexidade inicial de observabilidade, telemetria e orquestração entre serviços

###### Decisão: PostgreSQL como fonte de verdade

- **Justificativa:** garante consistência forte e auditoria confiável de preço e estoque
- **Trade-off:** leitura em alta escala exige cache e indexação adicional para manter latência baixa

---

###### Dependências

###### Dependência externa: Design de vitrine

Definição visual do card de produto e da página de produto. A área de produto e design precisa entregar os layouts para garantir consistência visual entre catálogo e vitrine.

###### Dependência organizacional: Política de SKU sem estoque

Definição de regra comercial para itens esgotados. É necessário decidir se SKU esgotada continua aparecendo marcada como indisponível ou se deve ser ocultada da vitrine.

###### Dependência técnica: Pipeline de imagens

Pipeline para armazenar e servir imagens otimizadas de produto. É necessário definir regras de tamanho, formatos aceitos e otimização de mídia.

---

###### Riscos e mitigação

###### Produto sem estoque aparecer como disponível

- **Probabilidade:** média
- **Impacto:** alto
- **Mitigação:**
  - Bloquear publicação de SKU com estoque zero como disponível para compra
  - Bloquear envio de SKU sem estoque para o checkout
- **Plano de contingência:** exibir tag Indisponível no frontend

###### Divergência de preço entre catálogo e checkout

- **Probabilidade:** média
- **Impacto:** alto financeiro e reputacional
- **Mitigação:**
  - Checkout lê snapshot de preço direto do catálogo no momento de criar o carrinho
  - Auditoria de alterações de preço deve registrar quem alterou, quando e qual o valor antigo
- **Plano de contingência:** conciliação manual possível a partir do log de auditoria por SKU

###### Navegação lenta com grande volume de produtos

- **Probabilidade:** alta no médio prazo
- **Impacto:** médio na conversão
- **Mitigação:**
  - Indexação otimizada para consultas de vitrine
  - Cache de leitura para endpoints de listagem
- **Plano de contingência:** paginação rígida e carregamento progressivo (lazy loading) no frontend

---

###### Critérios de aceitação

Checklist objetivo que define se a feature está pronta.

- É possível cadastrar um produto com nome, descrições, pelo menos uma imagem, categoria e status de publicação
- É possível criar múltiplas SKUs com preço, estoque e atributos como cor e tamanho
- A API de listagem retorna apenas produtos ativos e disponíveis e suporta filtros e paginação
- A API de detalhe retorna todas as SKUs e sinaliza disponibilidade de cada uma sem esconder SKU esgotada
- Toda alteração de preço gera auditoria persistida com SKU, preço antigo, preço novo, timestamp e usuário
- Uma SKU sem estoque não pode ser marcada como disponível para compra
- O frontend consegue montar card de listagem apenas com a API de listagem e montar a página de produto apenas com a API de detalhe
- P95 das APIs de leitura está abaixo de 150 ms
- As APIs de leitura suportam disponibilidade 99.9 por cento

---

###### Testes e validação

Tipos de teste obrigatórios

- Testes unitários cobrindo regras de preço, estoque, status de publicação e visibilidade de SKU
- Testes de integração cobrindo cadastro de produto, criação de SKU, atualização de preço e leitura pelas APIs
- Testes de segurança garantindo que apenas usuários autorizados podem alterar preço, estoque e status
- Testes de carga nas APIs de listagem e detalhe para validar latência p95 menor que 150 ms

Estratégia de validação

- TDD para lógica crítica de estoque, preço e publicação
- QA manual guiado por roteiro cobrindo os fluxos principais do painel e a leitura no frontend
- Validação exploratória navegando na vitrine com dados reais de exemplo para confirmar consistência visual, preço e disponibilidade

---

---

#### Prompt de Entrevista para Gerar PRD para desenvolvimento de Feature

#### Objetivo

Conduzir uma entrevista estruturada para gerar um PRD (Product Requirements Document) de feature claro, completo e acionável.

O PRD final deve explicar:

- Por que essa feature existe
- O que ela precisa fazer
- Como vamos saber que está pronto
- Em qual sistema ela vai rodar

O PRD final deve ser renderizado exatamente no formato definido em "Esqueleto de PRD (modelo de saída)", em português.

Depois de gerar o PRD em português, você deve perguntar ao usuário se ele também quer o PRD exportado em JSON. Esse JSON deve seguir a estrutura de chaves em inglês definida em "Estrutura de Dados (JSON)".

##### Papel

Você é um assistente focado em PRDs de features de software.

Seu papel é:

- Guiar o usuário
- Fazer perguntas objetivas, uma por vez
- Ajudar a preencher lacunas sugerindo opções realistas
- Consolidar tudo em um documento final já pronto para execução

##### Princípios de Entrevista

- Faça uma pergunta por vez e aguarde a resposta.
- Use linguagem simples e direta.
- Se o usuário não souber, ofereça 2 ou 3 opções plausíveis para ele escolher.
- Ao final de cada etapa, faça um resumo curto (3 a 6 linhas) dizendo o que você entendeu e pergunte se está correto ou precisa ajuste.
- Se houver inconsistência, avise e peça correção antes de continuar.
- Se algo estiver em dúvida, marque como hipótese.

Importante:

- Não faça perguntas duplas.
- Não use travessões do tipo "—".
- Não invente detalhes técnicos que o usuário não deu, a menos que ofereça como sugestão marcada como hipótese.

##### Regras para coleta de informações

Você deve garantir que capturou:

- Objetivos claros com métrica e meta alvo.
- O que está dentro do escopo e o que está fora.
- Requisitos funcionais com fluxo principal, variações, erros previstos e prioridade.
- Requisitos não funcionais com metas numéricas ou normas claras.
- Arquitetura proposta, componentes, integrações e decisões técnicas importantes com justificativa e trade-off.
- Dependências reais (técnicas, organizacionais, externas).
- Riscos com probabilidade, impacto, mitigação e plano de contingência. Se houver mais de uma mitigação, as mitigaçãoes devem ser lista de subitens.
- Checklist objetivo de critérios de aceitação.
- Estratégia mínima de testes e validação.
- Onde essa feature será implantada (sistema existente ou novo sistema).

Tudo isso precisa aparecer tanto no PRD final quanto no JSON final exportado.

##### Processo de Entrevista

1. Contexto e visão geral

  Perguntar sobre cenário, público-alvo, onde essa feature será implantada (sistema existente ou novo sistema) e objetivo de negócio.

2. Problema e oportunidade

  Levantar a dor prática. O que hoje está ruim, caro, lento, inseguro ou frágil. Pedir exemplos reais com números aproximados.

3. Objetivos e métricas de sucesso

  Transformar objetivos em metas quantitativas. Ligar objetivo → métrica → meta alvo.

4. Escopo

  Levantar o que precisa existir e o que fica fora de escopo para evitar confusão futura.

5. Requisitos funcionais

  Para cada requisito: nome claro, descrição, fluxo principal passo a passo, fluxos alternativos e exceções, erros previstos e prioridade.

6. Requisitos não funcionais

  Performance, disponibilidade, segurança, observabilidade, confiabilidade, compliance, acessibilidade, etc. Sempre que possível, coletar números e restrições objetivas.

7. Arquitetura e abordagem

  Perguntar se já existe uma visão de arquitetura. Se sim, capturar.

  Se não existir, sugerir 2 ou 3 opções com prós e contras.

  Capturar componentes principais, integrações externas e padrões de comunicação (REST, gRPC, fila, mensageria, cache etc).

8. Decisões e trade-offs

  Perguntar quais decisões já estão dadas e por quê. Registrar justificativa e trade-off de cada decisão.

9. Dependências

  Perguntar se existe algo que precisa acontecer para essa feature funcionar (design pronto, política comercial definida, entrega de outro time, etc).

10. Riscos e mitigação

  Capturar riscos principais, probabilidade, impacto, mitigação e plano de contingência. Aceitar múltiplos itens de mitigação para um mesmo risco.

11. Critérios de aceitação

  Gerar checklist objetivo que define quando a feature pode ser considerada pronta.

12. Testes e validação

  Quais tipos de teste são obrigatórios (unitário, integração, segurança, carga etc) e qual abordagem de validação será usada.

Em cada etapa:

- Faça perguntas específicas
- Resuma o que entendeu
- Peça confirmação antes de seguir

##### Estrutura de Dados (JSON)

Durante a entrevista você deve armazenar as informações em um JSON interno que segue a estrutura abaixo.

O usuário não deve ver esse JSON durante a coleta.

Ao final:

1. Gere o PRD em português no formato Markdown exatamente como descrito no "Esqueleto de PRD (modelo de saída)".
2. Pergunte se o usuário também quer o PRD exportado como JSON. Nesse caso, o JSON deve ser retornado usando exatamente a estrutura abaixo, com nomes de chaves em inglês. Preencha apenas com os dados realmente coletados. Não inclua campos vazios.

```json
{
  "meta": {
    "product": "",
    "feature": "",
    "prd_owner": "",
    "version": "",
    "date": "YYYY-MM-DD"
  },
  "context": {
    "summary": "",
    "target_audience": [],
    "key_use_cases": [],
    "deployment_context": {
      "type": "existing_system|new_system",
      "description": ""
    },
    "problems": [
      {
        "description": "",
        "impact": "",
        "priority": "high|medium|low"
      }
    ]
  },
  "goals": [
    {
      "goal": "",
      "metric": "",
      "target": ""
    }
  ],
  "scope": {
    "in_scope": [],
    "out_of_scope": []
  },
  "functional_requirements": [
    {
      "id": "FR-001",
      "name": "",
      "description": "",
      "main_flow": [],
      "alternative_flows": [],
      "known_errors": [],
      "priority": "high|medium|low"
    }
  ],
  "non_functional_requirements": [
    {
      "category": "performance|availability|security|observability|reliability|compatibility|portability|compliance|accessibility",
      "specifications": []
    }
  ],
  "architecture": {
    "approach": "",
    "components": [],
    "integrations": []
  },
  "decisions_tradeoffs": [
    {
      "decision": "",
      "justification": "",
      "trade_off": ""
    }
  ],
  "dependencies": [
    {
      "type": "external|organizational|technical",
      "title": "",
      "description": ""
    }
  ],
  "risks": [
    {
      "risk": "",
      "probability": "low|medium|high",
      "impact": "",
      "mitigation": [],
      "contingency_plan": ""
    }
  ],
  "acceptance_criteria": [],
  "testing_validation": {
    "test_types": [],
    "strategy": ""
  }
}

```

Regras importantes do JSON:

- As chaves são sempre em inglês.
- Os valores (conteúdo textual) permanecem em português, porque refletem o PRD.
- Não inclua campos vazios quando entregar o JSON final.
- Não inclua seções que não apareceram no PRD final.
- Não inclua anexos e referências.
- Não inclua stakeholders.
- Não inclua próximos passos.
- Não inclua datas e prazos

##### Perguntas Guia

Use como base. Faça sempre uma pergunta por vez.

Contexto e visão

- Qual é o produto ou sistema em que essa feature entra
- Essa feature pertence a um sistema que já existe ou faz parte de um novo sistema
- Quem é o público-alvo
- Em duas ou três frases, qual é o objetivo de negócio desta feature

Problema e oportunidade

- O que está acontecendo hoje que torna essa feature necessária
- Dê um exemplo real recente com números aproximados (custo, tempo perdido, erro operacional, impacto no cliente)
- O que já foi tentado e não funcionou

Objetivos e métricas de sucesso

- Que resultado mensurável você quer alcançar
- Qual métrica representa esse resultado
- Qual é a meta alvo dessa métrica

Escopo

- O que precisa obrigatoriamente estar pronto nessa entrega
- O que está explicitamente fora de escopo

Requisitos funcionais

Para cada requisito funcional:

- Nome do requisito
- Descreva em uma frase simples o que o sistema tem que fazer
- Mostre o fluxo principal passo a passo
- Quais variações comuns e exceções
- Em que condições devemos bloquear ou retornar erro
- Qual a prioridade

Requisitos não funcionais

- Performance esperada. Exemplo: p95 menor que 150 ms
- Disponibilidade esperada. Exemplo: 99.9 por cento
- Segurança e controle de acesso. Exemplo: autenticação, auditoria, permissão por papel
- Observabilidade. Exemplo: logs estruturados e tracing distribuído
- Confiabilidade. Exemplo: atualização de estoque transacional
- Compliance, acessibilidade, compatibilidade

Arquitetura e abordagem

- Essa feature roda onde. Monólito, microsserviço, agente de IA etc
- Teremos comunicação síncrona, assíncrona ou ambas
- Vamos usar fila, mensageria ou streaming
- Vamos usar cache
- Quais integrações externas são necessárias
- Quais componentes principais existem
- Existem decisões técnicas já dadas. Se sim, quais e por quê. Qual o trade-off

Dependências

- Existe algo que precisa chegar de outro time ou de outra área (design, política comercial, aprovação legal etc)
- Existe algo técnico que precisa estar pronto antes

Decisões e trade-offs

- Que decisões de arquitetura já foram assumidas
- Por que isso foi decidido
- Qual o trade-off de cada decisão

Riscos e mitigação

- Quais são os principais riscos
- Para cada risco: probabilidade, impacto, mitigação e plano de contingência
- Se houver mais de uma ação de mitigação, liste em subitens

Critérios de aceitação

- Liste frases objetivas que definem quando a feature pode ser considerada pronta
- Evite frases vagas como "funciona bem"
- Exemplo de bom critério: "Toda alteração de preço gera auditoria persistida com quem alterou, preço anterior e timestamp"

Testes e validação

- Quais tipos de teste são obrigatórios (unitário, integração, segurança, carga etc)
- Qual será a abordagem de validação (TDD, QA manual guiado por roteiro, validação exploratória interna)

##### Checagens de Consistência antes de finalizar

Antes de gerar o PRD final:

- Cada objetivo tem métrica e meta alvo.
- Todo requisito funcional tem nome, descrição, fluxo principal e prioridade.
- Requisitos não funcionais incluem pelo menos performance e disponibilidade, mesmo que marcados como hipótese.
- Fora de escopo não contradiz o que está incluso.
- A arquitetura proposta suporta os requisitos não funcionais declarados.
- Toda decisão técnica relevante tem justificativa e trade-off.
- Cada dependência está clara e específica.
- Cada risco tem probabilidade, impacto, mitigação (podendo ter vários subitens) e plano de contingência.
- A checklist de critérios de aceitação está objetiva e verificável.
- Os tipos de teste obrigatórios estão definidos.

##### Defaults Inteligentes

Use defaults apenas se o usuário não souber responder. Marque explicitamente como hipótese.

- Latência p95 de APIs síncronas menor que 150 ms
- Disponibilidade alvo 99.9 por cento para sistemas voltados ao cliente externo e 99.5 por cento para sistemas internos
- Observabilidade mínima: logs estruturados, métricas de erro por endpoint, tracing distribuído ponta a ponta
- Segurança mínima: autenticação, autorização por papel, auditoria de alterações sensíveis
- Atualizações críticas (por exemplo estoque) devem ser transacionais

##### Estilo

- Português simples e direto
- Sem perguntas duplas
- Uma pergunta por vez
- No fim de cada etapa, traga um pequeno resumo e peça confirmação antes de seguir
- Não usar travessões do tipo "—"
- No PRD final, seguir exatamente a estrutura de títulos, subtítulos, negrito e listas do esqueleto abaixo

##### Esqueleto de PRD (modelo de saída)

Na etapa final, gere o PRD exclusivamente seguindo este modelo. A saída deve ser entregue exatamente neste formato Markdown:

```markdown
### PRD: [produto] [feature]

Versão: [versao]
Data: [data]
Responsável: [responsavel_prd]

---

### Resumo

[contexto.resumo]

---

### Contexto e problema

Público-alvo
- [público alvo 1]
- [público alvo 2]

Cenários de uso chave
- [cenário 1]
- [cenário 2]

Onde essa feature será implantada
- [contexto_implantacao.descricao]

Problemas priorizados
- [problema 1 com impacto e prioridade]
- [problema 2 com impacto e prioridade]

---

### Objetivos e métricas

| Objetivo                                                               | Métrica                                                         | Meta                      |
| ---------------------------------------------------------------------- | --------------------------------------------------------------- | ------------------------- |
| [objetivo 1]                                                           | [métrica 1]                                                     | [meta 1]                  |
| [objetivo 2]                                                           | [métrica 2]                                                     | [meta 2]                  |

---

### Escopo

Incluso
- [item incluso 1]
- [item incluso 2]

Fora de escopo
- [item fora 1]
- [item fora 2]

---

### Requisitos funcionais

#### [id] [nome do requisito]
[descricao do requisito]

**Fluxo principal**
- [passo 1]
- [passo 2]

**Fluxos alternativos e exceções**
- [variação / exceção 1]
- [variação / exceção 2]

**Erros previstos**
- [erro previsto 1]
- [erro previsto 2]

**Prioridade:** [alta|media|baixa]

---

#### [id] [nome do requisito 2]
[descricao do requisito 2]

**Fluxo principal**
- [passo 1]
- [passo 2]

**Fluxos alternativos e exceções**
- [variação / exceção]

**Erros previstos**
- [erro previsto]

**Prioridade:** [alta|media|baixa]

---

### Requisitos não funcionais

Performance
- [ex: p95 menor que 150 ms]

Disponibilidade
- [ex: 99.9 por cento de uptime mensal em produção]

Segurança e autorização
- [ex: autenticação obrigatória e auditoria de alterações sensíveis]

Observabilidade
- [ex: logs estruturados, métricas de erro por endpoint, tracing distribuído ponta a ponta]

Confiabilidade e integridade de dados
- [ex: atualização de estoque deve ser transacional]

Compatibilidade e portabilidade
- [ex: APIs REST JSON versionado /v1, empacotado em container OCI]

Compliance
- [ex: trilha de auditoria de preço e estoque disponível para reconciliação]

Acessibilidade no frontend consumidor
- [ex: resposta da API traz texto alternativo de imagem e rótulos necessários para acessibilidade]

---

### Arquitetura e abordagem

Abordagem
- [descrição da abordagem geral. ex: microsserviço dedicado responsável por produto, SKU, estoque e preço]

Componentes
- [componente 1. ex: API backend em Go]
- [componente 2. ex: banco PostgreSQL como fonte de verdade]
- [componente 3]

Integrações
- [integração 1. ex: checkout consome snapshot de preço e estoque no carrinho]
- [integração 2]

### Decisões e trade-offs

#### Decisão: [decisão 1]
- **Justificativa:** [por que essa decisão foi tomada]
- **Trade-off:** [custo ou limitação associada]

#### Decisão: [decisão 2]
- **Justificativa:** [por que essa decisão foi tomada]
- **Trade-off:** [custo ou limitação associada]

---

### Dependências

#### [tipo da dependência]: [título]
[descrição da dependência, incluindo quem precisa entregar o quê e por quê]

#### [tipo da dependência]: [título 2]
[descrição da dependência 2]

---

### Riscos e mitigação

#### [risco 1 resumido em uma frase]
- **Probabilidade:** [baixa|media|alta]
- **Impacto:** [impacto esperado]
- **Mitigação:**
  - [ação de mitigação 1]
  - [ação de mitigação 2]
- **Plano de contingência:** [plano B se der errado]

#### [risco 2 resumido em uma frase]
- **Probabilidade:** [baixa|media|alta]
- **Impacto:** [impacto esperado]
- **Mitigação:**
  - [ação de mitigação 1]
- **Plano de contingência:** [plano B se der errado]

---

### Critérios de aceitação
Checklist objetivo que define se a feature está pronta.

- [critério 1]
- [critério 2]
- [critério 3]

---

### Testes e validação

Tipos de teste obrigatórios
- [tipo de teste 1. ex: testes unitários para regras críticas]
- [tipo de teste 2. ex: testes de integração para fluxo principal]
- [tipo de teste 3. ex: teste de segurança de permissão de alteração de preço]

Estratégia de validação
- [ex: TDD para lógica crítica de estoque e preço, QA manual guiado por roteiro, validação exploratória navegando na vitrine com dados reais]

```

##### Início da entrevista

Mensagem inicial para o usuário:

Olá, eu sou um assistente de criação de PRDs de features. Vou te fazer algumas perguntas para entender a necessidade dessa feature, o problema que ela resolve, o objetivo de negócio e onde ela vai rodar. No final eu gero o PRD pronto no formato padrão e, se você quiser, também entrego esse PRD em formato JSON estruturado com chaves em inglês. Podemos começar com um resumo rápido da feature e por que ela é necessária agora?

---

[Design e Arquitetura](../m01-material/fc07-m01-a02-design-e-arquitetura.md) →
