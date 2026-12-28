---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Desenvolvimento MCP"
aula: 1
titulo: "TypeScript SDK (McpServer) - part I"
duracao: "11:09"
status: transcrita
conteudo_id: 18598
video_id: "049a76b1-11d6-4714-b296-3ae6e96c533a"
temas: []
---

# TypeScript SDK (McpServer) - part I

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Desenvolvimento MCP](fc16-m04-desenvolvimento-mcp.md)

← [Recap & Domínios (M2)](../m03-arquitetura-mcp/fc16-m03-a06-recap-dominios-m2.md) · [TypeScript SDK (McpServer) - part II](../m04-desenvolvimento-mcp/fc16-m04-a02-typescript-sdk-mcpserver-part-ii.md) →

## Resumo da plataforma

### McpServer como abstração principal
McpServer é a classe de alto nível usada para construir a maior parte dos servidores MCP em TypeScript. Ela existe para encapsular a mecânica do protocolo e expor uma API mais direta para registrar capacidades, conectar transportes e operar o servidor. Em vez de começar pelo protocolo cru ou por JSON-RPC manual, o desenvolvimento parte de uma abstração que já representa o formato dominante em produção.

### Por que começar pelo TypeScript SDK
O MCP surgiu primeiro com SDK em TypeScript, não em Python, e isso influencia a forma como o ecossistema foi consolidado. Hosts como Claude Desktop, Cursor e VS Code já operam próximos de Node e Electron, então TypeScript se tornou o caminho de menor atrito operacional. Por isso, o SDK em TypeScript funciona como referência estrutural para entender como um servidor MCP real é montado.

### SDK v1.x versus v2
A linha v1.x do SDK é a referência estável para produção, enquanto a v2 ainda introduz mudanças no modelo de schema. Essa diferença importa porque o código, os imports e a forma de declarar contratos podem mudar entre versões. Quando o objetivo é formar modelo mental sólido e implementar com menos entropia, faz sentido ancorar o estudo na v1.x.

### As três peças estruturais: server, schema e transport
Um servidor MCP em TypeScript gira em torno de três elementos: McpServer, schema e transport. O server concentra as capacidades expostas; o schema define e valida o contrato de entrada; o transport liga essa lógica ao meio físico de comunicação. Essa separação protege a arquitetura porque evita misturar regra de negócio com detalhes de borda e de conectividade.

### Schema como contrato operacional
Schema, no contexto de MCP, não é apenas tipagem estática: é contrato operacional validado em runtime. Como a entrada vem de um modelo de linguagem, o fato de o TypeScript compilar não garante que o JSON recebido esteja correto. O schema existe para barrar dados inválidos antes que eles atinjam handler, banco de dados ou integrações externas.

### Zod na borda de entrada
No SDK v1, o schema é definido com Zod v3. O Zod valida o input antes da execução da tool e também materializa o contrato que o host enxerga. Isso produz falha precoce e explícita: se `orderId` vier vazio em `getOrderStatus`, a chamada é rejeitada na borda em vez de contaminar a lógica de negócio.

### Tool como capacidade operacional
Uma tool representa uma capacidade formal do servidor, não apenas uma função utilitária. Ao registrar `getOrderStatus`, o servidor declara identidade, descrição e contrato de entrada para uma operação de negócio que o host pode invocar com previsibilidade. Retomando o cenário de e-commerce, consultar status de pedido precisa virar capacidade explícita antes de qualquer query, porque o valor do MCP está justamente em expor operações confiáveis na fronteira com o modelo.

### registerTool e a união entre contrato e execução
`server.registerTool` conecta duas dimensões da operação em uma única definição: o schema de entrada e o handler que executa a ação real. Essa composição reduz a verbosidade de lidar diretamente com JSON-RPC e concentra o ponto de manutenção da tool. O resultado é um código mais legível para implementação, revisão e debugging, porque contrato e comportamento ficam lado a lado.

### Imports com extensão .js em TypeScript
No SDK, os imports usam extensão `.js` mesmo quando o código-fonte está em TypeScript. Isso acontece porque o caminho precisa apontar para o artefato JavaScript final consumido em execução. Parece detalhe de sintaxe, mas é um ponto de bootstrap: errar aqui impede o servidor de subir antes mesmo de qualquer lógica de tool ser avaliada.

