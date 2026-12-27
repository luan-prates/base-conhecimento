---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 4
titulo: "Artefatos do Claude Code que vamos usar"
duracao: "04:31"
status: transcrita
conteudo_id: 17645
video_id: "473a7fbb-aefd-4ef8-8d56-d1aec3030775"
temas: []
---

# Artefatos do Claude Code que vamos usar

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Nossos workflows de desenvolvimento com IA](../m07-projeto-pratico-workflow-base/fc08-m07-a03-nossos-workflows-de-desenvolvimento-com-ia.md) · [Criando projeto backend com Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a05-criando-projeto-backend-com-nest-js.md) →

## Resumo da plataforma

## Classificação
mixed

### `CLAUDE.md` global e `CLAUDE.md` aninhado
O `CLAUDE.md`, já introduzido anteriormente como contexto estrutural do projeto, passa a ter uma variação importante em monorepos: além do arquivo global na raiz, cada subprojeto pode manter seu próprio contexto local. O arquivo global concentra diretrizes amplas, como práticas de Git, organização de pastas e comandos compartilhados, enquanto os arquivos aninhados descrevem particularidades de cada aplicação. Essa separação evita misturar instruções de front-end e back-end quando apenas uma parte do repositório está em foco.

### Carregamento seletivo de contexto
O ganho prático do `CLAUDE.md` aninhado está no carregamento condicional. O contexto global entra em todo prompt, mas o contexto local só é incluído quando o trabalho ocorre naquele subprojeto específico. Em um monorepo com múltiplas aplicações, isso reduz ruído e preserva espaço na janela de contexto para informações realmente relevantes à tarefa atual.

### Claude Rules por área do projeto
Claude Rules funcionam como instruções delimitadas por escopo, aplicadas a arquivos, pastas ou áreas específicas do código. Diferentemente do contexto estrutural mais amplo, elas permitem associar regras locais a partes do sistema, como testes, camada de serviços ou convenções de implementação. Esse recorte fino melhora a precisão do agente e evita carregar orientações desnecessárias fora do contexto em que elas fazem sentido.

### O que colocar em Rules em vez de `CLAUDE.md`
Diretrizes globais continuam no `CLAUDE.md`; regras especializadas ficam melhor nas Rules. Exemplos típicos incluem padrões de teste, decisões sobre como escrever a camada de serviços e restrições que só valem em um subconjunto do projeto. A consequência é uma base de contexto mais modular, na qual cada instrução é posicionada onde gera mais valor e menos custo de contexto.

### Skills on-demand
Retomando o uso de Skills já estabelecido anteriormente, a forma convencional continua válida: a Skill é carregada quando sua description no front matter combina com a necessidade da tarefa. Esse mecanismo permite disponibilizar conhecimento ou procedimentos sem mantê-los sempre ativos. O resultado é um sistema mais econômico em contexto e mais aderente ao problema que está sendo resolvido.

### Skills como comando do usuário
Skills também podem assumir o papel de comando explícito do usuário. Em vez de depender apenas do carregamento automático, a Skill pode ser preparada para não entrar sob demanda e ser invocada diretamente com barra seguida do nome. Esse padrão substitui, na prática, parte do uso de commands personalizados e mantém a mesma ideia de acionamento intencional, mas alinhada ao modelo atual da ferramenta.

### Commands em modo legacy
Os commands personalizados continuam existindo por retrocompatibilidade, mas estão em modo legacy e depreciado. Isso significa que ainda funcionam, porém deixam de ser o caminho principal para novas estruturas de automação dentro do Claude Code. Ao migrar esse comportamento para Skills invocáveis, o projeto reduz dependência de uma funcionalidade em transição e adota um artefato mais consistente com a evolução da plataforma.

### Servidores MCP
Servidores MCP ampliam as capacidades do ambiente ao fornecer mais contexto ou ferramentas úteis ao desenvolvimento. Eles entram como artefatos complementares à fundação formada por contexto estrutural, regras e Skills. Em um projeto Greenfield, essa combinação organiza tanto o conhecimento estático do repositório quanto os recursos externos que o agente pode consultar ou operar.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre os artefatos que são essenciais para montar essa fundação de A que nós queremos usando o Cloud Code. Apesar de estarmos utilizando o Cloud Code, vários desses conceitos às vezes podem estar nomeados de outra forma, mas eles fazem parte dessas principais ferramentas, como Cursor, Copilot, Admini, enfim. Mas nós não queremos apenas ser um desenvolvedor que vai ficar usando o prompt passando para o agente de codificação. Nós vamos usar todos esses artefatos que aqui estão para montar essa fundação necessária. O primeiro artefato que vamos construir, e já vimos aqui no curso, é o conceito, o contexto estrutural do projeto que fica no Cloud MD.

**[00:55]** Então, eu tenho esse arquivo na raiz, porém, no nosso projeto nós temos uma outra necessidade, porque eu tenho projetos dentro do meu monorepo. Então, nós podemos criar os subclouds md ou cloud md nested. Você vai encontrar dessa forma quando você estiver pesquisando, porque eu posso ter um contexto global que seja genérico para todo projeto. como práticas de Git, a estrutura, pastas do projeto, comandos globais, mas cada subprojeto do meu monorepo pode ter o seu CloudMD com o seu contexto. Então, esse arquivo é carregado, o global, sempre em todo prompt, como nós já aprendemos, mas o subCloudMD é carregado apenas quando se estiver trabalhando com o projeto em questão. Então, se eu estiver fazendo uma feature apenas de back-end, ele não vai carregar o CloudMD do front-end. Nós vamos criar as Cloud Rules. A maioria das ferramentas trabalham dessa forma. Isso é parecido com o contexto estrutural, porém, nós temos uma forma de fazer uma aplicação delimitada a um contexto.

**[02:23]** Eu posso criar regras que são específicas a alguns arquivos, algumas pastas, ou algumas áreas do meu projeto. Isso faz com que eu diminua o que é carregado na minha janela de contexto. Então, aqui nós podemos colocar boas práticas para os testes, como eu quero que seja desenvolvida a minha camada de serviços, ou questões específicas que não precisam ficar no Cloud MD. Também tem as Skills, obviamente, nós temos falado muito sobre Skills nesse capítulo, mas nós vamos usar as Skills de duas formas. Primeiro, da forma convencional, usando as Skills On Demand para que ela carregue aqui no Agente quando for relevante, quando combine com a Description que está no Front Matter, mas utilizando também como user command. Por quê? O Cloud Code está colocando o commands, que você pode criar os seus comandos personalizados, em modo legacy, né? Depreciado. Ele vai funcionar ainda durante muito tempo, para que você tenha retrocompatibilidade. Mas você pode criar a sua skill, que ela...

**[03:45]** tem um reforço para ela não ser carregada sobre demanda, e você passa um barra o nome dela. Isso já foi mostrado aqui no curso. Então, nós vamos ter skills que são invocadas diretamente pelo usuário ou de forma direta. E, claro, vamos trabalhar com servidores MCPs para agregar mais contexto ou usar ferramentas úteis para o nosso desenvolvimento. esses artefatos que nós precisamos focar. Nós vamos criar todos juntos para que você entenda cada coisa que está sendo criada nesse projeto Greenfield.

---

← [Nossos workflows de desenvolvimento com IA](../m07-projeto-pratico-workflow-base/fc08-m07-a03-nossos-workflows-de-desenvolvimento-com-ia.md) · [Criando projeto backend com Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a05-criando-projeto-backend-com-nest-js.md) →
