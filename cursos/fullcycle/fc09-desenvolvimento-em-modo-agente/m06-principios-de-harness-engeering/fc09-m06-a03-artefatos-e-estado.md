---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 3
titulo: "Artefatos e estado"
duracao: "05:25"
status: transcrita
conteudo_id: 17887
video_id: "3cbda65a-6b57-410a-8666-ef5a1043a068"
temas: []
---

# Artefatos e estado

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Orquestração de subagentes](../m06-principios-de-harness-engeering/fc09-m06-a02-orquestracao-de-subagentes.md) · [Unidades pequenas e verificaveis](../m06-principios-de-harness-engeering/fc09-m06-a04-unidades-pequenas-e-verificaveis.md) →

## Resumo da plataforma

### Artefatos como memória operacional do projeto
Artefatos são documentos, arquivos e estruturas de dados que preservam decisões e progresso fora da sessão do agente. Em Harness Engineering, eles existem para manter o estado do projeto acessível, legível e reutilizável entre execuções. Sem isso, cada nova sessão precisa reconstruir contexto, o que aumenta custo, tempo e risco de erro. O valor do artefato não está só em documentar, mas em permitir continuidade confiável do trabalho.

### Contexto além de padrões genéricos
Design docs, especificações, planos de execução e ADRs fornecem o contexto que o agente não consegue inferir apenas por reconhecimento de padrões. Retomando a relação entre modelo e ambiente já estabelecida, muitas decisões relevantes não vêm da “melhor prática” abstrata, mas de restrições de negócio, histórico de migração e dependências legadas. Quando esse contexto está registrado, o agente deixa de decidir como se todo problema fosse genérico. Isso reduz respostas tecnicamente plausíveis, mas incompatíveis com a realidade do sistema.

### CLAUDE.md e AGENTS.md como índice, não como enciclopédia
À medida que o projeto evolui de Greenfield para Brownfield, arquivos como `CLAUDE.md` e `AGENTS.md` tendem a funcionar melhor como pontos de entrada do que como depósitos completos de regras. Em vez de concentrar tudo neles, o ideal é usá-los para apontar para pastas, arquivos e recursos especializados que o agente consulta sob demanda. Esse progressive disclosure evita sobrecarga de contexto e melhora a navegação em projetos grandes. Quando necessário, uma skill pode complementar esse acesso estruturado.

### Artefato central de estado
Um projeto orientado a agentes precisa de um artefato central que marque o que já foi feito, o que está funcionando e o que ainda não está funcionando. Esse registro é o ponto de retomada do processo, porque o agente precisa saber de onde continuar sem depender da memória da sessão anterior. O formato pode variar, mas a função é invariável: representar o estado atual de forma objetiva. Sem esse ponto de referência, a continuidade vira inferência.

### Granularidade orientada pelo Harness
A utilidade do arquivo de tarefas não depende de listar tudo no menor nível possível, mas de tornar visível o que foi concluído e o que permanece pendente. A granularidade adequada depende do Harness e do modelo utilizado, porque diferentes fluxos exigem diferentes níveis de detalhamento para coordenação e avaliação. Um registro excessivamente fino pode gerar custo operacional desnecessário; um registro amplo demais pode impedir retomada precisa. O critério correto é capacidade de continuidade e verificação, não preferência estética.

### Estado como contrato para avaliação
O artefato central de estado também funciona como contrato entre quem executa e quem verifica. Lembra da necessidade de unidades verificáveis já citada no início? É nesse ponto que ela se concretiza: outro agente, ou outra fase do processo, usa esse estado para validar se algo realmente passou, falhou ou ainda não foi concluído. O registro deixa de ser apenas organizacional e passa a sustentar avaliação objetiva.

### Estado persistente no repositório
O estado do projeto precisa ficar no repositório, não preso à sessão do agente. Sessões terminam, janelas de contexto são limitadas e novas execuções podem começar a qualquer momento; por isso, a persistência precisa ser externa e compartilhável. Qualquer sistema ou agente que entre no fluxo deve conseguir localizar esse estado sem depender de memória implícita. Persistir no repositório transforma continuidade em propriedade do processo, não da conversa.

### Formato do mecanismo de estado
O mecanismo de estado pode ser implementado com Markdown, SQLite ou outra estrutura simples, desde que cumpra duas funções: indicar onde o processo parou e registrar critérios de passagem ou falha. O formato é secundário diante da clareza operacional que ele oferece. Se o agente consegue ler a documentação, identificar o próximo passo e entender o status atual, o onboarding fica rápido. Em ambientes com contexto limitado, essa rapidez é parte do próprio design do Harness.

## Transcrição

