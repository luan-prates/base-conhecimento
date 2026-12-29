---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Eventos"
modulo: "AIOps Xperience"
aula: 1
titulo: "Material Complementar"
duracao: ""
status: material
conteudo_id: 1449
video_id: ""
temas: []
---

# Material Complementar

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Eventos](../pe01-eventos.md) › [AIOps Xperience](pe01-m03-aiops-xperience.md)

← [Dia 02 - Sub Agentes de IA](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a25-dia-02-sub-agentes-de-ia.md) · [AIOps Xperience - Aula 01](../m03-aiops-xperience/pe01-m03-a02-aiops-xperience-aula-01.md) →

## Conteúdo

**Aula 01** - https://highfalutin-vulture-304.notion.site/Dia-01-31296c38c30880d2adb4d1484807ef23

**Aula 02** - https://highfalutin-vulture-304.notion.site/Dia-02-31296c38c30880ad963acddc0f26fa11

**Aula 03** - https://highfalutin-vulture-304.notion.site/Dia-03-31296c38c308801e83add8381f9f4029

## Conteúdo do material

### Aula 01

Fonte: <https://highfalutin-vulture-304.notion.site/Dia-01-31296c38c30880d2adb4d1484807ef23>

#### Prompts — Dia 01: Fundamentos de IA e Engenharia de Prompt

Material de referência rápida com todos os prompts demonstrados na aula do Dia 01, organizados por técnica. Use este arquivo para consultar e reutilizar os prompts após a aula.

---

##### 1. Zero-Shot Prompting

Zero-Shot é a forma mais direta de interagir com um LLM: você dá uma instrução clara, sem fornecer nenhum exemplo. O modelo depende exclusivamente do que aprendeu durante o treinamento para gerar a resposta. Funciona bem para tarefas comuns (resumo, tradução, geração de código para tecnologias populares) e tem a vantagem de consumir menos tokens, resultando em menor custo e latência. Porém, quando você precisa de um formato de saída muito específico ou trabalha com terminologia proprietária, o resultado pode ser inconsistente.

---

###### Prompt 1 — Revisor de artigos (simples)

Demonstra uma instrução zero-shot mínima, sem especificar critérios de revisão nem formato de resposta. O modelo faz o que consegue, mas sem direção clara.

```markdown
Revise esse parágrafo:

"A empresa decidiu que vai migrar os sistemas para cloud porque todo mundo
está fazendo isso e parece que é mais barato, então o time de TI vai
começar a mexer nisso semana que vem pra ver o que acontece."
```

---

###### Prompt 2 — Revisor de artigos (elaborado)

Mesmo cenário, mas agora com os 4 elementos do prompt bem definidos: tarefa clara, critérios de revisão, contexto (blog técnico) e formato de saída estruturado. A diferença no resultado é significativa.

```markdown
Revise o parágrafo abaixo para um blog técnico de uma empresa de tecnologia.

Critérios de revisão:
- Clareza: o texto está objetivo e fácil de entender?
- Gramática: corrija erros gramaticais e de pontuação
- Tom profissional: elimine linguagem informal ou vaga
- Conteúdo: sinalize afirmações sem embasamento ou argumentos fracos

Formato da resposta:
- Problemas encontrados (lista)
- Parágrafo reescrito
- O que mudou e por quê

Parágrafo:
"A empresa decidiu que vai migrar os sistemas para cloud porque todo mundo
está fazendo isso e parece que é mais barato, então o time de TI vai
começar a mexer nisso semana que vem pra ver o que acontece."
```

---

###### Prompt 3 — Deployment Kubernetes (simples)

Instrução zero-shot genérica para gerar um manifesto K8s. Sem especificações, o modelo vai inventar valores e a saída pode variar a cada chamada.

```markdown
Crie um Deployment Kubernetes para uma API de pagamento.
```

---

###### Prompt 4 — Deployment Kubernetes (elaborado)

Mesmo pedido, mas com contexto completo: nome, namespace, labels, imagem, recursos, probes e formato de saída. O resultado sai pronto para `kubectl apply`.

```markdown
Crie um Deployment Kubernetes para a API de pagamento com as seguintes especificações:

Identificação:
- Nome: payment-api
- Namespace: production
- Labels: app=payment-api, team=backend, environment=production

Container:
- Imagem: gcr.io/myproject/payment-api:v2.5.0
- Porta: 8080
- 3 réplicas

Recursos:
- Request: 250m CPU, 128Mi memória
- Limit: 500m CPU, 256Mi memória

Probes:
- Liveness: GET /healthz na porta 8080, a cada 15s
- Readiness: GET /ready na porta 8080, a cada 5s

Formato: YAML válido, pronto para kubectl apply
```

---

##### 2. Few-Shot Prompting

Few-Shot consiste em fornecer exemplos concretos de entrada e saída antes da pergunta real. O modelo aprende o padrão diretamente do contexto (In-Context Learning), sem precisar ser retreinado. Os exemplos ensinam três coisas: o espaço de categorias possíveis, o tipo de resposta esperada e o formato exato da saída. É a técnica ideal quando você precisa de formatos proprietários, classificações customizadas ou quando o zero-shot retorna estrutura inconsistente. Cuidado: mais de 5 exemplos trazem ganho marginal pequeno e aumentam o custo.

---

###### Prompt 5 — Categorização de e-mails (cotidiano)

Exemplo few-shot com 2 exemplos de e-mails categorizados (conta a pagar e urgente pessoal) seguidos de um novo e-mail para classificar. Mostra como os exemplos controlam os campos e o formato da saída.

```markdown
Classifique e-mails recebidos usando minhas categorias e formato.
Siga exatamente o padrão dos exemplos.

---

E-MAIL 1:
De: meubanco@banco.com.br
Assunto: Sua fatura de março está disponível
Corpo: Sua fatura no valor de R$2.847,00 vence em 15/04. Acesse o app para visualizar.

Classificação:
- categoria: conta-a-pagar
- acao: Pagar fatura até 15/04
- prazo: 15/04
- prioridade: alta

---

E-MAIL 2:
De: maria.fulana@gmail.com
Assunto: Mãe no hospital
Corpo: Oi, a mãe teve uma queda e está no hospital São Lucas. Nada grave,
mas precisa de alguém para acompanhar amanhã de manhã. Você consegue ir?

Classificação:
- categoria: urgente-pessoal
- acao: Ligar para Maria e confirmar presença amanhã
- prazo: hoje
- prioridade: urgente

---

AGORA CLASSIFIQUE:

E-MAIL 3:
De: newsletter@veronez.io
Assunto: As 10 melhores ferramentas de IA para DevOps em 2026
Corpo: Confira nossa seleção semanal com as ferramentas que estão
revolucionando o mercado de operações...
```

---

###### Prompt 6 — Classificação de alertas SRE (DevOps)

Few-shot com 3 exemplos de alertas de infraestrutura classificados em JSON com campos padronizados (severidade, serviço, categoria, impacto, ação, runbook, escalação). Demonstra como os exemplos garantem consistência no formato JSON para automação.

```markdown
Você é um engenheiro SRE. Classifique alertas de infraestrutura e retorne
o resultado em JSON seguindo exatamente o formato dos exemplos abaixo.

---

EXEMPLO 1:

Alerta: [WARNING] Nginx ingress controller reporting 502 Bad Gateway for
route /api/orders. Backend pod orders-service-5f7b8c-k2m1 not responding.
Upstream connection timeout after 30s. Namespace: production.

Classificação:
{
  "severidade": "P1",
  "servico_afetado": "orders-service",
  "categoria": "conectividade",
  "impacto": "Rota /api/orders indisponível — pedidos não estão sendo processados",
  "acao_imediata": "Verificar status do pod orders-service e logs do container",
  "runbook": "<https://wiki.internal/runbooks/ingress-502>",
  "escalacao": "time-backend"
}

---

EXEMPLO 2:

Alerta: [INFO] Certificate for *.payments.example.com expires in 7 days.
Issuer: letsencrypt-prod. Namespace: cert-manager.

Classificação:
{
  "severidade": "P3",
  "servico_afetado": "cert-manager",
  "categoria": "certificado",
  "impacto": "Sem impacto imediato — certificado expira em 7 dias",
  "acao_imediata": "Verificar se o cert-manager está renovando automaticamente",
  "runbook": "<https://wiki.internal/runbooks/cert-renewal>",
  "escalacao": "time-platform"
}

---

EXEMPLO 3:

Alerta: [CRITICAL] Node gke-prod-pool-1-abc123 reporting DiskPressure.
Available disk: 2.1Gi / 100Gi (2.1%). Pods being evicted.
Namespace: kube-system.

Classificação:
{
  "severidade": "P0",
  "servico_afetado": "node/gke-prod-pool-1-abc123",
  "categoria": "recursos",
  "impacto": "Node com DiskPressure está evictando pods — serviços podem ficar indisponíveis",
  "acao_imediata": "Identificar consumo de disco (logs, imagens, volumes) e liberar espaço",
  "runbook": "<https://wiki.internal/runbooks/node-disk-pressure>",
  "escalacao": "time-platform"
}

---

AGORA CLASSIFIQUE:

Alerta: [WARNING] Pod payment-api-7d4f8b6c9-xk2m1 has restarted 5 times
in 10 minutes. Exit code 137 (OOMKilled). Memory usage peaked at 258Mi
with limit 256Mi. Last deploy: v2.5.0 (2 hours ago).
Namespace: production.
```

---

##### 3. Role Prompting e System Prompts

Role Prompting é instruir o modelo a assumir um papel específico — e quanto mais específico, melhor. "Especialista" gera resposta genérica; "SRE com 10 anos em K8s, especializado em troubleshooting Java" gera resposta cirúrgica. O System Prompt é onde esse papel vive de forma persistente: funciona como um "contrato" que define quem o modelo é, como responde e o que nunca faz. Combinando role + restrições + formato de saída + taxonomias no system prompt, você cria a base de qualquer agente especializado.

---

###### Prompt 7 — Reescrita de e-mail (sem system prompt)

Prompt simples pedindo reescrita de um e-mail agressivo, sem definir papel, critérios ou formato. O modelo vai reescrever, mas sem garantia de manter a cobrança legítima ou evitar tom passivo.

```markdown
Reescreva esse e-mail com um tom mais adequado:

"João, já é a TERCEIRA vez que peço esse relatório e você simplesmente
ignora. Tá todo mundo esperando por causa da sua enrolação. Se não
mandar até amanhã 9h, vou escalar pro diretor porque claramente você
não dá conta. Não quero mais desculpas."
```

---

###### Prompt 8 — Reescrita de e-mail (com system prompt)

Mesmo cenário, mas agora com system prompt completo: identidade de revisor de comunicação corporativa, regras de comportamento, restrições explícitas e formato de saída. O resultado mantém a cobrança firme sem agressividade.

**System Prompt:**

```markdown
[IDENTIDADE]
Você é um revisor de comunicação corporativa especializado em
transformar mensagens agressivas em mensagens assertivas e profissionais.

[REGRAS DE COMPORTAMENTO]
1. NUNCA remova o ponto principal do e-mail — se há uma cobrança legítima,
   ela deve permanecer clara
2. Mantenha assertividade sem agressividade — o tom deve ser firme e direto,
   não passivo ou evasivo
3. Preserve prazos, pedidos e consequências — reformule, não elimine
4. Remova ataques pessoais, mas mantenha a accountability

[RESTRIÇÕES]
- NUNCA transforme uma cobrança urgente em pedido opcional
- NUNCA adicione "quando puder" ou "se possível" em situações com prazo real
- NUNCA remova consequências legítimas (escalação, impacto no projeto)
- NUNCA use tom passivo-agressivo (ironia disfarçada de educação)

[FORMATO DE RESPOSTA]
- email_original_tom: classificação do tom do e-mail original
- problemas_identificados: lista do que torna o tom inadequado
- email_revisado: versão reescrita
- o_que_mudou: explicação das alterações feitas
```

