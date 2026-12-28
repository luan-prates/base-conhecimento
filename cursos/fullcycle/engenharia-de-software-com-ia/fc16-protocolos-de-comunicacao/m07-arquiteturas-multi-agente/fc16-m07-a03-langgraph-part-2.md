---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Arquiteturas Multi-Agente"
aula: 3
titulo: "LangGraph part 2"
duracao: "16:29"
status: transcrita
conteudo_id: 18932
video_id: "d0f172b8-ffef-493f-a981-2d87a62ed7f0"
temas: []
---

# LangGraph part 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Arquiteturas Multi-Agente](fc16-m07-arquiteturas-multi-agente.md)

← [LangGraph part 1](../m07-arquiteturas-multi-agente/fc16-m07-a02-langgraph-part-1.md) · [Observabilidade (OTel)](../m07-arquiteturas-multi-agente/fc16-m07-a04-observabilidade-otel.md) →

## Resumo da plataforma

### Compiler e Invoke
`compile()` é a etapa que transforma a definição declarativa do grafo em uma aplicação executável. Enquanto nodes e edges descrevem a receita da orquestração, o compiler materializa essa receita em um workflow pronto para rodar, com transições, estado e integração com persistência. `invoke()` é a porta de entrada de execução: recebe o input inicial e dispara o grafo já compilado. No MVP do Resolution Center, isso separa claramente modelagem de fluxo e execução real do atendimento.

### MVP linear do Resolution Center
Retomando o Resolution Center já estabelecido, o fluxo mínimo usa um state tipado simples e dois nodes locais: `node_atendente` e `node_analista`. O atendente extrai a intenção do ticket e o analista transforma esse resultado em uma resposta conversacional. Esse desenho é útil como base porque mostra a passagem explícita de contexto entre etapas, mas também expõe a limitação central do fluxo isolado: sem integração externa, o sistema ainda precisa pedir dados que a empresa já possui.

### Node de triagem e conditional edges
`node_triagem` introduz roteamento dinâmico dentro do grafo. Em vez de codificar a decisão com `if/else` espalhado, o node grava no state uma categoria, e o router devolve o nome do próximo node com base nesse valor. As conditional edges conectam essa decisão ao fluxo, permitindo enviar o ticket para reclamação, comercial ou técnico sem perder a estrutura declarativa. O comportamento do sistema muda de pipeline fixo para orquestração orientada por classificação.

### Router como contrato de transição
O router não executa trabalho de domínio; ele converte um valor do state em próxima transição válida do grafo. Isso importa porque a decisão deixa de ser implícita no código de um node e passa a ser parte testável da topologia do workflow. No exemplo de e-commerce, uma mensagem sobre parcelamento segue para o caminho comercial, enquanto uma reclamação ativa outro especialista. A escalabilidade vem dessa separação entre classificar e executar.

### Persistência de estado com SqliteSaver
A memória contínua surge quando o checkpoint passa a ser gravado em armazenamento persistente com `SqliteSaver`. Em vez de manter contexto apenas em memória de processo, cada passo do grafo gera um snapshot do state que pode ser recuperado depois. Isso transforma o atendimento em uma execução retomável por identidade, não em uma conversa efêmera. O ganho prático é continuidade operacional mesmo entre invocações separadas.

### thread_id e continuidade por identidade de cliente
`thread_id` é a chave que associa execuções diferentes ao mesmo histórico persistido. Quando o mesmo identificador é enviado na configuração, o grafo recupera o state anterior e continua a partir daquele contexto; quando o identificador muda, uma nova linha de atendimento começa do zero. No Resolution Center, usar o nome ou ID do cliente como `thread_id` permite lembrar produto, pedido e contexto sem exigir que o usuário repita tudo. A memória deixa de ser global e passa a ser segmentada por identidade.

