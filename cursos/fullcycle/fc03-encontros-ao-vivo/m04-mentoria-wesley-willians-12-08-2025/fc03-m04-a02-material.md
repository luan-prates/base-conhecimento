---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Encontros Ao Vivo"
modulo: "Mentoria - Wesley Willians 12/08/2025"
aula: 2
titulo: "Material"
duracao: ""
status: material
conteudo_id: 16519
video_id: ""
temas: []
---

# Material

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Encontros Ao Vivo](../fc03-encontros-ao-vivo.md) › [Mentoria - Wesley Willians 12/08/2025](fc03-m04-mentoria-wesley-willians-12-08-2025.md)

← [Aula ao Vivo - 12/08/25](../m04-mentoria-wesley-willians-12-08-2025/fc03-m04-a01-aula-ao-vivo-12-08-25.md) · [Aula ao Vivo - 21/08/2025](../m05-agentes-de-ia-21-08-2025/fc03-m05-a01-aula-ao-vivo-21-08-2025.md) →

Material: <https://devfullcycle.notion.site/Mentoria-Wesley-Willians-12-08-25-24e1423c038880bf9731e2893db1899e>

## Conteúdo do material

#### 1. Perguntas e Respostas

###### 1.1 Almir – Desafios técnicos em entrevistas (HackerRank, LeetCode)

- **Pergunta:** Vale a pena investir tempo treinando para desafios de código como HackerRank e LeetCode?
- **Resposta:** Sim, especialmente se você está se preparando para processos seletivos de empresas que aplicam testes técnicos nesses formatos. Porém, não deve ser a prioridade diária se seu trabalho real não exige esse tipo de prova.
- **Contexto:** Muitas entrevistas de grandes empresas bloqueiam o uso de IA e simulam cenários de pressão onde a lógica e o raciocínio rápido são testados.
- **Insight:**
  - Empresas grandes usam para medir pensamento algorítmico.
  - Pequenas às vezes replicam sem necessidade real.
  - É treino para a prova, não treino para o dia a dia.
- **Aplicação:** Treinar focando no formato das empresas-alvo, com metas claras e ciclos curtos de estudo, evitando sobrecarga com prática excessiva.

###### 1.2 Felipe – Garantir qualidade e evitar regressão em prompts

- **Pergunta:** Como evitar que mudanças em prompts façam a qualidade das respostas cair?
- **Resposta:** Versione cada mudança, crie testes automatizados e mantenha separado o system prompt (contexto fixo) do user prompt (entrada variável).
- **Contexto:** Pequenas alterações no prompt podem afetar drasticamente a performance do modelo.
- **Insight:**
  - Tratar prompt como código: versionar, testar.
  - Separar system prompt e user prompt.
  - Criar datasets de entrada/saída esperada.
- **Aplicação:** Montar pipeline automatizado de testes com histórico de resultados e métricas de comparação.

###### 1.3 Sílvio – “Cinto de segurança” em IA

- **Pergunta:** Quais práticas devo adotar para manter segurança e robustez em projetos com IA?
- **Resposta:** Criar prompts versáteis, usar datasets de alta qualidade e aplicar modularização.
- **Contexto:** Boas práticas devem ser independentes de frameworks e modelos específicos.
- **Insight:**
  - Criar prompts generalistas, independentes de framework.
  - Dataset é o ativo central.
  - Modularizar prompts com snippets reutilizáveis.
- **Aplicação:** Criar biblioteca interna de componentes testados para acelerar e padronizar o desenvolvimento.

###### 1.4 Alan – Documentar sistema legado com IA

- **Pergunta:** Como estruturar documentação de um sistema legado usando IA?
- **Resposta:** Definir o objetivo final da documentação e criar visões organizadas por perspectiva técnica ou de negócio.
- **Contexto:** Documentos espalhados e falta de padrão dificultam manutenção e evolução.
- **Insight:**
  - Definir resultado esperado antes de coletar dados.
  - Criar visões diferentes (produto, stack, ADRs, regras de negócio, acoplamento crítico).
  - Usar métricas de acoplamento para identificar classes críticas.
