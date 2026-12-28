---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Arquiteturas Multi-Agente"
aula: 6
titulo: "Ecossistema Final part 2"
duracao: "08:29"
status: transcrita
conteudo_id: 18934
video_id: "e1cc928c-31e6-42d9-8172-a9f9d850a389"
temas: []
---

# Ecossistema Final part 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Arquiteturas Multi-Agente](fc16-m07-arquiteturas-multi-agente.md)

← [Ecossistema Final part 1](../m07-arquiteturas-multi-agente/fc16-m07-a05-ecossistema-final-part-1.md) · [Recap & Domínios](../m07-arquiteturas-multi-agente/fc16-m07-a07-recap-dominios.md) →

## Resumo da plataforma

### Tool financeira no investigador
Retomando o Resolution Center já montado anteriormente, a camada nova começa na implementação concreta da tool `ler_pedido_financeiro`. Essa tool encapsula a leitura financeira do pedido: extrai o identificador a partir da entrada, consulta a fonte de dados e devolve um JSON estruturado para o restante do fluxo. O ponto importante não é apenas “buscar no banco”, mas transformar uma entrada textual em um contrato operacional confiável para o investigador. Sem essa etapa, o LLM continuaria genérico; com ela, passa a operar sobre dados reais do domínio.

### Extração do ID do pedido e retorno em JSON
Extrair o ID do pedido é a etapa que converte linguagem natural em chave de consulta. Se essa extração falha ou fica ambígua, todo o restante do fluxo perde confiabilidade, porque estoque, logística e síntese passam a trabalhar sobre um pedido errado ou inexistente. O retorno em JSON fecha esse contrato com um formato previsível, fácil de transportar entre nodes e simples de validar em testes. A alternativa seria retornar texto livre, mas isso aumentaria acoplamento semântico e dificultaria tanto a composição quanto a manutenção.

### Consulta ao banco mediada pela tool
A consulta ao banco aparece aqui como implementação da blindagem já estabelecida pelo MCP: o investigador não emite SQL arbitrário, ele chama uma capacidade controlada. No exemplo, a busca do pedido é mostrada de forma direta, inclusive com retorno de dados financeiros em estrutura serializável. Essa mediação importa porque o restante do ecossistema passa a depender de um payload estável, e não de detalhes internos da persistência. Quando a fonte mudar de dicionário para PostgreSQL, o contrato da tool pode permanecer o mesmo.

### Wiring assíncrono para estoque e logística
O orquestrador materializa as integrações remotas com funções assíncronas que disparam requisições HTTP para portas específicas. No fluxo mostrado, estoque e logística são chamados separadamente, cada um em seu endpoint, o que preserva autonomia de serviço e permite evolução independente. Esse wiring precisa ser explícito porque a topologia do grafo só vira comportamento real quando cada node sabe como acionar seu destino remoto. Uma alternativa seria serializar as chamadas em sequência, mas isso aumentaria a latência total sem necessidade.

### Fan-out como paralelismo executável
Lembra do fan-out já definido anteriormente; aqui ele deixa de ser padrão abstrato e vira duas arestas saindo do node investigador. Essa decisão topológica significa que, após a investigação inicial, o sistema abre duas linhas de execução concorrentes: uma para estoque e outra para logística. O ganho prático é desempenho, porque o tempo de resposta passa a depender do ramo mais lento, e não da soma dos dois. O desenho do grafo e o runtime ficam alinhados: duas saídas no grafo correspondem a duas chamadas remotas disparadas no mesmo estágio.

### Junção das respostas no critique
Depois do paralelismo, o sistema precisa reconciliar os resultados em um ponto único de consolidação. O `critique` recebe os payloads produzidos por estoque e logística, inspeciona o que cada agente devolveu e compõe a resposta final para o cliente. Essa junção não é mera concatenação; ela funciona como etapa de compilação semântica, transformando relatórios parciais em uma mensagem coerente. O valor dessa etapa aparece quando os agentes produzem saídas complementares e o usuário precisa de uma resposta única.

### Payloads entre agentes
Os payloads são os objetos que carregam contexto de trabalho entre investigador, agentes remotos e `critique`. O aspecto novo aqui não é o uso de JSON em si, mas a visibilidade de quais mensagens cada componente recebe e devolve durante a execução. Isso permite inspecionar contratos reais em vez de inferi-los pelo código, o que ajuda a depurar incompatibilidades de campo, ausência de dados e erros de integração. Em sistemas multiagente, payload mal definido costuma ser uma fonte mais comum de falha do que o transporte HTTP.

