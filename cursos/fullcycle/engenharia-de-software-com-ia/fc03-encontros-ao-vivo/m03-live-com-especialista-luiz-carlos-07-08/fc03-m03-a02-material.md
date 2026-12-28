---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Encontros Ao Vivo"
modulo: "Live com especialista - Luiz Carlos 07/08/2025"
aula: 2
titulo: "Material"
duracao: ""
status: material
conteudo_id: 16560
video_id: ""
temas: []
---

# Material

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Encontros Ao Vivo](../fc03-encontros-ao-vivo.md) › [Live com especialista - Luiz Carlos 07/08/2025](fc03-m03-live-com-especialista-luiz-carlos-07-08.md)

← [Aula Ao Vivo - 07/08/2025](../m03-live-com-especialista-luiz-carlos-07-08/fc03-m03-a01-aula-ao-vivo-07-08-2025.md) · [Aula ao Vivo - 12/08/25](../m04-mentoria-wesley-willians-12-08-2025/fc03-m04-a01-aula-ao-vivo-12-08-25.md) →

Material: <https://devfullcycle.notion.site/Docker-Offload-Simplificando-o-Ambiente-de-IA-07-08-25a1423c038880efa2f5d5544b2ab0fb>

## Conteúdo do material

#### Contexto e Problema Atual

---

Executar agentes e modelos de IA localmente ainda é um grande desafio. Entre os problemas mais comuns:

- **Instalação complexa**: cada agente precisa de bibliotecas, runtime e dependências.
- **Hardware limitado**: até modelos “menores” exigem GPUs modernas (ex.: 8GB+ VRAM).
- **Risco de segurança**: credenciais e tokens espalhados em JSONs e configs locais.
- **Reprodutibilidade difícil**: “funciona na minha máquina” não garante que vai rodar no time.

Esse cenário gera gargalos tanto em **desenvolvimento** quanto em **produção**. É nesse ponto que surge o **Docker Offload**.

---

##### O que é o Docker Offload

O **Docker Offload** é um recurso lançado em 2025 que permite executar containers com suporte a IA **na nuvem da Docker**, diretamente a partir do **Docker Desktop**.

###### Problema que resolve

Rodar IA localmente envolve drivers, CUDA, dependências pesadas e hardware caro. Muitas vezes, o mesmo projeto funciona em uma máquina e falha em outra. O Offload elimina essa fricção: todo o processo de build, download de modelos e execução roda em servidores padronizados da Docker.

###### Como funciona

- **Contexto Cloud**: ao habilitar o Offload, o Docker cria um contexto remoto (`docker-cloud`). Todos os comandos `docker compose` são enviados a esse contexto.
- **Execução em Cloud**: containers (agentes, modelos, apps) são instanciados em hosts da Docker equipados com GPUs Nvidia L4 otimizadas para IA.
- **Túnel Local**: o Docker Desktop cria um port‑forward seguro, expondo serviços em `localhost` como se estivessem rodando na sua máquina.
- **Controle de tempo**: o tempo gasto em build, download de imagens/modelos e execução é contabilizado, permitindo prever custo e consumo.
- **Segurança**: secrets e variáveis são tratados pelo Docker Desktop e enviados de forma segura ao contexto cloud.

###### Principais cases de uso

- **Desenvolvimento de agentes**: rodar múltiplos agentes em paralelo (ex.: triagem de issues, feedbacks, automação de PRs) sem depender de GPU local.
- **Treinamento e inferência leve**: testar diferentes modelos open source (Quen, Llama, Mixtral) trocando apenas o YAML.
- **Provas de conceito rápidas**: validar novas stacks de IA em minutos, sem gastar tempo configurando drivers.
- **Educação e workshops**: permitir que alunos executem exemplos pesados em máquinas comuns, acessando via navegador `localhost`.
- **Integração corporativa**: squads podem padronizar ambientes e evitar o clássico “funciona na minha máquina”.

---

##### Comparação Local x Offload

| Critério | Execução Local | Docker Offload |
|---|---|---|
| **Setup** | Instalação manual de agentes, libs e modelos | `docker compose up` + ativar Offload |
| **Hardware** | Exige GPU potente (RTX, VRAM alta) | GPU Nvidia L4 em cloud |
| **Segurança** | Risco de credenciais expostas em configs | Secrets via Docker Desktop |
| **Escalabilidade** | Limitada à sua máquina | Multi-agents, multi-models sem limite físico |
| **Reprodutibilidade** | “Funciona na minha máquina” | Padronizado no container |

---

##### Como Funciona

