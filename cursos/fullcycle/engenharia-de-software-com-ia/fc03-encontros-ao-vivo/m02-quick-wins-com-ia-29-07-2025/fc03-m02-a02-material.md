---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Encontros Ao Vivo"
modulo: "Quick Wins com IA - 29/07/2025"
aula: 2
titulo: "Material"
duracao: ""
status: material
conteudo_id: 16468
video_id: ""
temas: []
---

# Material

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Encontros Ao Vivo](../fc03-encontros-ao-vivo.md) › [Quick Wins com IA - 29/07/2025](fc03-m02-quick-wins-com-ia-29-07-2025.md)

← [Aula ao vivo - 29/07/2025](../m02-quick-wins-com-ia-29-07-2025/fc03-m02-a01-aula-ao-vivo-29-07-2025.md) · [Aula Ao Vivo - 07/08/2025](../m03-live-com-especialista-luiz-carlos-07-08/fc03-m03-a01-aula-ao-vivo-07-08-2025.md) →

Material: <https://devfullcycle.notion.site/Quick-Wins-com-IA-29-07-2025-2411423c0388801d8369f34cfe403e6c>

## Conteúdo do material

##### Excalidraw

[Link para o Excalidraw](https://link.excalidraw.com/readonly/o0p0jhaHnLDKZV1bdgv8)

#### Principais tópicos abordados

##### Ferramentas de desenvolvimento com IA

- Baseadas em IDEs:
  - [Cursor](https://cursor.com/)
  - [Windsurf](https://windsurf.com/)
  - [VSCode + Github Copilot](https://code.visualstudio.com/docs/copilot/getting-started)
  - [JetBrains](https://www.jetbrains.com/#)
- Agentes CLI
  - [Claude Code](https://www.anthropic.com/claude-code)
  - [Gemini](https://blog.google/technology/developers/introducing-gemini-cli-open-source-ai-agent/)
  - [Codex](https://help.openai.com/en/articles/11096431-openai-codex-cli-getting-started)

---

##### Documentos de Contexto

Documentos adicionados ao projeto de software tornam-se um ativo a longo prazo, ajudando a minimizar o aumento da complexidade do software com o tempo. Assim como os testes automatizados são ativos valiosos para o software, os documentos de contexto também se enquadram nessa categoria.

###### Rules / Memories

São documentos normalmente utilizados pelas IDEs e Agentes de IA para que o agente consiga aplicar regras e lembrar de comportamentos sobre como o software deve ser desenvolvido. Ferramentas como Cursor oferecem a possibilidade de criar diversos arquivos de rules, que ficam armazenados na pasta .cursor/rules. Já agentes CLI como Claude Code utilizam um arquivo específico para isso, ex: CLAUDE.md.

A diferença semântica entre Rules e Memories pode depender diretamente da IDE ou Agente. Por exemplo: O Cursor possui arquivos específicos de regras que a IA deve seguir, mas também conta com recursos de memories que são acessados pelo modelo, trazendo lembretes sobre como o agente deve se comportar. Ex: "Todas as vezes que criar uma função pública, deve-se fazer sua documentação como comentário logo acima da função."

Já ferramentas como CLAUDE Code, tratam o conceito de memories como instruções que são lidas diretamente do arquivo CLAUDE.md.

Imagem: image.png

##### Context Engineering

###### O que é?

Construção de sistemas e workflows que fornecem as informações e ferramentas corretas no formato ideal para a LLM.

###### O problema não está "somente" no LLM

A maioria das falhas em sistemas baseados em LLM não ocorre porque o modelo é ruim, mas porque o contexto, as instruções ou as ferramentas não foram fornecidos adequadamente.

###### Context Engineering vs Prompt Engineering

- Prompt Engineering concentra-se na criação de instruções textuais estáticas.
- Context Engineering abrange isso e vai além, organizando contextos dinâmicos, integrando múltiplas fontes e formatando-as apropriadamente para o modelo

Imagem: image.png

[https://blog.langchain.com/the-rise-of-context-engineering/](https://blog.langchain.com/the-rise-of-context-engineering/)

##### Tipos de documentos essenciais para ampliação de contexto:

- Contexto Geral (Descreve do que o projeto se trata)
  - Produto (Informações sobre o produto/feature a ser desenvolvido)
  - Técnica (Visão geral de tecnologias, metodologias e guidelines que serão utilizados)
- Stack
  - Libs/frameworks (terceiros)
    - Acesso à documentação oficial da biblioteca
    - Utilização do Context 7 como repositório de documentação
    - Clonagem do repositório do projeto para gerar documentação baseada no código fonte
    - Utilização do Firecrawl para webscraping mais profundo de páginas de documentação
- Guidelines (Regras recomendadas para que a IA siga determinados padrões como formatação, documentação, desenvolvimento, testes, entre outros)
- README
  - Informações para execução do projeto
  - Índice com o caminho para toda a documentação do projeto
- ADRs (Architecture Decision Records)
  - Documento que especifica por que determinada arquitetura, componente ou ferramenta foi escolhida. Isso reduz o risco da IA utilizar ferramentas/bibliotecas além do escopo definido na ADR.
- Plano de ação (Visão de alto nível do que será desenvolvido no projeto)
  - Vídeo explicativo com mais detalhes sobre plano de ação: [https://www.youtube.com/watch?v=9QONsyOEqa8](https://www.youtube.com/watch?v=9QONsyOEqa8)
- Tarefa
  - Itens detalhados passo a passo do que será desenvolvido, normalmente acompanhados de uma TODO list. Mesmo que ferramentas como Claude Code tenham sua própria todo list, o desenvolvedor terá seu próprio documento de gerenciamento de tarefas.
- State.local.md
  - Define o estado atual do projeto, informando em que momento ele está, quais features foram implementadas e onde o processo de desenvolvimento parou. O objetivo principal é que a IA entenda o estado atual do desenvolvimento.

> Nota mental: Lembre-se que cada vez que um novo chat é iniciado é como se um novo desenvolvedor tivesse sido contratado na empresa. Portanto, reflita sobre o que esse "desenvolvedor" precisa ter em mãos para entregar determinada tarefa com eficiência.

---

##### Assistentes para criação de documentos de Contexto e ADRs

- ADR Generator - [https://chatgpt.com/g/g-67b8030765cc81919232eb75ba5312d6-promptgo](https://chatgpt.com/g/g-67b8030765cc81919232eb75ba5312d6-promptgo)
- Context Generator - [https://chatgpt.com/g/g-67fd6d81ec6c8191a3a04adfc22d6fc5-context-generator](https://chatgpt.com/g/g-67fd6d81ec6c8191a3a04adfc22d6fc5-context-generator)

---

##### Janelas de Contexto

Todo modelo de IA possui uma **janela de contexto**, que representa a quantidade máxima de **tokens** que ele consegue processar em uma única interação (ou ao longo de uma sequência de mensagens) sem perder o “fio da meada”. Tokens são pedaços de texto que podem corresponder a uma palavra, parte de uma palavra ou até mesmo a pontuações. Por exemplo, a palavra “desenvolvimento” pode ser quebrada em dois ou três tokens, dependendo do modelo.

Quanto maior a interação com a IA, mais tokens são utilizados. Ao ultrapassar esse limite da janela de contexto, o modelo precisa **esquecer partes do início da conversa**, o que afeta diretamente a sua capacidade de manter coerência e aumenta significativamente o risco de **alucinações** (respostas erradas ou inventadas).

Esse processo funciona como uma **sliding window** (janela deslizante), onde os tokens mais recentes "empurram" os mais antigos para fora da memória ativa do modelo. Isso é especialmente importante quando estamos desenvolvendo em modo **agêntico**, ou seja, com agentes de IA que tomam decisões com base em múltiplas interações. Nesse caso, cada nova etapa consome tokens, e o histórico vai sendo gradualmente descartado se não houver controle.

Por isso, recomendamos fortemente **criar um chat para cada tarefa ou subtarefa**. Isso ajuda a manter o foco e evita que o modelo carregue informações desnecessárias, reduzindo o risco de inconsistência e melhorando a qualidade das respostas.

Quando utilizamos **documentos de contexto** durante o desenvolvimento, esses arquivos também consomem tokens ao serem lidos pela IA. Isso reduz a janela disponível para outras instruções ou histórico da conversa. Trata-se de um claro **trade-off**: quanto mais contexto textual oferecemos, mais tokens consumimos, mas em troca o modelo tende a gerar **respostas mais precisas e alinhadas com os documentos**. No entanto, isso pode (e deve) ser otimizado com bons prompts: é possível instruir a IA a **consultar apenas os documentos relevantes** para a tarefa atual, mantendo a eficiência do uso da janela de contexto.

Por fim, vale lembrar que alguns modelos, como **Gemini 2.5 Pro e GPT 4.1**, possuem **janelas de contexto muito amplas**, chegando a 1 milhão de tokens. Isso representa uma vantagem significativa para projetos complexos, pois permite o carregamento de grandes volumes de documentos e histórico sem perda de informações relevantes.

---

##### Context 7 e MCP Server

O Context 7 é um site que reúne uma extensa coleção de documentações oficiais de bibliotecas, linguagens de programação e frameworks. Ele disponibiliza um servidor MCP que permite à IA ter acesso mais direto a essas documentações.

Uma estratégia eficaz para utilizar o Context7 é baixar a documentação relevante ao escopo do projeto através da IA via servidor MCP. Dessa forma, a IA terá acesso mais contextualizado às documentações necessárias de bibliotecas de terceiros.

###### Exemplo de utilização do Context 7 junto ao Claude Code:

Passo 1: Adicionar o servidor MCP: 

```bash
claude mcp add --transport http context7 https://mcp.context7.com/mcp
```

Passo 2: Entrar na pasta do projeto e iniciar o Claude:

```shell
cd ~/Project
claude
```

Passo 3: Prompt simplificado para geração das documentações

```shell
Analise o codebase do projeto, focando na pasta src e no arquivo requirements.txt e identifique todas as bibliotecas de terceiros usadas. Use o Context7 MCP Server para buscar a documentação relevante de cada uma biblioteca. Crie arquivos markdown (*.md) na pasta /docs/libs com tais documentações (por exemplo: LANGCHAIN.md, PINECONE.md). GARANTA que você utilizará o Context7 MCP.
```

---

##### Workflow de desenvolvimento baseado em PRPs (Product Requiements Prompts)

> A PRP é um PRD + inteligência de base de código curada + agente/runbook — o pacote mínimo viável que uma IA precisa para gerar código pronto para produção já na primeira tentativa.

> O Product Requirement Prompt (PRP) é uma metodologia estruturada de prompt criada no verão de 2024, com foco principal em context engineering. Um PRP fornece a um agente de codificação por IA tudo o que ele precisa para entregar um recorte vertical de software funcional — nada mais, nada menos.

Essa iniciativa foi feita através do projeto: ‣. 

Observação: No README desse repositório há o detalhamento passo a passo de como colocar tudo em prática.

**Subpágina:** Exemplo de um PRP gerado durante a aula

---

##### Referências:

- [https://github.com/Wirasm/PRPs-agentic-eng](https://github.com/Wirasm/PRPs-agentic-eng)
- [https://context7.com/](https://context7.com/)
- [https://www.firecrawl.dev/](https://www.firecrawl.dev/)
- [https://blog.langchain.com/the-rise-of-context-engineering/](https://blog.langchain.com/the-rise-of-context-engineering/)
- [https://www.anthropic.com/news/model-context-protocol](https://www.anthropic.com/news/model-context-protocol)
- [https://link.excalidraw.com/readonly/o0p0jhaHnLDKZV1bdgv8](https://link.excalidraw.com/readonly/o0p0jhaHnLDKZV1bdgv8)

---

#### Exemplo de um PRP gerado durante a aula

#### Components Refactoring - RAG Strategy Pattern Enhancement

##### **Purpose**

Finalize the modular refactoring of the RAG system to ensure complete separation of retrieval strategies, remove unused legacy code, standardize naming conventions, and establish proper documentation while maintaining backward compatibility.

##### **Core Principles**

1. **SOLID Adherence**: Single Responsibility and Dependency Inversion principles
2. **Strategy Pattern**: Separate filters/retrievers for each document type
3. **Factory Pattern**: Centralized strategy creation and management
4. **Backward Compatibility**: Maintain existing API interfaces
5. **Global rules**: Follow all rules in CLAUDE.md

---

##### **Goal**

Complete the refactoring of the RAG system to eliminate hardcoded business logic scattered throughout the codebase, establishing a clean modular architecture where each document type has its own specialized strategy with proper naming conventions and comprehensive documentation.

##### **Why**

- **Maintainability**: Current system mixes business logic making it hard to maintain and extend
- **Extensibility**: Need to easily add new document types and search strategies
- **Consistency**: Standardize naming and implementation patterns across strategies
- **Debugging**: Easier to trace and debug specific document type behaviors
- **Team Productivity**: Clear separation of concerns allows parallel development

##### **What**

Enhance the existing modular architecture by completing the refactoring process, removing legacy code, standardizing interfaces, and establishing comprehensive documentation.

###### **Success Criteria**

- [ ] All unused legacy methods removed from agent.py
- [ ] Consistent naming conventions across all strategy components
- [ ] Complete documentation in docs/system-architecture.md
- [ ] All tests updated and passing
- [ ] No breaking changes to public API
- [ ] Script check_document_types.py works without errors

##### **All Needed Context**

###### **Documentation & References**

```yaml
# MUST READ - Include these in your context window- url: https://refactoring.guru/design-patterns/strategy/python/example
  why: Strategy pattern implementation best practices in Python

- url: https://refactoring.guru/design-patterns/factory-method/python/example
  why: Factory pattern for creating strategy instances

- url: https://realpython.com/factory-method-python/
  why: Advanced factory pattern techniques for complex systems

- url: https://www.digitalocean.com/community/conceptual-articles/s-o-l-i-d-the-first-five-principles-of-object-oriented-design
  why: SOLID principles for maintainable code architecture

- file: src/agents/rag/strategies/disciplina_strategy.py
  why: Example of well-implemented strategy with hybrid approach and query analysis

- file: src/agents/rag/strategies/base_strategy.py
  why: Abstract base class defining strategy interface and common functionality

- file: src/agents/rag/strategies/strategy_factory.py
  why: Current factory implementation pattern for strategy creation

- file: tests/agents/rag/test_agent.py
  why: Existing test patterns for agent functionality

```

###### **Current Codebase tree**

```shell
src/agents/rag/
├── __init__.py
├── agent.py# Main orchestrator - NEEDS CLEANUP
├── agent_original.py# Legacy backup - TO REMOVE
├── config.py# Configuration
├── course/# Course management components
│   ├── __init__.py
│   ├── availability_checker.py
│   ├── catalog_manager.py
│   └── document_optimizer.py
├── drive_manager.py# Google Drive integration
├── ingestion/# Document ingestion components
│   ├── __init__.py
│   ├── cleanup_manager.py
│   ├── document_ingester.py
│   └── sync_processor.py
├── retrievers/# Retrieval implementations
│   ├── __init__.py
│   ├── fallback_retriever.py
│   ├── hybrid_retriever.py
│   ├── name_based_retriever.py
│   └── progressive_retriever.py
├── strategies/# Document type strategies
│   ├── __init__.py
│   ├── base_strategy.py
│   ├── comparative_strategy.py
│   ├── disciplina_strategy.py
│   ├── faq_strategy.py
│   ├── overview_strategy.py
│   ├── participacoes_strategy.py
│   ├── professores_strategy.py
│   └── strategy_factory.py
├── utils/# Utility components
│   ├── __init__.py
│   ├── filter_builder.py
│   ├── performance_monitor.py
│   └── statistics_tracker.py
└── vector_manager.py# Pinecone vector operations
```

###### **Desired Codebase tree with files to be added and responsibility of file**

```shell
src/agents/rag/
├── agent.py# CLEANED - Pure orchestrator with delegation only
├── config.py# Configuration (unchanged)
├── course/# Course management (unchanged)
├── drive_manager.py# Google Drive integration (unchanged)
├── ingestion/# Document ingestion (unchanged)
├── retrievers/# Retrieval implementations (cleaned naming)
├── strategies/# ENHANCED - All strategies standardized
│   ├── base_strategy.py# ENHANCED - Better interface documentation
│   ├── comparative_strategy.py# CLEANED - Consistent with base pattern
│   ├── disciplina_strategy.py# REFERENCE - Already well implemented
│   ├── faq_strategy.py# CLEANED - Standardized implementation
│   ├── overview_strategy.py# CLEANED - Standardized implementation
│   ├── participacoes_strategy.py# CLEANED - Standardized implementation
│   ├── professores_strategy.py# CLEANED - Standardized implementation
│   └── strategy_factory.py# ENHANCED - Better error handling
├── utils/# Utility components (unchanged)
└── vector_manager.py# Pinecone operations (unchanged)

docs/
└── system-architecture.md# NEW - Complete architecture documentation
```

###### **Known Gotchas of our codebase & Library Quirks**

```python
# CRITICAL: Pinecone requires online mode for accurate document counts# Always use pinecone_only_mode=False when checking document availability# CRITICAL: Strategy factory caches strategy instances# Clear cache when configuration changes during testing# CRITICAL: Filter dict format for Pinecone# Use {'curso_id': course_id, 'tipo': doc_type} format# For multiple types: {'curso_id': course_id, 'tipo': {'$in': ['type1', 'type2']}}# CRITICAL: K_OPTIMAL values are based on real data analysis# disciplina: 23-30 (159 total chunks, avg 26.5 per course)# overview: 8 (74 total chunks)# faq: 1 (4 total chunks)# GOTCHA: Current check_document_types.py script has API compatibility issue# Uses old filter_dict parameter instead of search_kwargs format# PATTERN: All strategies must implement get_optimal_k() method# Return type: int, not Optional[int]# PATTERN: Hybrid retrievers combine multiple document types# Use $in operator for multiple tipos in filter_dict
```

##### **Implementation Blueprint**

###### **Data models and structure**

Current strategy interface is well-defined in base_strategy.py:

```python
# Abstract base class provides:# - get_retriever(course_id, query, k) -> retriever# - get_optimal_k(default_k) -> int# - supports_fallback() -> bool# - get_fallback_types() -> List[str]# - check_document_availability(course_id, doc_type) -> bool# - _create_retriever(filter_dict, k) -> retriever# Each strategy implements specialized logic for:# - Query analysis (listing vs content queries)# - Filter construction (single type vs hybrid)# - K value optimization based on document distribution# - Fallback type configuration
```

###### **List of tasks to be completed to fulfill the PRP in the order they should be completed**

```yaml
Task 1 - Audit and Clean Agent.py:
ANALYZE src/agents/rag/agent.py:
  - IDENTIFY unused legacy methods in RetrievalAgent class
  - FIND methods that don't follow delegation pattern
  - DOCUMENT methods that need to be removed vs standardized
  - CHECK backward compatibility requirements

Task 2 - Remove Legacy Code:
MODIFY src/agents/rag/agent.py:
  - REMOVE agent_original.py backup file
  - DELETE unused legacy methods from RetrievalAgent
  - PRESERVE all public API methods for backward compatibility
  - CLEAN up comments and unused imports

Task 3 - Standardize Strategy Implementations:
ANALYZE all files in src/agents/rag/strategies/:
  - COMPARE implementations against disciplina_strategy.py reference
  - IDENTIFY inconsistent naming patterns
  - DOCUMENT missing methods or incorrect signatures
  - CHECK K_OPTIMAL values alignment with real data

Task 4 - Enhance Strategy Factory:
MODIFY src/agents/rag/strategies/strategy_factory.py:
  - ADD better error handling for unsupported document types
  - IMPROVE logging and debugging information
  - ADD validation for strategy interface compliance
  - ENSURE proper cache management

Task 5 - Fix Script Compatibility:
MODIFY scripts/check_document_types.py:
  - FIX filter_dict parameter compatibility issue
  - UPDATE to use search_kwargs format from current API
  - TEST against all document types to ensure functionality
  - VALIDATE retriever creation works correctly

Task 6 - Update Test Suite:
MODIFY tests/agents/rag/test_agent.py:
  - ADD tests for each strategy type
  - UPDATE tests for cleaned agent methods
  - ADD integration tests for strategy factory
  - ENSURE all legacy method removal doesn't break tests

Task 7 - Create Architecture Documentation:
CREATE docs/system-architecture.md:
  - DOCUMENT overall system architecture and components
  - EXPLAIN strategy pattern implementation
  - DESCRIBE each document type strategy and its purpose
  - PROVIDE examples of adding new strategies
  - INCLUDE troubleshooting guide for common issues

Task 8 - Validate Complete System:
RUN comprehensive validation:
  - EXECUTE all tests and ensure they pass
  - RUN check_document_types.py script successfully
  - TEST demo_ask_question.py for each document type
  - VERIFY no breaking changes to public API

```

###### **Per task pseudocode as needed added to each task**

```python
# Task 1 - Audit Agent.pydef audit_agent_methods():
# Pattern: Check each method in RetrievalAgentfor method in RetrievalAgent.__dict__:
        if method.startswith('_build_filter'):
# Legacy filter building methods - can be removed# Replaced by FilterBuilder componentelif method.startswith('get_') and 'retriever' in method:
# Core retriever methods - must keep for API compatibility# Should delegate to appropriate componentelif method.startswith('_legacy_'):
# Obvious legacy methods - mark for removal# Task 3 - Standardize Strategiesclass StandardizedStrategy(DocumentSearchStrategy):
    def get_retriever(self, course_id: str, query: str = "", k: Optional[int] = None) -> Any:
# PATTERN: Always start with K optimization
        k = k or self.get_optimal_k()

# PATTERN: Log strategy decisions
        self.logger.info(f"[STRATEGY-{self.__class__.__name__.upper()}] Processing query for course '{course_id}'")

# PATTERN: Apply query analysis if neededif self._requires_special_handling(query):
            return self._get_specialized_retriever(course_id, query, k)
        else:
            return self._get_standard_retriever(course_id, k)

    def get_optimal_k(self, default_k: int = 10) -> int:
# PATTERN: Return optimized K based on data analysis# Each strategy should return specific K value, not default_kreturn self.OPTIMAL_K_VALUE

# Task 5 - Fix Script Compatibilitydef create_retriever_fixed(agent, doc_type, course_id=None):
# OLD (broken): agent.get_retriever(filter_dict={...})# NEW (working): agent.get_retriever(course_id=course_id, doc_type=doc_type)

    try:
        retriever = agent.get_retriever(course_id=course_id, doc_type=doc_type)
        return retriever
    except Exception as e:
        logger.error(f"Failed to create retriever for {doc_type}: {e}")
        return None

```

###### **Integration Points**

```yaml
DOCUMENTATION:
  - create: docs/system-architecture.md
  - pattern: "Follow structure from docs/context.md for consistency"

TESTING:
  - update: tests/agents/rag/test_agent.py
  - pattern: "Add test methods following existing test_agent_initialization pattern"

SCRIPTS:
  - fix: scripts/check_document_types.py
  - pattern: "Use agent.get_retriever(course_id, doc_type) instead of filter_dict"

STRATEGIES:
  - standardize: All files in src/agents/rag/strategies/
  - pattern: "Follow disciplina_strategy.py as reference implementation"

```

##### **Validation Loop**

###### **Level 1: Syntax & Style**

```shell
# Run these FIRST - fix any errors before proceeding
python -m pytest tests/agents/rag/test_agent.py -v# Core agent tests
python scripts/check_document_types.py# Script functionality
python scripts/demo_ask_question.py# Manual integration test# Expected: All tests pass, scripts run without errors
```

###### **Level 2: Unit Tests for each enhanced component**

```python
# ADD to tests/agents/rag/test_agent.py:def test_strategy_factory_all_types():
    """Test that factory can create all supported strategy types"""
    agent = RetrievalAgent(mock_config, pinecone_only_mode=True)
    for doc_type in ['overview', 'disciplina', 'faq', 'professores', 'participacoes', 'comparative']:
        strategy = agent.strategy_factory.get_strategy(doc_type)
        assert strategy is not None
        assert hasattr(strategy, 'get_retriever')
        assert hasattr(strategy, 'get_optimal_k')

def test_cleaned_agent_no_legacy_methods():
    """Verify legacy methods are removed"""
    agent = RetrievalAgent(mock_config, pinecone_only_mode=True)
    legacy_methods = ['_build_filter_cached', '_get_optimized_filter']# Add all removed methodsfor method in legacy_methods:
        assert not hasattr(agent, method), f"Legacy method {method} should be removed"

def test_document_types_script_compatibility():
    """Test that check_document_types.py works correctly"""
# This should run without the filter_dict errorimport subprocess
    result = subprocess.run(['python', 'scripts/check_document_types.py'],
                          capture_output=True, text=True)
    assert result.returncode == 0
    assert "filter_dict" not in result.stderr# Should not have compatibility errors
```

```shell
# Run and iterate until passing:
python -m pytest tests/agents/rag/test_agent.py -v
# If failing: Read error, understand root cause, fix code, re-run
```

###### **Level 3: Integration Test**

```shell
# Test each document type retrieval
python scripts/demo_ask_question.py
# Try questions like:# - "Quais são as disciplinas do mba-ia?" (disciplina strategy)# - "O que é o curso mba-ia?" (overview strategy)# - "Quem são os professores?" (professores strategy)# Expected: Each question type routes to correct strategy and returns relevant results# Check logs to confirm strategy selection: [STRATEGY-DISCIPLINA], [STRATEGY-OVERVIEW], etc.
```

##### **Final validation Checklist**

- [ ] All tests pass: `python -m pytest tests/ -v`
- [ ] check_document_types.py runs without errors
- [ ] demo_ask_question.py works for all document types
- [ ] No legacy methods remain in agent.py
- [ ] All strategies follow consistent naming patterns
- [ ] Strategy factory handles all supported document types
- [ ] Architecture documentation is complete and accurate
- [ ] No breaking changes to public agent API

---

##### **Anti-Patterns to Avoid**

- ❌ Don't remove public API methods used by ConversationalAgent
- ❌ Don't break backward compatibility for existing scripts
- ❌ Don't hardcode document types - use strategy factory
- ❌ Don't skip testing individual strategies
- ❌ Don't ignore the existing K_OPTIMAL data-driven values
- ❌ Don't create new patterns when existing strategy pattern works
- ❌ Don't mix business logic back into the main agent class

---

##### **Confidence Score: 9/10**

This PRP provides comprehensive context about the existing modular architecture and specific areas that need completion. The system is already 70% refactored, so this PRP focuses on finishing the work rather than starting from scratch. All necessary documentation, examples, and validation steps are included for successful one-pass implementation.

---

← [Aula ao vivo - 29/07/2025](../m02-quick-wins-com-ia-29-07-2025/fc03-m02-a01-aula-ao-vivo-29-07-2025.md) · [Aula Ao Vivo - 07/08/2025](../m03-live-com-especialista-luiz-carlos-07-08/fc03-m03-a01-aula-ao-vivo-07-08-2025.md) →
