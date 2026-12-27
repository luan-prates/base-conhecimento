---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Desenvolvimento MCP"
aula: 5
titulo: "Python SDK (FastMCP) parte III"
duracao: "03:14"
status: transcrita
conteudo_id: 18602
video_id: "96a831f0-e7c1-418d-a081-744ba71de81e"
temas: []
---

# Python SDK (FastMCP) parte III

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Desenvolvimento MCP](fc16-m04-desenvolvimento-mcp.md)

← [Python SDK (FastMCP) parte II](../m04-desenvolvimento-mcp/fc16-m04-a04-python-sdk-fastmcp-parte-ii.md) · [Erros, Logs e Progress](../m04-desenvolvimento-mcp/fc16-m04-a06-erros-logs-e-progress.md) →

## Resumo da plataforma

### Estado do pedido como fonte de verdade
O fluxo começa pela leitura do pedido via resource, porque é esse estado persistido que determina o que o agente pode concluir e quais ações ainda fazem sentido. Retomando o cenário de pedidos, a decisão não nasce de texto livre do usuário, mas dos dados estruturados do pedido: status, previsão de entrega, CEP e histórico operacional. Isso evita respostas especulativas e reduz o risco de o agente agir com base em contexto incompleto ou desatualizado.

### Resource como leitura inicial do fluxo
O resource funciona aqui como ponto de entrada operacional do agente: ele lê o pedido 8, identifica que há atraso e extrai o CEP para aprofundar a análise. A leitura inicial organiza o restante da execução, porque os próximos passos deixam de ser genéricos e passam a ser condicionados pelo conteúdo retornado. Em vez de chamar capacidades aleatórias, o agente encadeia consultas a partir do estado observado.

### Enriquecimento de contexto com consulta externa de CEP
A consulta externa de CEP adiciona contexto que não estava originalmente no pedido exposto ao agente, como rua e dados de localização. Esse enriquecimento existe porque certas decisões e comunicações exigem mais do que o estado interno do sistema; elas dependem de informação complementar obtida fora do banco principal. O ponto importante não é apenas “consultar uma API”, mas transformar um identificador já presente no pedido em contexto útil para análise e resposta.

### Decisão baseada em dados estruturados
A elegibilidade para frete prioritário não é inferida por linguagem natural; ela é concluída a partir de campos verificáveis, como atraso e estado atual do pedido. Quando o agente lê datas, compara previsão com data corrente e combina isso com o status operacional, a decisão se torna auditável e reproduzível. Esse padrão é essencial em fluxos de negócio, porque permite justificar por que uma ação foi sugerida, executada ou bloqueada.

### Confirmação de ação anterior já executada
Verificar se o frete prioritário já estava ativo impede ação duplicada e mantém o servidor idempotente do ponto de vista operacional do agente. No exemplo, o pedido qualifica para frete prioritário, mas a resposta informa que o upgrade já havia sido realizado em operação anterior. Essa checagem transforma o estado do pedido em mecanismo de proteção contra redundância, evitando repetir efeitos colaterais desnecessários.

### Composição entre tool, resource e prompt
Lembra das primitivas já estabelecidas? Aqui elas cooperam em sequência: o resource lê o pedido, a consulta externa enriquece o contexto e o prompt governa a forma da comunicação final. O valor arquitetural dessa composição está em separar aquisição de dados, decisão operacional e linguagem de saída, sem misturar tudo em uma única capability opaca.

### Governança de linguagem na comunicação final
A comunicação ao cliente não é gerada apenas com base em fatos; ela também precisa obedecer a diretrizes de tom, estrutura e identidade da empresa. Por isso, o agente usa um template parametrizado para redigir o e-mail do pedido 2, preenchendo nome, situação do pedido e elementos institucionais como assinatura e oferta. Governança de linguagem significa limitar a variabilidade do texto final para preservar consistência de atendimento, mesmo quando a redação é automatizada.