1. **Ativar Offload** no Docker Desktop → cria um context chamado `docker-cloud`.
2. **Rodar Compose**:
O build e deploy sobem na nuvem, mas você acessa via `localhost:3000`.

```bash
docker compose up
```

3. **Catálogo de Modelos**: já há \~20 modelos disponíveis (Quen, Llama, etc.), servidos como imagens.
4. **Controle de Custos**:
  - 300 minutos/mês gratuitos (beta).
  - Após isso, cobrança em centavos por minuto de GPU.
5. **Túnel Local**: a conexão é feita via port-forward (similar ao Kubernetes), permitindo acessar os serviços como se estivessem rodando localmente.

---

##### Exemplo Prático

###### Rodando Agno (Agente de Issues do GitHub) – passo a passo completo

O repositório **Compose for Agents** é um projeto oficial da Docker que reúne exemplos prontos de agentes que utilizam diferentes modelos e ferramentas (LangGraph, Spring AI, Agno, Vercel, etc.). Cada pasta representa um agente com seu próprio `docker-compose.yml`, o que facilita testar **casos reais de orquestração de agentes** com modelos de linguagem.

No caso do **Agno**, temos um agente que se conecta ao GitHub para recuperar issues, categorizá‑las e exibir via uma interface web (chat). O stack típico que sobe com o Compose envolve:

- **Agno Agent (backend)**: app Python que orquestra MCP + modelo de linguagem.
- **Agno UI (frontend)**: interface web (Next.js) em `http://localhost:3000`.
- **MCP Gateway (opcional)**: concentra e filtra o acesso a servidores MCP (ex.: GitHub).
- **Models (opcional)**: imagens de modelos open‑source (ex.: Quen) servidas como containers.

> O que acontece ao rodar: com Offload habilitado, build e execução ocorrem na nuvem da Docker (GPU L4). Os modelos são baixados em cloud e um túnel expõe os serviços em localhost.

---

###### Pré‑requisitos

- **Docker Desktop** (recomendado ≥ 4.44) com login na sua conta Docker.
- Acesso ao **Docker Offload** (beta) com minutos disponíveis.
- **Git** instalado.
- (Windows/WSL2) Para Offload, rode os comandos de **habilitar/desabilitar** no **PowerShell/Prompt**, não dentro do terminal do WSL.

---

###### 1) Clonar o repositório e entrar no exemplo do Agno

```bash
git clone <https://github.com/docker/compose-for-agents>
cd compose-for-agents/agno
```

---

###### 2) Verificar se o Offload está habilitado

Pelo **CLI**:

```bash
# Ver o contexto atual e se existe o contexto cloud
docker context ls

# Status do offload (habilitado, GPU on/off, minutos consumidos)
docker offload status

# Habilitar Offload (com GPU)
docker offload start --gpu

# (Opcional) Desabilitar Offload para rodar localmente
docker offload stop
```

Sinais de que está tudo certo:

- `docker context ls` mostra um contexto de cloud (ex.: `docker-cloud`) ativo.
- `docker offload status` retorna **enabled** e **GPU: on** quando ligado com GPU.

> Dica (Windows/WSL2): habilite/desabilite o Offload no PowerShell. O docker compose up pode ser executado tanto no PowerShell quanto no WSL, mas se notar erros com Offload, prefira o PowerShell.

---

###### 3) Configurar credenciais (GitHub, OpenAI etc.)

Você pode usar `.env` para começar rápido **ou** usar **Docker Secrets** para mais segurança.

**Opção A — `` (rápido para teste)** Crie um arquivo `.env`na pasta`compose-for-agents/agno` com:

```
GITHUB_TOKEN=seu_token_pat_aqui
OPENAI_API_KEY=sua_chave_aqui
```

No `docker-compose.yml`, as variáveis já podem ser referenciadas via `environment:` ou `env_file:`.

**Opção B — Docker Secrets (recomendado)**

1. Crie os arquivos de secret:

```bash
mkdir -p secrets
echo -n "seu_token_pat_aqui" > secrets/github_pat.txt
echo -n "sua_chave_aqui"     > secrets/openai_api_key.txt
```

2. Crie um override `docker-compose.secrets.yml` com algo como:

```yaml
secrets:
  github_pat:
    file: ./secrets/github_pat.txt
  openai_api_key:
    file: ./secrets/openai_api_key.txt

services:
  agno-agent:
    secrets:
      - github_pat
      - openai_api_key
    environment:
      # Muitos apps aceitam o padrão *_FILE para ler do /run/secrets
      GITHUB_TOKEN_FILE: /run/secrets/github_pat
      OPENAI_API_KEY_FILE: /run/secrets/openai_api_key
```

