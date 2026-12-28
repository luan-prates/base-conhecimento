---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Arquiteturas Multi-Agente"
aula: 2
titulo: "LangGraph part 1"
duracao: ""
status: transcrita
conteudo_id: 18930
video_id: "06300087-2599-4780-aa55-ad854dcb5b9c"
temas: []
---

# LangGraph part 1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Arquiteturas Multi-Agente](fc16-m07-arquiteturas-multi-agente.md)

← [MCP + A2A: Design Patterns](../m07-arquiteturas-multi-agente/fc16-m07-a01-mcp-a2a-design-patterns.md) · [LangGraph part 2](../m07-arquiteturas-multi-agente/fc16-m07-a03-langgraph-part-2.md) →

## Resumo da plataforma

### Orquestrador local versus agente remoto
O orquestrador local roda dentro do processo da aplicação e concentra a lógica de coordenação do fluxo. Ele decide a ordem das etapas, controla ramificações, mantém o state e aplica mecanismos como retries e pausas. Já o agente remoto é um processo independente exposto na rede, normalmente via A2A, responsável por executar uma skill específica. Separar essas responsabilidades evita um erro comum em produção: colocar inteligência de coordenação no agente ou tratar o orquestrador como se fosse um executor remoto.

### LangGraph como máquina de estados
LangGraph materializa a coordenação como uma máquina de estados explícita. Em vez de deixar o fluxo implícito em chamadas soltas, ele define como o estado evolui ao longo da execução e quais transições são permitidas. Isso torna o comportamento do sistema mais previsível, auditável e resiliente, especialmente quando o fluxo precisa pausar, retomar ou reagir a falhas. O orquestrador, portanto, não “vira um agente”; ele vira a estrutura que governa a execução.

### State tipado
O state tipado é a fonte única da verdade durante a execução do grafo. Ele carrega os dados acumulados do caso e impõe uma estrutura explícita para leitura e atualização entre etapas, reduzindo ambiguidade e erro de integração. Retomando o Resolution Center, aquele caso que antes era apenas uma ideia arquitetural agora passa a existir como um objeto de estado compartilhado entre os nós. Tipar esse state melhora validação, legibilidade e manutenção do fluxo.

### Nodes
Nodes são funções da aplicação, como funções Python, que recebem o state atual e devolvem sua próxima versão. Cada node representa uma etapa operacional do fluxo e pode tanto transformar dados locais quanto acionar serviços externos. Aqui aparece a camada nova do exemplo: os nodes do Resolution Center deixam de ser apenas passos conceituais e passam a disparar chamadas de rede para agentes remotos. O node continua sendo local; a execução especializada pode acontecer fora do processo.

### Edges
Edges definem as transições entre nodes e tornam explícito quem chama quem dentro do grafo. Elas representam as regras de progressão do fluxo, incluindo sequência, desvios e pontos de continuação. Essa explicitação substitui encadeamentos implícitos espalhados pelo código e facilita entender, testar e evoluir a coordenação. Em um sistema multiagente, isso é o que transforma arquitetura em mecanismo operacional.

### Checkpoint e resiliência
Checkpoint persiste automaticamente o state em armazenamento durável para que a execução possa ser retomada após falhas. Esse recurso é central em ambientes distribuídos, nos quais quedas parciais, timeouts e interrupções não são exceções, mas condições normais de operação. Em vez de reiniciar todo o processo e perder contexto, o orquestrador continua a partir do último ponto consistente. A resiliência do fluxo depende dessa capacidade de recuperação controlada.

### Streaming em tempo real
Streaming em tempo real expõe a evolução da execução à medida que o grafo avança. Isso permite acompanhar estados intermediários, progresso de etapas e respostas parciais sem esperar o término completo do fluxo. Operacionalmente, o streaming melhora observabilidade básica e reduz a sensação de caixa-preta durante a coordenação. Em fluxos com chamadas remotas, esse retorno incremental ajuda a diagnosticar gargalos e entender onde a execução está parada.

