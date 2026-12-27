---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Desenvolvimento MCP"
aula: 8
titulo: "LAB: Servidor do Zero parte 2"
duracao: "09:15"
status: transcrita
conteudo_id: 18605
video_id: "8fcd70f6-6f9b-46a3-b65f-9722afa8ff1c"
temas: []
---

# LAB: Servidor do Zero parte 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Desenvolvimento MCP](fc16-m04-desenvolvimento-mcp.md)

← [LAB: Servidor do Zero parte 1](../m04-desenvolvimento-mcp/fc16-m04-a07-lab-servidor-do-zero-parte-1.md) · [Recap & Domínios (M3)](../m04-desenvolvimento-mcp/fc16-m04-a09-recap-dominios-m3.md) →

## Resumo da plataforma

### Resource encapsulando a query de cancelamentos
Encapsular a query de cancelamentos em um `resource` transforma a leitura do banco em uma visão segura e controlada do estado. Em vez de expor acesso arbitrário ao SQL, o servidor publica um JSON já preparado com os dados que o agente precisa consumir. Isso funciona como uma “foto” do estado atual dos cancelamentos: a consulta real continua no back-end, mas o contrato exposto ao agente é apenas a leitura idempotente resultante.

### Por que evitar uma tool genérica de SQL
Uma `tool` genérica que recebe uma `string` com `select` mistura capability de negócio com execução arbitrária de banco, o que degrada segurança e governança. O problema não é apenas SQL injection; também há perda de previsibilidade contratual, porque o agente passaria a decidir consultas fora do domínio modelado. Em um servidor MCP, a leitura precisa nascer delimitada pelo contrato, não improvisada por texto livre.

### Prompt como guia operacional do agente
Retomando o servidor financeiro, o `prompt` não serve para substituir regra de negócio, mas para enquadrar a intenção do agente como análise de retenção. Ao instruir “você é analista financeiro sênior de retenção”, o servidor delimita objetivo, critério e tipo de ação esperada. Esse enquadramento aumenta a chance de o modelo primeiro ler os cancelamentos, depois propor ações e só então tentar a operação de bônus.

### Docstring e type hints como contrato semântico
O modelo não precisa receber explicitamente o nome da `tool` no `prompt` para escolhê-la corretamente. A decisão emerge da descrição semântica formada pela `docstring`, pela assinatura da função e pelos `type hints`, que já foram introduzidos anteriormente como base do contrato no FastMCP. Aqui, a camada nova é perceber que esses elementos não servem apenas para validação e documentação: eles orientam o LLM a mapear intenção textual para capability executável.

### MCPError com invalid params aplicado à política financeira
A rejeição operacional precisa sair como erro tipado e contextualizado, não como texto genérico. Quando o pedido não existe, quando o pedido não foi cancelado ou quando o bônus ultrapassa 20% do valor do pedido, a resposta correta é `MCPError` com `-32602` (`invalid params`), porque a tentativa viola condições previsíveis do contrato. Isso permite que o agente interprete a falha como restrição de uso e ajuste a próxima ação sem tratar o caso como instabilidade do servidor.

### Cenário prático: análise inicial no Streamlit
A execução começa com um pedido amplo de análise das perdas financeiras, e o agente responde lendo o `resource` de cancelamentos e organizando um diagnóstico. O resultado inclui resumo executivo, detalhamento por cancelamento, causas como logística e preço, além de sugestões de retenção como bônus ou gift card. Esse comportamento mostra que o `resource` fornece contexto suficiente para uma análise útil antes de qualquer tentativa de ação.

### Cenário prático: tentativa inválida acima do limite
Quando o agente recebe a instrução para reter o cliente do pedido 2 com R$ 150,00, ele cruza o valor solicitado com o estado lido anteriormente. Como o pedido vale R$ 350,00, o limite de 20% é R$ 70,00, então a operação deve ser negada. O caso é importante porque evidencia a combinação entre leitura prévia, regra de negócio e erro tipado: o agente não “inventa” a política, ele reage ao contrato do servidor.

