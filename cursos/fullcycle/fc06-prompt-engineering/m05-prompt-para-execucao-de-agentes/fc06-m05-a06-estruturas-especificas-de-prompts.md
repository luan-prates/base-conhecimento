---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt para execução de agentes workflows"
aula: 6
titulo: "Estruturas especificas de prompts"
duracao: "05:11"
status: transcrita
conteudo_id: 16694
video_id: "333a0585-d05e-4c61-96e6-c733be4a8110"
temas: []
---

# Estruturas especificas de prompts

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt para execução de agentes workflows](fc06-m05-prompt-para-execucao-de-agentes.md)

← [Executando Agente na prática](../m05-prompt-para-execucao-de-agentes/fc06-m05-a05-executando-agente-na-pratica.md) · [Visão geral do workflow de um projeto](../m05-prompt-para-execucao-de-agentes/fc06-m05-a07-visao-geral-do-workflow-de-um-projeto.md) →

## Resumo da plataforma

### Workflow specification prompt
Workflow specification prompt é a estrutura que descreve a execução de um trabalho como fluxo operacional, não apenas como instrução isolada. Ele define comandos específicos sobre o que deve acontecer quando um agente é executado e organiza essas ações em sequência explícita, inclusive quando há dependência entre agentes. Seu valor está em transformar uma tarefa difusa em um workflow verificável, com etapas e templates de saída esperados ao final da execução conjunta.

### Templates e fechamento do workflow
Nesse tipo de prompt, a saída final não fica aberta para improviso do modelo. O workflow já embute quais templates ou formatos devem ser produzidos depois que os agentes envolvidos terminarem suas partes, o que cria um contrato de fechamento para o processo inteiro. Isso é diferente de apenas mandar um agente “resolver o problema”: o prompt já antecipa como o resultado consolidado deve aparecer quando a cadeia de execução termina.

### Role specification
Role specification define um papel especializado dentro de um workflow multiagente. Esse prompt não só delimita responsabilidade própria, como também embute um framework de atuação: quais decisões o agente pode tomar, com base em quais princípios e como deve se comunicar. Retomando a lógica de agentes especialistas já usada antes, a novidade aqui é que o papel passa a ser desenhado como peça de coordenação dentro de um sistema maior, e não apenas como executor isolado.

### Papel, decisão e padronização de comunicação
Um role specification forte não descreve só “quem o agente é”, mas como ele decide e como ele se comunica com os demais componentes do workflow. Isso importa porque, em ambientes multiagentes, falha de coordenação costuma surgir menos por falta de capacidade e mais por mensagens ambíguas, formatos inconsistentes e responsabilidades sobrepostas. Ao padronizar comunicação e critérios de decisão, o prompt reduz atrito entre agentes e melhora a previsibilidade da colaboração.

### Orquestrador por prompt
Um orquestrador por prompt é um prompt cujo papel é coordenar outras tarefas ou outros agentes durante a execução. Ele não precisa ser entendido aqui como componente arquitetural completo; neste contexto, trata-se de uma camada de instrução que organiza o trabalho multiagente por meio de texto operacional. A distinção é importante: existe orquestração em arquitetura de software, mas aqui o foco está na orquestração implementada diretamente no prompt.

### Comando como execução de prompt
Retomando a ideia de comando já usada antes, o comando é a forma executável de disparar um prompt. Quando uma ferramenta como o Cloud Code oferece `commands`, ela está fornecendo uma interface operacional para iniciar esse comportamento, mas a lógica real continua sendo textual e instrucional. Por isso, mesmo fora de uma ferramenta com suporte nativo a comandos, ainda é possível reproduzir comportamento semelhante se o prompt estiver bem estruturado.

### Tarefas sequenciais e paralelas
Workflows com agentes podem combinar tarefas sequenciais e paralelas dentro da mesma execução. Em tarefas sequenciais, uma etapa depende da saída da anterior; em tarefas paralelas, múltiplos agentes executam partes independentes ao mesmo tempo e o resultado depois é consolidado. A escolha entre essas formas altera o desenho do prompt, porque o workflow precisa deixar claro o que depende de quê e o que pode avançar simultaneamente.

### Workflows com agentes
Um workflow com agentes distribui o trabalho entre prompts com papéis distintos, em vez de concentrar tudo em um único agente genérico. Um prompt pode atuar como comando de entrada, outro como especialista e outro como orquestrador que coordena a execução conjunta. Essa separação aumenta controle operacional e prepara o sistema para cenários mais complexos, especialmente em atividades de codificação e análise técnica.

