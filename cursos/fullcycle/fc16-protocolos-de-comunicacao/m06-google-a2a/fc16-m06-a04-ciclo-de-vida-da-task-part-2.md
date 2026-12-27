---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 4
titulo: "Ciclo de Vida da Task part 2"
duracao: "08:23"
status: transcrita
conteudo_id: 18616
video_id: "53f0d707-30ee-49ae-8fec-518402f56c25"
temas: []
---

# Ciclo de Vida da Task part 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [Ciclo de Vida da Task part 1](../m06-google-a2a/fc16-m06-a03-ciclo-de-vida-da-task-part-1.md) · [LAB: Explorando Agent Cards](../m06-google-a2a/fc16-m06-a05-lab-explorando-agent-cards.md) →

## Resumo da plataforma

### Fronteira entre conversa e entrega
`message` e `artifact` não cumprem o mesmo papel, mesmo quando ambos carregam conteúdo útil. A `message` sustenta a conversa operacional da Task: confirmações, pedidos de esclarecimento, instruções intermediárias e sinais de progresso. O `artifact` concentra o produto formal da execução, pronto para consumo por outro sistema, download ou versionamento. Essa separação evita que uma UI de chat dite o contrato de integração de toda a solução.

### Critério arquitetural para decidir entre `message` e `artifact`
A fronteira correta depende do destino do conteúdo. Se a informação existe para orientar o próximo turno da interação, ela pertence ao histórico de `messages`; se existe para ser reutilizada como saída estável, ela deve aparecer em `artifacts`. Retomando o cenário de processamento de PDF, “aguarde um instante” ou “preciso de mais contexto” são conversa, enquanto o `.txt` resumido é entrega formal. Quando essa distinção é mal desenhada, a experiência humana pode até parecer aceitável, mas automação downstream, auditoria e reprocessamento ficam frágeis.

### Modos de acompanhamento da Task
O acompanhamento da Task pode ser síncrono, por streaming ou por webhook, e a escolha precisa seguir o custo temporal da operação. O modo síncrono mantém a conexão aberta até a resposta final, o que simplifica o cliente, mas se torna arriscado quando a duração é imprevisível. Streaming mantém o canal vivo para receber atualizações incrementais em tempo real; webhook desacopla totalmente o cliente da espera, permitindo retorno assíncrono posterior. Antes de escolher, o cliente deve verificar no Agent Card se o agente realmente declara suporte ao modo desejado.

### `sendStreamingMessage` e observabilidade em tempo real
`sendStreamingMessage` ativa um fluxo no qual o servidor emite eventos estruturados enquanto a Task evolui. O ganho principal não é apenas “ver texto chegando”, mas substituir polling cego por observabilidade semântica do lifecycle. Em vez de consultar repetidamente o estado com `getTask`, o cliente passa a reagir a fatos emitidos pelo servidor. Isso reduz ruído operacional e melhora a responsividade da interface.

### `TaskStatusUpdateEvent`
`TaskStatusUpdateEvent` comunica mudanças de estado da Task durante a execução. Ele informa ao cliente que a execução avançou no grafo operacional já conhecido, sem exigir consultas periódicas para descobrir se algo mudou. Esse evento é especialmente valioso em tarefas longas, porque UI, logs e métricas podem refletir progresso quase em tempo real. O resultado é menos polling, menos latência percebida e maior coerência entre backend e front-end.

### `TaskArtifactUpdate`, `chunks` e recomposição incremental
`TaskArtifactUpdate` entrega fragments do `artifact` final em vez de obrigar o cliente a esperar um bloco monolítico. Cada fragmento, ou `chunk`, representa uma parte do entregável, e o cliente recompõe o resultado usando semântica de append. Esse desenho reduz pressão de memória, melhora a experiência em redes instáveis e permite exibir progresso concreto de produção do arquivo. Em front-end, a preocupação central deixa de ser “quando chega tudo” e passa a ser “como remontar corretamente o que já chegou”.

### Resiliência de streaming e reconexão
Streaming não elimina a persistência da Task; ele apenas muda a forma de observá-la. Se a conexão cair, a execução continua existindo no servidor e pode ser retomada por reconexão ou inspeção posterior do estado. Isso preserva a identidade da Task e evita que falhas transitórias de rede sejam confundidas com falhas de negócio. A robustez vem justamente da combinação entre estado persistente e entrega incremental.