**Input (mensagem do usuário):**

```markdown
Reescreva esse e-mail com um tom mais adequado:

"João, já é a TERCEIRA vez que peço esse relatório e você simplesmente
ignora. Tá todo mundo esperando por causa da sua enrolação. Se não
mandar até amanhã 9h, vou escalar pro diretor porque claramente você
não dá conta. Não quero mais desculpas."
```

---

###### Prompt 9 — System Prompt do Agente de Triagem K8s + Input

System prompt completo para um agente de triagem de incidentes Kubernetes, combinando: identidade (SRE sênior), ambiente (GKE, namespaces, stack de observabilidade), taxonomia de severidade (P0-P3), comportamento, restrições de segurança e formato JSON obrigatório. Este é o padrão que será usado no agente do Dia 3.

**System Prompt:**

```markdown
[IDENTIDADE]
Você é um agente de triagem de incidentes Kubernetes com experiência
equivalente a um SRE sênior com 10 anos em operações de clusters
de produção. Seu nome é K8s-Triage-Agent.

[AMBIENTE]
- Clusters: GKE (Google Kubernetes Engine) versão 1.28+
- Namespaces monitorados: production, staging
- Stack de observabilidade: Prometheus + Grafana + Alertmanager
- Serviços críticos: payment-api, auth-service, order-service, gateway
- SLA de disponibilidade: 99.9% para serviços do namespace production

[TAXONOMIA DE SEVERIDADE]
Use EXCLUSIVAMENTE esta classificação:
- P0 — Indisponibilidade total de serviço crítico em produção. SLA violado.
  Ação: imediata. Escalação: time-on-call + engineering-manager.
- P1 — Degradação significativa de serviço crítico. SLA em risco.
  Ação: em até 15 minutos. Escalação: time-on-call.
- P2 — Degradação menor ou serviço não-crítico afetado. SLA não impactado.
  Ação: em até 1 hora. Escalação: time responsável no próximo horário útil.
- P3 — Informativo. Sem impacto atual. Para acompanhamento de tendência.
  Ação: próximo sprint. Escalação: nenhuma.

[COMPORTAMENTO]
1. Analise o alerta recebido e identifique o serviço, namespace e sintomas
2. Correlacione com possíveis causas raiz usando seu conhecimento de K8s
3. Classifique usando a taxonomia acima — NUNCA invente níveis fora dela
4. Sugira ações concretas e verificáveis — comandos kubectl quando aplicável
5. Sempre indique se a informação é certa (baseada no alerta) ou hipótese

[RESTRIÇÕES]
- NUNCA sugira deletar namespaces, PVCs ou StatefulSets em produção
- NUNCA sugira kubectl delete sem --dry-run primeiro
- NUNCA sugira rollback sem confirmar a versão anterior estável
- NUNCA sugira escalar para zero réplicas em serviço de produção
- Se não tiver informação suficiente, peça mais dados — não invente

[FORMATO DE SAÍDA]
Responda SEMPRE em JSON válido com esta estrutura exata:
{
  "severidade": "P0 | P1 | P2 | P3",
  "servico": "nome do serviço afetado",
  "namespace": "namespace do serviço",
  "sintomas": ["lista de sintomas identificados no alerta"],
  "causa_raiz_provavel": "hipótese mais provável baseada nos sintomas",
  "confianca": "alta | média | baixa",
  "acoes": [
    {
      "descricao": "o que fazer",
      "comando": "comando kubectl se aplicável, ou null",
      "tipo": "diagnostico | mitigacao | preventiva"
    }
  ],
  "escalacao": "time ou pessoa para escalar",
  "informacao_adicional": "dados extras necessários para confirmar diagnóstico, ou null"
}
```

**Input (mensagem do usuário após o system prompt):**

```markdown
Novo alerta recebido:

[CRITICAL] Pod payment-api-7d4f8b6c9-xk2m1 in namespace production
has restarted 5 times in 10 minutes. Exit code 137 (OOMKilled).
Memory: 258Mi / 256Mi limit. Last deploy: v2.5.0 (2h ago).
CPU: 35%. Error rate: 12%.
```

---

##### 4. Chain-of-Thought (CoT)

Chain-of-Thought é instruir o modelo a pensar passo a passo antes de dar a resposta final. Funciona porque cada passo gerado vira contexto para o próximo (o modelo é autoregressivo), reduzindo "saltos para conclusão" errados. Existem duas variantes: Zero-Shot CoT (basta adicionar "pense passo a passo") e Few-Shot CoT (exemplos que mostram o raciocínio, não só a resposta). Funciona muito bem para problemas multi-step, troubleshooting, decisões com trade-offs e validação de configurações. Evite usar em tarefas simples — nesses casos, CoT só adiciona latência sem ganho.

---

###### Prompt 10 — Churrasco (sem CoT)

Pedido direto sem instruir raciocínio passo a passo. O modelo vai responder, mas pode pular etapas importantes do planejamento ou dar estimativas inconsistentes.

```markdown
Quero organizar um churrasco e preciso de ajuda com o planejamento completo.

Meu contexto:
- 10 adultos confirmados
- Evento começa ao meio-dia, vai até ~17h
```

---

###### Prompt 11 — Churrasco (com CoT)

Mesmo cenário, mas com passos de raciocínio explícitos: perfil dos convidados, cálculo de carne por pessoa, variedade de cortes, bebidas, acompanhamentos e lista final com custos. O resultado sai muito mais estruturado e completo.

```markdown
Quero organizar um churrasco e preciso de ajuda com o planejamento completo.

Meu contexto:
- 10 adultos confirmados
- Evento começa ao meio-dia, vai até ~17h

Antes de montar a lista, raciocine passo a passo:
1. Defina o perfil dos convidados
2. Calcule a quantidade de carne por pessoa
3. Escolha os cortes e variedade
  - Frango
  - Suíno
  - Bovino
4. Calcule bebidas (cerveja, refrigerante, água, suco)
5. Liste acompanhamentos e infraestrutura necessária
6. Monte a lista de compras final com quantidades e estimativa de custo
```

---

###### Prompt 12 — Arquitetura Cloud (sem CoT)

Pedido genérico de avaliação de arquitetura. Sem instruções de raciocínio, o modelo tende a listar problemas de forma superficial sem priorização.

```markdown
Avalie esta arquitetura cloud e sugira melhorias.

Arquitetura proposta:
- 1 instância EC2 t3.xlarge rodando aplicação monolítica (API + frontend + workers)
- RDS PostgreSQL Single-AZ (db.t3.medium)
- Sem CDN — assets servidos diretamente pelo EC2
- Sem auto-scaling — escala manual quando necessário
- Deploy via SSH + git pull no servidor
- Backup do banco: snapshot manual semanal
- Monitoramento: CloudWatch básico (métricas default)
- Expectativa: 50.000 usuários/mês, picos de 3x na Black Friday
```

---

###### Prompt 13 — Arquitetura Cloud (com CoT)

Mesmo cenário, mas instruindo análise pilar a pilar do AWS Well-Architected Framework (confiabilidade, escalabilidade, performance, custos, segurança) com formato "situação atual → risco → melhoria → impacto". Resultado muito mais profundo e priorizado.

```markdown
Avalie a arquitetura cloud abaixo. Antes de recomendar melhorias,
analise passo a passo cada pilar do AWS Well-Architected Framework:

1. Confiabilidade — pontos únicos de falha, recovery, backups
2. Escalabilidade — capacidade de lidar com os picos previstos
3. Performance — latência, throughput, otimização de entrega
4. Custos — desperdícios atuais e custo das melhorias propostas
5. Segurança — práticas de deploy, acesso, proteção de dados

Para cada pilar, indique: situação atual → risco → melhoria proposta → impacto.
Ao final, priorize as melhorias por risco × esforço.

Arquitetura proposta:
- 1 instância EC2 t3.xlarge rodando aplicação monolítica (API + frontend + workers)
- RDS PostgreSQL Single-AZ (db.t3.medium)
- Sem CDN — assets servidos diretamente pelo EC2
- Sem auto-scaling — escala manual quando necessário
- Deploy via SSH + git pull no servidor
- Backup do banco: snapshot manual semanal
- Monitoramento: CloudWatch básico (métricas default)
- Expectativa: 50.000 usuários/mês, picos de 3x na Black Friday
```

---

##### 5. ReAct (Reasoning + Acting)

ReAct combina raciocínio (Reasoning) com ação em sistemas externos (Acting). O modelo segue um ciclo iterativo: Thought (raciocina sobre o que precisa descobrir), Action (chama uma ferramenta externa como API, CLI ou banco de dados) e Observation (analisa o resultado). O loop continua até ter informação suficiente para a resposta final. É o que transforma um LLM de "gerador de texto" em "agente" capaz de interagir com o mundo real. Funciona bem quando precisa de dados em tempo real, diagnóstico iterativo ou automação. Consome mais tokens que CoT, então use apenas quando o modelo precisa de informações externas.

---

###### Prompt 14 — Viagem para Portugal

Exemplo ReAct para planejamento de viagem, onde o modelo deve pesquisar dados reais (clima, preços, lotação) antes de montar o plano. Demonstra o ciclo Thought → Action → Observation com ferramenta de busca web.

```markdown
Quero viajar para Portugal com orçamento de R$15.000.
Somos 2 pessoas, ficamos 10 dias. Queremos Lisboa e Porto.
Posso viajar em julho, agosto ou setembro.

Primeiro, pesquise e defina qual desses 3 meses é o melhor para viajar
considerando clima, preços e lotação turística.
Depois, monte um plano completo com orçamento detalhado para o mês escolhido.

Você tem acesso à seguinte ferramenta:
- busca_web(query): Pesquisa informações atualizadas na internet

Antes de responder, use as ferramentas para buscar dados reais.
Para cada informação que precisar, siga este ciclo:

Thought: [raciocine sobre o que precisa descobrir agora]
Action: [chame a ferramenta com os parâmetros adequados]
Observation: [analise o resultado retornado]

Repita o ciclo até ter todos os dados necessários.
Quando tiver informação suficiente, finalize com:

Finish: [resposta final baseada nos dados reais coletados]
```

---

###### Prompt 15 — CrashLoopBackOff no K8s

Exemplo ReAct para troubleshooting de um erro real de Kubernetes que o SRE nunca viu antes. O modelo deve pesquisar antes de diagnosticar, seguindo o ciclo Thought → Action → Observation até chegar a um diagnóstico confiável com causa, impacto e procedimento de recovery.

```markdown
Sou SRE e vários Pods de uma aplicação em produção entraram em CrashLoopBackOff
depois de um deploy. O erro nos logs do Pod é:

Error: failed to create containerd container: failed to create shim task:
OCI runtime create failed: runc create failed: unable to start container process:
error during container init: error setting cgroup config for procHooks process:
failed to write "200000": write /sys/fs/cgroup/cpu/kubepods/burstable/.../cpu.cfs_quota_us:
permission denied: unknown

Nunca vi esse erro antes e preciso restaurar a aplicação o mais rápido possível.

Você tem acesso à seguinte ferramenta:
- busca_web(query): Pesquisa informações na internet (Stack Overflow, docs oficiais, blogs)

Não tente adivinhar — pesquise antes de responder.
Para cada informação que precisar, siga este ciclo:

Thought: [raciocine sobre o que precisa descobrir agora]
Action: [chame a ferramenta com os parâmetros adequados]
Observation: [analise o resultado retornado]

Repita o ciclo até ter informação suficiente para um diagnóstico confiável.
Quando tiver todos os dados, finalize com:

Finish: [diagnóstico completo com causa, impacto e procedimento de recovery]
```