### Persistência não é chat genérico
A continuidade observada aqui não depende de uma janela de chat acumulando mensagens arbitrariamente. O que persiste é o state do workflow, com os campos que a orquestração decidiu registrar e reutilizar. Isso torna a memória mais controlável, auditável e alinhada ao processo de negócio. No exemplo, o sistema lembra a TV comprada porque esse dado foi salvo no state associado ao `thread_id` de João.

### Node remoto via A2A
`node_investigador_remoto` muda a fronteira de execução: o node local deixa de resolver tudo com LLM na mesma máquina e passa a disparar uma chamada remota para um agente especializado. A coordenação continua no LangGraph, mas a investigação logística ocorre fora do processo, via A2A sobre HTTP. Esse padrão preserva especialização e permite que o orquestrador componha capacidades distribuídas sem absorver a lógica de cada domínio. O efeito arquitetural é um grafo local governando execução remota real.

### Tradução de dado operacional em resposta conversacional
O agente remoto pode devolver um dado frio, como prazo padrão de entrega ou ausência de fornecedor identificado. Esse retorno bruto ainda não é a resposta final ao cliente; ele precisa ser reinterpretado por um node analista que preserve fidelidade ao dado e adicione clareza, tom e empatia. A tradução conversacional existe para transformar saída operacional em comunicação útil sem inventar fatos. O sistema, assim, separa obtenção de evidência e formulação da resposta.

### Paralelismo com MCP financeiro e A2A logístico
Retomando os componentes já construídos, o planner extrai o ID do ticket e dispara duas consultas em paralelo: uma para o servidor MCP ligado ao PostgreSQL e outra para o agente logístico via A2A. O grafo deixa de depender de uma única fonte e passa a consolidar dados financeiros e operacionais na mesma execução. Quando ambos retornam, o sintetizador combina os resultados e produz uma visão única do caso. Esse fan-out seguido de síntese reduz latência e aumenta cobertura informacional.

### Síntese final e consolidação de múltiplas fontes
A síntese final não apenas concatena respostas; ela reconcilia formatos e lacunas entre fontes heterogêneas. Se o PostgreSQL retorna dados financeiros completos e a logística informa que o ticket não contém fornecedor suficiente, a resposta final precisa expor o que foi confirmado e o que ainda está ausente. No Resolution Center, isso produz uma resposta mais honesta e operacionalmente útil. O grafo passa a funcionar como cérebro central que organiza coleta, memória, roteamento e consolidação.

## Transcrição

**[00:01]** Pessoal, nós já construímos agentes autônomos e orquestrações simples. Mas quando o projeto cresce e chega na vida real, a inteligência bruta da LLM não basta. Precisamos de processos, de fluxos determinísticos, de loops controlados. E é exatamente aqui que brilha o Lang Graphs. Ele é o maestro que transforma agentes soltos numa orquestra. E hoje nós vamos construir os blocos fundamentais do nosso Resolution Center de e-commerce. Bem... Vou prestar atenção aqui, pessoal, nesse primeiro aqui, que é o mínimo. Aqui temos o MVP do nosso suporte. É a base absoluta do LangGraph, dividida em cinco pilares estruturais. O primeiro é o State. Notem que usamos um simples TypeDict, um dicionário mesmo.

**[00:49]** Ele é o coração do ticket de atendimento. Pense no State como uma folha de papel que vai sendo passada de mão em mão entre os nós. Se não está no State, não existe no grafo. O segundo pilar são os nós. Vamos ver que a função é node atendente e node analista. Então, a gente tem o node atendente e o node analista. Um node nada mais é do que uma função Python que recebe o ticket, faz o trabalho, extrai a impressão ou rascunha a resposta, por exemplo, e atualiza aquela folha de papel. Então, sempre isso, ó. Recebe o State, tá? Agora, vamos ver como é que a gente compila, né? Esse workflow, tá?