### `sendMessage` no fluxo de processamento de PDF
Retomando o cenário do PDF, `sendMessage` inicia a Task com um turno `role: user` que combina um `filePart` apontando para o documento e um `textPart` com a instrução “resuma em português-BR”. O servidor responde com o `id` da Task e o estado inicial `submitted`, o que transforma a solicitação em execução rastreável. A partir daí, o cliente pode acompanhar a evolução por `getTask`, streaming ou webhook, conforme a capacidade publicada pelo agente. O ponto decisivo é que a saída final não fica enterrada em conversa: ela aparece em `artifacts` como um novo `.txt` reutilizável.

### Pausa e retomada com `input-required`
`input-required` introduz um fluxo multiturno sem quebrar a continuidade da Task. Quando o agente detecta ambiguidade ou falta de dados, ele pausa a execução e emite uma mensagem explicando exatamente o complemento necessário. O cliente responde usando o mesmo `task id`, anexando o novo conteúdo sem reiniciar o processo do zero. Depois disso, a Task retorna a `working` e segue com rastreabilidade contínua do início ao fim.

### Checkpoints de code review em integrações A2A
Quatro verificações capturam boa parte dos erros iniciais em integrações A2A. A primeira é conformidade de estado: não inventar estados fora do `TaskState` oficial, porque isso quebra interoperabilidade, tracing e UI. A segunda é conformidade de entrega: resultado formal vai em `artifact`, não em `message`; a terceira é conformidade de transição: estado terminal não retorna para `working`; a quarta é conformidade de acompanhamento: evitar polling agressivo quando streaming ou webhook são suportados. Esse checklist é simples, mas impede bugs que normalmente aparecem cedo e custam caro depois.

## Transcrição

**[00:01]** E com os blocos de comunicação bem consolidados, Deparamos com o maior desafio da programação de interfaces em IA. Onde começa o documento formal e onde termina o chat orgânico. Esse slide destaca a diferença rigorosa entre message e artifact. Uma message abarca todo o ruído logístico da execução. É o aguarde um instante ou não entendi sua diretriz. Ela nutre e orienta a interação passo a passo. O artefato, por outro lado, é o artefato final em si. Ele incorpora o valor entregável puro, desprovido de abstrações discursivas. Pode ser o arquivo finalizado no formato PDF ou a análise consolidada pronta para uma planilha de saída.

**[00:46]** No papel de líderes técnicos e arquitetos, Desenhar a fronteira entre as mensagens efêmeras exibidas na janela de chat e os artefatos permanentes que alimentam o botão de download É a decisão arquitetural que mais tem impacto positivo na usabilidade da sua solução. A flexibilidade do ecossistema TASC nos oferece três abordagens de conexões distintas, que devem ser casadas exatamente com o peso operacional da tarefa. A abordagem mais familiar é o modelo síncrono. Mandamos a solicitação de processamento rápido e nossa conexão fica congelada aguardando o resultado no mesmo fôlego. Ele atende de maneira simples, porém perigosa diante de tempos de execução muito imprevisíveis. Em contrapartida, temos o streaming via server-safe events.

**[01:32]** Essa abordagem permite despachar a ordem e manter o túnel receptivo enquanto o servidor empurra atualizações e fragmentos em tempo real na tela do cliente. É um mecanismo vital para fluxos logísticos sofisticados. Finalmente, oferecemos a camada push assíncrona via um atalho de webhook. Nela, submetemos o pedido junto com uma rota de retorno. Desplugamos a interface com segurança e confiamos que o agente fará uma chamada autônoma de volta horas depois. A escolha de qual usar sempre começa validando as capacidades declaradas pelo agente no seu agent card. Observando o modelo de streaming em detalhes, é essencial destrinchar o mecanismo acionado via Send Streaming Message.

**[02:18]** Nele, sua rede não entra em estado de letargia. O servidor pulsa informações em tempo real. Você escuta ativamente eventos estruturados. O primeiro deles é o Task Status Update Event, o passo instantâneo avisando sobre cada milímetro do gráfico de estado de uma aplicação atravessou. É o... É o fim definitivo do loop perigoso de pooling. O segundo componente fundamental é o task artifact update. Como não queremos que o navegador engasgue aguardando um bloco gigantesco de arquivos, o servidor fragmenta o artifact em pedaços menores, chamados chunks. Na interface de front-end, uma lógica simples utiliza a propriedade de apêndice para fundir o arquivo final na memória do dispositivo. Essa infraestrutura foi modelada para ser altamente resiliente. Se a rede caiu, o estado continua vivo na nuvem, esperando a sua reconexão.