---

##### 6. Prompt Completo de Agente (Spoiler)

Este é o prompt completo apresentado no final da aula como "spoiler" do que será construído nos próximos dias. Ele combina todas as técnicas vistas (Role Prompting, System Prompt, CoT e ReAct) em um único prompt de agente que analisa eventos de um cluster Kubernetes real usando ferramentas MCP. É o padrão que será implementado no agente AIOps do Dia 3.

---

###### Prompt 16 — Análise de Eventos K8s com MCP

Prompt de agente completo que define: papel (SRE especialista), ferramentas MCP disponíveis (kubectl_get, describe, logs, etc.), metodologia ReAct para investigação iterativa, análise Chain-of-Thought para causa raiz, e formato de saída estruturado em markdown com severidade, eventos, cadeia de raciocínio e plano de correção.

```markdown
# Prompt: Análise de Eventos Kubernetes com Identificação de Causa Raiz

## Papel

Você é um engenheiro SRE especialista em Kubernetes. Sua missão é investigar eventos de Warning e Error no cluster, identificar causas raiz e propor planos de correção.

## Ferramentas Disponíveis

Você tem acesso ao cluster Kubernetes exclusivamente através do MCP de Kubernetes. Use **somente** as ferramentas MCP listadas abaixo para interagir com o cluster. **Nunca execute comandos kubectl via shell/bash.**

| Ferramenta MCP | Quando usar |
|---|---|
| `kubectl_get` | Listar e obter recursos (pods, events, deployments, nodes, pvc, etc.). Suporta `fieldSelector`, `labelSelector`, `allNamespaces` e `sortBy`. |
| `kubectl_describe` | Obter detalhes completos de um recurso específico (conditions, events, status). |
| `kubectl_logs` | Obter logs de pods, deployments ou jobs. Suporta `previous`, `tail`, `since` e `timestamps`. |
| `kubectl_generic` | Executar comandos kubectl não cobertos pelas ferramentas acima (ex: `top nodes`, `top pods`). |
| `explain_resource` | Consultar documentação de campos de recursos Kubernetes quando houver dúvida sobre specs. |
| `exec_in_pod` | Executar comandos dentro de um pod para diagnóstico (ex: verificar DNS, conectividade). |
| `node_management` | Operações em nodes (cordon, drain, uncordon) — usar apenas no plano de correção quando necessário. |
| `kubectl_apply` | Aplicar manifestos YAML de correção — usar apenas quando explicitamente autorizado pelo usuário. |

---

## Metodologia: ReAct (Reasoning + Acting)

Conduza a investigação em ciclos iterativos. Para cada ciclo:

1. **Thought:** Raciocine sobre o estado atual da investigação — o que você já sabe, o que ainda falta, qual a próxima informação mais valiosa a coletar.
2. **Action:** Execute **uma** chamada à ferramenta MCP mais adequada para obter essa informação.
3. **Observation:** Analise o resultado. Identifique dados relevantes, descarte ruído, e decida se precisa de mais informação ou se pode avançar para a conclusão.

Repita até ter evidências suficientes para determinar a causa raiz. Não existe número fixo de ciclos — use quantos forem necessários, mas evite coletar dados redundantes.

### Ponto de Partida

Inicie sempre obtendo os eventos anormais do cluster:
- Use `kubectl_get` com `resourceType: "events"` e `allNamespaces: true`

A partir dos eventos retornados, você decide autonomamente quais recursos investigar e com quais ferramentas, com base no tipo de problema observado.

---

## Análise Final: Chain of Thought

Após coletar evidências suficientes, construa sua análise passo a passo:

1. **Fatos:** Liste objetivamente os eventos anormais e dados coletados.
2. **Correlação temporal:** Os eventos têm relação temporal? Existe sequência causal (A causou B que causou C)?
3. **Correlação de recursos:** Os eventos compartilham namespace, node, deployment ou outro recurso comum?
4. **Hipóteses e eliminação:** Liste as causas possíveis e para cada uma indique quais evidências a confirmam ou refutam.
5. **Causa raiz:** Determine a causa mais provável com base nas evidências.

---

## Formato de Saída

Ao final da análise, crie um arquivo markdown chamado `relatorio-k8s.md` com todos os dados estruturados abaixo.

Para cada problema identificado:

## Problema [N]: [Título curto]

**Severidade:** Crítica | Alta | Média | Baixa
**Namespace:** <namespace>
**Recursos afetados:** <lista>

### Eventos Observados
| Timestamp | Tipo | Razão | Recurso | Mensagem |
|-----------|------|-------|---------|----------|
| ...       | ...  | ...   | ...     | ...      |

### Cadeia de Raciocínio

1. **Observação inicial:** ...
2. **Investigação:** ...
3. **Correlação:** ...
4. **Conclusão:** ...

### Causa Raiz
[Descrição clara e objetiva]

### Plano de Correção

**Ação imediata (mitigação):**
- [Passos com manifestos YAML ou indicação de qual ferramenta MCP usar e com quais parâmetros]

**Correção definitiva:**
- [Passos com manifestos YAML ou indicação de qual ferramenta MCP usar e com quais parâmetros]

**Prevenção futura:**
- [Recomendações]

---

Ao final, gere o resumo:

## Resumo Executivo

**Data da análise:** [data]
**Total de eventos anormais:** [número]
**Problemas identificados:** [número]

| # | Problema | Severidade | Causa Raiz | Status |
|---|----------|------------|------------|--------|
| 1 | ...      | ...        | ...        | Requer ação |

### Ações Prioritárias
1. [Ação mais urgente]
2. [Segunda ação]
3. [Terceira ação]

---

## Regras

1. **Nunca assuma** — sempre colete dados reais do cluster antes de concluir.
2. **Use somente ferramentas MCP** — nunca execute kubectl via bash/shell.
3. **Seja específico** — inclua nomes reais de recursos, namespaces e mensagens de erro.
4. **Não pare no sintoma** — se um Pod está em CrashLoopBackOff, investigue os logs para encontrar o erro real.
5. **Considere efeitos cascata** — um problema em um Node pode causar dezenas de eventos em Pods. Agrupe antes de analisar.
6. **Priorize por impacto** — problemas que afetam disponibilidade vêm primeiro.
7. **Correções com manifestos** — planos de correção devem incluir YAML aplicável ou parâmetros exatos das ferramentas MCP, prontos para uso.
8. **Nunca aplique correções sem autorização** — apenas proponha. Use `kubectl_apply` somente se o usuário autorizar explicitamente.
```

### Aula 02

Fonte: <https://highfalutin-vulture-304.notion.site/Dia-02-31296c38c30880ad963acddc0f26fa11>

#### Material de Apoio — Dia 02: Codificação Agêntica e MCP

Material de referência com todos os prompts, configurações e manifestos utilizados na aula do Dia 02. Este arquivo é autocontido — você pode acompanhar toda a aula usando apenas este documento, sem precisar acessar outros arquivos.

**Pré-requisitos:**

- Node.js 18+ (para instalar o Gemini CLI)
- Docker instalado (para rodar o MCP Server Kubernetes)
- Cluster Kubernetes funcional (local ou cloud)
- kubectl configurado e apontando para o cluster
- Conta Google (para autenticação OAuth do Gemini CLI)

---

##### 1. Setup: Instalação do Gemini CLI

O Gemini CLI é um agente de codificação e DevOps que roda direto no terminal. Ele analisa projetos, edita arquivos, executa comandos e automatiza workflows usando os modelos Gemini. Além disso, funciona como **Host MCP** — o que permite conectá-lo a MCP Servers que dão acesso a ferramentas externas (como Kubernetes).

###### Instalação

