---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 7
titulo: "LAB: Explorando Agent Cards 3"
duracao: "03:03"
status: transcrita
conteudo_id: 18619
video_id: "7b76f332-8324-4f84-8cbe-130f8b9aedd0"
temas: []
---

# LAB: Explorando Agent Cards 3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [LAB: Explorando Agent Cards 2](../m06-google-a2a/fc16-m06-a06-lab-explorando-agent-cards-2.md) · [Recap & Domínios (M5)](../m06-google-a2a/fc16-m06-a08-recap-dominios-m5.md) →

## Resumo da plataforma

### Descoberta como pré-condição do roteamento
Retomando o cenário de descoberta automática já validado, o orquestrador só consegue coordenar agentes porque primeiro enxerga quem está disponível e quais skills cada um publicou. Aqui, o ponto novo não é a descoberta em si, mas o uso operacional desse catálogo para decidir a execução. Quando o ambiente retorna dois especialistas — logística e estoque — o orquestrador passa a ter base concreta para decompor uma solicitação composta. Se uma skill não estiver publicada corretamente, a capacidade existe no servidor, mas continua invisível para o roteamento.

### Consulta composta e decomposição por domínio
Uma pergunta como “qual é o status do pedido 123 e o estoque do SKU-TEC01?” mistura duas intenções de negócio diferentes no mesmo prompt. O orquestrador precisa separar a parte ligada ao pedido da parte ligada ao SKU e mapear cada trecho para o agente especializado correspondente. Essa decomposição evita enviar contexto irrelevante para um único agente e preserva a responsabilidade de cada serviço. O resultado é uma coordenação horizontal: cada agente resolve apenas o que seu contrato indica que sabe fazer.

### Agente de estoque como especialista acionável
O agente de estoque entra no fluxo como um especialista de domínio, não como um detalhe secundário do exemplo. Sua função é responder consultas de disponibilidade a partir da skill de verificação de estoque descoberta no Agent Card. Isso importa porque o orquestrador não decide com base em nomes arbitrários de serviço, mas na capacidade publicada e consumível. Quando a consulta contém um SKU, esse sinal semântico é suficiente para justificar o encaminhamento ao agente de estoque.

### Observação do fluxo interno do orquestrador
Observar o fluxo por baixo do capô significa inspecionar a sequência real de decisões e chamadas que o orquestrador executa depois de receber o prompt. Primeiro ele reconhece que a solicitação é composta; depois emite uma resposta intermediária informando que vai consultar pedido e estoque; em seguida chama os agentes adequados e coleta as respostas individuais. Essa visibilidade é valiosa para debugging porque mostra se o erro está na descoberta, no roteamento ou na execução do especialista. Sem essa inspeção, uma resposta final incorreta parece um problema único, quando na verdade pode ser uma falha em qualquer etapa da coordenação.

### Respostas parciais e consolidação final
O agente logístico retorna o resultado de `rastrear-pedido`, enquanto o agente de estoque devolve a resposta de `verificar-estoque`. O orquestrador recebe essas saídas separadamente e produz uma resposta consolidada para o usuário, mantendo a interface simples mesmo com múltiplas chamadas internas. Essa consolidação é a camada que transforma composição distribuída em experiência unificada. O usuário faz uma pergunta só, mas o sistema executa um pequeno plano multiagente para respondê-la.

### Streamlit como interface e LangGraph como camada de coordenação
O Streamlit funciona aqui como a superfície de interação: ele recebe o texto do usuário e exibe a resposta final. A lógica de decidir “o que pedir” e “para quem pedir” fica no orquestrador implementado com LangGraph, que usa o conhecimento obtido dos Agent Cards para montar o fluxo. Essa separação é importante porque a interface não precisa conhecer detalhes de cada agente. O acoplamento principal fica concentrado na camada de coordenação, que conversa com especialistas via A2A.

### A2A puro versus coordenação assistida
As engrenagens manuais do A2A puro continuam existindo e são o fundamento da interoperabilidade entre agentes. O ganho da coordenação assistida com o padrão ReAct e LangGraph está em absorver a complexidade de seleção, decomposição e agregação sem esconder o contrato subjacente. Em vez de o desenvolvedor orquestrar cada passo manualmente, a camada inteligente usa as skills descobertas para planejar as chamadas. Isso reduz atrito operacional, mas continua dependente de Agent Cards corretos e especialistas bem definidos.

## Transcrição

**[00:00]** Pessoal, estava com um probleminha aqui de dados dos agentes que estavam quebrando a aplicação, mas agora deu tudo certo, tá? Deixa eu mostrar aqui para vocês uma coisa. Vou pedir para descobrir que agentes que têm na rede, tá? Ah, eu vou apagar aqui, pessoal, porque isso aqui foi eu testando. Deixa eu abrir de novo aqui, tá? Vamos lá. Vamos pedir para o orquestrador aqui, tá? Que é o multiagente do LinkGraph, descobrir que outros agentes ele tem na rede, tá? Aí ele descobriu, pessoal, o sistema descobriu agentes e os skills.

**[00:47]** Então ele descobriu dois agentes, tá? O agente logístico, o agente estoque, obviamente, é o que a gente esperava, né? E só para mostrar, pessoal, que no agente de... No agente de logística, né? A gente tinha implementado o rastrear pedido, tá aqui tudo certinho, ó. Beleza? Tá? Então, ótimo. Então, beleza. Então, vamos lá. Agora, vamos colocar aqui, ó. Vamos colocar aqui, ó. Qual o status do pedido 123 e o estoque do SKU -TEC01, né? Ele deveria chamar os dois agentes, né? O rastrear pedido e o verificar estoque. Beleza? Vamos ver, ó.

**[01:33]** Ele falou, ó, o status do pedido 123 é esse e o estoque é esse aqui. Então, agora vamos ver o que está acontecendo por debaixo dos panos aqui, por debaixo do capô, pessoal. Olha só. O agente executou o ato. O agente respondeu via2way. Vou consultar o status do pedido e a disponibilidade do estoque para você. Então, vem aqui. O agente logístico executou rastrear pedido e respondeu via2way. Pedido 2, 3, status entregue, data de entrega, tal hora. E o agente estoque executou verificar estoque e respondeu via2way. Mesma coisa. Ou seja, então olha que interessante, nesse caso aqui, o Streamlit, ele é o chat, na verdade, ela é a interface através do qual o orquestrador do LinkGraph, ele recebe esse prompt do usuário, e ele, por saber que existem dois agentes, um especialista em estoque e outro especialista em logística, ele sabe exatamente o que pedir para quem.

**[02:35]** Beleza, pessoal. Então, hoje a gente descobriu a comunicação multiagente. Vimos uma comunicação multiagente usando o E2A. Vimos como as engrenagens manuais rodando soltas no protocolo E2A puro. E, na sequência, comprovamos como inteligência artificial poderosa engole essa complexidade para a gente usando o padrão React com o LegGraph. Beleza, pessoal. Até a próxima.

---

← [LAB: Explorando Agent Cards 2](../m06-google-a2a/fc16-m06-a06-lab-explorando-agent-cards-2.md) · [Recap & Domínios (M5)](../m06-google-a2a/fc16-m06-a08-recap-dominios-m5.md) →