**[01:36]** E como que a gente conecta as coisas. Então, olha só. Com o terceiro pilar, os edges, que são as arestas, né? A gente vai criando o nosso gráfico, tá? Então, olha só. É declarativo, explícito e claro. Então, ao final, nós chamamos o Workflow Compiler, que é o nosso quarto pilar, que pega essa receita e transforma em uma aplicação rodável, executável. E, por fim, o Invoke. O Invoke, pessoal, ele... Vou achar aqui. O Invoke, pessoal, nada mais é...

**[02:23]** do que a gente entrar com uma, obviamente, com crompt, tá? E executar, beleza? Então, vamos ver isso no Streamlit, pessoal, acontecendo, ó. Vamos ver. Então, vamos pra demo 1, ó. Comprei o celular ontem e agora o status não mudou. O que que houve? Vamos ver. É um fluxo linear. Atendente e analista. O atendente extrai a intenção do ticket e o analista rascunha a resposta. Olha só. Ele extraiu a intenção e gerou uma resposta conversacional educada. Está aqui embaixo. Mas repare no detalhe. A gente pediu o número do pedido. Se você for olhar, olha só.

**[03:12]** Deu uma olhada no pedido para confirmar o status. Quer que eu dê uma olhada no seu pedido? Óbvio. Só preciso do número. Ou seja, a gente já não sabe quem é o cliente logado. A gente não tem o banco de dados da loja. É por isso que o agente isolado, apenas o LLM, não serve para a produção. Ele precisa estar conectado aos sistemas corporativos. E é exatamente esse problema que vamos resolver na nossa demo final hoje. Agora, vamos para a segunda. Então, vamos lá. Mas a verdade dura é que no e-commerce o mundo não é uma linha reta. E se precisarmos direcionar o cliente para o setor de retenção ou vendas, por exemplo. Então, vamos ver aqui o node de triagem.

**[04:03]** Aqui tem o node de triagem. Agora, pessoal, isso aqui é uma evolução. Vamos ver o node de triagem. Ele avalia se o ticket roteia para o time correto. Então, vamos ver aqui. Vejo que é para lá e vamos ver aqui ó, eu adicionei também uma conditional adicional, é de condicional, é que ele só vai ser chamado para triagem, tá? Se tiver uma reclamação, né? Se for uma reclamação para o tipo de reclamação, se for comercial, esse por então, simples, quanto isso. Então aqui a gente tem o seguinte: ó, tem um novo triagem, tem uma nova reclamação, tem um novo comercial e tem um novo técnico, tá? E tem o router. O router, ele lê a categoria do estado e devolve o nome do próximo nó, tá bom? Então, a gente passa qual nó, resumindo o seguinte: a gente está passando aqui qual nó toma a decisão, né? Que é o triângulo. O link do grafo, ele pausa o fluxo, olha para o valor que é o triângulo, cuspiu e dinamicamente ativa o setor correto. Sem if, else, espaguete, tá? Tudo no contrato do grafo.

**[05:06]** Então, vamos ver aqui, ó, no Streamlit. Nó de triagem, categoria e reclamação. Enviou para o nó de reclamação. E aí, resposta. Como vocês podem ver, o LLM triou corretamente para o setor comercial e ativou o agente especializado de vendas. Vamos ver. Na verdade, é o seguinte. Nesse caso, ainda é reclamação.

**[05:56]** Agora, eu vou mudar o prompt, pessoal. Eu errei aqui, eu usei o mesmo, o default, esqueci de colar. Então, vamos ver aqui, ó. Então, vamos ver. Ó, vocês parcelam 12 vezes no cartão de crédito, a gente vai pelo caminho diferente, tá? Ó, nó comercial. Então, olha que interessante, pessoal. No outro, reclamação foi certinho, tá? Agora, a parcela é o seguinte. Como vocês podem ver, o LLM criou corretamente o setor comercial e ativou o agente especializado de vendas. Escalabilidade pura. Sensacional. Então, vamos lá.