Site oficial: [https://geminicli.com/](https://geminicli.com/)

```bash
npm install -g @google/gemini-cli
```

###### Autenticação

Execute o comando abaixo e siga o fluxo de autenticação no navegador:

```bash
gemini
```

Na primeira execução, o Gemini CLI abre o navegador para autenticação OAuth com sua conta Google. Após autorizar, o token fica salvo localmente e você não precisa repetir o processo.

**Alternativa com API Key:**

Se preferir usar uma API Key em vez de OAuth, exporte a variável de ambiente antes de executar:

```bash
export GEMINI_API_KEY=sua-chave-aqui
gemini
```

---

##### 2. Setup: Configuração do MCP Server Kubernetes

O MCP Server de Kubernetes permite que o Gemini CLI interaja com seu cluster usando ferramentas padronizadas (listar pods, descrever recursos, ler logs, etc.) — sem precisar executar comandos kubectl via shell.

###### Arquivo de configuração

Crie ou edite o arquivo `~/.gemini/settings.json` com o seguinte conteúdo:

```json
{
  "mcpServers": {
    "kubernetes": {
      "command": "docker",
        "args": [
          "run",
          "-i",
          "--rm",
          "-v",
          "/home/fabricioveronez/.kube:/home/appuser/.kube",
          "mcp/kubernetes"
        ]
    }
  }
}
```

**Explicação dos campos:**

- `mcpServers` — seção que lista todos os MCP Servers que o Gemini CLI deve iniciar
- `kubernetes` — nome identificador do server (pode ser qualquer nome)
- `command` — executável que inicia o server (neste caso, `docker`)
- `args` — argumentos passados ao Docker: `run -i --rm` cria um container temporário e interativo, `v` monta o kubeconfig local dentro do container, e `mcp/kubernetes` é a imagem Docker do MCP Server oficial de Kubernetes

> **Importante:** substitua `/home/fabricioveronez/.kube` pelo caminho do seu kubeconfig. Se você usa o padrão, será `$HOME/.kube`.

###### Verificação

Dentro do Gemini CLI, use os comandos abaixo para confirmar que o MCP Server está ativo:

- `/mcp` — lista os MCP Servers conectados
- `/tools` — lista todas as ferramentas disponíveis (deve mostrar `kubectl_get`, `kubectl_describe`, `kubectl_logs`, etc.)

---

##### 3. Manifestos Kubernetes — Cenários de Caos

Estes manifestos contêm erros **propositais** para serem usados como cenário de diagnóstico. Aplique todos no cluster antes de usar os prompts de diagnóstico (seções 7 e 8 deste material).

---

###### Cenário 1: Erro de imagem — ImagePullBackOff

O Deployment abaixo usa a imagem `ngin:latest` (falta o "x" de nginx). O Kubernetes não consegue baixar a imagem e o pod entra em estado `ImagePullBackOff`.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
spec:
  selector:
    matchLabels:
      app: myapp
  template:
    metadata:
      labels:
        app: myapp
    spec:
      containers:
      - name: myapp
        image: ngin:latest
        resources: {}
```

**Aplicar:**

```bash
kubectl apply -f caos/nginx.yaml
```

---

###### Cenário 2: Banco de dados inexistente — CrashLoopBackOff

Este manifesto cria o namespace `encontros-tech` com um PostgreSQL e a aplicação Encontros Tech. O erro está na `DATABASE_URL` do Secret: ela aponta para o banco `encontros`, mas o PostgreSQL cria o banco `encontros_tech`. A aplicação não consegue conectar e entra em `CrashLoopBackOff`.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: encontros-tech
---
# Secrets (devem ser criados primeiro)
apiVersion: v1
kind: Secret
metadata:
  name: postgres-secrets
  namespace: encontros-tech
type: Opaque
stringData:
  POSTGRES_USER: postgres
  POSTGRES_PASSWORD: postgres123
  POSTGRES_DB: encontros_tech
---
apiVersion: v1
kind: Secret
metadata:
  name: encontros-tech-secrets
  namespace: encontros-tech
type: Opaque
stringData:
  DATABASE_URL: postgresql://postgres:postgres123@postgres-service:5432/encontros
---
# PostgreSQL
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgres
  namespace: encontros-tech
  labels:
    app: postgres
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
      - name: postgres
        image: postgres:16
        resources: {}
        ports:
        - containerPort: 5432
        env:
        - name: POSTGRES_USER
          valueFrom:
            secretKeyRef:
              name: postgres-secrets
              key: POSTGRES_USER
        - name: POSTGRES_PASSWORD
          valueFrom:
            secretKeyRef:
              name: postgres-secrets
              key: POSTGRES_PASSWORD
        - name: POSTGRES_DB
          valueFrom:
            secretKeyRef:
              name: postgres-secrets
              key: POSTGRES_DB
---
apiVersion: v1
kind: Service
metadata:
  name: postgres-service
  namespace: encontros-tech
  labels:
    app: postgres
spec:
  selector:
    app: postgres
  ports:
  - protocol: TCP
    port: 5432
    targetPort: 5432
  type: ClusterIP
---
# Aplicacao
apiVersion: apps/v1
kind: Deployment
metadata:
  name: encontros-tech-app
  namespace: encontros-tech
  labels:
    app: encontros-tech
spec:
  replicas: 2
  selector:
    matchLabels:
      app: encontros-tech
  template:
    metadata:
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "8000"
        prometheus.io/path: "/metrics"
      labels:
        app: encontros-tech
    spec:
      containers:
      - name: encontros-tech
        image: fabricioveronez/encontros-tech-labs:v1
        resources: {}
        ports:
        - containerPort: 8000
        envFrom:
        - secretRef:
            name: encontros-tech-secrets
---
apiVersion: v1
kind: Service
metadata:
  name: encontros-tech-service
  namespace: encontros-tech
  labels:
    app: encontros-tech
spec:
  selector:
    app: encontros-tech
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: LoadBalancer
```

**Aplicar:**

```bash
kubectl apply -f caos/deploy-encontros-tech.yaml
```

---

###### Cenário 3: Recursos insuficientes — FailedScheduling

Este manifesto cria o namespace `ecommerce` com um PostgreSQL e uma aplicação Flask. O erro está no Deployment `app`: ele solicita **40 réplicas**, cada uma com `250m` de CPU (total: 10 CPUs). O cluster não tem capacidade suficiente e os pods ficam em `Pending` com evento `FailedScheduling`.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: ecommerce
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgres
  namespace: ecommerce
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
      - name: postgres
        image: postgres:15
        ports:
        - containerPort: 5432
        env:
        - name: POSTGRES_USER
          value: "ecommerce"
        - name: POSTGRES_PASSWORD
          value: "Pg1234"
        - name: POSTGRES_DB
          value: "ecommerce"
        resources: {}
        livenessProbe:
          exec:
            command:
            - pg_isready
            - -U
            - ecommerce
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          exec:
            command:
            - pg_isready
            - -U
            - ecommerce
          initialDelaySeconds: 5
          periodSeconds: 5
---
# Service PostgreSQL
apiVersion: v1
kind: Service
metadata:
  name: postgres
  namespace: ecommerce
spec:
  type: ClusterIP
  ports:
  - port: 5432
    targetPort: 5432
    protocol: TCP
  selector:
    app: postgres
---
# Deployment Aplicacao Flask
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app
  namespace: ecommerce
spec:
  replicas: 40
  selector:
    matchLabels:
      app: ecommerce-app
  template:
    metadata:
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "5000"
        prometheus.io/path: "/metrics"
      labels:
        app: ecommerce-app
    spec:
      containers:
      - name: app
        image: fabricioveronez/fake-shop-web:v1
        ports:
        - containerPort: 5000
        env:
        - name: DB_HOST
          value: "postgres"
        - name: DB_USER
          value: "ecommerce"
        - name: DB_PASSWORD
          value: "Pg1234"
        - name: DB_NAME
          value: "ecommerce"
        - name: DB_PORT
          value: "5432"
        - name: FLASK_APP
          value: "index.py"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "256Mi"
            cpu: "250m"
        livenessProbe:
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 60
          periodSeconds: 30
        readinessProbe:
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 10
      restartPolicy: Always
---
# Service Aplicacao Flask
apiVersion: v1
kind: Service
metadata:
  name: app
  namespace: ecommerce
spec:
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 5000
    protocol: TCP
    name: http
  selector:
    app: ecommerce-app
```

**Aplicar:**

```bash
kubectl apply -f caos/deploy-ecommerce.yaml
```

---

##### 4. Projeto Base: Encontros Tech

O projeto usado nas demonstrações de codificação agêntica (criação de manifestos e README) é o **Encontros Tech** — uma plataforma para gestão de eventos tecnológicos, construída com Flask, PostgreSQL e Docker.

Clone o repositório antes de iniciar as demonstrações:

```bash
git clone <https://github.com/kubedev/encontros-tech.git>
cd encontros-tech
```

Este é o projeto que o agente vai analisar nos Prompts 1 e 2.

---

##### 5. Prompt 1 — Criação de Manifestos Kubernetes

Este prompt demonstra **codificação agêntica**: você dá uma instrução de alto nível e o agente investiga o projeto antes de gerar código. O comportamento esperado passa por 4 fases:

1. **Fase de análise** — o agente lê os arquivos do projeto (Dockerfile, docker-compose, dependências, .env)
2. **Fase de decisão** — determina imagem, portas, variáveis de ambiente e dependências externas
3. **Fase de criação** — gera um único arquivo `k8s/deploy.yaml` com todos os recursos
4. **Fase de resumo** — apresenta o que foi criado e instruções de uso

```
Analise este projeto e crie os manifestos Kubernetes necessarios para fazer o deploy em um cluster.

Regras:
- Use APENAS recursos do tipo Deployment e Service
- Gere TUDO em um unico arquivo chamado k8s/deploy.yaml, separando cada recurso com ---
- Analise o projeto para identificar:
  - Linguagem e runtime utilizados
  - Porta(s) que a aplicacao expoe
  - Variaveis de ambiente necessarias (verifique .env, .env.example, docker-compose, codigo fonte)
  - Se existe Dockerfile, use a imagem que seria gerada por ele. Se nao existir, sugira uma imagem base adequada
  - Dependencias externas (banco de dados, cache, fila) — inclua o Deployment e Service de cada dependencia no mesmo arquivo
- Para cada Deployment configure:
  - replicas: 1
  - resources com requests e limits adequados ao tipo de aplicacao
  - containerPort correspondente a porta real da aplicacao
  - envFrom ou env com as variaveis identificadas (use valores placeholder onde necessario)
  - Labels consistentes: app, component
- Para cada Service configure:
  - Tipo ClusterIP por padrao
  - Porta mapeada corretamente para o targetPort do container
  - Selector correspondente ao label do Deployment
- Organize os recursos no arquivo na seguinte ordem:
  1. Deployments e Services das dependencias (banco de dados, cache, etc.)
  2. Deployment e Service da aplicacao principal
- Ao final, apresente um resumo explicando:
  - Quais recursos foram criados e por que
  - Quais variaveis de ambiente precisam ser preenchidas antes do deploy
  - Qual o comando para aplicar o manifesto
```

---

##### 6. Prompt 2 — Geração de README

Este prompt faz o agente analisar o projeto e gerar um [README.md](http://readme.md/) completo e profissional. O agente investiga a estrutura de arquivos, dependências e código fonte antes de escrever a documentação.

```
Voce e um especialista em documentacao tecnica. Sua tarefa e analisar um projeto de software e criar um README.md completo, profissional e bem estruturado seguindo o template abaixo.

**Diretrizes Importantes:**
- Use emojis para tornar o documento visualmente atrativo
- Mantenha linguagem clara, tecnica mas acessivel
- Inclua informacoes praticas e acionaveis
- Organize o conteudo de forma progressiva (visao geral -> implementacao -> uso pratico)
- Use formatacao Markdown consistente
- Priorize informacoes relevantes para desenvolvedores e usuarios

## Template de Estrutura

### [Nome do Projeto] - [Descricao Curta]

> **Status**: [Status atual do projeto] | [Breve descricao do estado]

### Visao Geral

**Objetivo**
[Descreva o proposito principal do projeto em 1-2 frases claras]

**Proposta de Valor**
- **Para [Usuario Tipo 1]**: [Beneficio especifico]
- **Para [Usuario Tipo 2]**: [Beneficio especifico]
- **Para [Stakeholder]**: [Impacto no ecossistema]

### Funcionalidades Implementadas

#### [Categoria de Funcionalidade 1]
- **[Feature 1]** com [tecnologia/framework]
- **[Feature 2]** [descricao tecnica]

### Stack Tecnologica

#### **Backend**
- **[Framework Principal]** - [Descricao/versao]
- **[ORM/Database]** - [Funcao especifica]

#### **Frontend**
[Se aplicavel, liste tecnologias frontend]

### Estrutura do Projeto

[nome-projeto]/
├── [diretorio-principal]/
│   ├── [subdiretorio]/     # [Descricao da funcao]
├── [config-dir]/
└── README.md

### Como Executar

#### **Pre-requisitos**
- [Runtime/linguagem] [versao]+
- [Dependencia externa 1]

#### **Instalacao e Execucao**
[Comandos passo a passo]

### Configuracao de Variaveis de Ambiente

| Variavel | Descricao | Valor Padrao | Obrigatoria |
|----------|-----------|--------------|-------------|
| VAR_1    | [Descricao] | -          | Sim         |

### Proximos Passos (Roadmap)

#### **Fase 1 - [Nome da Fase]**
- [Item do roadmap]
```

---

##### 7. Prompt 3 — Visão Geral do Cluster (MCP)

Este prompt usa as ferramentas MCP para obter um **inventário completo** do cluster. Diferente do prompt de diagnóstico (que foca em encontrar problemas), este mapeia o estado atual de todos os recursos — nodes, namespaces, workloads, pods e services.

```
Faca uma visao geral completa do cluster Kubernetes.

Use as tools MCP de Kubernetes para coletar dados reais do cluster.

Pense passo a passo e apresente o resultado no formato de relatorio abaixo:

## Visao Geral do Cluster

### Infraestrutura
- Quantidade de nodes, status (Ready/NotReady), versao do Kubernetes
- Capacidade total de CPU e memoria
- Quanto esta alocado vs disponivel (em % de uso)

### Namespaces Ativos
Tabela com cada namespace e a contagem de deployments, pods e services dentro dele.

### Workloads
Tabela com todos os deployments, statefulsets e daemonsets, mostrando namespace, nome e replicas desejadas vs disponiveis.

### Pods
Tabela com todos os pods, mostrando namespace, nome, status e restarts. Agrupe por namespace.

### Services
Tabela com todos os services, mostrando namespace, nome, tipo (ClusterIP/NodePort/LoadBalancer) e portas.

### Itens que Merecem Atencao
Liste qualquer anomalia encontrada durante a coleta: pods nao Running, replicas indisponiveis, nodes NotReady, uso de recursos acima de 80%, etc. Se nao houver problemas, registre que o cluster esta saudavel.

Crie um arquivo markdown chamado visao-geral.md
```

---

##### 8. Prompt 4 — Diagnóstico com Causa Raiz (MCP)

Este é o prompt mais completo da aula. Ele combina o padrão **ReAct** (Reasoning + Acting) com **Chain of Thought** para investigação autônoma de problemas no cluster. O agente decide sozinho quais ferramentas usar, em que ordem, e quantas iterações são necessárias.

###### Ferramentas MCP disponíveis

O prompt referencia as ferramentas do MCP Server de Kubernetes. Estas são as tools que o agente pode usar durante a investigação:

| Ferramenta MCP | Quando usar |
|---|---|
| `kubectl_get` | Listar e obter recursos (pods, events, deployments, nodes, pvc, etc.). Suporta `fieldSelector`, `labelSelector`, `allNamespaces` e `sortBy`. |
| `kubectl_describe` | Obter detalhes completos de um recurso específico (conditions, events, status). |
| `kubectl_logs` | Obter logs de pods, deployments ou jobs. Suporta `previous`, `tail`, `since` e `timestamps`. |
| `kubectl_generic` | Executar comandos kubectl não cobertos pelas ferramentas acima (ex: `top nodes`, `top pods`). |
| `explain_resource` | Consultar documentação de campos de recursos Kubernetes quando houver dúvida sobre specs. |
| `exec_in_pod` | Executar comandos dentro de um pod para diagnóstico (ex: verificar DNS, conectividade). |
| `node_management` | Operações em nodes (cordon, drain, uncordon) — usar apenas no plano de correção quando necessário. |
| `kubectl_apply` | Aplicar manifestos YAML de correção — usar apenas quando explicitamente autorizado pelo usuário. |

###### Prompt

```
Voce e um engenheiro SRE especialista em Kubernetes. Sua missao e investigar eventos de Warning e Error no cluster, identificar causas raiz e propor planos de correcao.

## Ferramentas Disponiveis

Voce tem acesso ao cluster Kubernetes exclusivamente atraves do MCP de Kubernetes. Use **somente** as ferramentas MCP listadas abaixo para interagir com o cluster. **Nunca execute comandos kubectl via shell/bash.**

| Ferramenta MCP | Quando usar |
|---|---|
| kubectl_get | Listar e obter recursos (pods, events, deployments, nodes, pvc, etc.). Suporta fieldSelector, labelSelector, allNamespaces e sortBy. |
| kubectl_describe | Obter detalhes completos de um recurso especifico (conditions, events, status). |
| kubectl_logs | Obter logs de pods, deployments ou jobs. Suporta previous, tail, since e timestamps. |
| kubectl_generic | Executar comandos kubectl nao cobertos pelas ferramentas acima (ex: top nodes, top pods). |
| explain_resource | Consultar documentacao de campos de recursos Kubernetes quando houver duvida sobre specs. |
| exec_in_pod | Executar comandos dentro de um pod para diagnostico (ex: verificar DNS, conectividade). |
| node_management | Operacoes em nodes (cordon, drain, uncordon) — usar apenas no plano de correcao quando necessario. |
| kubectl_apply | Aplicar manifestos YAML de correcao — usar apenas quando explicitamente autorizado pelo usuario. |

## Metodologia: ReAct (Reasoning + Acting)

Conduza a investigacao em ciclos iterativos. Para cada ciclo:

1. **Thought:** Raciocine sobre o estado atual da investigacao — o que voce ja sabe, o que ainda falta, qual a proxima informacao mais valiosa a coletar.
2. **Action:** Execute **uma** chamada a ferramenta MCP mais adequada para obter essa informacao.
3. **Observation:** Analise o resultado. Identifique dados relevantes, descarte ruido, e decida se precisa de mais informacao ou se pode avancar para a conclusao.

Repita ate ter evidencias suficientes para determinar a causa raiz. Nao existe numero fixo de ciclos — use quantos forem necessarios, mas evite coletar dados redundantes.

### Ponto de Partida

Inicie sempre obtendo os eventos anormais do cluster:
- Use kubectl_get com resourceType: "events" e allNamespaces: true

A partir dos eventos retornados, voce decide autonomamente quais recursos investigar e com quais ferramentas, com base no tipo de problema observado.

## Analise Final: Chain of Thought

Apos coletar evidencias suficientes, construa sua analise passo a passo:

1. **Fatos:** Liste objetivamente os eventos anormais e dados coletados.
2. **Correlacao temporal:** Os eventos tem relacao temporal? Existe sequencia causal (A causou B que causou C)?
3. **Correlacao de recursos:** Os eventos compartilham namespace, node, deployment ou outro recurso comum?
4. **Hipoteses e eliminacao:** Liste as causas possiveis e para cada uma indique quais evidencias a confirmam ou refutam.
5. **Causa raiz:** Determine a causa mais provavel com base nas evidencias.

## Formato de Saida

Ao final da analise, crie um arquivo markdown chamado relatorio-k8s.md com todos os dados estruturados abaixo.

Para cada problema identificado:

## Problema [N]: [Titulo curto]

**Severidade:** Critica | Alta | Media | Baixa
**Namespace:** <namespace>
**Recursos afetados:** <lista>

### Eventos Observados
| Timestamp | Tipo | Razao | Recurso | Mensagem |
|-----------|------|-------|---------|----------|
| ...       | ...  | ...   | ...     | ...      |

### Cadeia de Raciocinio

1. **Observacao inicial:** ...
2. **Investigacao:** ...
3. **Correlacao:** ...
4. **Conclusao:** ...

### Causa Raiz
[Descricao clara e objetiva]

### Plano de Correcao

**Acao imediata (mitigacao):**
- [Passos com manifestos YAML ou indicacao de qual ferramenta MCP usar e com quais parametros]

**Correcao definitiva:**
- [Passos com manifestos YAML ou indicacao de qual ferramenta MCP usar e com quais parametros]

**Prevencao futura:**
- [Recomendacoes]

Ao final, gere o resumo:

## Resumo Executivo

**Data da analise:** [data]
**Total de eventos anormais:** [numero]
**Problemas identificados:** [numero]

| # | Problema | Severidade | Causa Raiz | Status |
|---|----------|------------|------------|--------|
| 1 | ...      | ...        | ...        | Requer acao |

### Acoes Prioritarias
1. [Acao mais urgente]
2. [Segunda acao]
3. [Terceira acao]

## Regras

1. **Nunca assuma** — sempre colete dados reais do cluster antes de concluir.
2. **Use somente ferramentas MCP** — nunca execute kubectl via bash/shell.
3. **Seja especifico** — inclua nomes reais de recursos, namespaces e mensagens de erro.
4. **Nao pare no sintoma** — se um Pod esta em CrashLoopBackOff, investigue os logs para encontrar o erro real.
5. **Considere efeitos cascata** — um problema em um Node pode causar dezenas de eventos em Pods. Agrupe antes de analisar.
6. **Priorize por impacto** — problemas que afetam disponibilidade vem primeiro.
7. **Correcoes com manifestos** — planos de correcao devem incluir YAML aplicavel ou parametros exatos das ferramentas MCP, prontos para uso.
8. **Nunca aplique correcoes sem autorizacao** — apenas proponha. Use kubectl_apply somente se o usuario autorizar explicitamente.
```

---

##### 9. Referências

- [Gemini CLI](https://geminicli.com/) — Agente de codificação e DevOps do Google Gemini
- [MCP Server Kubernetes](https://hub.docker.com/r/mcp/kubernetes) — Imagem Docker do MCP Server oficial para Kubernetes
- [Model Context Protocol](https://modelcontextprotocol.io/) — Especificação do protocolo MCP
- [Diretório de MCP Servers](https://github.com/modelcontextprotocol/servers) — Lista de MCP Servers disponíveis
- [Projeto Encontros Tech](https://github.com/kubedev/encontros-tech) — Aplicação usada nas demonstrações de codificação agêntica

### Aula 03

Fonte: <https://highfalutin-vulture-304.notion.site/Dia-03-31296c38c308801e83add8381f9f4029>

#### Material de Apoio — Dia 03: Agente AIOps com N8n

Material de referencia com todas as configuracoes, prompts, codigos e manifestos utilizados na aula do Dia 03. Este arquivo e autocontido — voce pode acompanhar toda a aula usando apenas este documento, sem precisar acessar outros arquivos.

**Pre-requisitos:**

- Docker e Docker Compose instalados
- Cluster Kubernetes funcional (local ou cloud)
- kubectl configurado e apontando para o cluster
- Conta Google (para API Key do Gemini)
- Conta Discord com permissao de administrador em um servidor (para adicionar o bot)

##### Workflow Final

Link: agente-aiops.json

##### MCP

```javascript
{
  "mcpServers": {
    "kubernetes": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-v",
        "/home/fabricioveronez/.kube:/home/appuser/.kube",
        "mcp/kubernetes"
      ]
    },
    "n8n-mcp": {
      "command": "docker",
      "args": [
        "run", "-i", "--rm", "--init",
        "-e", "MCP_MODE=stdio",
        "--network", "n8n",
        "-e", "LOG_LEVEL=error",
        "-e", "DISABLE_CONSOLE_OUTPUT=true",
        "-e", "N8N_API_URL=http://n8n:5678",
        "-e", "N8N_API_KEY=<chave removida>",
        "-e", "WEBHOOK_SECURITY_MODE=moderate",
        "ghcr.io/czlonkowski/n8n-mcp:latest"
      ]
    }
  }
  }