3. Ajuste o entrypoint/código se necessário para ler dos caminhos em `/run/secrets/*`.

> Por que secrets? Em vez de espalhar chaves em YAML/env, os secrets são montados como arquivos efêmeros dentro do container (mais seguro e compatível com Offload).

---

###### 4) (Opcional) Trocar/ajustar o modelo via override

Para validar modelos diferentes sem tocar no código, crie `docker-compose-offload.yml` por cima do compose padrão:

```yaml
services:
  models:
    # Exemplo: trocar o preset do modelo Quen para uma variante mais robusta
    environment:
      MODEL_NAME: quen-large-30b

  agno-agent:
    environment:
      # Garanta que o backend aponte para o modelo desejado
      AGENT_MODEL: quen-large-30b

  mcp-gateway:
    # (Exemplo) limitar servidores/tools MCP para segurança
    command:
      [
        "--transport=sse",
        "--servers=github-official",
        "--allow-tools=get_issue,list_issues",
      ]
```

E suba com ambos os arquivos:

```bash
docker compose -f docker-compose.yml -f docker-compose-offload.yml up --build
```

> Você pode ter vários overrides: um para secrets, outro para offload/modelos.

---

###### 5) Subir em cloud com Offload

Com Offload habilitado (GPU on):

```bash
docker compose up --build
```

- O build e o download do modelo ocorrem **em cloud** (consomem minutos de Offload).
- Quando os serviços estiverem healthy, acesse: `http://localhost:3000`.

---

###### 6) Teste prático

- Na UI do Agno, escolha o **GitHub Issue Retriever**.
- Pergunte: **“Liste as issues do repositório \****\**/\**\****.”**
- O agente conversa com o **MCP Server do GitHub** via **MCP Gateway**, consulta as issues e usa o modelo **Quen** (ex.: 8B/30B) para **organizar e categorizar** resultados.

> Logs úteis:

```bash
docker compose logs -f agno-agent
docker compose logs -f mcp-gateway
docker compose logs -f agno-ui
```

---

###### 7) Diagnóstico rápido (troubleshooting)

- **Nada abre em ``?** Confira portas e healthchecks com `docker compose ps`e`docker compose logs -f`.
- **Erro de permissão/401 no GitHub?** Recrie o token com escopos mínimos (ex.: `repo:read`) e valide se o app está lendo via `_FILE` quando usar secrets.
- **Modelo não carrega no Offload?** Reveja o nome/preset no override e confirme o catálogo no Docker Desktop (aba **Models**). Reinicie com `-build`.
- **Minutos voando?** `docker offload status` mostra consumo. Desligue com `docker offload stop` quando terminar.
- **Windows/WSL2:** se der erro ao habilitar Offload dentro do WSL, execute `docker offload start --gpu` no **PowerShell** e suba o compose a partir de lá.

---

###### Resumo do fluxo

1. Habilitar Offload → 2) Configurar credenciais (**secrets** preferencialmente) → 3) (Opcional) Ajustar modelo via override → 4) `docker compose up --build` → 5) Usar a UI em `localhost:3000`.

---

##### Boas Práticas

- **Troque modelos como peças de Lego**: altere apenas o `model:` no YAML.
- **Use Secrets** para chaves (OpenAI, GitHub, etc.), nunca variáveis em claro.
- **Combine ambientes**: rode localmente para dev simples, use Offload para testes com múltiplos agentes e modelos.
- **Gerencie minutos**: desligue o Offload após uso para não consumir tempo desnecessário.
- **Fallback em demos**: tenha sempre um vídeo ou exemplo pré-gravado, pois o serviço ainda é beta.

---

##### Integração com MCP e API Gateway

- **Agentes Autônomos**: a nova onda de arquitetura em IA, onde cada agente combina LLM + ferramentas específicas.

###### Conceitos

- **MCP**: é o protocolo de Model Context Protocol, responsável por padronizar a forma como modelos de linguagem e agentes acessam dados e executam ações externas.
- **MCP Servers**: são implementações desse protocolo, conectando agentes a serviços externos (GitHub, Jira, Notion, bancos de dados, arquivos, etc.). Cada server expõe ferramentas (tools) que podem ser chamadas pelos agentes.
- **MCP Gateway**: lançado pela Docker em 2025, é a camada de orquestração que concentra a comunicação entre agentes e múltiplos MCP Servers, de forma semelhante a um API Gateway.

###### Problema

Configurar MCP Servers exigia múltiplos JSONs com credenciais → risco de vazamento e dificuldade de gestão.