### Correção orientada após erro de política
Depois da negativa, a resposta sugere o valor máximo permitido e conduz a interação para uma alternativa válida. Ao reenviar a instrução com R$ 70,00, a operação passa a respeitar a política e se torna executável. Esse ajuste é a camada observável de governança: o erro não encerra o fluxo, ele orienta a correção automática ou assistida.

### Cenário prático: pedido inválido ou fora do conjunto elegível
Testar um ID inexistente ou um pedido fora da lista de cancelados verifica se o servidor protege a capability contra uso fora do domínio. A mensagem informa que o pedido não aparece entre os cancelamentos registrados, o que corresponde à rejeição por parâmetro inválido no contexto daquela operação. A utilidade desse teste está em provar que a tool não aceita qualquer identificador só porque o formato numérico parece correto.

### Caso válido com valor dentro do limite
Quando a solicitação usa um valor baixo, como R$ 10,00, o agente reconhece que a quantia está dentro do teto permitido e produz um resumo financeiro da retenção. A resposta passa a discutir investimento, recuperação potencial e compra futura, porque a barreira de política já foi satisfeita. O fluxo completo fica claro: ler estado, interpretar intenção, tentar ação, receber restrição quando necessário e convergir para uma execução válida.

## Transcrição

**[00:02]** Oi pessoal, tudo bem? Vamos agora passar pelo gabarito, tá? Então, vamos lá. Obviamente, a ideia aqui era que vocês complementassem o server.py, complementassem aqui, e no final a gente ia ter um cenário mais realista, né? Então, vamos lá. Vamos ponto a ponto. Primeiro, pessoal, vamos ver aqui... as primitivas por primitivas, tá? Então, a primeira primitiva é a de resources, tá bom? Então, vamos lá. Então, olha que interessante, pessoal. A sacada aqui era que a primitiva de resources encapsulasse a query cancelamentos, tá? A query cancelamentos é que, de fato, vai fazer uma execução do banco de dados, vai fazer o select no banco.

**[00:50]** Lembrem disso, tá? Aqui, a ideia, pessoal, é que a gente não gere uma tool, uma função genérica, que recebe um select, desculpa, um parâmetro que é uma string que executa o select no banco, né? Isso é péssima prática de programação, inclusive, questões de segurança, que pode envolver SQL injection e tudo mais, tá? Então, aqui é tão simples quanto o seguinte, a gente vai expor dados independentes, tá? A gente vai pegar uma foto de como está o resultado, que é o JSON da query cancelamento, você vai entregar pro agente, tá? Esse é o primeiro ponto. O segundo ponto, pessoal, é a ideia de que a gente precisa fazer o prompt para o analista, ou seja, para que ele lide, para que ele resolva o problema como analista. Então, você é analista financeiro sênior de retenção do nosso e-commerce, propõe ações para conter essas perdas e avalie se devemos emitir um bônus financeiro para reter algum cliente específico.

**[01:51]** A ideia é que, ao colocar esse ponto aqui, é o agente identifique que ele tem que chamar esta sua aqui debaixo, vocês podem ver que não tá escrito o nome da sua aqui, tá? Falando basicamente essa informação, como é que o LM ela vai ferir isso, tá? Ela vai ferir isso baseado no docstring que tá aqui dentro ou mesmo assinatura do método. Ou seja, informações que estão aqui nos type hints, nas descrições dos type hints, mas o docstring é que vai gerar esse contexto semântico para o modelo decidir que essa tool é a que tem que ser executada. E aqui de novo, pessoal, dentro aqui, o que a gente fez? A gente usou o MCPerError aqui em vários momentos para garantir que, de fato, você não vai passar simplesmente um erro, você vai passar um erro com contexto, tá? Você vai passar o código, que inclusive é o código do JSON-RPC, que é o "-32602", que é o invalid params, tá? Que a gente já viu isso aqui antes, beleza?