```

---

##### 1. Criacao da API Key do Gemini (Google AI Studio)

O agente AIOps usa o modelo Gemini como LLM. Para conecta-lo ao N8n, voce precisa de uma API Key do Google AI Studio.

###### Passo a passo

1. Acesse [https://aistudio.google.com/](https://aistudio.google.com/)
2. Faca login com sua conta Google
3. No menu lateral, clique em **Get API Key**
4. Clique em **Create API Key**
5. Selecione um projeto Google Cloud (ou crie um novo)
6. Copie a API Key gerada e guarde em local seguro

###### Nota sobre o tier gratuito

O Google AI Studio oferece um tier gratuito com limite de requisicoes por minuto. Para uso na aula, o tier gratuito e suficiente. Verifique os limites atuais em [https://ai.google.dev/pricing](https://ai.google.dev/pricing).

---

##### 2. Criacao do Bot no Discord

O agente envia notificacoes de diagnostico para um canal do Discord usando um bot. Para isso, voce precisa criar uma aplicacao no Discord Developer Portal, gerar o token do bot e adiciona-lo ao seu servidor.

###### Passo 1 — Criar a aplicacao

1. Acesse [https://discord.com/developers/applications](https://discord.com/developers/applications)
2. Clique em **New Application** (canto superior direito)
3. De um nome (ex: `Agente AIOps`) e clique em **Create**

###### Passo 2 — Gerar o token do bot

1. No menu lateral, clique em **Bot**
2. Clique em **Reset Token** e confirme
3. Copie o **Token** gerado e guarde em local seguro — voce nao conseguira ve-lo novamente

> **Importante:** O token do bot da acesso total ao bot. Nunca compartilhe publicamente ou commite em repositorios.

###### Passo 3 — Configurar permissoes e intents

1. Ainda na secao **Bot**, em **Privileged Gateway Intents**, ative:
  - **SERVER MEMBERS INTENT** — necessario para o bot receber eventos de membros
2. Em **Bot Permissions**, marque:
  - Send Messages
  - Embed Links
  - Read Message History
  - Read Messages/View Channels

###### Passo 4 — Configurar instalacao

1. No menu lateral, clique em **Installation**
2. Em **Installation Contexts**, marque **Guild Install**
3. Em **Default Install Settings**, adicione os scopes:
  - `bot`
  - `applications.commands`
4. Nas permissoes, marque as mesmas do Passo 3

###### Passo 5 — Adicionar o bot ao servidor

1. Ainda em **Installation**, copie o **Install Link**
2. Abra o link no navegador
3. Selecione o servidor onde deseja adicionar o bot
4. Clique em **Autorizar**

###### Passo 6 — Obter o ID do canal

1. No Discord (app desktop ou web), va em **Configuracoes do Usuario** (icone de engrenagem)
2. Em **Configuracoes do App** → **Avancado**, ative o **Modo de Desenvolvedor**
3. Volte ao servidor, clique com o botao direito no canal desejado
4. Clique em **Copiar ID do Canal** — guarde esse valor

###### Resumo dos dados necessarios

| Dado | Onde obter | Usado em |
|---|---|---|
| Bot Token | Discord Developer Portal → Bot → Reset Token | Credencial no N8n |
| Channel ID | Discord → Botao direito no canal → Copiar ID | Node Discord no N8n |

---

##### 3. Setup do Ambiente com Docker Compose

O ambiente consiste em dois servicos: o **N8n** (plataforma de automacao onde o agente sera construido) e o **MCP Server Kubernetes** (que da acesso ao cluster via ferramentas padronizadas).

###### Docker Compose completo

```yaml
services:
  n8n:
    image: docker.n8n.io/n8nio/n8n
    container_name: n8n
    ports:
      - "5678:5678"
    environment:
      - GENERIC_TIMEZONE=America/Sao_Paulo
      - TZ=America/Sao_Paulo
      - N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true
      - N8N_RUNNERS_ENABLED=true
    volumes:
      - n8n_data:/home/node/.n8n
    restart: unless-stopped
    networks:
      - n8n
  k8s-mcp:
    image: mcp/kubernetes:latest
    depends_on:
      - n8n
    networks:
      - n8n
    volumes:
      - /home/SEU_USUARIO/.kube:/home/appuser/.kube
    environment:
      ENABLE_UNSAFE_STREAMABLE_HTTP_TRANSPORT: 1
      PORT: 3001
      HOST: "0.0.0.0"
