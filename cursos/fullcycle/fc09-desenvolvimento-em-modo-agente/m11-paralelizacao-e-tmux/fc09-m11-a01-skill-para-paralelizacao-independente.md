---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Paralelização e tmux"
aula: 1
titulo: "Skill para paralelização independente"
duracao: "04:13"
status: transcrita
conteudo_id: 18046
video_id: "41489380-5c0f-4b13-a662-df037b2f6524"
temas: []
---

# Skill para paralelização independente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Paralelização e tmux](fc09-m11-paralelizacao-e-tmux.md)

← [AGENTS.md improver](../m10-nova-feature-desafio-inicial/fc09-m10-a07-agents-md-improver.md) · [Wrapper em cima do implement-and-evaluate](../m11-paralelizacao-e-tmux/fc09-m11-a02-wrapper-em-cima-do-implement-and-evaluate.md) →

## Resumo da plataforma

### Escala de execução: de feature isolada para wave
Implement and Evaluate funciona bem quando o problema é uma feature isolada: existe um ciclo claro de implementar, avaliar, corrigir, reavaliar e abrir uma PR ao final. Esse modelo começa a ficar limitado quando o projeto já tem várias features prontas, cada uma com documentação, plano, especificações e contratos definidos. Nessa situação, o gargalo deixa de ser a capacidade de implementar uma feature e passa a ser a necessidade de executar várias implementações sem depender de operação manual sequencial.

### Wave como unidade de paralelização
Quando as features já estão agrupadas em waves no PRD, a unidade de trabalho deixa de ser apenas a feature individual e passa a ser o conjunto. Operar no nível de wave significa tratar várias features independentes como candidatas a execução simultânea, em vez de enfileirá-las uma por uma. Essa mudança altera a escala do processo sem trocar o mecanismo central de implementação: o que muda é a orquestração.

### Implement and Evaluate TMUX como wrapper
A skill Implement and Evaluate TMUX encapsula o fluxo já conhecido de Implement and Evaluate e o replica para múltiplas features ao mesmo tempo. Em vez de reinventar a implementação, ela reutiliza a skill mais adequada dentro desse contexto e adiciona uma camada de coordenação. O resultado é um wrapper que recebe uma wave ou uma lista de features, identifica o que precisa ser executado e dispara execuções independentes.

### Resolução e validação das features
Ao receber algo como `implement-and-evaluate-tmux` ou `implement-and-evaluate-wave3`, a skill primeiro resolve quais features pertencem à wave informada. Depois, valida se essas features podem ser implementadas naquele momento, com base na organização já existente do projeto. Só então ela inicia uma execução separada para cada item, preservando a independência entre as tarefas.

### Agentes independentes por feature
Cada feature passa a ser executada por um agente próprio, com ambiente isolado, branch dedicada, logs próprios e ciclo individual de implementação. Isso evita que o estado de uma execução contamine outra e permite acompanhar o progresso de cada feature de forma separada. Retomando o cenário de múltiplas features prontas, F03, F05 e F07 podem avançar em paralelo sem competir pelo mesmo contexto operacional.

### Paralelismo real com sessões simultâneas
O paralelismo aqui não é apenas lógico ou organizacional; ele acontece por meio de sessões simultâneas de execução. Cada feature roda em sua própria janela e em sua própria árvore de trabalho, o que permite que vários fluxos de Implement and Evaluate ocorram ao mesmo tempo. Essa separação é o que torna a paralelização prática e operacionalmente confiável.