- **Aplicação:** Criar documentação modular e priorizar módulos críticos para o negócio.

###### 1.5 Charles – “Pokédex” da IA

- **Pergunta:** Qual tipo de projeto é mais indicado para começar a aprender IA na prática?
- **Resposta:** Iniciar com um projeto simples usando LangChain e agentes básicos, evoluindo depois para RAG.
- **Contexto:** Aprender de forma gradual ajuda a consolidar conceitos.
- **Insight:**
  - Começar com LangChain, agentes simples.
  - Integrar com banco vetorial e RAG.
  - Criar servidores MCP (STDIO e HTTP).
- **Aplicação:** Criar uma sequência de projetos que aumentam a complexidade de forma progressiva.

###### 1.6 Elias – Melhorando código gerado pela IA

- **Pergunta:** Como elevar a qualidade do código gerado pela IA?
- **Resposta:** Tratar a IA como um desenvolvedor júnior, com revisão constante e um style guide claro.
- **Contexto:** Códigos sem padronização geram retrabalho.
- **Insight:**
  - Tratar IA como dev júnior: fazer code review e registrar ajustes.
  - Reaproveitar feedbacks recorrentes em guias e templates.
- **Aplicação:** Construir e atualizar um style guide adaptado para uso com IA.

###### 1.7 Gustavo – Refinement automático no Jira

- **Pergunta:** Como automatizar a etapa de refinement no Jira com IA?
- **Resposta:** Centralizar todas as saídas da IA em uma única chamada bem estruturada.
- **Contexto:** O desafio é transformar reuniões em tarefas, subtarefas e testes sem ruído excessivo.
- **Insight:**
  - Consolidar tudo numa única chamada em JSON.
  - Limitar quantidade de itens no prompt.
- **Aplicação:** Criar prompt mestre com seções definidas para cada tipo de entrega.

###### 1.8 Rodrigo – Futuro do QA na era da IA

- **Pergunta:** O QA ainda terá espaço no mercado com o avanço da IA?
- **Resposta:** Sim, mas migrando para funções mais estratégicas e de curadoria.
- **Contexto:** A automação está assumindo testes operacionais.
- **Insight:**
  - QA que usa IA será mais valioso.
  - Parte braçal pode ser automatizada.
- **Aplicação:** Atuar como curador, ajustando e validando resultados gerados por IA.

###### 1.9 Rodrigo – O que é “saber cloud” nas entrevistas

- **Pergunta:** O que realmente significa “saber cloud” para um recrutador?
- **Resposta:** Ter domínio dos fundamentos e experiência prática em pelo menos um provedor.
- **Contexto:** Vagas nem sempre detalham expectativas.
- **Insight:**
  - Conhecer VM, VPC, containers, Kubernetes, bancos gerenciados.
  - Saber subir apps em container em pelo menos um provedor.
- **Aplicação:** Montar projetos práticos envolvendo deploy, redes e integrações na nuvem.

###### 1.10 Gabriel – Segurança e código gerado por IA

- **Pergunta:** Como manter segurança no código que a IA gera?
- **Resposta:** Aplicar análise estática, isolamento de execução e padrões OWASP adaptados para LLMs.
- **Contexto:** Ambientes críticos exigem proteção contra vulnerabilidades específicas da IA.
- **Insight:**
  - Ferramentas (Sonar) podem marcar código gerado por IA.
  - Novas ameaças: prompt injection, contaminação entre modelos.
  - OWASP Top 10 para LLMs como referência.
- **Aplicação:** Isolar fluxos sensíveis, validar entradas e monitorar vulnerabilidades em tempo real.

---

← [Aula ao Vivo - 12/08/25](../m04-mentoria-wesley-willians-12-08-2025/fc03-m04-a01-aula-ao-vivo-12-08-25.md) · [Aula ao Vivo - 21/08/2025](../m05-agentes-de-ia-21-08-2025/fc03-m05-a01-aula-ao-vivo-21-08-2025.md) →
