---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 25
titulo: "Avaliando implementação da fase 02"
duracao: "04:24"
status: transcrita
conteudo_id: 17963
video_id: "aebe69fa-0960-4221-8ad1-3cc800434002"
temas: []
---

# Avaliando implementação da fase 02

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Avaliando implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a24-avaliando-implementacao-da-fase-02.md)

## Resumo da plataforma

### Prática deliberada após a implementação base
Desenvolver com IA exige repetição intencional sobre um projeto real, porque o ganho de competência aparece nos detalhes de decisão, revisão e ajuste fino. O projeto já construído funciona como base para continuar evoluindo as próximas fases, corrigir pendências da fase 2 e consolidar o que foi aprendido no workflow. Sem prática, o conhecimento fica superficial e os padrões de uso das ferramentas não se tornam operacionais.

### Evolução do front-end a partir do que já foi entregue
Retomando a implementação da fase 2, o próximo passo não é refazer a base, mas iterar sobre ela. Isso inclui corrigir fricções, reduzir drifts detectados anteriormente e melhorar a qualidade visual das telas com apoio do design de referência. O uso de Figma e de DS Tokens já foi estabelecido; aqui o ponto central é tratá-los como insumos de melhoria contínua, não como artefatos estáticos.

### Portabilidade do design entre ferramentas
O design não deve ficar preso a uma única ferramenta, desde que a estrutura visual e os contratos de interface sejam preservados. Quando o time não usa Figma como ferramenta principal, o fluxo viável é transferir a referência para outra solução e continuar a implementação a partir dela. O importante é manter consistência entre telas, tokens e comportamento visual, mesmo quando o ambiente de design muda.

### Curadoria de skills para contexto real de projeto
As skills usadas no workflow não são receitas fixas; elas precisam ser ajustadas ao contexto técnico, ao escopo e às restrições do projeto. Curadoria de skills significa adicionar instruções úteis, remover excesso, especializar prompts e até derivar novas skills a partir das existentes. Esse trabalho aumenta a aderência da IA ao processo real e reduz respostas genéricas ou desalinhadas com a codebase.

### Planejamento de implementação como composição de workflow
Uma skill pode servir como ponto de partida para montar um plano de implementação com etapas explícitas, critérios de progresso e pontos de revisão. Isso transforma a execução em workflow, em vez de uma sequência solta de comandos. O valor está em externalizar a estratégia: cada etapa produz evidência, recebe feedback e alimenta a próxima decisão.

### Desenvolvimento com IA orientado por etapas e feedbacks
Retomando o workflow já construído no capítulo, os processos mais confiáveis tendem a ser cadenciados em ciclos curtos com inspeção frequente. A forma exata pode variar — inclusive em abordagens spec-driven —, mas a estrutura vencedora continua sendo decomposição em etapas, visibilidade do estado atual e retroalimentação do processo. Esse modelo melhora controle, reduz deriva de implementação e torna o harness mais saudável ao longo do tempo.

### Planejar mais do que codificar
O papel do desenvolvedor se desloca de executor manual de código para arquiteto do processo de entrega. Codificar continua existindo, mas deixa de ser a atividade dominante quando a IA assume parte da produção e o humano passa a orquestrar contexto, restrições, validações e correções. Planejar mais do que codificar significa garantir direção, trilhos e qualidade antes de ampliar volume de implementação.

## Transcrição

**[00:00]** Nesta aula, nós vamos encerrar a disciplina. Então, primeiramente, eu quero te dar os parabéns. Você chegou até aqui, foi resiliente e, com certeza, já tem uma noção totalmente diferente do que é desenvolver com inteligência artificial. Então, não pare somente no que foi passado nas aulas. Pratique. Essa é a principal dica para que você consiga evoluir agora. Se você não praticar, você vai esquecer, não vai pegar os detalhes, não vai absorver o que é necessário. Nós temos esse projeto disponibilizado, pegue e implemente as próximas fases.

**[00:48]** Nós temos ali questões a serem ajustadas na fase 2, corrija esses detalhes, faça melhorias no que já é existente. E aproveitando a questão do Figma, melhore o design do Figma, construa as telas, ajuste os tokens de design, os DS Tokens. Se você não for utilizar o Figma, utilize qualquer outra ferramenta, isso é muito comum, pegue o design do Figma e transfira para qualquer outra ferramenta ou aquelas que nós listamos aqui na disciplina. Construa suas telas, ajuste... os detalhes, fricções, drifts que foram encontrados. Em relação às skills, recomendo que você use as skills que foram passadas nessa disciplina no seu dia a dia.

**[01:50]** Você já entendeu que essas skills muitas vezes precisam ser adaptadas ao projeto. Então não tenha medo, nós já entendemos como faz... a curadoria de skills, pegue essas skills, acrescente detalhes, retire outros, ou crie as suas novas skills baseadas nas skills do projeto. Você pode pegar ali uma skill, criar um plano de implementação, colocando as suas ideias e vai montando o seu workflow, estruture o seu workflow baseado em etapas e feedbacks. É porque nós precisamos... Você pode pegar outras formas de desenvolver.

**[02:39]** Alguns processos vão ser mais granulares, outros até menores, mas você vai ver que os melhores processos que nós temos para desenvolver com IA, eles passam por um desenvolvimento baseado em etapas e feedbacks. Não interessa se é spec-driven ou se é qualquer outra coisa. Você vai cadenciar mais... Vai ter uma visibilidade de cada etapa, depois vai ter os feedbacks disso e vai melhorando, retroalimentando todo o harness. Esse é o conceito que nós temos que falar agora e que vai ser abordado depois no curso. É isso que nós precisamos para que o processo continue saudável.

**[03:28]** Sempre planeje mais. Que codifique. Essa ideia de codificar pode existir em alguns momentos ainda, não virou um crime, mas a redefinição da nossa profissão é ser um arquiteto, E você orquestrar a execução das tarefas, fazer com que as coisas aconteçam nos trilhos, não mais ficar no chão de fábrica. Digitando o código. Então, Agradeço muito os feedbacks que vocês já deram nesta disciplina e também todo o impacto do código fonte compartilhado que eu já vi que vocês estão acessando.

**[04:17]** Assim, encerro por aqui e desejo bons estudos para você. Tchau!

---

← [Avaliando implementação da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a24-avaliando-implementacao-da-fase-02.md)
