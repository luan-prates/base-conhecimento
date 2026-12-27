---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 9
titulo: "A fundação de IA que vamos implementar"
duracao: "03:48"
status: transcrita
conteudo_id: 17650
video_id: "f81bba6a-47a8-4a51-b3c3-6907a0728e8a"
temas: []
---

# A fundação de IA que vamos implementar

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Prova dos noves - Usando a IA crua](../m07-projeto-pratico-workflow-base/fc08-m07-a08-prova-dos-noves-usando-a-ia-crua.md) · [Criando arquivo CLAUDE.md global](../m07-projeto-pratico-workflow-base/fc08-m07-a10-criando-arquivo-claude-md-global.md) →

## Resumo da plataforma

### Fundação de IA do projeto
A fundação de IA do projeto é a combinação de contexto automático, instruções especializadas e integrações externas que orientam o agente durante o desenvolvimento. Retomando os artefatos já definidos anteriormente, o ponto novo aqui é a organização desses elementos como uma base operacional única para o projeto. Essa base reduz respostas genéricas, melhora a aderência ao stack adotado e torna os prompts do desenvolvedor mais eficazes. O agente deixa de trabalhar com contexto cru e passa a operar com referências estruturadas sobre arquitetura, convenções e ferramentas.

### Arquivos carregados automaticamente
Os arquivos carregados automaticamente formam a camada persistente de contexto. O `CLAUDE.md` global, o `sub-CLAUDE.md` e as Rules já foram apresentados antes; aqui eles entram como a primeira categoria da fundação, responsável por manter convenções e direcionamentos sempre disponíveis sem depender de acionamento manual. Isso garante consistência em decisões recorrentes, especialmente em estilo de código, organização do projeto e restrições locais. O efeito prático é diminuir variação indesejada entre respostas para tarefas semelhantes.

### Skills sob demanda
Skills sob demanda são instruções especializadas ativadas quando o problema exige conhecimento mais profundo de uma área específica. Neste projeto, elas cobrem boas práticas de NestJS, uso de TypeORM e um guia de testes próprio, criado para refletir como os testes devem ser escritos, refatorados e evoluídos no contexto da aplicação. A Skill de NestJS orienta a IA sobre o uso correto dos artefatos do framework; a de TypeORM alinha a geração de código com a camada de persistência; e a de testes concentra o padrão mais crítico do projeto. Em vez de poluir todo prompt com regras extensas, esse conhecimento é carregado apenas quando necessário.

### Test Guide específico do projeto
O Test Guide é tratado como a Skill mais importante porque ele transforma expectativa implícita em critério operacional para a IA. Em vez de depender de noções genéricas de teste, o projeto define explicitamente como os testes devem ser criados, refatorados e estruturados. Isso aumenta a consistência entre implementações novas e manutenção de código existente, além de reduzir o ciclo de correções causado por testes mal alinhados com o padrão da equipe. A ideia geral do Test Guide já existia como referência, mas aqui ele é adaptado às necessidades concretas do projeto.

### Skills como User Commands
Skills User Commands não entram no contexto de forma automática; elas são executadas diretamente pelo usuário para tarefas pontuais e deliberadas. Esse modelo é adequado para operações como gerar o Test Guide, planejar uma fase do projeto ou acionar uma busca mais aprofundada durante o planejamento. A vantagem é separar conhecimento estrutural, que precisa estar sempre disponível, de capacidades operacionais que só fazem sentido em momentos específicos. Isso preserva foco na janela de contexto e evita carregar instruções desnecessárias.

### Planejamento de fase com apoio de busca
O planejador da fase parte de um entendimento prévio do escopo do projeto, como telas e funcionalidades já conhecidas, e ajuda a transformar esse escopo em execução orientada. Quando surgem dúvidas ou lacunas durante esse planejamento, a capacidade de busca complementa o processo com informação externa mais precisa. O resultado é um fluxo em que a IA não apenas implementa, mas também apoia a decomposição do trabalho antes da codificação. Isso melhora a qualidade das decisões tomadas nas etapas iniciais de cada fase.