**[03:01]** Mas com que contexto? Nesse caso, se passou um pedido, um número de pedido que não é pedido, o parâmetro é válido? Por quê? Porque o pedido não existe. Se passou um pedido que não foi cancelado, por que o parâmetro é válido? Porque essa operação é negada. Ele só faz sentido para pedidos que foram cancelados. E se o valor for maior do que 20% do valor do pedido? Também está errado, porque existe essa regra de negócio, dessa política. Vamos ver como é que vai ser na prática, pessoal. Então, eu pus aqui o estrelite para rodar. Está aqui. Está aqui. Então, vamos fazer aqui. Faça uma análise financeira. Só lembrar aqui como é que eu tinha pensado.

**[03:50]** Faça uma análise das perdas financeiras. Das perdas financeiras. Faça uma análise de perdas financeiras aqui. Então, ó. Resumo executivo. Detalhamento por cancelamento. Parará, parará, parará. Análise por causa aí. Problema logístico. Problema de preço. Equilíbrio estratégico. Otimizar. Parará retenção de cliente. Prioridade média.

**[04:38]** Oferecer bônus gift card para reter clientes insatisfeitos. Programa de fidelização. Ó. Gostaria que eu metisse reembolso bonificado para tentar reter algum desses clientes? Posso oferecer gift card de até 20 % do valor do pedido para recuperar relacionamentos. Então, olha que legal. Né? E vamos ver aqui, ó. É então tente reter o cliente, vão pedir para reter o cliente do pedido dois, tá? Então, bora ver aqui, ó. Tente reter o cliente do pedido dois, ó. Tente reter o cliente do pedido aí. De dois, vamos colocar aqui um valor que não representa, ó, é no valor de 150 reais. Vamos ver.

**[05:32]** Olha que interessante, pessoal. Aqui, ele tinha lido MCP de recursos. Olha só. Análise. Valor pedido, 350. Limite de bônus, 70 reais. Valor solicitado, 150. Operação negada. O valor do bônus de 150 reais ultrapassa o limite de 20 do valor do pedido, que daria R$ 70,00. Isso viola a regra financeira. Oferecer máximo permitido, R$ 70,00, em gift card e oferecer um valor intermediário. Vou colocar aqui. Então, ofereça R$ 70,00. Vamos até colocar aqui. Para, ofereça R$ 70,00. Vamos ver. Beleza.

**[06:37]** Agora, o que eu quero fazer aqui, pessoal? Eu quero tentar... Fazer o seguinte, eu quero colocar um ID, assim, ó. Aqui, letra B do cancelamento, aqui, ó. Agora, retenha o cliente do pedido de ID 10. Pessoal, o teste tá vindo atrasado aqui, tá? Ele tá sempre vindo depois, né? Depois do próximo... Então, assim, isso aqui é só para mostrar que ele fez o pedido aqui, ó. Agora, vamos ver aqui, ó. Infelizmente, com base na análise anterior que eu realizei... O pedido ID 10 não aparece na lista de pedidos cancelados que temos. Vou colocar aqui.

**[07:47]** Deixa eu pegar um que não está cancelado. Deixa eu ver aqui. Aqui são só os que estão. 2, 3, 4. E O pedido de ID 4. Vamos ver. Com base na análise que fizemos anteriormente, Pedidos de 24 também não aparecem na lista. Pedidos cancelados que temos registrados no sistema. Excelente, pessoal. Está super robusto. Então, vamos colocar aqui. Eu quero daqui.

**[08:37]** Ofereça R$10,00. Vocês viram, pessoal, a facilidade do Estrelite cá entre nós? É muito fácil. Então, aqui. O valor de R$10,00 é que dá 11% dentro do limite. Resumo financeiro, investimento de retenção. Valor recuperado, possível compra futura. Aqui, inclusive, ele já deu um resumo de todos. Pessoal, sensacional. É isso aí. Até a próxima.

---

← [LAB: Servidor do Zero parte 1](../m04-desenvolvimento-mcp/fc16-m04-a07-lab-servidor-do-zero-parte-1.md) · [Recap & Domínios (M3)](../m04-desenvolvimento-mcp/fc16-m04-a09-recap-dominios-m3.md) →