**[06:46]** Agora, como seria um atendimento contínuo? Então, até aqui, cada vez que rodávamos o grafo, ele começava do zero, com amnésia. Mas no canal de atendimento ao cliente, precisamos de memória de contexto contínuo. Então, seria esse caso aqui, que é a demo 3. Então, olha só. Olha o que a gente demonstra, ó. Agora tem o thread ID, tá? Que é o nome do cliente. O LLM lembra o número do pedido dele, tá? Aí, quando é um outro cliente, ele, obviamente, começa do zero, tá? Mas se você voltar para o anterior, ele vai fazer tudo certinho. Então, aqui é o seguinte, olha, pessoal. Vamos ver aqui, ó. SQL Lightsaver, tá? Vamos ver aqui, ó. Olha só. O link graph, ele resolve a memória com o checkpoint.

**[07:53]** O que isso faz? Ele tira um snapshot, uma foto do estado do grafo, e a cada passo se grava no banco usando o SQL Saver, tá bom? É isso que ele faz. Checkpoint e ele salva lá, beleza? Então, olha só. Para recuperar o histórico do cliente, nós simplesmente passamos o thread ID dele na configuração, tá bom? É esse cara aqui, o thread ID. Eu adiciono o thread ID na configuração, beleza? Aí eu invoco a mensagem, que é o pedido, e a gente vê o próximo estado histórico. Agora, vamos dar uma olhada no Streamlit, como é que isso aqui funciona? Vamos ver. Cliente João.

**[08:43]** Vamos colocar aqui. Você comprou TV conosco, que produto excelente. Posso ajudar? Agora nós vamos colocar. Pode confirmar o produto que eu levei? Sim, você levou a TV 4K conosco, é isso mesmo? Olha só, reparem, eu não passei o produto na segunda mensagem, mas o assistente recuperou o estado inteiro do SQL Lite com base no cliente João, tá bom?

**[09:30]** Então, o atendente agora tem continuidade, ou seja, isso aqui não é um chat, tá, pessoal? Então, se ele fez transformar no chat, ele falou, eu comprei a TV, aí terminou esse fluxo, ele reseta. Aí, quando ele voltou, pode confirmar o produto que eu levei? Como eu não mudei o ID do cliente, obviamente ele mantém, tá? Agora vamos colocar aqui, ó. Vamos mudar o ID do cliente, tá? De cliente agora é Maria, beleza? Oi, sou Maria. Agora eu vou mudar para o João.

**[10:29]** E a gente vai ver que ele vai falar... Ah, já viu? Voltou para o João e ele resgatou da memória, tá? E não é porque está salvo que não, tá, gente? Ele realmente usou o SQL Lite. A gente salvou isso no banco de dados, tá? Beleza? Então, o seguinte, nós temos o que faz a triagem, o especialista é a memória. Falta apenas uma coisa, buscar dados do mundo real. E se o nosso analista precisar investigar no stop? Então, aí que entra o... Perdão, pessoal. Aí que entra... Agora nós vamos fazer o link graph, acionar um agente externo via A2A. Então, olha só. Preste atenção na mudança do paradigma. O nosso Node Investigator remoto... tá achando aqui para vocês o Node Investigator remoto, tá? Ele não chama o LLM local na mesma máquina, beleza? Tá? É ele dispara uma requisição HTTP via protocolo HTTP/2 para o investigador remoto, muito legal, né? Então, seja, tá aqui ó.

**[11:37]** Chamar 8way tá, ele vem aqui que que Eu chamar 8way faz, olha só, ele cria Uma chamada HTTP e envia para o agente, Tá? Então, ou seja, a gente não tá aqui fazendo o código no Python aqui agora. Então, vamos ver isso acontecendo? Olha que legal. O nó investigador, aí O nó executado, que é o analista, ó. Um, dois, três, então a gente tem... Então, Ou seja, é... Pessoal, no final, Olha só. Isso significa que o Link Graph virou o orquestrador macro da empresa.