### MCPs como sistemas externos de apoio
Os MCPs entram como fontes externas que enriquecem o contexto com dados e documentação atualizados. O Context7 é usado para consultar documentação de NestJS, TypeORM e outras tecnologias, enquanto o MCP do Postgres permite inspecionar os dados manipulados durante interações com o projeto e até observar o comportamento dos testes sobre o banco. Essa combinação conecta o agente tanto ao conhecimento oficial das ferramentas quanto ao estado real da aplicação em execução. O ganho está em reduzir suposições e aproximar a geração de código do ambiente concreto do projeto.

### Enriquecimento da janela de contexto
A janela de contexto passa a receber apenas o que é necessário de cada categoria: contexto persistente, Skills especializadas, comandos acionados pelo usuário e dados vindos de MCPs. Essa composição enriquece a interação sem depender exclusivamente de prompts longos e manuais. Retomando a comparação com o uso de IA crua, a diferença central é que agora o agente trabalha com uma fundação preparada para o domínio do projeto. Isso tende a produzir respostas mais consistentes, menos alucinação e maior aderência à fase de autenticação e às próximas etapas.

## Transcrição

**[00:00]** Nesta aula, nós vamos conhecer a fundação de A que nós vamos montar para o nosso projeto. Nós já tínhamos falado sobre vários artefatos do Cloud Coding que nós vamos usar, mas agora nós vamos ter uma visão mais apurada. Então, nós vamos ter esse diagrama, que está presente aqui, com uma visão mais específica. Nós vamos montar tudo isso para o nosso projeto. E aí você, desenvolvedor, vai usar os seus Prompts passando para o agente do cloud porém com toda essa base aqui então eu dividi essa parte em quatro categorias nós vamos ter os arquivos que são carregados de forma automática como o CloudMD Global, o SubCloudMD e os arquivos das regras, que vão ficar mais focados nas convenções de código. Mas nós vamos ter skills sob demanda. Vamos ter uma skill.

**[01:02]** de boas práticas do NestJS para guiar a IA de como ela tem que trabalhar com os artefatos do framework, porque o framework tem muitos artefatos bem categóricos e ela precisa entender muito bem como nós queremos que ela trabalhe. Vamos ter também uma skill para o TypeORM, que vai ser o ORM que vai lidar com o banco de dados. E uma skill que eu considero a mais importante de todo o nosso projeto, que vai ser um guia de testes para o projeto em específico. Nós vamos usar a ideia que o Wesley passou do Test Guide, mas nós vamos criar um Test Guide focado nas nossas necessidades. Como nós entendemos que os testes devem ser criados, refatorados e construídos. Então vão ser essas três Skills que vão ser carregadas sempre sob demanda. A ideia básica das Skills. Mas nós vamos ter Skills User Commands que vão ser acionadas diretamente pelo usuário, ou seja, pela gente. Elas não vão ser carregadas em nenhum momento aleatório. Então tem o gerador desse Test Guide que nós vamos criar.

**[02:21]** O planejador da fase, temos ali um planejamento geral do projeto, nós já sabemos o que o projeto precisa, precisa de tais telas, etc, etc, etc. E a parte da busca, porque quando nós estamos planejando essa fase, podemos querer fazer uma busca mais apurada. E na parte de MCP, nós vamos utilizar Isso aqui é considerado um sistema externo. Vamos usar o context-7 para buscar documentação do nestjs, documentação do typerem, documentação de qualquer coisa que seja. É o principal MCP que nós temos hoje no mercado para isso.

**[03:09]** e o MCP do Postgres, porque aí nós podemos avaliar os dados que estão sendo manipulados no momento que nós fazemos qualquer interação com o projeto, até mesmo ver o que os testes estão fazendo. Então, tudo isso aqui vai formar essa base, mandando o que é necessário para a janela de contexto, enriquecendo esse contexto, melhorando a nossa experiência. E até é interessante como nós já fizemos um teste com IA crua, podemos comparar depois essa mesma fase 2 da autenticação desenvolvida com tudo isso aqui. Vai ser totalmente diferente.

---

← [Prova dos noves - Usando a IA crua](../m07-projeto-pratico-workflow-base/fc08-m07-a08-prova-dos-noves-usando-a-ia-crua.md) · [Criando arquivo CLAUDE.md global](../m07-projeto-pratico-workflow-base/fc08-m07-a10-criando-arquivo-claude-md-global.md) →