### Waterfall de traces no Phoenix
A visualização em waterfall mostra a ordem temporal e a sobreposição das operações distribuídas. Quando o LangGraph inicia a requisição pai e cada integração gera seus spans, o Phoenix passa a exibir a causalidade completa: chamada da tool, acesso ao MCP, requisição para logística e demais etapas do fluxo. Esse formato é especialmente útil para confirmar se o fan-out realmente ocorreu em paralelo ou se alguma integração ficou bloqueando a outra. Em troubleshooting, o waterfall transforma a topologia lógica do grafo em evidência observável de runtime.

### Telemetria das tools e chamadas remotas
A telemetria útil não registra apenas o início e o fim da requisição principal; ela precisa capturar também invocações de tools e chamadas entre serviços. No fluxo implementado, isso permite navegar por cada etapa e localizar onde o tempo foi gasto ou onde uma falha ocorreu. A consequência prática é operacional: o sistema deixa de ser uma caixa-preta e passa a oferecer rastreabilidade ponta a ponta. Em produção, essa visibilidade reduz o custo de diagnosticar erros intermitentes e gargalos distribuídos.

### Testes como documentação operacional para IA
Os testes cumprem um papel adicional em ecossistemas com IA: eles descrevem com precisão o que entra, o que deve sair e quais contratos precisam ser preservados. Texto e diagrama continuam úteis, mas testes executáveis delimitam comportamento esperado de forma verificável, inclusive para manutenção assistida por IA. Quando a suíte cobre tools, payloads e integrações do grafo, ela se torna a documentação mais confiável para evoluir o sistema sem quebrar o fluxo. Quanto melhor a IA consegue ler esses testes, maior a chance de ela propor mudanças compatíveis com o comportamento real do código.

## Transcrição

**[00:01]** Bem, chegamos ao último laboratório do nosso curso, tá? E ao longo dessa jornada, aprendemos a conectar LLMs a banco de dados com MCP e aprendemos a fazer agentes conversarem via protocolo A2A, né? Agora a gente vai unir isso tudo, tá? Bem, só para vocês terem uma ideia, né? Aqui é o nosso aplicativo, né? O nosso Streamlit, tá? Tem aqui a topologia do nosso lab, tá? Tem aqui a interface conversacional. Tem aqui o OpenTelemetry do Phoenix, tá? Bem, então vamos seguir aqui, ó. Então, vamos lá. Então, como vocês já deveriam ter resolvido os desafios laboratoriais, né? Então, vamos analisar o resultado final, tá?

**[00:54]** Deixa eu mostrar aqui o PostgreSQL, tá? Então, vamos lá. Então, é... Vamos procurar aqui o TUDU. TUDU 1. Boa. O TUDU 1 era implementar a declaração da TUR, ler pedido financeiro, tá bom? Então, aqui está o coração do investigador, tá? O objetivo era declarar a TUR, né? E logo abaixo, tá? Nós extraímos, que é no TUDU 2 e 3, tá? E 4 também, nós extraímos o ID, consultamos o banco e devolvemos o JSON. Isso transforma o LLM genérico no analista financeiro plugado à realidade do banco de dados, tá, pessoal? Mas legal, olha aqui, o OpenTelemetry aparecendo aqui também, tá?

**[01:43]** Então, pessoal, era simples assim, era fazer a declaração da TUR, né? Obviamente, a chamada da TUR, né? Que é extrair o ID do pedido. Depois buscar o pedido no dicionário e, enfim, retornar o conteúdo com os dados via JSON, tá? Bem, agora aqui no grafo, pessoal, que tal? Isso aqui é a espinha dorsal do nosso sisteminha, tá? Então, a topologia é start, play no investigador, tem o fanout, tá? O pre-stock para a logística, depois o critique, né? E aí, retornando para o usuário, tá bom? Aqui, vamos... Especificamente no grafo, tá? Vou procurar o to-do aqui também.

**[02:37]** Veja como que ficou, gente. Aqui no orquestrador, os to-dos 1 e 2. Eu acho que eu apaguei os to-dos, mas deixa eu ver se eu acho aqui. É uma função assíncrona que dispara a requisição HTTP. Vamos ver aqui. Vamos lá. Tanto para estoque quanto para logística. Aqui, boa. Tanto para estoque. Beleza? Tanto para estoque, que é o 8-way call, tá?