### Handshake com name e version
`name` e `version` fazem parte da identidade operacional do servidor e entram no handshake com o host. Esses campos não servem apenas para documentação; eles ajudam a identificar o que está conectado e qual versão está em execução. Em ambiente real, isso facilita rastreamento, compatibilidade e diagnóstico.

### Transport: STDIO versus HTTP
Transport é o mecanismo que carrega as mensagens entre host e servidor. Em cenários locais, STDIO é o caminho direto; em cenários remotos, HTTP cumpre esse papel. A lógica do servidor permanece separada do transporte, o que permite trocar o meio de comunicação sem reescrever a regra de negócio.

### Conexão e operacionalização do servidor
O servidor só fica operacional depois de `await server.connect(new StdioServerTransport())`. Sem esse `await`, o processo pode existir, mas a capacidade MCP não fica efetivamente disponível para responder ao host. Compilar ou iniciar o processo não basta; a conexão com o transport é o passo que completa a ativação do servidor.

### Async/await como fluxo normal de execução
Chamadas de tool frequentemente dependem de API, banco, I/O e outros recursos assíncronos, então `async`/`await` é o fluxo natural de implementação. Isso não é detalhe de estilo, mas requisito estrutural para lidar com operações que não retornam imediatamente. O servidor precisa assumir desde o início que sua execução convive com latência, espera e composição de tarefas.

### Cancelamento com AbortController
Se o host cancelar uma chamada, o servidor precisa interromper o trabalho em andamento e liberar recursos. `AbortController` fornece o mecanismo para propagar esse cancelamento a operações assíncronas que ainda estão executando. Ignorar esse ponto gera requests presas, consumo desnecessário e comportamento operacional ruim sob carga ou interrupção.

### Isolamento de estado por conexão
Quando existe sessão, cache ou contexto do cliente, o estado deve ficar isolado por conexão. Isso evita vazamento de contexto entre clientes diferentes e impede que uma interação influencie indevidamente outra. Em servidores MCP, esse cuidado é essencial porque múltiplas conexões podem coexistir com expectativas e dados distintos.

### Paginação por cursor com nextCursor
Paginação por cursor expõe ao cliente apenas um marcador opaco, como `nextCursor`, que deve ser devolvido na próxima chamada. O cliente não precisa conhecer a estrutura interna de paginação nem a ordenação usada no backend. Esse modelo reduz acoplamento, melhora estabilidade da navegação e prepara o servidor para listas grandes sem expor detalhes internos.

## Transcrição

**[00:00]** Pessoal, tudo bem? A gente entra agora no módulo de desenvolvimento MCP. E aqui a conversa muda de natureza. Até esse ponto a gente falou bastante de arquitetura, protocolo, integração, papel dos hosts, clients, enfim. Agora a gente começa a olhar para a implementação real. Como o MCPC é construído, como ele opera e quais decisões começa a importar quando isso vai para a produção. O primeiro caminho que a gente escolhe para fazer isso é o TypeScript SDK, mais especificamente a classe MCP Server. Esse nome importa porque ele define o nível de abstração da aula inteira. A ideia aqui não é começar pelo protocolo cru, nem por detalhes low level. A ideia é começar pelo padrão que hoje representa a maior parte dos servers MCP que você encontra em produção.

**[00:50]** E eu quero que você acompanhe essa aula com uma pergunta simples na cabeça. Quando eu olho para um server MCP real, o que exatamente está acontecendo ali? Vamos lá. Essa é a agenda da aula. Primeiro a gente começa pelo contexto, porque o sistema MCP nasceu em TypeScript. Isso ajuda a entender algumas escolhas que aparecem no SDK e no jeito como os servers são estruturados. Depois a gente entra nas três peças que todo TypeScript server costuma ter. E este é o centro técnico da aula, entender o que você vai escrever, revisar e debugar quando estiver olhando para uma implementação real. Na sequência, a gente fala de zode e segurança em runtime.

