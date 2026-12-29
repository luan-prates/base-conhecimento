---
tipo: tema
tema: "Docker e Kubernetes"
grupo: "Arquitetura e operação"
---

# Docker e Kubernetes

[Índice](../INDICE.md) · [Minhas notas sobre este tema](../notas/docker-e-kubernetes.md)

_Página gerada: não edite aqui, escreva nas suas notas._


## UniPDS

### Engenharia de Software em IA Aplicada — 20 aulas

**Comece por estas:**

- [KUBERNETES LOCAL: DO DOCKER AO CLUSTER COM MINIKUBE (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a04-kubernetes-local-do-docker-ao-cluster-com.md) — Ferramentas de IA para DevOps, 12:32, 32 menções
- [CLOUD SIMULADA: LOCALSTACK DENTRO DO KUBERNETES (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a06-cloud-simulada-localstack-dentro-do-kubernetes-pt.md) — Ferramentas de IA para DevOps, 10:47, 10 menções
- [KUBERNETES LOCAL: DO DOCKER AO CLUSTER COM MINIKUBE (PT-2)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a05-kubernetes-local-do-docker-ao-cluster-com.md) — Ferramentas de IA para DevOps, 12:42, 8 menções
- [IA OFFLINE COM OLLAMA NO KUBERNETES (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a10-ia-offline-com-ollama-no-kubernetes-pt-1.md) — Ferramentas de IA para DevOps, 08:29, 4 menções
- [CLOUD SIMULADA: LOCALSTACK DENTRO DO KUBERNETES (PT-2)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a07-cloud-simulada-localstack-dentro-do-kubernetes-pt.md) — Ferramentas de IA para DevOps, 09:38, 3 menções
- [IA OFFLINE COM OLLAMA NO KUBERNETES (PT-2)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a11-ia-offline-com-ollama-no-kubernetes-pt-2.md) — Ferramentas de IA para DevOps, 06:45, 2 menções
- [INTERFACE DO AGENTE: DASHBOARDS COM STREAMLIT NO KUBERNETES (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a08-interface-do-agente-dashboards-com-streamlit-no.md) — Ferramentas de IA para DevOps, 09:49, 3 menções
- [INTERFACE DO AGENTE: DASHBOARDS COM STREAMLIT NO KUBERNETES (PT-2)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a09-interface-do-agente-dashboards-com-streamlit-no.md) — Ferramentas de IA para DevOps, 08:36, 2 menções

**Também falam do tema:**

- [DOCKERIZAÇÃO: CRIANDO O ARTEFATO DE IA IMUTÁVEL (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a01-dockerizacao-criando-o-artefato-de-ia-imutavel-pt.md) — Ferramentas de IA para DevOps, 11:41, 27 menções
- [INDO ALÉM EM SERVICORES MCP: DIFERENTES TRANSPORTS E IDEIAS PARA SEU PRÓXIMO SERVIDOR](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d03-model-context-protocol-mcp/m07/d03-m07-a02-indo-alem-em-servicores-mcp-diferentes-transports.md) — Model Context Protocol (MCP), 04:41, 7 menções
- [DOCKERIZAÇÃO: CRIANDO O ARTEFATO DE IA IMUTÁVEL (PT-3)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a03-dockerizacao-criando-o-artefato-de-ia-imutavel-pt.md) — Ferramentas de IA para DevOps, 05:32, 8 menções
- [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-2)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m08/d06-m08-a02-eficiencia-extrema-no-ciclo-de-entrega-pt-2.md) — Ferramentas de IA para DevOps, 06:21, 7 menções
- [ARQUITETURA ENTERPRISE (PT-3)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a03-arquitetura-enterprise-pt-3.md) — Arquitetura de Sistemas com IA, 20:12, 13 menções
- [TEMPLATE INICIAL E ARQUITETURA + BOAS PRÁTICAS DE ORGANIZAÇÃO DE CÓDIGO E ESTRUTURA DE PROJETO](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d03-model-context-protocol-mcp/m05/d03-m05-a01-template-inicial-e-arquitetura-boas-praticas-de.md) — Model Context Protocol (MCP), 07:53, 6 menções
- [DA AUTOMAÇÃO À INTELIGÊNCIA AGÊNTICA (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m01/d06-m01-a01-da-automacao-a-inteligencia-agentica-pt-1.md) — Ferramentas de IA para DevOps, 11:52, 8 menções
- [O QUE PODEMOS FAZER COM IA EM DEVOPS? (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m13/d06-m13-a12-o-que-podemos-fazer-com-ia-em-devops-pt-1.md) — Ferramentas de IA para DevOps, 08:12, 5 menções
- [WALKING SKELETON E DEPLOY ZERO](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d11-projeto-integrador-capstone-project/m01/d11-m01-a07-walking-skeleton-e-deploy-zero.md) — Projeto Integrador – Capstone Project, 21:02, 13 menções
- [ORQUESTRAÇÃO E SRE ASSISTIDA POR IA (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d06-ferramentas-de-ia-para-devops/m03/d06-m03-a01-orquestracao-e-sre-assistida-por-ia-pt-1.md) — Ferramentas de IA para DevOps, 13:18, 8 menções
- [ARQUITETURA ENTERPRISE (PT-1)](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d08-arquitetura-de-sistemas-com-ia/m05/d08-m05-a01-arquitetura-enterprise-pt-1.md) — Arquitetura de Sistemas com IA, 22:16, 6 menções
- [EXTRAINDO PREFERÊNCIAS DE USUÁRIOS A PARTIR DE INTERAÇÕES DE USUÁRIOS](../cursos/unipds/engenharia-de-software-em-ia-aplicada/d02-apis-de-ia-generativa-e-prompt-engineering/m04/d02-m04-a02-extraindo-preferencias-de-usuarios-a-partir-de.md) — APIs de IA Generativa e Prompt Engineering, 17:47, 6 menções

## Full Cycle

### MBA em Engenharia de Software com IA — 50 aulas

**Comece por estas:**

- [Hands-on: Docker Compose e Manifests Kubernetes](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m02-introducao/fc15-m02-a04-hands-on-docker-compose-e-manifests-kubernetes.md) — DevOps e SRE com IA, 11:54, 30 menções
- [Hands-on: Ambiente local, Dockerfile e Docker Compose](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m02-introducao/fc15-m02-a03-hands-on-ambiente-local-dockerfile-e-docker.md) — DevOps e SRE com IA, 13:04, 30 menções
- [Configurando Docker no projeto](../cursos/fullcycle/engenharia-de-software-com-ia/fc08-desenvolvimento-de-software-e-aplicacoes-com/m07-projeto-pratico-workflow-base/fc08-m07-a06-configurando-docker-no-projeto.md) — Desenvolvimento de Software e Aplicações com IA, 04:52, 14 menções
- [Hands-on: Manifests Kubernetes](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m02-introducao/fc15-m02-a05-hands-on-manifests-kubernetes.md) — DevOps e SRE com IA, 12:16, 16 menções
- [Código e Docker Compose](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m07-observabilidade/fc11-m07-a09-codigo-e-docker-compose.md) — Arquitetura na Era da IA, 05:09, 6 menções
- [Docker MCP Toolkit](../cursos/fullcycle/engenharia-de-software-com-ia/fc16-protocolos-de-comunicacao/m05-producao-e-seguranca/fc16-m05-a03-docker-mcp-toolkit.md) — Protocolos de Comunicação, 17:35, 21 menções
- [Preparação do Ambiente de Desenvolvimento](../cursos/fullcycle/engenharia-de-software-com-ia/fc10-desenvolvimento-de-agentes-com-ia/m01-introducao-ao-desenvolvimento-de/fc10-m01-a04-preparacao-do-ambiente-de-desenvolvimento.md) — Desenvolvimento de Agentes com IA, 04:07, 9 menções
- [Deploy do Serviço](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m05-resposta-a-incidentes/fc15-m05-a03-deploy-do-servico.md) — DevOps e SRE com IA, 11:56, 21 menções

**Também falam do tema:**

- [Introdução](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m02-introducao/fc15-m02-a01-introducao.md) — DevOps e SRE com IA, 07:35, 14 menções
- [Estrutura dos arquivos iniciais](../cursos/fullcycle/engenharia-de-software-com-ia/fc11-arquitetura-na-era-da-ia/m06-rag/fc11-m06-a06-estrutura-dos-arquivos-iniciais.md) — Arquitetura na Era da IA, 03:35, 6 menções
- [Configurando MCP do PostgreSQL](../cursos/fullcycle/engenharia-de-software-com-ia/fc08-desenvolvimento-de-software-e-aplicacoes-com/m07-projeto-pratico-workflow-base/fc08-m07-a20-configurando-mcp-do-postgresql.md) — Desenvolvimento de Software e Aplicações com IA, 08:27, 16 menções
- [Pipeline de Deploy pt5](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m03-ci-cd-seguranca/fc15-m03-a06-pipeline-de-deploy-pt5.md) — DevOps e SRE com IA, 07:48, 10 menções
- [MCP & Langfuse pt2](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a08-mcp-langfuse-pt2.md) — DevOps e SRE com IA, 13:19, 15 menções
- [Hands-on Runbook Operacional](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m02-introducao/fc15-m02-a06-hands-on-runbook-operacional.md) — DevOps e SRE com IA, 11:17, 14 menções
- [Deploy do Fault Injection MCP](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m05-resposta-a-incidentes/fc15-m05-a08-deploy-do-fault-injection-mcp.md) — DevOps e SRE com IA, 16:47, 15 menções
- [Aula Ao Vivo - 07/08/2025](../cursos/fullcycle/engenharia-de-software-com-ia/fc03-encontros-ao-vivo/m03-live-com-especialista-luiz-carlos-07-08/fc03-m03-a01-aula-ao-vivo-07-08-2025.md) — Encontros Ao Vivo, 2:22:42, 140 menções
- [Instrumentação e Consultas pt1](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a04-instrumentacao-e-consultas-pt1.md) — DevOps e SRE com IA, 13:35, 15 menções
- [Iniciando com PgVector](../cursos/fullcycle/engenharia-de-software-com-ia/fc18-nivelamento-introducao-ao-langchain/m07-data-loading-e-rag/fc18-m07-a05-iniciando-com-pgvector.md) — Nivelamento: Introdução ao LangChain, 06:55, 8 menções
- [Tentantiva de subir ambiente](../cursos/fullcycle/engenharia-de-software-com-ia/fc08-desenvolvimento-de-software-e-aplicacoes-com/m02-quick-start/fc08-m02-a03-tentantiva-de-subir-ambiente.md) — Desenvolvimento de Software e Aplicações com IA, 04:32, 10 menções
- [Ferramentas & Prática (Postmortem Generator)](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m05-resposta-a-incidentes/fc15-m05-a06-ferramentas-pratica-postmortem-generator.md) — DevOps e SRE com IA, 08:57, 8 menções
- [MCP & Langfuse pt4](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a10-mcp-langfuse-pt4.md) — DevOps e SRE com IA, 09:51, 10 menções
- [Conceitos, Arquitetura & Hands-on](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m02-introducao/fc15-m02-a02-conceitos-arquitetura-hands-on.md) — DevOps e SRE com IA, 12:12, 12 menções
- [Pipeline de Deploy pt3](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m03-ci-cd-seguranca/fc15-m03-a04-pipeline-de-deploy-pt3.md) — DevOps e SRE com IA, 08:45, 9 menções
- [Feedback do projeto e ajustes nas rules](../cursos/fullcycle/engenharia-de-software-com-ia/fc08-desenvolvimento-de-software-e-aplicacoes-com/m08-projeto-pratico-workflow-base/fc08-m08-a10-feedback-do-projeto-e-ajustes-nas-rules.md) — Desenvolvimento de Software e Aplicações com IA, 10:04, 11 menções
- [Skill com MCP](../cursos/fullcycle/engenharia-de-software-com-ia/fc17-ia-labs/m01-skills/fc17-m01-a17-skill-com-mcp.md) — IA Labs, 17:40, 16 menções
- [Ferramentas & Prática (Conectar MCP's)](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m05-resposta-a-incidentes/fc15-m05-a05-ferramentas-pratica-conectar-mcp-s.md) — DevOps e SRE com IA, 12:13, 9 menções
- [Introdução](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m03-ci-cd-seguranca/fc15-m03-a01-introducao.md) — DevOps e SRE com IA, 05:40, 5 menções
- [Agente de Troubleshooting Operacional](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m05-resposta-a-incidentes/fc15-m05-a02-agente-de-troubleshooting-operacional.md) — DevOps e SRE com IA, 07:37, 6 menções
- [Aula ao vivo - 15/01/2026](../cursos/fullcycle/engenharia-de-software-com-ia/fc03-encontros-ao-vivo/m19-subagentes-na-pratica-com-claude-code/fc03-m19-a01-aula-ao-vivo-15-01-2026.md) — Encontros Ao Vivo, 2:08:03, 84 menções
- [Avaliando implementação da fase 02](../cursos/fullcycle/engenharia-de-software-com-ia/fc08-desenvolvimento-de-software-e-aplicacoes-com/m10-projeto-pratico-workflow-base-rpi/fc08-m10-a24-avaliando-implementacao-da-fase-02.md) — Desenvolvimento de Software e Aplicações com IA, 15:53, 14 menções
- [MCP & Langfuse pt3](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a09-mcp-langfuse-pt3.md) — DevOps e SRE com IA, 11:09, 7 menções
- [LAB: Deploy e Gateway parte 1](../cursos/fullcycle/engenharia-de-software-com-ia/fc16-protocolos-de-comunicacao/m05-producao-e-seguranca/fc16-m05-a04-lab-deploy-e-gateway-parte-1.md) — Protocolos de Comunicação, 11:34, 13 menções
- [LAB: Setup do Ecossistema 2](../cursos/fullcycle/engenharia-de-software-com-ia/fc16-protocolos-de-comunicacao/m03-arquitetura-mcp/fc16-m03-a05-lab-setup-do-ecossistema-2.md) — Protocolos de Comunicação, 20:36, 16 menções
- [Pipeline de Deploy pt4](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m03-ci-cd-seguranca/fc15-m03-a05-pipeline-de-deploy-pt4.md) — DevOps e SRE com IA, 09:35, 7 menções
- [Documento como um todo e pre-commit](../cursos/fullcycle/engenharia-de-software-com-ia/fc07-design-docs-com-ia/m07-engineering-guidelines/fc07-m07-a05-documento-como-um-todo-e-pre-commit.md) — Design Docs com IA, 07:11, 11 menções
- [Instrumentação e Consultas pt2](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a06-instrumentacao-e-consultas-pt2.md) — DevOps e SRE com IA, 13:54, 7 menções
- [Hands-on_ Definindo SLIs e SLOs com os Four Golden Signals](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m02-introducao/fc15-m02-a08-hands-on-definindo-slis-e-slos-com-os-four-golden.md) — DevOps e SRE com IA, 15:06, 8 menções
- [MCP](../cursos/fullcycle/engenharia-de-software-com-ia/fc19-nivelamento-claude-code/m02-colocando-em-pratica/fc19-m02-a05-mcp.md) — Nivelamento: Claude Code, 11:46, 6 menções
- [Introdução](../cursos/fullcycle/engenharia-de-software-com-ia/fc15-devops-e-sre-com-ia/m04-monitoramento-observabilidade/fc15-m04-a01-introducao.md) — DevOps e SRE com IA, 10:05, 5 menções
- [Gates do projeto e scripts de inicialização](../cursos/fullcycle/engenharia-de-software-com-ia/fc09-desenvolvimento-em-modo-agente/m07-projeto-pratico/fc09-m07-a06-gates-do-projeto-e-scripts-de-inicializacao.md) — Desenvolvimento em modo agente, 07:03, 6 menções

Mais 10 aulas: use a busca.

### Full Cycle 4.0 — 325 aulas

**Comece por estas:**

- [Escolha do nome de arquivo Docker Compose](../cursos/fullcycle/full-cycle-4/f403-docker-para-desenvolvimento/m04-compose-para-desenvolvimento/f403-m04-a01-escolha-do-nome-de-arquivo-docker-compose.md) — Docker para desenvolvimento, 01:26, 18 menções
- [Qual utilizar Docker Desktop ou Docker Engine](../cursos/fullcycle/full-cycle-4/f403-docker-para-desenvolvimento/m02-pontape-inicial/f403-m02-a02-qual-utilizar-docker-desktop-ou-docker-engine.md) — Docker para desenvolvimento, 02:25, 32 menções
- [Docker init](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m11-docker-init/f402-m11-a01-docker-init.md) — Docker na prática, 01:30, 13 menções
- [Docker vs Docker Inc](../cursos/fullcycle/full-cycle-4/f404-containers-deep-dive/m02-containers-runtime/f404-m02-a07-docker-vs-docker-inc.md) — Containers Deep Dive, 15:18, 94 menções
- [Docker](../cursos/fullcycle/full-cycle-4/f404-containers-deep-dive/m02-containers-runtime/f404-m02-a06-docker.md) — Containers Deep Dive, 08:58, 49 menções
- [Docker e contexto em que foi criado](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m02-introducao-e-primeiros-passos/f402-m02-a05-docker-e-contexto-em-que-foi-criado.md) — Docker na prática, 07:36, 74 menções
- [Instalando Docker no Linux](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m02-introducao-e-primeiros-passos/f402-m02-a11-instalando-docker-no-linux.md) — Docker na prática, 09:04, 90 menções
- [Instalação e formas de usar o Docker Scout](../cursos/fullcycle/full-cycle-4/f405-docker-para-producao/m08-docker-scout/f405-m08-a03-instalacao-e-formas-de-usar-o-docker-scout.md) — Docker para produção, 04:31, 21 menções

**Também falam do tema:**

- [Instalação do Docker e Docker Desktop](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m02-introducao-e-primeiros-passos/f402-m02-a07-instalacao-do-docker-e-docker-desktop.md) — Docker na prática, 03:22, 35 menções
- [Instalando Docker Desktop no Mac](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m02-introducao-e-primeiros-passos/f402-m02-a09-instalando-docker-desktop-no-mac.md) — Docker na prática, 06:31, 66 menções
- [Considerações finais](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m09-compose/f402-m09-a11-consideracoes-finais.md) — Docker na prática, 06:38, 85 menções
- [Introdução a containers em produção](../cursos/fullcycle/full-cycle-4/f405-docker-para-producao/m10-docker-para-producao/f405-m10-a01-introducao-a-containers-em-producao.md) — Docker para produção, 14:30, 63 menções
- [Introduzindo Docker Compose](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m09-compose/f402-m09-a01-introduzindo-docker-compose.md) — Docker na prática, 01:56, 17 menções
- [Considerações finais](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m11-docker-init/f402-m11-a06-consideracoes-finais.md) — Docker na prática, 03:21, 30 menções
- [Docker Inc](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m02-introducao-e-primeiros-passos/f402-m02-a06-docker-inc.md) — Docker na prática, 10:12, 92 menções
- [Docker vs Podman](../cursos/fullcycle/full-cycle-4/f404-containers-deep-dive/m02-containers-runtime/f404-m02-a11-docker-vs-podman.md) — Containers Deep Dive, 18:32, 79 menções
- [Como resolver problemas gerais que acontecem no Docker](../cursos/fullcycle/full-cycle-4/f403-docker-para-desenvolvimento/m05-comandos-no-dia-a-dia/f403-m05-a01-como-resolver-problemas-gerais-que-acontecem-no.md) — Docker para desenvolvimento, 03:57, 34 menções
- [Boas vindas e apresentação do curso](../cursos/fullcycle/full-cycle-4/f405-docker-para-producao/m02-pontape-inicial/f405-m02-a01-boas-vindas-e-apresentacao-do-curso.md) — Docker para produção, 03:06, 17 menções
- [Docker compose config](../cursos/fullcycle/full-cycle-4/f403-docker-para-desenvolvimento/m05-comandos-no-dia-a-dia/f403-m05-a06-docker-compose-config.md) — Docker para desenvolvimento, 02:57, 22 menções
- [Introdução ao Docker Desktop e Containers](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m10-docker-desktop/f402-m10-a01-introducao-ao-docker-desktop-e-containers.md) — Docker na prática, 09:36, 74 menções
- [Habilitando Buildkit](../cursos/fullcycle/full-cycle-4/f405-docker-para-producao/m03-sistema-de-build-do-docker/f405-m03-a03-habilitando-buildkit.md) — Docker para produção, 04:26, 15 menções
- [Docker compose build](../cursos/fullcycle/full-cycle-4/f403-docker-para-desenvolvimento/m05-comandos-no-dia-a-dia/f403-m05-a04-docker-compose-build.md) — Docker para desenvolvimento, 01:57, 15 menções
- [Builds](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m10-docker-desktop/f402-m10-a04-builds.md) — Docker na prática, 07:20, 47 menções
- [Criando cluster do Docker Swarm](../cursos/fullcycle/full-cycle-4/f405-docker-para-producao/m10-docker-para-producao/f405-m10-a10-criando-cluster-do-docker-swarm.md) — Docker para produção, 07:45, 21 menções
- [Docker outside of Docker](../cursos/fullcycle/full-cycle-4/f412-testcontainers/m08-cenarios-de-uso-avancados/f412-m08-a02-docker-outside-of-docker.md) — Testcontainers, 27:15, 73 menções
- [Container runtimes e Docker](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m02-introducao-e-primeiros-passos/f402-m02-a04-container-runtimes-e-docker.md) — Docker na prática, 04:15, 22 menções
- [Docker compose override](../cursos/fullcycle/full-cycle-4/f403-docker-para-desenvolvimento/m04-compose-para-desenvolvimento/f403-m04-a16-docker-compose-override.md) — Docker para desenvolvimento, 09:59, 55 menções
- [Networks e host.docker.internal - parte 2](../cursos/fullcycle/full-cycle-4/f403-docker-para-desenvolvimento/m04-compose-para-desenvolvimento/f403-m04-a09-networks-e-host-docker-internal-parte-2.md) — Docker para desenvolvimento, 12:09, 62 menções
- [Rocket rkt](../cursos/fullcycle/full-cycle-4/f404-containers-deep-dive/m02-containers-runtime/f404-m02-a08-rocket-rkt.md) — Containers Deep Dive, 04:45, 24 menções
- [Criando e inicializando novo Builder](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m07-builds-avancados-com-buildx/f402-m07-a02-criando-e-inicializando-novo-builder.md) — Docker na prática, 09:16, 81 menções
- [Entendendo o host.docker.internal](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m08-network/f402-m08-a06-entendendo-o-host-docker-internal.md) — Docker na prática, 16:26, 75 menções
- [Recomendações sobre instalação e configurações do Docker em produção](../cursos/fullcycle/full-cycle-4/f405-docker-para-producao/m10-docker-para-producao/f405-m10-a03-recomendacoes-sobre-instalacao-e-configuracoes-do.md) — Docker para produção, 03:14, 8 menções
- [Containerd](../cursos/fullcycle/full-cycle-4/f404-containers-deep-dive/m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a04-containerd.md) — Containers Deep Dive, 10:39, 50 menções
- [Builder na prática](../cursos/fullcycle/full-cycle-4/f405-docker-para-producao/m03-sistema-de-build-do-docker/f405-m03-a05-builder-na-pratica.md) — Docker para produção, 12:54, 31 menções
- [Problemas que o Kubernetes resolve](../cursos/fullcycle/full-cycle-4/f423-kubernetes/m01-introducao/f423-m01-a03-problemas-que-o-kubernetes-resolve.md) — Kubernetes, 06:09, 20 menções
- [DockerHub, imagens confiáveis e SBOM](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m05-explorando-imagens-docker/f402-m05-a04-dockerhub-imagens-confiaveis-e-sbom.md) — Docker na prática, 12:10, 61 menções
- [Introdução à cenários avançados](../cursos/fullcycle/full-cycle-4/f412-testcontainers/m08-cenarios-de-uso-avancados/f412-m08-a01-introducao-a-cenarios-avancados.md) — Testcontainers, 03:58, 18 menções
- [Filtrando imagens e verificando utilização em disco](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m05-explorando-imagens-docker/f402-m05-a03-filtrando-imagens-e-verificando-utilizacao-em.md) — Docker na prática, 03:53, 19 menções
- [Configurações avançadas](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m10-docker-desktop/f402-m10-a07-configuracoes-avancadas.md) — Docker na prática, 15:59, 69 menções
- [Extensões](../cursos/fullcycle/full-cycle-4/f402-docker-na-pratica/m10-docker-desktop/f402-m10-a06-extensoes.md) — Docker na prática, 03:38, 16 menções

Mais 285 aulas: use a busca.

### Full Cycle 3.0 — 308 aulas

**Comece por estas:**

- [Buildando images com Docker-compose](../cursos/fullcycle/full-cycle-3/f302-docker/m08-docker-compose/f302-m08-a02-buildando-images-com-docker-compose.md) — Docker, 05:10, 28 menções
- [Integrando Docker com WSL 2](../cursos/fullcycle/full-cycle-3/f302-docker/m01-comecando-do-zero/f302-m01-a07-integrando-docker-com-wsl-2.md) — Docker, 08:27, 39 menções
- [Instalando Docker](../cursos/fullcycle/full-cycle-3/f302-docker/m01-comecando-do-zero/f302-m01-a02-instalando-docker.md) — Docker, 05:45, 26 menções
- [Removendo containers](../cursos/fullcycle/full-cycle-3/f302-docker/m03-iniciando-com-docker/f302-m03-a04-removendo-containers.md) — Docker, 04:54, 23 menções
- [Instalando docker compose](../cursos/fullcycle/full-cycle-3/f312-ansible/m03-trabalhando-com-playbooks/f312-m03-a06-instalando-docker-compose.md) — Ansible, 07:02, 26 menções
- [Criando manifesto Kubernetes](../cursos/fullcycle/full-cycle-3/f313-gitops/m02-na-pratica/f313-m02-a06-criando-manifesto-kubernetes.md) — GitOps, 03:57, 14 menções
- [Instalando o docker](../cursos/fullcycle/full-cycle-3/f330-admin-catalogo-de-video-codeflix-java-back/m01-apresentacao-e-configuracao-de-ambiente/f330-m01-a07-instalando-o-docker.md) — Admin catalogo de vídeo - Codeflix - Java (Back-end), 04:22, 19 menções
- [Devo usar meu banco de dados no kubernetes](../cursos/fullcycle/full-cycle-3/f305-kubernetes/m08-statefulsets-e-volumes-persistentes/f305-m08-a07-devo-usar-meu-banco-de-dados-no-kubernetes.md) — Kubernetes, 05:52, 22 menções

**Também falam do tema:**

- [Kubernetes ingress kong](../cursos/fullcycle/full-cycle-3/f308-api-gateway-com-kong-e-kubernetes/m01-conceitos-basicos/f308-m01-a02-kubernetes-ingress-kong.md) — API Gateway com Kong e Kubernetes, 09:30, 34 menções
- [Introdução ao Kubernetes](../cursos/fullcycle/full-cycle-3/f305-kubernetes/m02-iniciando-com-kubernetes/f305-m02-a01-introducao-ao-kubernetes.md) — Kubernetes, 16:36, 54 menções
- [Iniciando com Docker-compose](../cursos/fullcycle/full-cycle-3/f302-docker/m08-docker-compose/f302-m08-a01-iniciando-com-docker-compose.md) — Docker, 07:45, 24 menções
- [Instalando docker usando ansible role](../cursos/fullcycle/full-cycle-3/f312-ansible/m03-trabalhando-com-playbooks/f312-m03-a05-instalando-docker-usando-ansible-role.md) — Ansible, 14:08, 37 menções
- [Utilizando proxy para acessar API do Kubernetes](../cursos/fullcycle/full-cycle-3/f305-kubernetes/m04-services/f305-m04-a04-utilizando-proxy-para-acessar-api-do-kubernetes.md) — Kubernetes, 06:07, 18 menções
- [Criando cluster multi node](../cursos/fullcycle/full-cycle-3/f305-kubernetes/m02-iniciando-com-kubernetes/f305-m02-a05-criando-cluster-multi-node.md) — Kubernetes, 09:11, 23 menções
- [Criando banco de dados MySQL](../cursos/fullcycle/full-cycle-3/f302-docker/m08-docker-compose/f302-m08-a03-criando-banco-de-dados-mysql.md) — Docker, 08:05, 20 menções
- [Adicionando Elastic Search ao docker compose](../cursos/fullcycle/full-cycle-3/f336-admin-catalogo-de-video-codeflix-net-back-end/m24-observabilidade/f336-m24-a02-adicionando-elastic-search-ao-docker-compose.md) — Admin catalogo de vídeo - Codeflix - .NET (Back-end), 03:52, 11 menções
- [Modelos deployment kong kubernetes](../cursos/fullcycle/full-cycle-3/f308-api-gateway-com-kong-e-kubernetes/m01-conceitos-basicos/f308-m01-a03-modelos-deployment-kong-kubernetes.md) — API Gateway com Kong e Kubernetes, 08:20, 22 menções
- [Rodar o laravel 11 com docker](../cursos/fullcycle/full-cycle-3/f340-microsservico-assinaturas-com-php-back-end/m08-comecando-com-o-laravel/f340-m08-a02-rodar-o-laravel-11-com-docker.md) — Microsserviço: Assinaturas com PHP (Back-end), 04:36, 11 menções
- [Criando a estrutura de sandbox com docker](../cursos/fullcycle/full-cycle-3/f330-admin-catalogo-de-video-codeflix-java-back/m33-ambiente-sandbox/f330-m33-a04-criando-a-estrutura-de-sandbox-com-docker.md) — Admin catalogo de vídeo - Codeflix - Java (Back-end), 15:04, 28 menções
- [Criando Dockerfile](../cursos/fullcycle/full-cycle-3/f304-integracao-continua/m04-ci-com-docker/f304-m04-a01-criando-dockerfile.md) — Integração contínua, 05:22, 12 menções
- [Docker entrypoint exec](../cursos/fullcycle/full-cycle-3/f302-docker/m04-trabalhando-com-imagens/f302-m04-a05-docker-entrypoint-exec.md) — Docker, 10:29, 17 menções
- [Trabalhando com volumes](../cursos/fullcycle/full-cycle-3/f302-docker/m03-iniciando-com-docker/f302-m03-a07-trabalhando-com-volumes.md) — Docker, 08:21, 17 menções
- [Criando Ambiente Com Docker](../cursos/fullcycle/full-cycle-3/f333-encoder-de-video-com-go-lang-codeflix/m04-iniciando-microsservico/f333-m04-a01-criando-ambiente-com-docker.md) — Encoder de Vídeo com Go Lang - Codeflix, 04:16, 9 menções
- [Gerando build da imagem via CI](../cursos/fullcycle/full-cycle-3/f304-integracao-continua/m04-ci-com-docker/f304-m04-a03-gerando-build-da-imagem-via-ci.md) — Integração contínua, 15:21, 30 menções
- [Instalando Kind](../cursos/fullcycle/full-cycle-3/f305-kubernetes/m02-iniciando-com-kubernetes/f305-m02-a02-instalando-kind.md) — Kubernetes, 09:44, 18 menções
- [Rodando mysql local com docker](../cursos/fullcycle/full-cycle-3/f330-admin-catalogo-de-video-codeflix-java-back/m05-springboot-e-configuracoes/f330-m05-a04-rodando-mysql-local-com-docker.md) — Admin catalogo de vídeo - Codeflix - Java (Back-end), 03:07, 8 menções
- [Rodando elasticsearch com docker](../cursos/fullcycle/full-cycle-3/f334-microsservico-api-do-catalogo-com-java-back/m06-configurando-elasticsearch/f334-m06-a02-rodando-elasticsearch-com-docker.md) — Microsserviço: API do Catálogo com Java ( Back-end ), 08:20, 13 menções
- [Fazer build da aplicação laravel com docker](../cursos/fullcycle/full-cycle-3/f338-admin-catalogo-de-video-codeflix-php/m41-build/f338-m41-a03-fazer-build-da-aplicacao-laravel-com-docker.md) — Admin catalogo de vídeo - Codeflix - PHP, 05:10, 11 menções
- [Dependência entre containers](../cursos/fullcycle/full-cycle-3/f302-docker/m08-docker-compose/f302-m08-a07-dependencia-entre-containers.md) — Docker, 11:01, 18 menções
- [Build e execução da aplicação junto do docker compose](../cursos/fullcycle/full-cycle-3/f330-admin-catalogo-de-video-codeflix-java-back/m33-ambiente-sandbox/f330-m33-a05-build-e-execucao-da-aplicacao-junto-do-docker.md) — Admin catalogo de vídeo - Codeflix - Java (Back-end), 21:08, 32 menções
- [Executando testes com Docker](../cursos/fullcycle/full-cycle-3/f342-microsservico-api-do-catalogo-com-python/m06-abstraindo-e-organizando/f342-m06-a01-executando-testes-com-docker.md) — Microsserviço: API do Catálogo com Python ( Back-end ), 07:54, 20 menções
- [Subindo o ElasticSearch no docker](../cursos/fullcycle/full-cycle-3/f337-microsservico-api-do-catalogo-com-net-back/m04-overview-sobre-o-elasticsearch/f337-m04-a04-subindo-o-elasticsearch-no-docker.md) — Microsserviço: API do Catálogo com .Net ( Back-end ), 06:33, 13 menções
- [Integração com Docker](../cursos/fullcycle/full-cycle-3/f345-microsservico-api-do-catalogo-com-typescript/m02-preparacao-do-ambiente-de/f345-m02-a03-integracao-com-docker.md) — Microsserviço: API do Catálogo com TypeScript ( Back-end ), 09:58, 17 menções
- [Publicando portas com nginx](../cursos/fullcycle/full-cycle-3/f302-docker/m03-iniciando-com-docker/f302-m03-a03-publicando-portas-com-nginx.md) — Docker, 11:50, 21 menções
- [Criando imagem Docker](../cursos/fullcycle/full-cycle-3/f313-gitops/m02-na-pratica/f313-m02-a03-criando-imagem-docker.md) — GitOps, 05:41, 9 menções
- [Criando primeiro cluster com Kind](../cursos/fullcycle/full-cycle-3/f305-kubernetes/m02-iniciando-com-kubernetes/f305-m02-a04-criando-primeiro-cluster-com-kind.md) — Kubernetes, 06:29, 11 menções
- [Hello World](../cursos/fullcycle/full-cycle-3/f302-docker/m03-iniciando-com-docker/f302-m03-a01-hello-world.md) — Docker, 08:42, 15 menções
- [Criar imagem docker php fpm 8](../cursos/fullcycle/full-cycle-3/f340-microsservico-assinaturas-com-php-back-end/m03-ambiente/f340-m03-a01-criar-imagem-docker-php-fpm-8.md) — Microsserviço: Assinaturas com PHP (Back-end), 11:49, 18 menções
- [Adicionando Kibana ao docker compose](../cursos/fullcycle/full-cycle-3/f336-admin-catalogo-de-video-codeflix-net-back-end/m24-observabilidade/f336-m24-a03-adicionando-kibana-ao-docker-compose.md) — Admin catalogo de vídeo - Codeflix - .NET (Back-end), 03:11, 6 menções
- [Trabalhando com host](../cursos/fullcycle/full-cycle-3/f302-docker/m05-networks/f302-m05-a03-trabalhando-com-host.md) — Docker, 03:36, 13 menções

Mais 268 aulas: use a busca.

## Asimov Academy

### Engenheiro de Agentes de IA — 2 aulas

**Comece por estas:**

- [O agente no WhatsApp com o WAHA](../cursos/asimov/engenheiro-de-agentes-de-ia/as09-seu-agente-no-whatsapp-hoje/m01-curso-completo/as09-m01-a07-o-agente-no-whatsapp-com-o-waha.md) — Seu Agente no WhatsApp Hoje, 13:45, 22 menções
- [A Duda na VPS](../cursos/asimov/engenheiro-de-agentes-de-ia/as10-seu-agente-de-atendimento-24h/m01-curso-completo/as10-m01-a05-a-duda-na-vps.md) — Seu Agente de Atendimento 24h, 08:16, 5 menções

### AI Designer — 0 aulas

Nenhuma aula com foco neste tema.

### Analista de Dados — 39 aulas

**Comece por estas:**

- [Apresentação](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m01-maquinas-virtuais-e-containers/da18-m01-a01-apresentacao.md) — Docker do Zero: como usar e criar containers rodando Python, 02:35, 21 menções
- [Docker para os Apressados](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m01-maquinas-virtuais-e-containers/da18-m01-a02-docker-para-os-apressados.md) — Docker do Zero: como usar e criar containers rodando Python, 06:20, 37 menções
- [O que é o Docker](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a01-o-que-e-o-docker.md) — Docker do Zero: como usar e criar containers rodando Python, 07:19, 38 menções
- [Rodando Container usando Imagem de Produção](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a09-rodando-container-usando-imagem-de-producao.md) — Docker do Zero: como usar e criar containers rodando Python, 06:45, 22 menções
- [Comandos Essenciais do Docker](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m01-maquinas-virtuais-e-containers/da18-m01-a04-comandos-essenciais-do-docker.md) — Docker do Zero: como usar e criar containers rodando Python, 06:38, 23 menções
- [Instalando dependências + Docker no WSL](../cursos/asimov/analista-de-dados/da31-deploy-na-google-cloud-platform-gcp-usando/m01-ambientacao-e-conceitos-fundamentais/da31-m01-a04-instalando-dependencias-docker-no-wsl.md) — Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto), 08:20, 20 menções
- [Trabalhando com Volumes Gerenciados pelo Docker](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a09-trabalhando-com-volumes-gerenciados-pelo-docker.md) — Docker do Zero: como usar e criar containers rodando Python, 08:26, 18 menções
- [Exportando, Removendo, Importando e Reutilizando uma Imagem Docker](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a04-exportando-removendo-importando-e-reutilizando.md) — Docker do Zero: como usar e criar containers rodando Python, 15:43, 34 menções

**Também falam do tema:**

- [Fazendo Backup e Restauração de Volume Gerenciado pelo Docker](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a10-fazendo-backup-e-restauracao-de-volume-gerenciado.md) — Docker do Zero: como usar e criar containers rodando Python, 13:58, 27 menções
- [Criando Imagem Docker do ZERO](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a03-criando-imagem-docker-do-zero.md) — Docker do Zero: como usar e criar containers rodando Python, 19:36, 34 menções
- [Volumes](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a06-volumes.md) — Docker do Zero: como usar e criar containers rodando Python, 07:07, 14 menções
- [Conceitos básicos de container e Docker](../cursos/asimov/analista-de-dados/da31-deploy-na-google-cloud-platform-gcp-usando/m01-ambientacao-e-conceitos-fundamentais/da31-m01-a07-conceitos-basicos-de-container-e-docker.md) — Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto), 06:53, 13 menções
- [Upload de Imagem para Docker Hub](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a10-upload-de-imagem-para-docker-hub.md) — Docker do Zero: como usar e criar containers rodando Python, 13:35, 17 menções
- [Início do Projeto](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a01-inicio-do-projeto.md) — Docker do Zero: como usar e criar containers rodando Python, 24:26, 33 menções
- [Executando Script Python com Docker](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a08-executando-script-python-com-docker.md) — Docker do Zero: como usar e criar containers rodando Python, 18:09, 29 menções
- [Detalhes do Setup com Docker Compose](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m03-dags-do-aeroporto-de-schiphol/da19-m03-a12-detalhes-do-setup-com-docker-compose.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 13:06, 19 menções
- [Desmistificando o Isolamento do Docker](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a02-desmistificando-o-isolamento-do-docker.md) — Docker do Zero: como usar e criar containers rodando Python, 16:33, 20 menções
- [Usando Volumes no Docker para Persistência de Dados](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m02-docker/da18-m02-a07-usando-volumes-no-docker-para-persistencia-de.md) — Docker do Zero: como usar e criar containers rodando Python, 07:59, 7 menções
- [Construindo Imagem para Produção](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a08-construindo-imagem-para-producao.md) — Docker do Zero: como usar e criar containers rodando Python, 12:06, 6 menções
- [Gerenciando Linha de Comando do APP com argparse](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a03-gerenciando-linha-de-comando-do-app-com-argparse.md) — Docker do Zero: como usar e criar containers rodando Python, 07:54, 3 menções
- [Customizando Devcontainer](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a02-customizando-devcontainer.md) — Docker do Zero: como usar e criar containers rodando Python, 17:45, 7 menções
- [Salvando dados da API](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a06-salvando-dados-da-api.md) — Docker do Zero: como usar e criar containers rodando Python, 14:28, 5 menções
- [Acessando API de Produtos e Carts](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a05-acessando-api-de-produtos-e-carts.md) — Docker do Zero: como usar e criar containers rodando Python, 10:26, 3 menções
- [Escrevendo Scripts de Produção](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a07-escrevendo-scripts-de-producao.md) — Docker do Zero: como usar e criar containers rodando Python, 12:47, 4 menções
- [Configuração Avançada de Logging](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m03-do-zero-ao-docker-hub/da18-m03-a04-configuracao-avancada-de-logging.md) — Docker do Zero: como usar e criar containers rodando Python, 12:44, 3 menções
- [Introdução](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m01-airflow-na-pratica/da19-m01-a01-introducao.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 01:47, 3 menções
- [Criando um container para a aplicação](../cursos/asimov/analista-de-dados/da31-deploy-na-google-cloud-platform-gcp-usando/m02-deploy/da31-m02-a01-criando-um-container-para-a-aplicacao.md) — Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto), 10:43, 12 menções
- [Ambiente de Execução Reproduzido e Isolado](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m01-maquinas-virtuais-e-containers/da18-m01-a03-ambiente-de-execucao-reproduzido-e-isolado.md) — Docker do Zero: como usar e criar containers rodando Python, 12:20, 11 menções
- [Namespaces – Experimento com Hostname](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m01-maquinas-virtuais-e-containers/da18-m01-a06-namespaces-experimento-com-hostname.md) — Docker do Zero: como usar e criar containers rodando Python, 06:46, 5 menções
- [Criando Banco de Dados: Schiphol_DB](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m03-dags-do-aeroporto-de-schiphol/da19-m03-a05-criando-banco-de-dados-schiphol-db.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 13:32, 8 menções
- [Airflow e Arquitetura](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m01-airflow-na-pratica/da19-m01-a02-airflow-e-arquitetura.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 11:45, 8 menções
- [Executando Airflow pela Primeira Vez](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m01-airflow-na-pratica/da19-m01-a05-executando-airflow-pela-primeira-vez.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 10:41, 7 menções
- [AircraftTypes: Criando Tabela](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m03-dags-do-aeroporto-de-schiphol/da19-m03-a06-aircrafttypes-criando-tabela.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 04:53, 2 menções
- [DAG Avançado: Retry e Delay](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m03-dags-do-aeroporto-de-schiphol/da19-m03-a15-dag-avancado-retry-e-delay.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 06:26, 3 menções
- [CGroups – Experimento de Controle de Uso de CPU](../cursos/asimov/analista-de-dados/da18-docker-do-zero-como-usar-e-criar-containers/m01-maquinas-virtuais-e-containers/da18-m01-a05-cgroups-experimento-de-controle-de-uso-de-cpu.md) — Docker do Zero: como usar e criar containers rodando Python, 09:33, 4 menções
- [HttpOperator: Consumindo API](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m02-dags-e-operadores/da19-m02-a04-httpoperator-consumindo-api.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 19:36, 5 menções
- [Airlines: Transform e Load](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m03-dags-do-aeroporto-de-schiphol/da19-m03-a09-airlines-transform-e-load.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 15:20, 3 menções
- [Primeira DAG com BashOperator](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m02-dags-e-operadores/da19-m02-a01-primeira-dag-com-bashoperator.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 19:24, 4 menções
- [AircraftTypes: Extract e Paginação](../cursos/asimov/analista-de-dados/da19-airflow-na-pratica-etl-profissional-com/m03-dags-do-aeroporto-de-schiphol/da19-m03-a02-aircrafttypes-extract-e-paginacao.md) — Airflow na prática: ETL profissional com containers no Docker Compose, 23:21, 1 menções

## DevOps Pro

### DevOps Pro 2.0 — 657 aulas

**Comece por estas:**

- [Arquitetura do Docker](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m01-introducao-a-containers-e-docker/dp05-m01-a10-arquitetura-do-docker.md) — Docker 2.0, 06:42, 77 menções
- [Introdução](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a01-introducao.md) — Kubernetes 2.0 - Aplicações, 01:55, 15 menções
- [Introdução](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m29-docker-api-e-docker-sdk/dp05-m29-a01-introducao.md) — Docker 2.0, 06:16, 47 menções
- [Docker Info](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m24-troubleshooting/dp05-m24-a02-docker-info.md) — Docker 2.0, 03:03, 23 menções
- [Instalação no Kubernetes](../cursos/devopspro/devops-pro-2/dp09-metricas-e-monitoramento-com-prometheus/m02-instalacao/dp09-m02-a02-instalacao-no-kubernetes.md) — Métricas e monitoramento com Prometheus, 23:52, 289 menções
- [Docker descontinuado, e agora?](../cursos/devopspro/devops-pro-2/dp15-kubernetes/m01-introducao/dp15-m01-a03-docker-descontinuado-e-agora.md) — Kubernetes, 05:07, 31 menções
- [Arquitetura do Kubernetes](../cursos/devopspro/devops-pro-2/dp15-kubernetes/m01-introducao/dp15-m01-a02-arquitetura-do-kubernetes.md) — Kubernetes, 04:01, 24 menções
- [Docker in Docker com o docker.sock](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m30-docker-in-docker/dp05-m30-a02-docker-in-docker-com-o-docker-sock.md) — Docker 2.0, 04:06, 25 menções

**Também falam do tema:**

- [Introdução](../cursos/devopspro/devops-pro-2/dp15-kubernetes/m04-utilizando-kubernetes-as-a-service/dp15-m04-a01-introducao.md) — Kubernetes, 01:10, 12 menções
- [Docker in Docker com DinD](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m30-docker-in-docker/dp05-m30-a04-docker-in-docker-com-dind.md) — Docker 2.0, 02:09, 12 menções
- [O que é o EKS ?](../cursos/devopspro/devops-pro-2/dp14-devops-na-aws/m12-elastic-kubernetes-service/dp14-m12-a02-o-que-e-o-eks.md) — DevOps na AWS, 03:42, 22 menções
- [Docker inspect](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m24-troubleshooting/dp05-m24-a05-docker-inspect.md) — Docker 2.0, 04:10, 19 menções
- [Introdução](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m30-docker-in-docker/dp05-m30-a01-introducao.md) — Docker 2.0, 04:44, 25 menções
- [Introdução](../cursos/devopspro/devops-pro-2/dp16-kubernetes-2-0-administracao/m01-introducao/dp16-m01-a01-introducao.md) — Kubernetes 2.0 - Administração, 01:56, 15 menções
- [Introdução](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m22-docker-compose/dp05-m22-a01-introducao.md) — Docker 2.0, 05:26, 26 menções
- [Docker in Docker com DinD na prática](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m30-docker-in-docker/dp05-m30-a05-docker-in-docker-com-dind-na-pratica.md) — Docker 2.0, 08:19, 39 menções
- [Introdução ao Docker Registry](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m11-docker-registry/dp05-m11-a01-introducao-ao-docker-registry.md) — Docker 2.0, 05:02, 25 menções
- [A evolução do docker compose](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m22-docker-compose/dp05-m22-a02-a-evolucao-do-docker-compose.md) — Docker 2.0, 05:58, 27 menções
- [Introdução](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a01-introducao.md) — Kubernetes 2.0 - Aplicações, 02:10, 12 menções
- [MicroK8S](../cursos/devopspro/devops-pro-2/dp15-kubernetes/m03-kubernetes-no-seu-ambiente-local/dp15-m03-a06-microk8s.md) — Kubernetes, 14:24, 26 menções
- [Visual Studio Code](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m02-montando-o-seu-primeiro-ambiente/dp06-m02-a06-visual-studio-code.md) — Kubernetes 2.0 - Aplicações, 01:54, 9 menções
- [Flexibilidade e Interfaces do Kubernetes](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a07-flexibilidade-e-interfaces-do-kubernetes.md) — Kubernetes 2.0 - Aplicações, 06:34, 25 menções
- [Arquitetura do Kubernetes](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a06-arquitetura-do-kubernetes.md) — Kubernetes 2.0 - Aplicações, 11:30, 42 menções
- [Projetos Open Source do Docker](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m01-introducao-a-containers-e-docker/dp05-m01-a12-projetos-open-source-do-docker.md) — Docker 2.0, 05:26, 21 menções
- [Kubernetes](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a03-kubernetes.md) — Kubernetes 2.0 - Aplicações, 06:04, 22 menções
- [Docker Restart - Introdução](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a02-docker-restart-introducao.md) — Docker 2.0, 04:53, 19 menções
- [O que é e como funciona o Kubernetes HA?](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a08-o-que-e-e-como-funciona-o-kubernetes-ha.md) — Kubernetes 2.0 - Aplicações, 02:57, 12 menções
- [Introdução](../cursos/devopspro/devops-pro-2/dp17-devops-no-azure/m06-azure-kubernetes-service/dp17-m06-a01-introducao.md) — DevOps no Azure, 01:02, 8 menções
- [Instalando o Multipass e MicroK8S](../cursos/devopspro/devops-pro-2/dp15-kubernetes/m03-kubernetes-no-seu-ambiente-local/dp15-m03-a02-instalando-o-multipass-e-microk8s.md) — Kubernetes, 01:03, 8 menções
- [E no Mac, como faço ?](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m02-instalacao-do-docker/dp05-m02-a07-e-no-mac-como-faco.md) — Docker 2.0, 01:56, 8 menções
- [Nosso projeto rodando em container e criando containers](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m30-docker-in-docker/dp05-m30-a06-nosso-projeto-rodando-em-container-e-criando.md) — Docker 2.0, 07:12, 27 menções
- [Kubeadm - Iniciando o Cluster Kubernetes](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m05-outras-formas-de-criar-o-seu-kubernetes/dp06-m05-a06-kubeadm-iniciando-o-cluster-kubernetes.md) — Kubernetes 2.0 - Aplicações, 07:16, 31 menções
- [Docker Volume](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m17-docker-volume/dp05-m17-a06-docker-volume.md) — Docker 2.0, 08:28, 31 menções
- [Formas de criar um Cluster Kubernetes](../cursos/devopspro/devops-pro-2/dp06-kubernetes-2-0-aplicacoes/m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a09-formas-de-criar-um-cluster-kubernetes.md) — Kubernetes 2.0 - Aplicações, 10:50, 38 menções
- [Docker Restart - unless-stopped](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a04-docker-restart-unless-stopped.md) — Docker 2.0, 05:22, 15 menções
- [Acessando a API do Docker](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m29-docker-api-e-docker-sdk/dp05-m29-a02-acessando-a-api-do-docker.md) — Docker 2.0, 15:09, 53 menções
- [Arquitetura do Docker mais a fundo](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m01-introducao-a-containers-e-docker/dp05-m01-a11-arquitetura-do-docker-mais-a-fundo.md) — Docker 2.0, 17:28, 54 menções
- [Autenticando e Subindo a Imagem Docker](../cursos/devopspro/devops-pro-2/dp17-devops-no-azure/m04-azure-container-registry/dp17-m04-a04-autenticando-e-subindo-a-imagem-docker.md) — DevOps no Azure, 08:29, 29 menções
- [Bind Mount no Windows](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m17-docker-volume/dp05-m17-a04-bind-mount-no-windows.md) — Docker 2.0, 02:56, 10 menções
- [Principais comandos com imagem](../cursos/devopspro/devops-pro-2/dp05-docker-2-0/m09-avancando-em-imagens-docker-com/dp05-m09-a15-principais-comandos-com-imagem.md) — Docker 2.0, 05:41, 20 menções

Mais 617 aulas: use a busca.

### Programa Profissional de Elite — 36 aulas

**Comece por estas:**

- [Dia 01 - Introdução ao Kubernetes](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a07-dia-01-introducao-ao-kubernetes.md) — Eventos, 17:19, 73 menções
- [Dia 01 - Docker Hub](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a06-dia-01-docker-hub.md) — Eventos, 11:59, 36 menções
- [Dia 01 - Criação do Cluster Kubernetes](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a08-dia-01-criacao-do-cluster-kubernetes.md) — Eventos, 23:08, 57 menções
- [Dia 01 - Primeiros Comandos com Docker](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a03-dia-01-primeiros-comandos-com-docker.md) — Eventos, 30:30, 70 menções
- [Como usar Kubernetes e Cloud para escalar suas aplicações](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m01-maratona-devops-ia-julho-de-2025/pe01-m01-a02-como-usar-kubernetes-e-cloud-para-escalar-suas.md) — Eventos, 3:24:27, 262 menções
- [Dia 01 - O que é Docker e Containers ?](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a02-dia-01-o-que-e-docker-e-containers.md) — Eventos, 22:50, 39 menções
- [Docker e DevOps na prática: primeiros passos para construir aplicações modernas com IA](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m01-maratona-devops-ia-julho-de-2025/pe01-m01-a01-docker-e-devops-na-pratica-primeiros-passos-para.md) — Eventos, 3:02:50, 237 menções
- [Dia 01 - Como fazer Deploy no Kubernetes](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a09-dia-01-como-fazer-deploy-no-kubernetes.md) — Eventos, 18:31, 25 menções

**Também falam do tema:**

- [Dia 01 - Imagens Docker](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a05-dia-01-imagens-docker.md) — Eventos, 32:36, 41 menções
- [Dia 01 - Kubernetes Service](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a11-dia-01-kubernetes-service.md) — Eventos, 12:20, 6 menções
- [Dia 01 - Docker e Claude Code](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a04-dia-01-docker-e-claude-code.md) — Eventos, 23:57, 5 menções
- [Dia 02 - Introdução](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a13-dia-02-introducao.md) — Eventos, 15:02, 29 menções
- [Dia 02 - Pipeline de CD - Parte 02](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a18-dia-02-pipeline-de-cd-parte-02.md) — Eventos, 20:14, 25 menções
- [Dia 01 - Deploy na Prática](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a10-dia-01-deploy-na-pratica.md) — Eventos, 15:56, 24 menções
- [Dia 01 - Aplicação no Ar](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a12-dia-01-aplicacao-no-ar.md) — Eventos, 16:35, 20 menções
- [Dia 02 - Pipeline de CD - Parte 01](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a17-dia-02-pipeline-de-cd-parte-01.md) — Eventos, 23:00, 23 menções
- [Dia 02 - Instalação do Prometheus](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a21-dia-02-instalacao-do-prometheus.md) — Eventos, 10:05, 10 menções
- [Dia 02 - Sub Agentes de IA](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a25-dia-02-sub-agentes-de-ia.md) — Eventos, 25:03, 23 menções
- [Aula 01 - Tarde](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m05-claude-code-pra-devops/pe01-m05-a02-aula-01-tarde.md) — Eventos, 5:34:26, 258 menções
- [AIOps Xperience - Aula 02](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m03-aiops-xperience/pe01-m03-a03-aiops-xperience-aula-02.md) — Eventos, 2:47:33, 108 menções
- [Dia 02 - Como conectar a IA](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a24-dia-02-como-conectar-a-ia.md) — Eventos, 07:33, 5 menções
- [DevOps com IA: como maximizar sua produtividade e a eficiência das suas entregas](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m01-maratona-devops-ia-julho-de-2025/pe01-m01-a05-devops-com-ia-como-maximizar-sua-produtividade-e.md) — Eventos, 3:09:57, 108 menções
- [Dia 02 - Pipeline de CI](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a16-dia-02-pipeline-de-ci.md) — Eventos, 33:54, 20 menções
- [Como criar pipelines de CI/CD com GitHub Actions (passo a passo)](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m01-maratona-devops-ia-julho-de-2025/pe01-m01-a03-como-criar-pipelines-de-ci-cd-com-github-actions.md) — Eventos, 2:53:10, 91 menções
- [Prometheus e Grafana: como monitorar aplicações para garantir performance](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m01-maratona-devops-ia-julho-de-2025/pe01-m01-a04-prometheus-e-grafana-como-monitorar-aplicacoes.md) — Eventos, 2:29:02, 74 menções
- [Dia 02 - Grafana](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a23-dia-02-grafana.md) — Eventos, 10:30, 5 menções
- [Aula 02 - Tarde](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m05-claude-code-pra-devops/pe01-m05-a04-aula-02-tarde.md) — Eventos, 4:20:06, 100 menções
- [Terraform e Inteligência Artificial](../cursos/devopspro/programa-profissional-de-elite/pe05-laboratorio-pratico/m02-terraform-e-inteligencia-artificial/pe05-m02-a01-terraform-e-inteligencia-artificial.md) — Laboratório Prático, 1:43:14, 49 menções
- [Dia 01 - Introdução](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a01-dia-01-introducao.md) — Eventos, 22:53, 10 menções
- [Dia 02 - Pipeline de CD - Múltiplos Ambientes](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a19-dia-02-pipeline-de-cd-multiplos-ambientes.md) — Eventos, 26:42, 9 menções
- [AIOps Xperience - Aula 03](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m03-aiops-xperience/pe01-m03-a04-aiops-xperience-aula-03.md) — Eventos, 3:04:27, 59 menções
- [Dia 02 - Introdução a Observabilidade](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m02-maratona-devops-ia-segunda-edicao/pe01-m02-a20-dia-02-introducao-a-observabilidade.md) — Eventos, 24:16, 8 menções
- [Aula 02 - Manhã](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m05-claude-code-pra-devops/pe01-m05-a03-aula-02-manha.md) — Eventos, 3:20:39, 55 menções
- [AIOps Xperience - Aula 01](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m03-aiops-xperience/pe01-m03-a02-aiops-xperience-aula-01.md) — Eventos, 2:44:47, 33 menções
- [AIOps com Edilson Freitas](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m04-aiops-com-edilson-freitas/pe01-m04-a01-aiops-com-edilson-freitas.md) — Eventos, 2:17:52, 26 menções
- [Aula 01 - Manhã](../cursos/devopspro/programa-profissional-de-elite/pe01-eventos/m05-claude-code-pra-devops/pe01-m05-a01-aula-01-manha.md) — Eventos, 3:37:11, 28 menções
