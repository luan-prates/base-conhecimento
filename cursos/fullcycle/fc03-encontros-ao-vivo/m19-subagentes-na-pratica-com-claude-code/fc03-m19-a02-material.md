---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Encontros Ao Vivo"
modulo: "Subagentes na prática com Claude Code - 15/01/2026"
aula: 2
titulo: "Material"
duracao: ""
status: material
conteudo_id: 17337
video_id: ""
temas: []
---

# Material

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Encontros Ao Vivo](../fc03-encontros-ao-vivo.md) › [Subagentes na prática com Claude Code - 15/01/2026](fc03-m19-subagentes-na-pratica-com-claude-code.md)

← [Aula ao vivo - 15/01/2026](../m19-subagentes-na-pratica-com-claude-code/fc03-m19-a01-aula-ao-vivo-15-01-2026.md) · [Aula ao vivo - 29/01/2026](../m20-loop-agent-27-01-2026/fc03-m20-a01-aula-ao-vivo-29-01-2026.md) →

Material: <https://github.com/devfullcycle/mba-ia-live-devops-claude-code/>

## Conteúdo do material

### Encontros Tech

Aplicacao web para gerenciamento de eventos tecnicos, desenvolvida com Flask e PostgreSQL.

#### Imagem Docker

```
fabricioveronez/encontros-tech-labs
```

#### Requisitos

- Python 3.12+
- PostgreSQL 16+
- Docker (opcional)
- Kubernetes (opcional)

#### Configuracao

Copie o arquivo de exemplo e ajuste as variaveis:

```bash
cp src/.env.example src/.env
```

Variaveis principais:

| Variavel | Descricao | Padrao |
|----------|-----------|--------|
| DATABASE_URL | URL de conexao PostgreSQL | postgresql://postgres:postgres123@localhost:5432/encontros_tech |
| HOST | Host da aplicacao | 0.0.0.0 |
| PORT | Porta da aplicacao | 8000 |
| DEBUG | Modo debug | false |
| LOG_LEVEL | Nivel de log | INFO |

#### Executando Localmente

```bash
cd src
pip install -r requirements.txt
python main.py
```

Acesse: http://localhost:8000

#### Executando com Docker

```bash
# Build
docker build -t encontros-tech ./src

# Run (necessita PostgreSQL disponivel)
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql://user:pass@host:5432/encontros_tech \
  encontros-tech
```

#### Deploy no Kubernetes

```bash
kubectl apply -f k8s/deployment-erro01.yaml
```

O manifest inclui:
- PostgreSQL (Deployment + Service)
- Aplicacao (Deployment com 2 replicas + LoadBalancer Service)
- Secrets para credenciais

#### Testes

```bash
cd src
pytest tests/ -v
```

#### API Endpoints

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| GET | /api/events/ | Lista eventos |
| POST | /api/events/ | Cria evento |
| GET | /api/events/by-token/{token} | Busca evento por token |
| PUT | /api/events/by-token/{token} | Atualiza evento |

#### Metricas

Prometheus metrics disponiveis em `/metrics`.

---

← [Aula ao vivo - 15/01/2026](../m19-subagentes-na-pratica-com-claude-code/fc03-m19-a01-aula-ao-vivo-15-01-2026.md) · [Aula ao vivo - 29/01/2026](../m20-loop-agent-27-01-2026/fc03-m20-a01-aula-ao-vivo-29-01-2026.md) →