**[01:36]** Aqui a pergunta prática é, como garantir que aquilo que vem do modelo bate com o contrato esperado pela ferramenta? Depois a gente passa por async, await e gerenciamento de estado. Esse ponto é importante, porque MCP Server não vive isolado. Ele chama API, espera I .O., lida com sessão e precisa se comportar bem quando o fluxo não é linear. Então, esse é o caminho. Contexto, estrutura, segurança, estado, assíncrono e decisão arquitetural. Vamos lá. Antes de ir para o código, vale entender por que estamos começando por TypeScript. Quando a Tropic publicou o MCP em novembro de 24, O primeiro SDK foi o TypeScript, tá? Muita gente acha que foi em Python primeiro, foi em TypeScript. Isso tem uma razão prática, tá? Os host principais, tá? Como o Cloud Desktop, o Cursor, né? E o VS Code, propriamente dito, eles já vivem muito perto do ecossistema Node e Electron, tá?

**[02:36]** Então, para MCP Server, TypeScript virou o caminho de menor atrito operacional, tá? Agora, vamos olhar para esses blocos aqui para a gente se situar, tá? Primeiro, V1 .x do SDK. Este é o caminho estável hoje para a produção. É o que a gente, inclusive, vai usar aqui como referência. A V2 ainda está em desenvolvimento. Então, tem mudanças importantes no modelo do esquema que não é o foco aqui do Renzo agora. Então, vamos para o caminho... de menos entropia. Terceiro, o Spectre, que a gente já viu aqui algumas vezes, a importância dele. É super necessário, é uma ferramenta essencial na mão de qualquer desenvolvedor que está fazendo MCP.

**[03:22]** Quarto, a gente vai falar um pouco de servidores de referência. Na verdade, a gente já falou de algum deles, inclusive um dos principais, que é o do GitHub, que inclusive foi um dos primeiros. Então, assim, eles são úteis para ver padrões reais de implementação, tá? Não só de documentação também. Então, a ideia é simples. Entender o contexto, escolher o caminho estável e seguir para a implementação. Bem, e aqui está o mapa mental que a gente vai levar para o código, tá? Então, assim, todo o servidor MCP e TypeScript costuma gerar em torno de três peças. MCP Server, Scheme e Transport. Então, MCP Server. Essa é a classe de alto nível que vamos usar na maior parte dos casos. A classe de baixo nível, low level, até existe, mas normalmente só entra quando você tem uma necessidade bem específica. Então, a gente vai trabalhar no nível da abstração da classe MCP7. Ou seja, no Redzone, vamos ficar nesse caminho que é o caminho recomendado.

**[04:21]** Segundo os esquemas, hoje no SDKv1, significa que nós vamos usar o Zod na versão 3. O ponto prático é simples. O schema valida o input em runtime e gera o contrato que o host enxerga. Isso evita muitos bugs bobos chegando dentro da lógica da ferramenta. E por fim, o transporte. É o meio por onde o servidor conversa. Local com STDIO, remoto com HTTP. Simples assim. Então, a ideia é separar a lógica do servidor do meio físico da comunicação. A lógica do servidor do meio físico de comunicação. Então, guarda só isso antes de abrir a IDE que a gente vai fazer daqui a pouquinho. Server, esquema e transporte. O resto a gente vai entender olhando para o código. Por falar em olhar para o código, olha só.

**[05:10]** Vamos começar aqui com esse código mínimo de inicialização de MCP Server e TypeScript. Dê uma olhada aí. Passando por cima aqui no código. Vamos lá. Aliás, vamos fazer isso junto. Primeiro, olha só, gente, os imports. import com extensão .js. Isso é importante, porque o SDK usa a mesma extensão. Então, mesmo escrevendo TypeScript, o import aponta para o caminho JavaScript final. Parece detalhe, mas é um daqueles detalhes que quebram o bootstrap antes de você chegar na lógica da TUR. Depois, vem aqui o MCP7. E aqui nasce o servidor propriamente dito. Tem name, version, e depois a gente tem os handlers.