### Agente orquestrando capacidades do servidor MCP
O agente atua como coordenador do fluxo, não como fonte primária da verdade do negócio. Ele consulta o resource correto, decide quando chamar a API externa, verifica o estado atual e só então produz a comunicação adequada. LangChain entra como camada de orquestração dessa sequência, conectando capacidades MCP sem deslocar regras de negócio para fora do servidor.

### Passo a passo do fluxo executado
No pedido 8, a execução segue uma cadeia clara: ler o pedido, detectar atraso, extrair o CEP, consultar a API externa, obter a rua, verificar elegibilidade para frete prioritário e confirmar se a ação já havia sido aplicada. O resultado não é apenas uma resposta textual; é uma síntese de estado, contexto enriquecido e decisão operacional. No pedido 2, o fluxo muda de objetivo: o agente lê o estado atualizado e usa o prompt de comunicação para gerar um e-mail amigável informando o reembolso com linguagem alinhada à política da empresa.

## Transcrição

**[00:00]** Bom, pessoal, descobri. Tinha um probleminha aqui no nosso banco de dados. Mas problema resolvido. Vamos agora voltar ao ponto que a gente estava. Vamos lá. Na verdade, agora eu quero conversar. Eu quero fazer esse pedido aqui. Gera um e-mail para o cliente do pedido 2. Desculpa. Não, eu não quero esse aqui agora, não. Eu quero o seguinte. Desculpa. A gente precisa ver o do CEP sendo executado. Então, aqui é aquele, consulta o status do pedido 8, se ele estiver atrasado, verifica o CEP dele, me diga a rua e se ele qualifica para um FET prioritário. Então, vamos lá.

**[00:50]** Olha o que ele fez aqui. Ele executou o recurso com o pedido 8, tá bom? Depois, ele fez a consulta do CEP, passando o CEP, coisa que a gente não tinha antes, processou aqui, deu ok, perfeito. Aqui estão as informações solicitadas para o pedido 8, a análise que eu pego do pedido: status de atraso, data de previsão de entrega 1 do 6, data atual 2 do 6, status atrasado. Informações de localização do CEP. Aqui tem as informações, tudo bonitinho. Resultado final, pedido 8 qualifica para FET prioritário e já foi upgradeado com sucesso na operação anterior. Então, aqui é o resumo dessa informação. Então, de novo, gente, a gente leu o recurso do pedido, identificou o CEP, chamou a PI externa de CEP para pegar o endereço e confirmou que o frete prioritário já estava ativo.

**[01:42]** Agora eu vou pedir para ele gerar uma comunicação formal personalizada baseada no status desse pedido, tá? Então, vamos aqui. Já o e-mail para o cliente do pedido 2, contou a amigável explicando que ele foi reembolsado. Vamos lá, e-mail para o cliente 2. Para Ana. Seu reembolso foi processado com sucesso. Ana Silva, esperamos que esteja bem. Estamos entrando em contato para informar. Ou seja, ele usou aquela template do pedido 2, pegou as informações do pedido 2, inseriu aqui. Então, o que mudou?

**[02:28]** Saímos... Aliás, sabemos que isso pode ser frustrante. Ou seja, de novo, ele usou a template. Acho que é importante, ele usou aquela template lá de geração de e-mails, até falou aqui, suporte, loja, arroba, até o DDD 31, parará, equipe de atendimento ao cliente, sua loja de e-commerce, aproveite um desconto especial de 15%. Pessoal, o agente buscou o status atualizado do pedido via recurso e redigiu a mensagem de pós-atendimento perfeitamente alinhada com as diretrizes da empresa, tá, pessoal? Basicamente... os nossos prompts lá. Essa flexibilidade prova o poder de ter o Langchain orquestrando o servidor MCP completo, tools, sources e prompts. Com isso, nós finalizamos o nosso laboratório e nos vemos no próximo módulo. Fechado? Valeu!

---

← [Python SDK (FastMCP) parte II](../m04-desenvolvimento-mcp/fc16-m04-a04-python-sdk-fastmcp-parte-ii.md) · [Erros, Logs e Progress](../m04-desenvolvimento-mcp/fc16-m04-a06-erros-logs-e-progress.md) →