**[03:24]** Quanto para logística, pessoal, tá? O que a gente está fazendo é exatamente isso. Um na porta 9002, outro na porta 9003, tá? Beleza? Agora, vamos ver como é que o grafo ficou, tá, pessoal? Vamos lá embaixo. A mágica da performance acontece aqui, que é o fanout, tá? É aqui, o fanout. Ó, a gente tá criando dois ads, tá? Os dois saem do mesmo nó, que é o investigador. Um vai pro nó estoque, o outro vai pro nó logística, tá? Então aqui eu tenho um nó investigador, né? E um do investigador eu vou pro do estoque e pro logística. No desenho, pessoal, é esse aqui, ó. No desenho é esse aqui, ó. Do investigador eu dou, né? Esse aqui é o nó, né?

**[04:15]** A partir do momento que eu adiciono esses dois caminhos aqui, tendo o investigador como origem, tá? É o fanout, tá bom? E depois, pessoal, a gente faz a junção desses nós das respostas, que é, no caso, ao contrário. Eu tenho dois nós diferentes desembocando no mesmo nó. E, obviamente, o final é o nó do critique. De novo, é exatamente essa topologia aqui. Beleza? Bem... Mas como é que a gente monitora essa produção? Nós não vamos voar cegas, tá? Nós vamos implementar o Opentelemetry, tá? E aí, pessoal, eu vou abrir aqui para vocês a aba do Fenix, tá? Do Opentelemetry, tá?

**[05:08]** O Fenix... Aliás, vamos executar, né, pessoal? Deixa eu mostrar aqui para vocês, executando primeiro, né? Vamos ver aqui, ó. E... A resposta, pessoal, que eu gerei aqui, vocês vão ver, ela está o mais detalhada possível para vocês depois poderem entender o que está acontecendo em cada item, né? Então, aqui, pessoal, a gente tem basicamente os payloads, tá? Tem o planejador, né? Vocês podem depois ver com detalhes todas as mensagens que foram passadas, tá? O que o investigador recebe, tá? né? É o que que ele envia para cada um é dos dois agentes, olha para você ver relatório do agente de estoque remoto, relatório da gente logística, tá?

**[06:00]** né? E depois esses dois resultados a gente envia para o critique, tá? Que vai ver que vai compilar essas respostas, gerar uma resposta por cliente. Olha lá, tudo bem? É uma boa notícia, bem bacana, sobre o seu pedido, né? Da Samsung, ou seja, O critique, pessoal, ele é como se tivesse sido o copilador das respostas, tá? E vocês podem ver aqui embaixo depois a máquina de estado, tá? O que aconteceu quando, tá? De novo, pessoal, deem uma navegada aqui depois, né? Gastem um tempo em cima dessa parte, tá? Mas o mais legal é isso aqui, pessoal. Olha só. Aqui vocês vão ver, tá? Toda a execução. É via OpenTelemetry, tá? Toda execução via Telemetry de todas as chamadas, tá? Olha, olha que legal, pessoal, a gente tem aqui a chamada ao sistema do logística, tá? A chamada é do MCP, então, pessoal, aqui vocês vão poder de fato navegar, entender o que está acontecendo em cada item, tá? Então, isso é um espetáculo, né? Ou seja, conseguiu capturar todo o trace, né?

**[07:13]** E o link graph da requisição, obviamente, só para lembrar. O Link Graph iniciou a requisição pai, né? E podemos ver o formato waterfall. Tá, pessoal? De tudo que está acontecendo, tá? Até mesmo as invocações das tools. O servidor MCP do banco de dados são traçadas aqui. Tá? Depois dêem uma olhada, tá bom? Todas as chamadas estão aqui, ó. Ó, tudo, está tudo aqui bonitinho, tá? Para vocês depois darem uma olhada, beleza? Bem, e obviamente, pessoal, também sugiro depois que vocês deem uma olhada na parte dos testes. Inclusive, todos os nossos labs têm uma camada de testes muito bem estruturada. E, pessoal, se tem algo que hoje documenta melhor o código do que a...

**[08:05]** Porque o próprio texto, o diagrama, enfim, tá? Não que isso não tenha um valor. São os testes somente para IA, tá? Porque os testes, para IA, ele entende o que se espera e o que se espera de entrada e o que se espera de resultado, tá? Com isso, vocês vão ver que a IA que melhor conhece sobre os seus testes é a IA que melhor consegue manter o seu código, tá bom? Isso aí, pessoal. Até!

---

← [Ecossistema Final part 1](../m07-arquiteturas-multi-agente/fc16-m07-a05-ecossistema-final-part-1.md) · [Recap & Domínios](../m07-arquiteturas-multi-agente/fc16-m07-a07-recap-dominios.md) →