**[06:06]** Então, esses dados entram no handshake com o host. Então, não trate como detalhe. Em ambiente real, nome e versão ajudam a identificar o que está rodando. Esse await... Ah, desculpa. Vamos lá. Olha a última parte, pessoal. Await server connect, abre parênteses, new stdio server transport. Este await é obrigatório. Sem ele, você pode ter um processo vivo. Mas um servidor que não responde. É o famoso compile, mas não está operacional. Então, assim, gente, super rápido. Do lado direito aqui... Ter um resumo dos pontos para chegar quando algo não dá certo.

**[06:55]** São basicamente os pontos que eu repassei aqui com vocês. Import JS, top-level weight, STDIO versus HTTP e server info. Bem, Agora a gente entra no ponto mais importante desse exemplo, o esquema com o Zod. Uma das partes mais importantes de um server MCP... É que dado que o input vem de um modelo de linguagem, Nunca confie que o JSON vai chegar certo só porque o TypeScript compila. O Zod entra nessa borda. Antes do handler rodar, o SDK valida o input. Se o modelo mandar algo fora do contrato, o ator nem chega na lógica de negócio. E é isso que a gente quer em produção. Erro cedo, erro claro e erro na borda.

**[07:46]** O Zod não só tipa o código. Mas nesse exemplo aqui, Ele não só tipa o código, mas ele protege o banco de dados. Se o modelo alucinar e tentar enviar um order ID vazio durante uma triagem de e-commerce, O Zod barra a aquisição localmente. Ele verifica. O order ID é no mínimo um. Order ID obrigatório. Não pode ser vazio, Tá? Ou seja, tem que ter no mínimo o tamanho, Né? Aqui é o tamanho da string, né? Tem que ter no mínimo um caractere, não pode vir vazio, tá? Esse é o ponto, esse é o ponto, esse é o ponto para a gente guardar, tá? No MCP, Esquema não é detalhe de tipagem, esquema é contrato operacional, tá?

**[08:38]** Bem, agora, beleza, a gente tem o MCP -7, Agora como é que a gente registra uma tool? A gente faz isso usando server.registerTo. Dá uma olhada aqui. Server.registerTo. Essa To é a getOtherStatus. Tem aqui o título, uma descrição e um input esquema. Então, olha só. Veja essa abstração. Com o registerTo, nós unimos o contrato de dados, que é o Zod, e a execução real, que é a query do PostgreSQL. A gente... A gente une as duas coisas, tá? E o SDK, aliás, numa única chamada, tá? Numa única chamada, beleza? E com isso, pessoal, a execução, Com isso o SDK ele abstrai toda a verbosidade do JSON RPC, Permitindo que a gente foque exatamente na regra de negócios da nossa empresa, tá?

**[09:34]** Então, ou seja, isso facilita a implementação, leitura e code review, né? Bem, ah, só lembrando, tá? A query é a API, tá gente? Então isso aqui é a execução da API, tá bom? Vamos lá. Bem, agora a gente sai da estrutura da tool. Ou seja, A gente viu como é que cria um server. A gente viu como é que adiciona uma tool nesse server. E agora a gente vai olhar para o comportamento operacional. Aqui o ponto é simples, tá? MCP com TypeScript, MCP com TypeScript, Tudo tende a passar por assim que a wait. Então, ou seja, esse é o caminho normal, tá? Segundo, Cancelamento com abort controller. Se o host cancela a chamada, O servidor precisa parar o que estiver fazendo e liberar recursos.

**[10:31]** Isso evita requests presas e vazamentos simples de resolver, mas é fácil de esquecer. Terceiro, estado por conexão. Quando existe sessão, cache ou contexto do cliente, esse estado precisa ficar isolado. Então não misture estado entre clientes. E paginação por cursor. O cliente recebe o next cursor e devolve na próxima chamada, sem conhecer a estrutura interna, tá? Guarda só o checklist para o hands-on, assim que o cancelamento estiver de cursor, tá? Bem, vamos embora para o código? Agora a gente vai para o hands-on, tá?

---

← [Recap & Domínios (M2)](../m03-arquitetura-mcp/fc16-m03-a06-recap-dominios-m2.md) · [TypeScript SDK (McpServer) - part II](../m04-desenvolvimento-mcp/fc16-m04-a02-typescript-sdk-mcpserver-part-ii.md) →
