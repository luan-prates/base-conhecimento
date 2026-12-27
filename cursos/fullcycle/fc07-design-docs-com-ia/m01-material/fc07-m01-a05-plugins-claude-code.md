---
tipo: material
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Material"
aula: 5
titulo: "Plugins Claude Code"
duracao: ""
status: material
conteudo_id: 17234
video_id: ""
temas: []
---

# Plugins Claude Code

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Material](fc07-m01-material.md)

← [Classificação de Documentos](../m01-material/fc07-m01-a04-classificacao-de-documentos.md) · [Alinhando expectativas](../m02-introducao/fc07-m02-a01-alinhando-expectativas.md) →

Material: <https://github.com/devfullcycle/claude-mkt-place/tree/main>

## Conteúdo do material

### Full Cycle Claude Marketplace

A collection of Claude Code plugins for software architecture and design documentation.

#### Available Plugins

This marketplace provides four powerful plugins for architectural documentation and analysis:

- **[ADRs Management](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/adrs-management/USAGE.md)** - Comprehensive Architecture Decision Records (ADRs) analysis, generation, and linking
- **[Diagrams Generator](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/diagrams-generator/USAGE.md)** - Generate C4 and Mermaid diagrams from Feature Design Documents (FDDs)
- **[Project Analyzer](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/project-analizer/USAGE.md)** - Comprehensive architectural analysis, component deep-dive, and dependency auditing
- **[Development Guidelines](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/development-guidelines/USAGE.md)** - Generate comprehensive language-specific development guideline documents

#### Installation

##### Add Marketplace

To use these plugins, first add this marketplace to Claude Code:

```bash
/plugin marketplace add devfullcycle/claude-mkt-place
```

This command adds the GitHub repository as a plugin marketplace source.

##### Install Plugins

After adding the marketplace, install individual plugins:

```bash
# Install ADRs Management plugin
/plugin install adrs-management@devfullcycle

# Install Diagrams Generator plugin
/plugin install diagrams-generator@devfullcycle

# Install Project Analyzer plugin
/plugin install project-analizer@devfullcycle

# Install Development Guidelines plugin
/plugin install development-guidelines@devfullcycle
```

**Note**: The marketplace identifier (`devfullcycle`) is derived from the GitHub organization/username. After adding the marketplace, you can also browse available plugins using:

```bash
/plugin
```

#### Quick Start

##### ADRs Management

Document architectural decisions systematically:

```bash
/adr-map                    # Phase 1: Map codebase
/adr-identify AUTH DATA     # Phase 2: Identify potential ADRs
/adr-generate BILLING       # Phase 3: Generate formal ADRs
/adr-link                   # Link ADRs with relationships
```

##### Diagrams Generator

Create visual documentation from FDDs:

```bash
/c4-generate docs/features/payment-fdd.md
/mermaid-generate docs/features/auth-fdd.md
```

##### Project Analyzer

Analyze project architecture and dependencies:

```bash
/generate-architectural-report
/run-dependency-audit
```

##### Development Guidelines

Generate comprehensive development guidelines for any programming language:

```bash
/generate-development-guideline Python
/generate-development-guideline TypeScript --orm=prisma --web=express --testing=jest
/generate-development-guideline Go --orm=sqlc --web=chi --db=pgx
```

#### Documentation

For detailed usage instructions, see each plugin's documentation:

- [ADRs Management Usage Guide](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/adrs-management/USAGE.md)
- [Diagrams Generator Usage Guide](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/diagrams-generator/USAGE.md)
- [Project Analyzer Usage Guide](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/project-analizer/USAGE.md)
- [Development Guidelines Usage Guide](https://github.com/devfullcycle/claude-mkt-place/blob/HEAD/plugins/development-guidelines/USAGE.md)

---

← [Classificação de Documentos](../m01-material/fc07-m01-a04-classificacao-de-documentos.md) · [Alinhando expectativas](../m02-introducao/fc07-m02-a01-alinhando-expectativas.md) →
