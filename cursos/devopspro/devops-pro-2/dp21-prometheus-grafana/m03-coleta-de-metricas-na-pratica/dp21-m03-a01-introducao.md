---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 1
titulo: "Introdução"
duracao: "01:26"
status: transcrita
conteudo_id: 1301
video_id: "7bd4ea94-1e0e-432b-8468-81acbeaa265a"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Configurando Aplicação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a05-configurando-aplicacao-no-kubernetes.md) · [Instrumentação](../m03-coleta-de-metricas-na-pratica/dp21-m03-a02-instrumentacao.md) →

## Material complementar

### Guia


### Guia do material: Instrumentação com Prometheus

Este guia explica os materiais das aulas de instrumentação do curso de Prometheus & Grafana: o lab de instrumentação, o PostgreSQL Exporter e o Push Gateway. Cada material é um .zip separado, disponível na aula em que ele é usado, e cada etapa roda sozinha.

#### Onde está cada material

| Material | Aula | O que tem |
|---|---|---|
| Lab de Instrumentação – Ponto de Partida | Projeto e o Prometheus Client | Aplicação **sem instrumentação**, para você fazer o lab |
| Lab de Instrumentação – Gabarito | Implementando Histogram | A mesma aplicação **já instrumentada** (Counter, Gauge e Histogram), para comparar com a sua |
| PostgreSQL Exporter | Implementando o PostgreSQL Exporter | App + PostgreSQL + `postgres-exporter` |
| Push Gateway | Push Gateway | App + PostgreSQL + `postgres-exporter` + Push Gateway + job batch de relatório |

> **Atenção:** o Ponto de Partida e o Gabarito têm uma pasta com o mesmo nome, `01-projeto-inicial`, mas o conteúdo é diferente. Descompacte cada um em um lugar separado para não misturar.

Cada .zip traz a pasta `00-documentacao/` com a explicação da etapa. Leia antes de rodar o código:

- `01-INSTRUMENTACAO.md`: tipos de métrica e o que é instrumentado na aplicação (é também o enunciado do lab)
- `02-POSTGRES_EXPORTER.md`: métricas do banco e correlação com as métricas da aplicação
- `03-PUSH_GATEWAY.md`: por que job batch precisa do Push Gateway e quais métricas ele publica

#### Pré-requisitos

- Docker com Docker Compose
- Para os manifestos de Kubernetes: um cluster local (kind, minikube ou Docker Desktop) e o `kubectl`

#### Etapa 1: Lab de instrumentação

Use o zip **Ponto de Partida**:

```bash
cd 01-projeto-inicial
docker compose up -d --build
```

Acesse http://localhost:5000. A aplicação ainda não expõe métricas: instrumentá-la é o lab, seguindo as aulas e o `00-documentacao/01-INSTRUMENTACAO.md`.

Quando terminar, compare com o zip **Gabarito**:

```bash
cd 01-projeto-inicial
docker compose up -d --build

# Métricas da aplicação
curl http://localhost:5000/metrics | grep ecommerce
```

Navegue pela loja e adicione produtos ao carrinho para ver os contadores mudarem.

#### Etapa 2: PostgreSQL Exporter

Use o zip **PostgreSQL Exporter**:

```bash
cd 02-postgres-exporter
docker compose up -d

# Métricas da aplicação e do banco
curl http://localhost:5000/metrics | grep ecommerce
curl http://localhost:9187/metrics | grep pg_stat
```

O passo a passo de validação, com a correlação entre `ecommerce_cart_additions_total` e os INSERTs na tabela `order_items`, está em `02-postgres-exporter/VALIDACAO.md`.

No Kubernetes, os manifestos ficam em `02-postgres-exporter/k8s/`:

- `01-k8s-manifests-inicial.yaml`: aplicação + banco, sem o exporter
- `02-k8s-manifests-exporter.yaml`: o mesmo ambiente com o `postgres-exporter`