**[00:01]** Bom, pessoal, e agora vamos falar de outra categoria aqui que é muito importante, que é em relação a artefatos. Basicamente, quando a gente está pensando em Harness Engineering, a gente tem que pensar como que nós vamos gerar documentos, arquivos ou qualquer tipo de dado para que a gente consiga manter o estado do nosso projeto. E também nós temos unidades verificáveis. Então, a primeira coisa que a gente tem que pensar é o seguinte, toda vez que vai acontecer um processo de desenvolvimento, a gente tem que pensar que nós precisamos ter uma forma com que a gente mantenha o estado do projeto. Quando o desenvolvimento vai acontecer, a gente tem que fazer com que a gente entenda o projeto e em qual momento do projeto a gente está.

**[00:54]** Então... Artefatos super importantes, design docs, especificações, planos de execução, ADRs e etc. Todos esses artefatos vão entrar como contexto para o agente, para ele entender o que ele tem que fazer. Muita gente fala, a gente não precisa mais de um monte dessas documentações, porque o agente consegue fazer ali... as buscas, ele é muito rápido, ele entende padrão e tudo mais, sim, ele entende padrão, ele é muito inteligente, mas o grande ponto é que muitas vezes uma decisão que a gente tomou não foi baseada apenas num padrão, foi uma decisão às vezes de negócio, às vezes foi uma decisão que um sistema legado antes que esse cara foi migrado aconteceu, quando a gente entende esse tipo de coisa, ele começa a tomar decisões diferentes.

**[01:43]** Outra coisa importante também aí nesse caso é, conforme o seu projeto vai evoluindo, ele vai saindo de Greenfield para Brownfield, ou se o projeto já existe, tanto o seu Cloud MD, o seu Agents.md, eles tendem a ficar quase mais como um índice apontando para uma determinada pasta, para um determinado arquivo, onde o agente pode ir fazendo aquele... Progressive Disclosure. Basicamente, ele vai lendo conforme ele vai precisando. Quando você começa a colocar muita coisa nesses arquivos, e o projeto começa a ficar muito grande, você não vai conseguir colocar todas as regras do mundo. Nesse caso, vai ser muito melhor você ter uma documentação, ou principalmente, você pode ter uma skill para conseguir te ajudar nesses aspectos. Então, o ponto importante do meio da história é... As instruções, sim, elas sempre vão ser lidas ali no CloudMD, no Agents.md. Os artefatos, eles são importantes para que o agente entenda o projeto. Agora, uma das coisas que a gente vai precisar sempre é um artefato central de estado marcando o que já foi feito, o que está funcionando e o que não está funcionando.

**[03:00]** Isso aí é independente de qualquer coisa, Porque é a partir dali que o agente vai continuar o progresso. Do que ele está fazendo. Então, Sabe aquele arquivinho de tarefas que todo mundo acha que não sei se vale a pena, Ou tarefa por tarefa, granular ou não? O ponto não é a tarefa em si, É o que já foi feito e o que não foi feito. O nível de granularidade disso você vai poder definir baseado no seu Harness, Baseado no modelo que você está utilizando. Agora, um ponto importante que você vai perceber... É que esse artefato central de estado, Ele vai se tornar um contrato para que Um outro agente ou uma outra fase de avaliação, Ele consiga fazer o seu trabalho, Que é fazer o que no final das contas?

**[03:52]** Verificar se aquilo realmente está funcionando. Ou seja, A ideia é que o estado do projeto seja De uma forma extremamente simples e que ele fique... No repositório, Onde qualquer sistema, qualquer agente que for utilizar vai saber. Isso não pode ficar na sessão do agente, Porque a sessão do agente vai morrer ali Na hora que você acabar o processo de desenvolvimento. Então, O que acontece é o seguinte, Você tem que ter um mecanismo para marcar se aquilo passou ou se não passou, Se está funcionando ou não. E esse mesmo mecanismo é uma forma de verificação para realmente... Você saber se aquilo ali já está feito ou não. Beleza? Então, Isso aqui é quando a gente está falando de Artefatos e estrutura como mecanismo de estado.

**[04:46]** Então, independente de como você vai trabalhar, Se você vai trabalhar até mesmo com SQLite, Hoje em dia tem muita gente que faz isso, Ou se você vai trabalhar com arquivo Markdown, não interessa. O ponto é que você tem que ter um ponto de partida onde, quando a gente começar, Ele saber de onde que ele vai ter que continuar. Lembre-se, que o contexto, a janela de contexto é limitada. A gente pode querer começar várias vezes novas sessões. O agente tem que ter um onboarding muito rápido. Então, uma vez que ele lê as documentações, Ele sabe o que tem que fazer e ele sabe onde o processo parou, Vai ficar muito mais fácil de ele continuar.

---

← [Orquestração de subagentes](../m06-principios-de-harness-engeering/fc09-m06-a02-orquestracao-de-subagentes.md) · [Unidades pequenas e verificaveis](../m06-principios-de-harness-engeering/fc09-m06-a04-unidades-pequenas-e-verificaveis.md) →