### Maturidade do workflow em Harness Engineering
Paralelizar não depende apenas de ter uma skill conveniente; depende de um processo maduro o suficiente para suportar execuções concorrentes com segurança. Em Harness Engineering, o ganho vem da combinação entre modelo operacional, isolamento de contexto e evolução contínua do software e do workflow. Quanto mais maduros forem esses pontos de apoio, maior a confiança de que os agentes vão implementar corretamente e de que eventuais problemas poderão ser tratados sem interromper o avanço do restante.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já entendeu como é que funciona um pouco mais sobre o Implement and Evaluate, Implement and evaluate, a pergunta natural é a seguinte. O que acontece quando a gente não quer implementar apenas uma feature? Porque até agora a gente estava pensando em um fluxo bem definido. Você pega uma feature, roda a implementação, avalia, corrige, reavalia, se tiver tudo certo, vai lá e abre uma PR, por exemplo. Então, esse bloco e esse processo são muito bons para uma feature isolada. Mas a gente sabe... que num projeto real, principalmente quando você começa a trabalhar e você tem um PRD, as Waves, as especificações, os contratos, normalmente você não tem uma feature necessariamente esperando para outra ser implementada.

**[00:47]** Eu tenho um conjunto dessas features que, nesse caso, no nosso contexto, a gente separou isso como Waves. Então, a gente começa a ter um problema realmente bem prático. Se eu já tenho cinco features prontas para serem implementadas, tudo com documentação, plano... por que eu tenho que rodar na realidade uma por uma ou fazer isso manualmente? Então, é por isso que eu tenho a skill que eu chamei de Implement and Evaluate TMUX. E eu vou falar um pouquinho dela aí para você. Se você pensar bem, não existe uma feature, uma forma melhor dentro do contexto que a gente está trabalhando aqui de Harness Engineer e com a implementação da skill que a gente já tem. Não tem uma skill melhor que a Implement and Evaluate dentro do nosso contexto.

**[01:34]** Obviamente que existem diversas metodologias, existem diversas ferramentas, a NDE, que fazem coisas parecidas, mas dentro do nosso escopo, a Implement and Evaluate é própria para fazer isso. Agora, existe uma forma para a gente mudar a escala dessa execução. Então, ao invés de você operar no nível de uma feature, você começa a operar no nível de uma wave. E isso significa... na realidade, uma mudança muito forte. Porque uma coisa é você ter o agente trabalhando em uma tarefa, outra coisa é você ter vários agentes trabalhando em tarefas diferentes ao mesmo tempo, cada um com seu próprio ambiente, com a sua própria branch, com seus próprios logs, seu próprio ciclo de implementação. Então, essa skill, ela pega uma wave do PRD, ou lista, ou você pode pegar uma lista de features, e a gente transforma cada uma dessas features em um time, vamos dizer assim, de agentes independentes. Então, na prática, se você rodar algo como implement -and -evaluate -tmux, implement -and -evaluate -wave3, A skill resolve quais features estão dentro dessa nossa Wave 3, valida se elas podem ser implementadas e dispara uma execução independente para cada uma delas. Ou seja, a F3 roda um Arc Tree, a F05 roda em outro, a F07 roda em outro e assim por diante. Então, cada uma tem sua branch, uma janela.

**[03:02]** A gente vai falar disso depois, E cada uma executando o seu próprio Implementing Evaluate. Então entenda essa skill como se ela fosse um wrapper do Implementing Evaluate para você rodar várias features ao mesmo tempo ali. E nesse ponto, isso aí não é um paralelismo, vamos dizer, fake. Eu simplesmente faço diversas sessões simultâneas. Então, isso aí é um ponto que eu acho que é mais importante e, obviamente, a gente tem uma segurança mais forte desse workflow e, obviamente, como a gente está falando de Harness Engineering, a questão não é você ter a melhor skill, as melhores ferramentas, mas, nesse caso, é... A gente tem um modelo, um processo e a gente tem pontos em volta de todo o nosso software que vai ficando mais maduro ao longo do tempo para que a gente possa fazer execuções como essa com uma tranquilidade maior de que o agente vai implementar de uma forma cada vez mais adequada e se a gente tiver algum problema, a gente segue ali em frente.

---

← [AGENTS.md improver](../m10-nova-feature-desafio-inicial/fc09-m10-a07-agents-md-improver.md) · [Wrapper em cima do implement-and-evaluate](../m11-paralelizacao-e-tmux/fc09-m11-a02-wrapper-em-cima-do-implement-and-evaluate.md) →