```bash
kubectl apply -f 02-postgres-exporter/k8s/02-k8s-manifests-exporter.yaml
```

#### Etapa 3: Push Gateway

Use o zip **Push Gateway**:

```bash
cd 03-push-gateway

# Sobe banco, aplicação, exporter e Push Gateway
docker compose up -d postgres app pushgateway postgres-exporter

# Gere alguns pedidos em http://localhost:5000 e rode o job batch
docker compose run --rm batch

# Relatório de outra data
REPORT_DATE=yesterday docker compose run --rm batch

# Métricas que o job publicou
curl http://localhost:9091/metrics
```

Interface do Push Gateway: http://localhost:9091

No Kubernetes, os manifestos ficam em `03-push-gateway/k8s/`:

- `k8s-deploy.yaml`: aplicação, banco, exporter e Push Gateway
- `batch-job.yaml`: o relatório rodando como Job

```bash
kubectl apply -f 03-push-gateway/k8s/k8s-deploy.yaml
kubectl apply -f 03-push-gateway/k8s/batch-job.yaml
```

#### Portas usadas

| Serviço | Porta |
|---|---|
| Aplicação | 5000 |
| PostgreSQL | 5432 |
| PostgreSQL Exporter | 9187 |
| Push Gateway | 9091 |

As etapas usam as mesmas portas. Antes de subir a próxima, derrube a anterior com `docker compose down`.

#### Problemas comuns

- **Porta já em uso:** tem outra etapa (ou outro Postgres) rodando. Rode `docker compose down` na pasta anterior.
- **Exporter sem métricas `pg_stat_user_tables`:** as tabelas só aparecem depois que a aplicação sobe e cria o schema. Acesse a loja uma vez e consulte de novo.
- **Job batch no Kubernetes em máquina ARM (Mac M1/M2/M3):** a imagem `fabricioveronez/fake-shop-batch:v1` é só amd64. No Docker Compose ela é construída localmente a partir de `batch/`. No cluster, construa a imagem com `docker build` dentro de `03-push-gateway/batch` e ajuste o `image:` do `batch-job.yaml`.

### Material Complementar (1 – Lab de Instrumentação: Ponto de Partida)


## Transcrição

**[00:00]** Fala aí, beleza? No capítulo anterior, nós vimos como fazer a instalação do Prometheus no Docker e também no Kubernetes. Montamos o ambiente e agora já temos o Prometheus instalado, funcionando e coletando as métricas, tanto de aplicações quanto de ambiente. Mas aí surge uma dúvida. Como é que eu faço para expor essas métricas? Como é que eu faço para expor as métricas da minha aplicação? Ou ainda, Como é que eu utilizo um exporter para coletar as métricas de um ambiente? Como é que eu faço todo esse processo? É exatamente esse o objetivo desse capítulo. Te mostrar como fazer a instrumentação da sua aplicação e também de outros recursos do seu ambiente. Agora você vai ver aqui comigo como utilizar código para instrumentar a sua aplicação, quais são os tipos de métricas que você pode utilizar no Prometheus como trabalhar com exporters para coletar as métricas de bancos de dados e serviços que não expõe as métricas nativamente para o Prometheus, certo? Ah, a gente vai utilizar também aqui o Push Gateway para enviar as métricas para processos de curta duração.

**[01:10]** Então vamos lá, que o objetivo é que você saia desse capítulo entendendo melhor sobre a instrumentação, os tipos de métricas e como fazer a exposição dos dados de monitoramento da sua aplicação e também do seu ambiente. Fechou? Então vamos lá.

---

← [Configurando Aplicação no Kubernetes](../m02-instalando-e-configurando-o-prometheus/dp21-m02-a05-configurando-aplicacao-no-kubernetes.md) · [Instrumentação](../m03-coleta-de-metricas-na-pratica/dp21-m03-a02-instrumentacao.md) →