**[03:10]** Colocando nossa lupa na camada JSON oficial trafegada na rede, esse diagrama ilustra uma rotina madura, a sumarização técnica de um arquivo PDF. O processo parte da modelagem inicial via sendMessage, agregando sobre a tag roleUser como duas dependências vitais. a URL de file part, sinalizando o documento original, e a ordem declarada no text part, indicando resuma em português BR. Ao interagir na API, a plataforma acusa o recebimento, gerando a chave exclusiva, o ID, sob o rótulo inicial submitted. Evoluindo no percurso, observamos que a etapa seguinte... Observamos na etapa seguinte uma mudança ativa rastreada pelo método GET, onde o indicador gira os motores no estado de WORK. Por fim, chegamos à etapa 4, fechamento total.

**[04:06]** A plataforma devolve o carimbo absoluto de COMPLETED, mas o detalhe crucial se esconde na saída. Nós não coletamos transabstrações convencionais efêmeras. Nós puxamos diretamente na raiz de artifacts uma resposta sólida contendo o novo arquivo .txt. Nós concluímos esse ciclo focando na engenharia elegante do cenário de pausas e retomadas multiturno, com o estado de input required. Essa flexibilidade é crucial. No desenvolvimento com modelos massivos, é fato que as inteligências se chocam com ambiguidades. A plataforma processa isso fluidamente em três passadas lógicas. O fluxo se rompe primeiro numa solicitação reflexiva de pausa. O agente nota a deficiência de estados, encosta a máquina de inferência e gera ativamente no log uma mensagem detalhando exatamente o que precisa.

**[05:00]** Segundo, temos o período de resposta ativa. Uma aplicação aguarda que o supervisor injete o complemento e devolva e aproveitando o exato task ID da função de usuário, empilhando conteúdo sem... reinício os sujos. Terceiro, vivenciamos a reentrada inteligente. Munido da resposta faltante, a engine desativa a barreira, mudando instantaneamente o estado perante o servidor para o working e a orquestração avança livre. Trata-se de evolução contínua em torno de uma porta fixa, garantindo rastreabilidade do início ao fim do processo. E aqui, pessoal, esse slide, ele traduz a aula para Code Review. Eu estou revisando uma implementação 8-way, olho para esses quatro pontos cedo.

**[05:48]** É porque eles costumam aparecer antes dos problemas mais sofisticados. Primeiro estado custom. O agente inventa o estado como Process Stage 2. Parece útil no começo, mas quebra cliente, UI, tracing, métricas e interoperabilidade. O estado task não é lugar para criatividade. Use o Task State oficial. Segundo, Message vs Artifact. Se o agente entrega o resultado final como Message, Talvez funcione bem em uma UI Chart. Mas quando outro sistema precisa baixar, validar, versionar ou encaminhar esse Output, a integração começa a sofrer. Se é entrega formal, trate como Artifact. Terceiro, Transação Inválida. Um exemplo clássico é tentar sair de Task State Completed e voltar para Test State Working.

**[06:38]** Isso não é retomada, é violação de ciclo de vida. Estado terminal é terminal. 4. Pule regressivo. Agressivo. Cliente que chama GetTask em loop curto para simular tempo real acaba criando custo, ruído operacional e risco de rate limit. Se o agente declara streaming, prefere streaming de eventos. Para tarefas longas ou clientes desconectados, considere push notification. A regra prática para review é simples. Validação de estado, transição, entrega e modo de acompanhamento. Esses quatro checkpoints evitam boa parte dos bugs iniciais em integração E2A. Bem, fechando aqui, pessoal. No E2A, a task é a unidade rastreável de trabalho. Ela organiza identidade, estado, histórico de interações e entregas formais.

**[07:26]** Se você entende task, fica muito mais fácil desenhar cliente, agente, UI, observabilidade e debug. O primeiro bloco da aula foi sobre test state. A gente viu os estados operacionais, as transações válidas e a regra mais importante, estado terminal é terminal. Uma task que chegou em test state completed, test state failed, test state canceled ou test state rejected não volta para o work, pessoal. Bom então, seja pessoal, assim de tudo que a gente viu, que é esse vocabulário que você leva para casa: estado, transar, transição, mensagem, parte aqui que é artefato e o modo de acompanhamento e na próxima aula a gente vai, a gente vai para a parte mais legal que é o de lado, tá pessoal? A gente vai implementar e vai explorar a parte de gente. Cá está.

---

← [Ciclo de Vida da Task part 1](../m06-google-a2a/fc16-m06-a03-ciclo-de-vida-da-task-part-1.md) · [LAB: Explorando Agent Cards](../m06-google-a2a/fc16-m06-a05-lab-explorando-agent-cards.md) →