**[12:27]** E fizemos isso de forma totalmente distribuída. Ele está se comunicando com agentes reais em tempo real, sem simulação. Reparem no tom incrível dessa resposta. O agente logístico remoto nos devolveu um dado frio de sistema. Mas o LLMLocal, o analista, traduziu isso com empatia e fluidez. Sem informações do fornecedor. É do produto logístico, Prazo estimado, padrão para entrega, cinco dias úteis, Tá vendo? Então, aí o analista, ele gerou uma resposta bacana para o cliente, tá? Ou seja, A nossa orquestração mesclou a governança do State Graph Com a força técnica do H-Way. Ou seja, a fundação, ela está pronta, tá? Agora a gente vai fazer um sisteminha Completo, tá, galera? E aí vocês vão ver que massa, tá? Então, olha só.

**[13:20]** Tudo o que vimos até aqui foi legal. Mas lembra que no módulo 3 nós criamos um servidor E um ICP de banco de dados PostgreSQL? E no módulo 5 e 6 nós criamos um agente remote H2A para cuidar da logística? Então, a gente vai conectar isso tudo agora, galera. Então, olha só. Vamos Ver aqui. Add. Olha só. O Planner extrai o Add e então chamamos aqui no adicionar Adds, que é o Add. Então, ele adiciona aqui, Start Planner, Planner, Planner. E aí, É o seguinte. Quando ambos finalizarem, o sintetizador junta tudo. Aí, junta o MCP financeiro, que vem da logística, Para o sintetizador. E depois, o sintetizador termina.

**[14:08]** Então, ou seja, agora o Lang Graph é o cérebro central. O Planner extrai o ID do ticket. E é mais o que acontece aqui. Workflow .Edge, Planner, MCP financeiro. Nesse aqui. Planner, MCP financeiro, Planner, H2A, logística. Sim, pessoal, O Lang Graph está adicionando o servidor MCP PostgreSQL e o agente 8-Way paralelamente. E quando ambos retornam, o sintetizador junta tudo. Então, olha só. Vamos ver aqui. O nó MCP Financeiro, pessoal, o que ele está fazendo? Ele está chamando o MCP Server. E, no caso, o logístico está chamando o 8-Way.

**[14:58]** Vamos agora ver o... o resultado disso, pessoal? Ficou muito legal. Tem o ID, o MCP financeiro foi lá, executou, o MCP de logística falou, Não consigo processar, só o ticket formado, não específico fornecedor. Aí, o sintetizador, olha só, PostgreSQL, cliente, Nome Maria, saldo, status entregue, motivo cancelamento, custo... E armazém físico, não consigo processar essa notificação. Ticket informado não especifica o fornecedor ou pedido identificado no contexto logístico disponível. Para obter status, nome do fornecedor ou nome do produto específico. Olha a interface. Na coluna da esquerda, dados financeiros puxados diretamente do nosso PushGreen.

**[15:50]** E na coluna da direita, dados físicos do armazém puxados via protocolo E2A. E embaixo, a resposta rígida da DLLM cruzando tudo isso, tá? Então, pessoal, a gente consegue, de alguma forma, extrair toda a complexidade, tá? É, é de um fluxo de término de um fluxo a gente tá conectando agora, nós conectamos todos os pontos do que a gente desenvolveu até aqui, tá? Agora, é o que a gente então seja então, foi um building box, tá? Ou seja, dominamos os cinco pilares do link gráfico, coroamos com efeito a alta união do MCP e da Link Green, tá bom? Isso aí, pessoal.

---

← [LangGraph part 1](../m07-arquiteturas-multi-agente/fc16-m07-a02-langgraph-part-1.md) · [Observabilidade (OTel)](../m07-arquiteturas-multi-agente/fc16-m07-a04-observabilidade-otel.md) →