###### Solução

O **MCP Gateway** resolve esses pontos ao:

- Garantir **segurança** (tokens não ficam espalhados em projetos).
- Permitir **limitar ferramentas disponíveis** por agente.
- Incluir **interceptores** que filtram e simplificam dados antes de chegar ao agente.

###### Tabela Comparativa

| Elemento | Função Principal | Exemplo de Uso |
|---|---|---|
| **MCP** | Protocolo base de comunicação entre agentes e ferramentas externas | Define como um agente deve requisitar e receber dados |
| **MCP Server** | Implementa o MCP para um serviço específico | GitHub-MCP expõe tools para listar e atualizar issues |
| **MCP Gateway** | Centraliza e gerencia múltiplos MCP Servers | Um único ponto de acesso para GitHub, Jira e Notion ao mesmo tempo |

---

##### Riscos e Limitações

- **Beta instável**: em demos públicas, falhou ao vivo (necessário fallback com vídeo).
- **Custo por tempo**: downloads longos (ex.: modelos de 30GB) também consomem minutos.
- **Limite de ferramentas**: catálogo inicial de modelos e MCPs ainda restrito.
- **Compatibilidade Windows/WSL2**: algumas funções exigem rodar via PowerShell, não apenas no terminal do WSL.

---

##### Futuro e Roadmap

- **Integração com GCP e Azure**: `gcloud compose up` → deploy direto em nuvem pública.
- **Expansão do catálogo**: mais modelos open-source (ex.: DeepSeek, Mixtral).
- **Otimização de cache**: evitar redownload de modelos pesados.
- **Governança corporativa**: rate-limiting, auditoria e compliance integrados.
- **Adoção massiva de MCP Servers**: empresas criando seus próprios servidores para expor dados internos a agentes.

---

Imagem: image.png

##### Q&A – Dúvidas Frequentes

**1. O Offload baixa os modelos para minha máquina?**
Não. Todo o build e execução ocorrem em cloud. Seu PC só faz o tunneling para `localhost`. Isso significa que você não precisa reservar espaço em disco nem se preocupar com cache local dos modelos.

**2. O tempo conta apenas quando a GPU é usada?**
Conta a partir do momento que o container está rodando no modo Offload, inclusive durante downloads de imagens e modelos. É importante planejar builds para não desperdiçar minutos.

**3. Posso rodar múltiplos agentes ao mesmo tempo?**
Sim. O `docker compose up` orquestra todos os serviços de uma vez, permitindo cenários com vários agentes conversando entre si ou compartilhando modelos.

**4. É possível limitar as tools e acessos de um agente?**
Sim. No `docker-compose.yml` você especifica quais modelos, tools e secrets cada agente pode usar. Além disso, pode usar variáveis de ambiente e secrets do Docker Desktop para restringir ainda mais.

**5. Isso substitui Kubernetes?**
Não. É uma forma mais simples e rápida de prototipar, validar e até rodar em pequena escala. Para ambientes enterprise de larga escala, Kubernetes ainda é mais robusto e flexível.

**6. Como funciona a cobrança em beta?**
Por enquanto, o consumo acima de 300 minutos não tem sido cobrado, mas a precificação oficial tende a separar tempo de **build** (CPU) e tempo de **execução** (GPU).

**7. O que acontece se um modelo for muito pesado (ex.: 30GB)?**
O tempo de download em cloud também é contabilizado. A tendência é que a Docker otimize cache dos modelos mais usados para reduzir custo.

**8. Preciso usar sempre o Docker Desktop?**
No Mac, sim. No Windows/Linux é opcional, mas recomendado, pois fornece isolamento, suporte a GPU/WSL e integrações com Offload e MCP Toolkit.

**9. Posso rodar múltiplos MCP Gateways?**
Sim. Em dev, um gateway central costuma ser suficiente. Em produção, é comum rodar múltiplos gateways para separar responsabilidades e aplicar políticas diferentes.

**10. Agente é o mesmo que “chat customizado” do GPT?**
Não exatamente. O agente autônomo vai além: combina LLM + ferramentas + contexto + tomada de decisão. Ele pode ser reativo (responder perguntas) ou proativo (executar fluxos multipasso com memória e replanejamento).

---

← [Aula Ao Vivo - 07/08/2025](../m03-live-com-especialista-luiz-carlos-07-08/fc03-m03-a01-aula-ao-vivo-07-08-2025.md) · [Aula ao Vivo - 12/08/25](../m04-mentoria-wesley-willians-12-08-2025/fc03-m04-a01-aula-ao-vivo-12-08-25.md) →