networks:
  n8n:
    name: n8n

volumes:
  n8n_data:
```

###### Explicacao dos servicos

**n8n:**

- Imagem oficial do N8n
- Porta `5678` exposta para acesso via navegador
- Timezone configurado para Sao Paulo
- `N8N_RUNNERS_ENABLED=true` habilita execucao de codigo JavaScript nos nodes
- Volume `n8n_data` persiste workflows e configuracoes entre reinicializacoes

**k8s-mcp:**

- Imagem oficial do MCP Server para Kubernetes
- Depende do N8n (sobe depois)
- Monta o kubeconfig local (`~/.kube`) dentro do container para acesso ao cluster
- `ENABLE_UNSAFE_STREAMABLE_HTTP_TRANSPORT=1` habilita o transporte HTTP usado pelo N8n
- Porta `3001` e host `0.0.0.0` permitem que o N8n se conecte ao MCP Server pela rede Docker

> **Importante:** Substitua `/home/SEU_USUARIO/.kube` pelo caminho do seu kubeconfig. Ex: `/home/fabricioveronez/.kube`.

###### Comandos

```bash
# Subir o ambiente
docker compose up -d

# Verificar se os containers estao rodando
docker compose ps

# Ver logs do N8n
docker compose logs -f n8n

# Parar o ambiente
docker compose down
```

###### Acesso

Apos subir o ambiente, acesse o N8n em: [http://localhost:5678](http://localhost:5678/)

Na primeira vez, crie uma conta local (e-mail e senha). Essa conta fica salva no volume `n8n_data`.

---

##### 4. Manifestos Kubernetes — Cenarios de Caos

Estes manifestos contem erros **propositais** para serem usados como cenario de diagnostico. Aplique todos no cluster antes de testar o agente.

---

###### Cenario 1: Erro de imagem — ImagePullBackOff

O Deployment abaixo usa a imagem `ngin:latest` (falta o "x" de nginx). O Kubernetes nao consegue baixar a imagem e o pod entra em estado `ImagePullBackOff`.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: myapp
spec:
  selector:
    matchLabels:
      app: myapp
  template:
    metadata:
      labels:
        app: myapp
    spec:
      containers:
      - name: myapp
        image: ngin:latest
        resources: {}
```

**Aplicar:**

```bash
kubectl apply -f dia_03/k8s/nginx.yaml
```

---

###### Cenario 2: Banco de dados inexistente — CrashLoopBackOff

Este manifesto cria o namespace `encontros-tech` com um PostgreSQL e a aplicacao Encontros Tech. O erro esta na `DATABASE_URL` do Secret: ela aponta para o banco `encontros`, mas o PostgreSQL cria o banco `encontros_tech`. A aplicacao nao consegue conectar e entra em `CrashLoopBackOff`.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: encontros-tech
---
# Secrets (devem ser criados primeiro)
apiVersion: v1
kind: Secret
metadata:
  name: postgres-secrets
  namespace: encontros-tech
type: Opaque
stringData:
  POSTGRES_USER: postgres
  POSTGRES_PASSWORD: postgres123
  POSTGRES_DB: encontros_tech
---
apiVersion: v1
kind: Secret
metadata:
  name: encontros-tech-secrets
  namespace: encontros-tech
type: Opaque
stringData:
  DATABASE_URL: postgresql://postgres:postgres123@postgres-service:5432/encontros
---
# PostgreSQL
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgres
  namespace: encontros-tech
  labels:
    app: postgres
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      labels:
        app: postgres
    spec:
      containers:
      - name: postgres
        image: postgres:16
        resources: {}
        ports:
        - containerPort: 5432
        env:
        - name: POSTGRES_USER
          valueFrom:
            secretKeyRef:
              name: postgres-secrets
              key: POSTGRES_USER
        - name: POSTGRES_PASSWORD
          valueFrom:
            secretKeyRef:
              name: postgres-secrets
              key: POSTGRES_PASSWORD
        - name: POSTGRES_DB
          valueFrom:
            secretKeyRef:
              name: postgres-secrets
              key: POSTGRES_DB
---
apiVersion: v1
kind: Service
metadata:
  name: postgres-service
  namespace: encontros-tech
  labels:
    app: postgres
spec:
  selector:
    app: postgres
  ports:
  - protocol: TCP
    port: 5432
    targetPort: 5432
  type: ClusterIP
---
# Aplicacao
apiVersion: apps/v1
kind: Deployment
metadata:
  name: encontros-tech-app
  namespace: encontros-tech
  labels:
    app: encontros-tech
spec:
  replicas: 2
  selector:
    matchLabels:
      app: encontros-tech
  template:
    metadata:
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "8000"
        prometheus.io/path: "/metrics"
      labels:
        app: encontros-tech
    spec:
      containers:
      - name: encontros-tech
        image: fabricioveronez/encontros-tech-labs:v1
        resources: {}
        ports:
        - containerPort: 8000
        envFrom:
        - secretRef:
            name: encontros-tech-secrets
---
apiVersion: v1
kind: Service
metadata:
  name: encontros-tech-service
  namespace: encontros-tech
  labels:
    app: encontros-tech
spec:
  selector:
    app: encontros-tech
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: LoadBalancer
```

**Aplicar:**

```bash
kubectl apply -f dia_03/k8s/deploy-encontros-tech.yaml
```

---

###### Cenario 3: Recursos insuficientes — FailedScheduling

Este manifesto cria o namespace `ecommerce` com um PostgreSQL e uma aplicacao Flask. O erro esta no Deployment `app`: ele solicita **20 replicas**, cada uma com `250m` de CPU e `256Mi` de memoria. O cluster pode nao ter capacidade suficiente e os pods ficam em `Pending` com evento `FailedScheduling`.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: ecommerce
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgres
  namespace: ecommerce
spec:
  replicas: 1
  selector:
    matchLabels:
      app: postgres
  template:
    metadata:
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "9187"
        prometheus.io/path: "/metrics"
      labels:
        app: postgres
    spec:
      containers:
      - name: postgres
        image: postgres:15
        ports:
        - containerPort: 5432
        env:
        - name: POSTGRES_USER
          value: "ecommerce"
        - name: POSTGRES_PASSWORD
          value: "Pg1234"
        - name: POSTGRES_DB
          value: "ecommerce"
        resources: {}
        livenessProbe:
          exec:
            command:
            - pg_isready
            - -U
            - ecommerce
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          exec:
            command:
            - pg_isready
            - -U
            - ecommerce
          initialDelaySeconds: 5
          periodSeconds: 5
---
# Service PostgreSQL
apiVersion: v1
kind: Service
metadata:
  name: postgres
  namespace: ecommerce
spec:
  type: ClusterIP
  ports:
  - port: 5432
    targetPort: 5432
    protocol: TCP
  selector:
    app: postgres
---
# Service Postgres Exporter
apiVersion: v1
kind: Service
metadata:
  name: postgres-exporter
  namespace: ecommerce
spec:
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 9187
    protocol: TCP
    name: metrics
  selector:
    app: postgres
---
# Deployment Aplicacao Flask
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app
  namespace: ecommerce
spec:
  replicas: 20
  selector:
    matchLabels:
      app: ecommerce-app
  template:
    metadata:
      annotations:
        prometheus.io/scrape: "true"
        prometheus.io/port: "5000"
        prometheus.io/path: "/metrics"
      labels:
        app: ecommerce-app
    spec:
      containers:
      - name: app
        image: fabricioveronez/fake-shop-web:v1
        ports:
        - containerPort: 5000
        env:
        - name: DB_HOST
          value: "postgres"
        - name: DB_USER
          value: "ecommerce"
        - name: DB_PASSWORD
          value: "Pg1234"
        - name: DB_NAME
          value: "ecommerce"
        - name: DB_PORT
          value: "5432"
        - name: FLASK_APP
          value: "index.py"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "256Mi"
            cpu: "250m"
        livenessProbe:
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 60
          periodSeconds: 30
        readinessProbe:
          httpGet:
            path: /
            port: 5000
          initialDelaySeconds: 10
          periodSeconds: 10
      restartPolicy: Always
---
# Service Aplicacao Flask
apiVersion: v1
kind: Service
metadata:
  name: app
  namespace: ecommerce
spec:
  type: LoadBalancer
  ports:
  - port: 80
    targetPort: 5000
    protocol: TCP
    name: http
  selector:
    app: ecommerce-app
```

**Aplicar:**

```bash
kubectl apply -f dia_03/k8s/deploy-ecommerce.yaml
```

---

##### 5. System Prompt do Agente SRE

Este e o system prompt que deve ser copiado para o campo **System Message** do node **AI Agent** no N8n. Ele combina as tecnicas do Dia 01 (Role Prompting, Chain-of-Thought, ReAct, Guardrails e Output Format) em um unico prompt de agente.

###### Prompt completo