### Independência relativa da ferramenta
Como comando, orquestrador e especialista continuam sendo, no fundo, prompts, o comportamento central não depende exclusivamente da plataforma usada. Ferramentas como Cloud Code facilitam a execução com subagentes e paralelismo, mas a lógica conceitual pode ser aplicada em outros ambientes. O ponto decisivo não é o nome do recurso da ferramenta, e sim a clareza com que o prompt define papéis, execução e coordenação de estado.

## Transcrição

**[00:01]** Bom pessoal, e agora a gente vai começar a falar especificamente também de alguns tipos de prompts que vão te ajudar a amarrar as pontas quando você precisa que agentes executem tarefas, tanto de formas sequenciais quanto de formas paralelas, tá? Nós vamos falar aqui especificamente de dois tipos de prompts e eu vou explicar pra vocês, inclusive na prática, como que é o comportamento desses tipos de prompts quando eles trabalham, vamos dizer assim. em conjunto, ok? Então, o negócio é o seguinte, nós temos um tipo de prompt que normalmente eu gosto de chamá-lo de Workflow Specification Prompt. Basicamente, o que esse prompt faz? Ele nos traz comandos específicos do que deve acontecer quando você executa um agente. Mas o grande passo aqui nesse caso é que ele pensa exatamente em um workflow. Ou seja, apesar dele ser algo mais procedural, vamos dizer assim, onde ele segue step by step, ele tem, no final do dia também, templates claros que você quer que sejam gerados a partir desse comando quando todos os agentes que, por exemplo, podem depender dele, acabam de ser executados. Então, esse é um tipo de prompt e eu vou mostrar para vocês onde esse camarada pode ser inserido.

**[01:45]** Nós temos também uma outra opção de prompt, que é chamada de role specification. Normalmente, eu gosto de chamar ele desse nome. Por quê? Porque esse camarada tem um papel extremamente específico, com responsabilidade score dele, mas ele também tem um framework, ou seja, uma espécie de um workflow do que ele deve fazer, e ele também Ele faz com que a nossa inteligência artificial, o LLM, tome algumas decisões baseadas em alguns princípios e ele também trabalha muito forte em relação à parte de comunicação, padronização em relação à parte de comunicação. O porquê que eu estou dizendo isso? Eu estou colocando isso aqui como orquestrador em parênteses porque eu vou mostrar esses prompts trabalhando exatamente, um como um orquestrador, outro como um comando que vai ser executado.

**[02:47]** Esse aí é o grande ponto que eu quero que vocês entendam nessa introdução que eu quero trazer aqui pra vocês, porque é uma nova forma, vamos dizer assim, de você ter possibilidades de fazer com que agentes trabalhem em conjunto, principalmente quando a gente está falando de codificação, tá? E, por conta disso, eu vou mostrar esses exemplos aí na prática utilizando o Cloud Code. Lembrando que o Cloud Code, hoje, pelo menos no momento que eu estou gravando esse vídeo, ele possui recursos onde ele consegue trabalhar com sub-agentes ou com agentes dentro dele mesmo, inclusive de forma paralela. Então, comandos, aqui nesse caso, pode ser considerado um comando que é executado pelo Cloud Code. Mas, no final das contas, a gente sabe que esse comando simplesmente é a execução de um prompt.

**[03:45]** E, da mesma forma, nós temos esse orquestrador, que vai servir para trabalhar de forma multi-agente. E, lembrando, pessoal, nós estamos falando aqui bastante do quê? Pelo prisma da parte de prompts, especificamente. Eu não estou falando aqui no lado mais arquitetural, porque, quando a gente está falando em arquitetura, de software e de solução com o IA, nós também temos orquestradores, mas não necessariamente esses orquestradores são, vamos dizer assim, um agente do cloud. Basicamente, esse orquestrador nosso aqui o que ele faz é, através de um prompt, ele consegue trabalhar em conjunto com outras tarefas que estão sendo executadas. Agora, um ponto importante que eu vou falar para vocês é que, como tudo isso é prompt, independente da ferramenta de A que você está utilizando, você consegue ter resultados muito similares, por exemplo, mesmo que você não utilize um Cloud Code da vida que não possui, por exemplo, uma parte de comando, porque o que é um comando no final das contas é a execução de um prompt, tá? Então...

**[05:00]** Eu quero deixar isso bem claro pra você, porque a gente vai entrar com mais detalhes nos prompts daqui pra frente. Fechou? Então, vamos nessa!

---

← [Executando Agente na prática](../m05-prompt-para-execucao-de-agentes/fc06-m05-a05-executando-agente-na-pratica.md) · [Visão geral do workflow de um projeto](../m05-prompt-para-execucao-de-agentes/fc06-m05-a07-visao-geral-do-workflow-de-um-projeto.md) →