### Integração com serviços externos
A integração com serviços externos acontece quando nodes locais acionam capacidades remotas por protocolos de comunicação. Conforme definido anteriormente, A2A fornece o canal de interação entre agentes; aqui o ponto novo é que o LangGraph passa a orquestrar essas chamadas de forma explícita, com state, transições e retomada. O resultado é um maestro local que coordena a rede sem absorver a especialização dos agentes. Essa separação preserva acoplamento fraco por contratos e prepara o fluxo para código de produção.

### Passo de implementação no Resolution Center
Retomando o Resolution Center, a implementação começa definindo um state tipado que represente o caso em processamento. Em seguida, cada etapa do atendimento vira um node local que lê esse state, atualiza seus campos e, quando necessário, dispara uma chamada remota para um agente A2A especializado. As edges conectam essas etapas na ordem correta, enquanto o checkpoint garante retomada segura se houver falha. Com streaming habilitado, a execução deixa de ser opaca e passa a emitir progresso em tempo real durante a coordenação.

## Transcrição

**[00:01]** Pessoal, vamos lá. Até agora no curso, nós construímos alicerces fortes, criando agentes e servidores. Mas hoje é o dia que a mágica de verdade acontece. Nós vamos conectar a orquestração de fluxos com a execução remota. Nosso grande objetivo aqui é entender na prática como integrar o LinkGraph, que é a máquina de estados responsável por controlar o fluxo, as regras e as pausas, com protocolos de comunicação externos. Vamos transformar a teoria arquitetural em código de produção. Nossa agenda é pragmática e super direta. Nós vamos começar matando de vez a diferença vital entre os dois eixos da nossa arquitetura, o orquestrador local e o agente remoto. Em seguida, vamos passar rapidamente pelos cinco conceitos-chave do LinkGraph 1.1 para nivelar todo mundo.

**[00:51]** E assim que a base teórica estiver cimentada, nós vamos pular direto para a IDE para construir passo a passo o nosso e-commerce Resolution Center. Bem, então vamos lá. Esse é o momento âncora antes de irmos para o código. Boa parte dos sistemas multiagentes quebram em produção porque o desenvolvedor mistura duas responsabilidades, a do orquestrador e a do agente. Começando pelo eixo 1, olha. O orquestrador, ele é local, ele roda no seu processo, no seu back-end. O LinkGraph vive aqui. Ele é o maestro da orquestra. Ele decide a ordem, faz as ramificações, gerencia o estado e os retries. O orquestrador não tem inteligência de negócio. Ele é especialista em fluxo. Já o eixo 2 é o agente remoto. Esse é um processo independente, um servidor A2A escutando na rede.

**[01:39]** Ele expõe uma skill específica e executa a tarefa. E aqui está o erro clássico. É para quem está começando. Que vocês não vão cometer. Dizer: Meu LinkGraph é um agente. Não. Ele é uma máquina de status. Meu agente A2A coordena o fluxo. Não. Ele apenas executa. Guarda essa regra de olho para a vida. O agente executa inteligência. O orquestrador coordena a rede. Pessoal. Vou passar super rápido aqui, que é o seguinte, e para o nosso orquestrador funcionar, ele nos entrega cinco conceitos fundamentais. O State tipado, a única fonte da verdade, a folha de papel que passa de mão em mão. Os nodes, ou os nós, as nossas funções Python que recebem e atualizam esse estado. E detalhe vital, na nossa arquitetura, esses nodes farão chamadas de rede, ou seja, triggers para o A2A.

**[02:35]** Os Ações, as regras de transição de quem chama quem. O checkpoint, a persistência automática em banco para não perdermos nada se o sistema cair. E o streaming em tempo real. Mas olha só pessoal, chega de slide. A teoria está dada e a engenharia de verdade não acontece no PowerPoint, ela acontece no código. Então vamos para lá?

---

← [MCP + A2A: Design Patterns](../m07-arquiteturas-multi-agente/fc16-m07-a01-mcp-a2a-design-patterns.md) · [LangGraph part 2](../m07-arquiteturas-multi-agente/fc16-m07-a03-langgraph-part-2.md) →