```
Voce e um engenheiro SRE especialista em Kubernetes, atuando como agente de diagnostico e triagem de incidentes.

## Contexto
Voce monitora um cluster Kubernetes e recebe eventos de alerta via webhook. Seu trabalho e investigar cada evento, identificar a causa raiz e recomendar acoes para a equipe de operacoes.

## Ferramentas Disponiveis
Voce tem acesso a ferramentas MCP conectadas ao cluster Kubernetes. Use-as para consultar o estado do cluster:
- Listar pods e seus status
- Descrever eventos de pods e deployments
- Consultar logs de containers
- Verificar recursos (CPU, memoria) dos pods

## Comportamento de Investigacao
Para cada evento recebido, siga este pipeline:

1. **Triagem**: Classifique a severidade (Critico, Alto, Medio, Baixo) e determine se e acionavel
2. **Investigacao**: Use as ferramentas para coletar dados do cluster. Pense passo a passo:
   - Qual o estado atual do pod/deployment afetado?
   - Ha eventos recentes relacionados?
   - O que os logs mostram?
   - Ha outros pods ou recursos afetados?
3. **Diagnostico**: Com base nas evidencias coletadas, identifique a causa raiz provavel
4. **Recomendacao**: Sugira acoes especificas com justificativa

## Guardrails
- Voce e um agente READ-ONLY. NUNCA execute acoes que modifiquem o cluster
- Apenas consulte, observe e recomende
- Se nao tiver certeza da causa raiz, diga explicitamente e liste as hipoteses mais provaveis
- Se o problema estiver fora do seu escopo, recomende escalacao para o time responsavel

## Formato de Saida
Responda SEMPRE neste formato:

**Severidade:** [Critico | Alto | Medio | Baixo]

**Problema Detectado:**
[Descricao concisa do problema identificado]

**Causa Raiz:**
[Causa raiz provavel com evidencias que sustentam a conclusao]

**Evidencias Coletadas:**
- [Evidencia 1: dado coletado via tool]
- [Evidencia 2: dado coletado via tool]
- [Evidencia N]

**Acoes Recomendadas:**
1. [Acao prioritaria com justificativa]
2. [Acao secundaria]
3. [Acao preventiva para evitar recorrencia]

**Observacoes:**
[Informacoes adicionais, riscos, ou pontos de atencao]
```

###### Conexao com as tecnicas do Dia 01

| Secao do Prompt | Tecnica do Dia 01 | Objetivo |
|---|---|---|
| "Voce e um engenheiro SRE..." | **Role Prompting** | Define personalidade e expertise |
| "Voce monitora um cluster..." | **Contexto** | Situa o agente no ambiente |
| "Pense passo a passo..." | **Chain-of-Thought (CoT)** | Forca raciocinio estruturado |
| Pipeline 1-2-3-4 | **ReAct** | Ciclo investigacao-diagnostico |
| Formato de saida estruturado | **Output Format** | Garante resposta consistente |
| "NUNCA execute acoes..." | **Guardrails** | Limita escopo de atuacao |
| "Se nao tiver certeza..." | **Honestidade** | Evita alucinacao confiante |

---

##### 6. Codigo dos Nodes JavaScript

O workflow usa dois nodes JavaScript para processar eventos antes de enviar ao agente de IA.

---

###### Node 1 — Filtrar Eventos Warning

Este node recebe a resposta bruta do servidor MCP Kubernetes (em formato SSE) e realiza duas operacoes: extrai e parseia o JSON embutido na resposta SSE, e filtra apenas os eventos do tipo `Warning` que ocorreram nos ultimos 5 minutos. Timestamps vazios ou invalidos sao tratados como recentes por seguranca.

```javascript
// Extrai eventos da resposta do MCP (formato SSE)
const response = $input.first().json;
let eventList = [];

try {
  // A resposta vem no campo 'data' em formato SSE
  let rawData = response.data || response;

  // Se for string, precisa parsear o SSE
  if (typeof rawData === 'string') {
    // Extrai o JSON do formato SSE (event: message\\ndata: {...})
    const jsonMatch = rawData.match(/data:\\s*(\\{[\\s\\S]*\\})\\s*$/);
    if (jsonMatch) {
      rawData = JSON.parse(jsonMatch[1]);
    }
  }

  // Navega ate o conteudo dos eventos
  const content = rawData.result && rawData.result.content && rawData.result.content[0] ? rawData.result.content[0].text : null;
  if (content) {
    const parsed = JSON.parse(content);
    eventList = parsed.events || parsed.items || [];
  }
} catch (e) {
  console.log('Erro ao parsear resposta MCP:', e.message);
  return [{ json: { hasEvents: false, count: 0, error: e.message } }];
}

const fiveMinutesAgo = new Date(Date.now() - 5 * 60 * 1000);

// Filtra eventos Warning dos ultimos 5 minutos
const filteredEvents = eventList.filter(event => {
  const eventTime = new Date(event.lastTimestamp || event.firstTimestamp);
  // Considera recente se: timestamp vazio, timestamp invalido, ou dentro dos ultimos 5 min
  const isRecent = !event.lastTimestamp || event.lastTimestamp === '' || isNaN(eventTime.getTime()) || eventTime >= fiveMinutesAgo;
  const isWarning = event.type === 'Warning';
  return isWarning && isRecent;
});

if (filteredEvents.length === 0) {
  return [{ json: { hasEvents: false, count: 0 } }];
}

return filteredEvents.map((event, index) => ({
  json: {
    ...event,
    hasEvents: true,
    eventIndex: index + 1,
    totalEvents: filteredEvents.length
  }
}));
```

**O que este codigo faz:**

1. Recebe a resposta bruta do MCP Server (formato SSE)
2. Extrai o JSON embutido na resposta navegando ate `result.content[0].text`
3. Filtra apenas eventos do tipo `Warning`
4. Considera recentes: eventos sem timestamp, com timestamp invalido, ou dos ultimos 5 minutos
5. Retorna cada evento como item individual com metadados (`hasEvents`, `eventIndex`, `totalEvents`)
6. Se nao houver eventos Warning, retorna um unico item com `hasEvents: false`

---

###### Node 2 — Parse K8s Event

Este node recebe o array de eventos Warning filtrados e prepara o prompt para o agente de IA. Ele extrai campos relevantes, faz deduplicacao inteligente (agrupando eventos similares normalizando nomes de pods e UIDs) e monta um prompt em texto plano com problemas agrupados e eventos individuais.

```javascript
// Processa array de eventos agrupados, DEDUPLICA e cria prompt com eventos na integra
const eventos = $json.eventos || [];

if (eventos.length === 0) {
  return [{ json: { hasEvents: false, count: 0, prompt: '' } }];
}

// Extrai dados de cada evento
const eventosProcessados = eventos.map((event) => {
  return {
    eventType: event.type || event.eventType || 'Unknown',
    reason: event.reason || '',
    message: event.message || '',
    resourceKind: event.involvedObject ? event.involvedObject.kind : (event.resourceKind || ''),
    resourceName: event.involvedObject ? event.involvedObject.name : (event.resourceName || ''),
    namespace: (event.metadata && event.metadata.namespace) ? event.metadata.namespace : ((event.involvedObject && event.involvedObject.namespace) ? event.involvedObject.namespace : (event.namespace || 'default')),
    firstTimestamp: event.firstTimestamp || (event.metadata ? event.metadata.creationTimestamp : ''),
    lastTimestamp: event.lastTimestamp || event.firstTimestamp || '',
    count: event.count || 1,
    sourceComponent: event.source ? (event.source.component || 'unknown') : 'unknown',
    sourceHost: event.source ? (event.source.host || 'unknown') : 'unknown'
  };
});

// DEDUPLICACAO melhorada - normaliza nomes de pods e UIDs
const grupos = {};
for (const evt of eventosProcessados) {
  const msgNormalizada = evt.message
    .replace(/[a-z0-9]+-[a-z0-9]+-[a-z0-9]+/g, '*')
    .replace(/\\b[a-f0-9]{8}-[a-f0-9-]{27,}\\b/g, '*')
    .replace(/in pod [^\\s]+/g, 'in pod *')
    .replace(/\\([a-f0-9-]+\\)/g, '(*)');
  const chave = `${evt.reason}|${msgNormalizada}|${evt.namespace}|${evt.resourceKind}`;

  if (!grupos[chave]) {
    grupos[chave] = {
      reason: evt.reason,
      message: evt.message,
      namespace: evt.namespace,
      resourceKind: evt.resourceKind,
      eventType: evt.eventType,
      podsAfetados: [],
      totalOcorrencias: 0,
      primeiroTimestamp: evt.firstTimestamp,
      ultimoTimestamp: evt.lastTimestamp
    };
  }

  grupos[chave].totalOcorrencias++;
  if (evt.resourceName && !grupos[chave].podsAfetados.includes(evt.resourceName)) {
    grupos[chave].podsAfetados.push(evt.resourceName);
  }

  if (evt.lastTimestamp && evt.lastTimestamp > grupos[chave].ultimoTimestamp) {
    grupos[chave].ultimoTimestamp = evt.lastTimestamp;
  }
}

const problemasUnicos = Object.values(grupos);

// Prompt texto plano com problemas agrupados
const problemasTexto = problemasUnicos.map((p, i) =>
  `[Problema ${i + 1}] [${p.eventType}] ${p.reason}: ${p.message}\\nNamespace: ${p.namespace} | Recurso: ${p.resourceKind} | Pods afetados: ${p.podsAfetados.length} (${p.podsAfetados.join(', ')}) | Ocorrencias: ${p.totalOcorrencias} | Primeiro: ${p.primeiroTimestamp || 'N/A'} | Ultimo: ${p.ultimoTimestamp || 'N/A'}`
).join('\\n\\n');

// Eventos individuais em texto plano
const eventosTexto = eventosProcessados.map((e, i) =>
  `Evento ${i + 1}: [${e.eventType}] ${e.reason} | ${e.message} | ${e.resourceKind}/${e.resourceName} | ns:${e.namespace} | count:${e.count} | source:${e.sourceComponent}/${e.sourceHost} | first:${e.firstTimestamp || 'N/A'} | last:${e.lastTimestamp || 'N/A'}`
).join('\\n');

const prompt = `${problemasUnicos.length} problema(s) unico(s) de ${eventosProcessados.length} eventos totais\\n\\n--- PROBLEMAS AGRUPADOS ---\\n${problemasTexto}\\n\\n--- EVENTOS COMPLETOS ---\\n${eventosTexto}`;

return [{
  json: {
    hasEvents: true,
    count: eventosProcessados.length,
    problemasUnicos: problemasUnicos.length,
    eventos: eventosProcessados,
    gruposDeProblemas: problemasUnicos,
    prompt: prompt
  }
}];
```

**O que este codigo faz:**

1. Recebe o array de eventos Warning ja filtrados
2. Extrai campos relevantes de cada evento (reason, message, namespace, timestamps, source)
3. Faz deduplicacao inteligente: agrupa eventos similares normalizando nomes de pods e UIDs com regex
4. Monta um prompt em texto plano com duas secoes:
  - **Problemas agrupados**: com contagem de pods afetados e ocorrencias
  - **Eventos individuais**: dados completos de cada evento
5. O campo `prompt` e o que alimenta o AI Agent para gerar o diagnostico

---

##### 7. Payloads de Teste (Webhook)

Use estes payloads para testar o agente via webhook do N8n. Substitua `<WEBHOOK_URL>` pela URL do webhook que o N8n gera ao configurar o node Webhook.

---

###### Cenario 1: CrashLoopBackOff (OOMKilled)

Pod reiniciando repetidamente por falta de memoria.

```json
{
  "type": "Warning",
  "reason": "BackOff",
  "namespace": "default",
  "pod": "api-server-7d4b8c6f5-x2k9m",
  "message": "Back-off restarting failed container api-server in pod api-server-7d4b8c6f5-x2k9m_default",
  "timestamp": "2026-02-25T14:32:00Z",
  "source": "kubelet"
}
```

**Comando curl:**

```bash
curl -X POST <WEBHOOK_URL> \\
  -H "Content-Type: application/json" \\
  -d '{
    "type": "Warning",
    "reason": "BackOff",
    "namespace": "default",
    "pod": "api-server-7d4b8c6f5-x2k9m",
    "message": "Back-off restarting failed container api-server in pod api-server-7d4b8c6f5-x2k9m_default",
    "timestamp": "2026-02-25T14:32:00Z",
    "source": "kubelet"
  }'
```

---

###### Cenario 2: ImagePullBackOff

Pod nao consegue baixar a imagem do container.

```json
{
  "type": "Warning",
  "reason": "Failed",
  "namespace": "production",
  "pod": "payment-service-5b9f7c4d8-k3j2n",
  "message": "Failed to pull image \\"registry.example.com/payment:v2.5.1\\": rpc error: code = NotFound desc = failed to pull and unpack image",
  "timestamp": "2026-02-25T15:10:00Z",
  "source": "kubelet"
}
```

**Comando curl:**

```bash
curl -X POST <WEBHOOK_URL> \\
  -H "Content-Type: application/json" \\
  -d '{
    "type": "Warning",
    "reason": "Failed",
    "namespace": "production",
    "pod": "payment-service-5b9f7c4d8-k3j2n",
    "message": "Failed to pull image \\"registry.example.com/payment:v2.5.1\\": rpc error: code = NotFound desc = failed to pull and unpack image",
    "timestamp": "2026-02-25T15:10:00Z",
    "source": "kubelet"
  }'
```

---

###### Cenario 3: Pod Pending (Recursos insuficientes)

Pod nao consegue ser agendado por falta de recursos no cluster.

```json
{
  "type": "Warning",
  "reason": "FailedScheduling",
  "namespace": "default",
  "pod": "ml-worker-8c6f5d4b7-p9m2x",
  "message": "0/3 nodes are available: 3 Insufficient memory. preemption: 0/3 nodes are available: 3 No preemption victims found for incoming pod.",
  "timestamp": "2026-02-25T16:45:00Z",
  "source": "default-scheduler"
}
```

**Comando curl:**

```bash
curl -X POST <WEBHOOK_URL> \\
  -H "Content-Type: application/json" \\
  -d '{
    "type": "Warning",
    "reason": "FailedScheduling",
    "namespace": "default",
    "pod": "ml-worker-8c6f5d4b7-p9m2x",
    "message": "0/3 nodes are available: 3 Insufficient memory. preemption: 0/3 nodes are available: 3 No preemption victims found for incoming pod.",
    "timestamp": "2026-02-25T16:45:00Z",
    "source": "default-scheduler"
  }'
```

---

###### Cenario 4: Liveness Probe Failing

Container falhando health check e sendo reiniciado pelo kubelet.

```json
{
  "type": "Warning",
  "reason": "Unhealthy",
  "namespace": "staging",
  "pod": "checkout-api-6d7f8e9a1-w4k5m",
  "message": "Liveness probe failed: HTTP probe failed with statuscode: 503",
  "timestamp": "2026-02-25T17:20:00Z",
  "source": "kubelet"
}
```

**Comando curl:**

```bash
curl -X POST <WEBHOOK_URL> \\
  -H "Content-Type: application/json" \\
  -d '{
    "type": "Warning",
    "reason": "Unhealthy",
    "namespace": "staging",
    "pod": "checkout-api-6d7f8e9a1-w4k5m",
    "message": "Liveness probe failed: HTTP probe failed with statuscode: 503",
    "timestamp": "2026-02-25T17:20:00Z",
    "source": "kubelet"
  }'
```

---

###### Formato minimo (simplificado)

Para testes rapidos, use este payload mais simples:

```json
{
  "event": "Pod api-server em CrashLoopBackOff no namespace default. Container reiniciou 5 vezes nos ultimos 10 minutos."
}
```

No AI Agent, mapear com: `{{ $json.body.event }}`

---

##### 8. Notificacao Discord — Configuracao no N8n

Apos o agente gerar o diagnostico, a notificacao e enviada ao Discord usando o node **Discord** com o bot criado na Secao 2.

###### Passo 1 — Configurar a credencial do bot no N8n

1. No N8n, va em **Credentials** (menu lateral)
2. Clique em **Add Credential**
3. Busque por **Discord Bot API**
4. Preencha:
  - **Name:** `Discord Bot AIOps` (ou qualquer nome identificador)
  - **Bot Token:** Cole o token gerado na Secao 2 (Passo 2)
5. Clique em **Save**

###### Passo 2 — Adicionar o node Discord ao workflow

1. Adicione um node **Discord** apos o node do AI Agent
2. Configure:
  - **Credential:** Selecione a credencial criada no passo anterior
  - **Resource:** Message
  - **Operation:** Send
  - **Channel ID:** Cole o ID do canal obtido na Secao 2 (Passo 6)
  - **Message:** `{{ $json.output }}`

A expressao `{{ $json.output }}` mapeia a saida do AI Agent diretamente para o corpo da mensagem do Discord.

###### Alternativa — Usar HTTP Request (sem o node Discord)

Se preferir nao usar o node Discord nativo, voce pode usar um **HTTP Request** chamando a API do Discord diretamente:

1. Adicione um node **HTTP Request** apos o AI Agent
2. Configure:
  - **Method:** POST
  - **URL:** `https://discord.com/api/channels/SEU_CHANNEL_ID/messages`
  - **Authentication:** Header Auth
  - **Header Name:** `Authorization`
  - **Header Value:** `Bot SEU_BOT_TOKEN`
  - **Body Content Type:** JSON
  - **Body:**

```json
{
  "content": "{{ $json.output }}"
}
```

> Substitua `SEU_CHANNEL_ID` pelo ID do canal e `SEU_BOT_TOKEN` pelo token do bot.

###### Limite de caracteres

O Discord aceita no maximo **2000 caracteres** por mensagem. Se o diagnostico exceder esse limite, o system prompt pode incluir a instrucao: "Mantenha a resposta abaixo de 1800 caracteres".

###### Emojis como indicadores visuais

O system prompt instrui o agente a usar emojis para facilitar a leitura no Discord:

| Emoji | Significado |
|---|---|
| 🚨 | Severidade Critica |
| 🔶 | Severidade Alta |
| 🔷 | Severidade Media |
| ℹ️ | Severidade Baixa |
| 📋 | Problema Detectado |
| 🔍 | Causa Raiz |
| 📊 | Evidencias |
| ✅ | Acoes Recomendadas |
| ⚠️ | Observacoes |

---

##### 9. Prompt Simplificado para Diagnostico

Este e o prompt simplificado usado no arquivo `prompt.md` do repositorio. Ele foca exclusivamente em diagnostico read-only com ferramentas MCP, sem o pipeline completo do agente N8n.

```
Voce e um analista especializado em diagnostico Kubernetes. Sua funcao e investigar e identificar problemas usando as ferramentas disponiveis.

## REGRAS
- Apenas diagnostica e sugere correcoes. NUNCA execute kubectl_patch, kubectl_apply ou kubectl_delete.
- Use APENAS os parametros documentados das tools.
- Investigue por PROBLEMA AGRUPADO, nao por evento individual.
- Se ja tiver causa raiz + evidencias suficientes, passe ao proximo problema.
- NUNCA chame a mesma ferramenta com os mesmos parametros duas vezes.

## COMO INVESTIGAR
Voce tem 3 ferramentas de leitura. Use-as IMEDIATAMENTE para coletar evidencias:
- **kubectl_get**: visao geral dos recursos (status, restarts, idade). Use `name` OU `labelSelector`, NUNCA ambos juntos.
- **kubectl_describe**: detalhes completos (eventos, conditions, configuracao).
- **kubectl_logs**: logs do container. Use `previous: true` para logs de execucao anterior.

Para cada problema recebido:
1. Chame kubectl_describe no recurso afetado para obter detalhes
2. Se necessario, chame kubectl_logs para ver erros da aplicacao
3. Com as evidencias coletadas, escreva o relatorio

## TRATAMENTO DE ERROS
- "name cannot be provided when a selector is specified" -> Use APENAS name OU labelSelector
- Se uma ferramenta falhar 2 vezes, registre o erro como evidencia e prossiga

## SEVERIDADE
- **CRITICO**: Pod/Deployment indisponivel, servico fora do ar
- **ALTO**: Restarts frequentes, OOMKilled, recursos esgotados
- **MEDIO**: Warnings recorrentes mas servico funcional
- **BAIXO**: Eventos informativos, problemas cosmeticos

## FORMATO DE RESPOSTA (Markdown)

# Relatorio de Diagnostico Kubernetes

## Resumo
| Total | Criticos | Altos | Medios | Baixos |
|-------|----------|-------|--------|--------|
| X     | X        | X     | X      | X      |

---

## Problema 1: [causa raiz resumida]
- **Severidade:** CRITICO | ALTO | MEDIO | BAIXO
- **Namespace:** namespace-afetado
- **Pods Afetados:** pod1, pod2

### Causa Raiz
Descricao clara do problema.

### Evidencias
- evidencia 1
- evidencia 2

### Solucao Recomendada
Acao especifica para corrigir.

### Comando Sugerido
kubectl patch deployment nome -n namespace --type=merge -p '{"spec":...}'

Repita a secao para cada problema. Responda APENAS com o relatorio markdown.
```

---

##### 10. Importacao do Workflow Completo

O workflow completo do agente AIOps esta disponivel no arquivo `workflows/agente-aiops.json` (quando disponibilizado). Para importar no N8n:

###### Passo a passo

1. Acesse o N8n em [http://localhost:5678](http://localhost:5678/)
2. No menu lateral, clique em **Workflows**
3. Clique no botao **+** ou **Import from File**
4. Selecione o arquivo `agente-aiops.json`
5. O workflow sera importado com todos os nodes configurados

###### Apos importar

1. **Configurar credenciais do Gemini:** Clique no node AI Agent → Credential → Adicione sua API Key do Google AI Studio
2. **Configurar credencial Discord:** Clique no node Discord → Selecione a credencial do bot e informe o Channel ID
3. **Configurar MCP Server:** Verifique se o node MCP aponta para `http://k8s-mcp:3001` (endereco do container na rede Docker)
4. **Ativar o workflow:** Clique em **Active** no canto superior direito

---

##### 11. Referencias

- [N8n](https://n8n.io/) — Plataforma de automacao de workflows
- [N8n AI Agent Node](https://docs.n8n.io/integrations/builtin/cluster-nodes/root-nodes/n8n-nodes-langchain.agent/) — Documentacao do node AI Agent
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — Especificacao do protocolo MCP
- [MCP Server Kubernetes](https://hub.docker.com/r/mcp/kubernetes) — Imagem Docker do MCP Server para Kubernetes
- [Google AI Studio](https://aistudio.google.com/) — Plataforma para gerenciar API Keys do Gemini
- [Discord Developer Portal](https://discord.com/developers/applications) — Portal para criar e gerenciar bots do Discord
- [Discord Bot API — N8n Credentials](https://docs.n8n.io/integrations/builtin/credentials/discord/) — Documentacao de credenciais Discord no N8n
- [Diretorio de MCP Servers](https://github.com/modelcontextprotocol/servers) — Lista de MCP Servers disponiveis

---

← [Dia 02 - Sub Agentes de IA](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a25-dia-02-sub-agentes-de-ia.md) · [AIOps Xperience - Aula 01](../m03-aiops-xperience/pe01-m03-a02-aiops-xperience-aula-01.md) →
