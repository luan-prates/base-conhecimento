---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Arquitetura MCP"
aula: 6
titulo: "Recap & Domínios (M2)"
duracao: "13:17"
status: transcrita
conteudo_id: 18597
video_id: "282dbf8c-8ecb-4fde-be22-49d05e9ed746"
temas: []
---

# Recap & Domínios (M2)

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Arquitetura MCP](fc16-m03-arquitetura-mcp.md)

← [LAB: Setup do Ecossistema 2](../m03-arquitetura-mcp/fc16-m03-a05-lab-setup-do-ecossistema-2.md) · [TypeScript SDK (McpServer) - part I](../m04-desenvolvimento-mcp/fc16-m04-a01-typescript-sdk-mcpserver-part-i.md) →

## Resumo da plataforma

### Papéis arquiteturais e fronteiras de responsabilidade
Host, client e server continuam formando a separação central do MCP, mas aqui o ponto decisivo é operacional: governança fica no host, sessão protocolar fica no client e execução de domínio fica no server. Essa divisão não serve apenas para organizar código; ela determina onde permissões, timeouts, falhas e observabilidade devem ser tratados. Quando autorização escapa do host ou quando o client passa a carregar lógica que não é dele, a arquitetura perde governança e o debug fica ambíguo.

### Critério semântico para tool, resource e prompt
Retomando a distinção já estabelecida entre leitura e ação, a decisão correta depende da natureza da capacidade exposta. Tool representa ação com efeito colateral e, por isso, exige schema claro, argumentos tipados e retorno estruturado; resource representa leitura estável e não deve alterar estado; prompt permanece como template parametrizado disparado pelo usuário. Misturar essas fronteiras degrada a UX do agente, porque ele passa a escolher mecanismos errados para obter contexto ou executar ações.

### Sampling como inversão de controle
Sampling é o caso em que o server interrompe sua execução para pedir inferência ao host, usando o modelo já governado por ele. A diferença para uma tool comum não é sintática, mas arquitetural: o server não incorpora vendor, credenciais, budget nem política de uso de modelo. Esse desenho preserva centralização de custo, contexto e governança, mas só faz sentido quando existe uma barreira semântica real que código determinístico não resolve bem.

### Fase de initialize e negociação de capabilities
A conexão MCP começa com `initialize`, que funciona como handshake entre client e server. Nessa troca, cada lado declara versão suportada e capabilities disponíveis, e capability ausente deve ser lida como funcionalidade desabilitada, não como omissão tolerável. O fechamento dessa fase ocorre com `notifications/initialized`, uma notification JSON-RPC sem ID, sinalizando que a sessão pode entrar em operação normal.

### Capability ausente significa feature desligada
No MCP, ausência de capability não é detalhe cosmético nem valor default implícito. Se uma capability não foi anunciada, o outro lado deve assumir que aquela superfície não existe e ajustar o comportamento sem tentar adivinhar suporte parcial. Essa regra reduz ambiguidade de integração e evita bugs em que host ou client chamam fluxos que o server nunca declarou suportar.

### Fase de operação: chamadas, progress e cancellation
Depois do handshake, a sessão entra na fase operacional, onde circulam chamadas como `tools/call`, `resources/read` e `prompts/get`, além de mensagens auxiliares de progresso e cancelamento. `progress` existe para dar visibilidade a operações longas, permitindo que host e usuário acompanhem execução sem tratar silêncio como travamento. `cancellation` existe para interromper trabalho que perdeu utilidade, expirou por timeout ou foi abandonado pelo usuário, evitando consumo inútil de CPU, rede e recursos externos.

### Timeout e cancelamento como requisito operacional
Request sem timeout em integração distribuída é um incidente em potencial, porque rede oscila, dependências degradam e processos congelam. O client precisa impor prazo máximo e, quando esse prazo expira, emitir cancelamento e encerrar a operação de forma controlada. Sem isso, o sistema acumula conexões penduradas, recursos presos e estados difíceis de diagnosticar.

### Fase de shutdown e dependência do transporte
O shutdown do MCP não acontece por uma mensagem de protocolo equivalente a `exit`; ele depende do transporte usado pela sessão. Em `stdio`, o client encerra o processo fechando `STDIN` e, se necessário, escala para sinais como `SIGTERM` e `SIGKILL`; em HTTP streaming, o encerramento ocorre pelo fechamento da conexão. Essa diferença importa porque shutdown graceful, limpeza de recursos e tratamento de travamentos precisam ser implementados na camada de transporte, não esperados do protocolo.

### Leitura on wire do protocolo
Ler o MCP on wire significa observar a sequência real de mensagens JSON-RPC trocadas entre client e server, em vez de inferir comportamento apenas pelo código da aplicação. Retomando o uso do Inspector já conhecido, a trilha de `initialize`, negociação de capabilities, `notifications/initialized`, chamadas, `progress`, `cancellation` e encerramento permite reconstruir a sessão com precisão. Essa observabilidade transforma debugging de opinião em debugging por evidência.

### Inspector, múltiplos servers e preparação para implementação
O Inspector continua sendo a ferramenta neutra para validar contrato, transporte e sequência protocolar antes de culpar host ou modelo. No cenário com múltiplos servers já visto anteriormente, ele ajuda a confirmar que a orquestração depende de contratos e sessão corretos, não de glue code artesanal entre domínios. A próxima etapa natural é implementar servers com SDKs, mas já com critérios claros de handshake, capabilities, timeout, progress, cancellation e shutdown.

## Transcrição

**[00:02]** Oi pessoal, tudo bem? Vamos lá, vamos para mais um recap e domínios, tá bom? Só para relembrar, são quatro perguntas, eu leio e você responde mentalmente, em silêncio, né? E depois eu respondo em voz alta, né? Se a sua resposta bateu com a minha, anota mentalmente aí que, putz, dominou esse assunto, tá? Se não bateu, anota no caderno o número da pergunta, né? E o nome dele na hora original, né? Porque o slide vai te dizer exatamente para onde voltar. Sem julgamento, né? Recap é diagnóstico, tá, pessoal? Não prova, tá? Beleza? Então, vamos lá. A pergunta é, o que fazem host, client e server? Nesse momento, pessoal, você dá uma pausa aí, tá? No seu vídeo, tá bom?

**[00:50]** Já já eu volto para poder responder. Bem, a resposta vem em três papéis, né? Host é governança, é a aplicação onde o LLM vive. Mantém o contexto da conversa, gerencia permissões e decide qual modelo usar. Por exemplo, o Cloud Desktop, o Cursor, o VSCode, o IntelliJ, enfim, todos exercem esse papel. E repara no ponto importante, autorização pertence ao host. É ele que decide se uma tool pode ou não ser executada. O client é a diplomacia, ele fica dentro do host. E existe um client para cada server conectado. Ele cuida da conversa protocolar, tá? O handshake com o MCP, conformidade JSON-RPC e ciclo de vida do transporte.

**[01:37]** Pensa como uma sessão dedicada, tá? Isso ajuda a isolar o estado, né, conexão e falha de cada server. Quando alguma integração quebra em produção, essa separação faz a diferença no debug. E agora o server propriamente dito. O server é a execução. É um processo separado, tá? Sem LLM dentro, tipicamente. Eles põem tools, resources e prompts ao host via o protocolo. É onde normalmente mora a lógica de negócio e integração externa, tá? Então, vamos lá. Host governa, client traduz e server executa. E esse detalhe importa mais do que parece, tá? Se alguém propõe colocar lógica de autorização no client, por exemplo, você já consegue perceber o problema arquitetural, tá? Ou seja, o client conduz sessão. Governança pertence ao host, tá bom?

**[02:24]** Vamos para a próxima, pessoal. Leia a pergunta, já já eu volto. Bem, como escolher entre True, Tool, Resource ou Prompt? E aí? Bem, a resposta é simples, pessoal. Pergunta, qual é o domínio da coisa? Tool é ação com efeito, ou seja, criar eixo, enviar e-mail, iniciar serviço, executar query mutativa, enfim. Existe efeito colateral, alguma coisa muda no sistema. E repara em outro detalhe importante. Tu precisa de contrato claro, argumentos tipados, retorno estruturado, esquema bem definido.

**[03:10]** Tu sem esquema normalmente vira debugging por tentativa e erro. Agora, resource é dado indepotente. Ou seja, um arquivo, Esquema de tabela, configuração, histórico do cliente. A leitura não altera o estado. Você consulta, injeta contexto, referencia via URI estável, mas não execução. E aqui existe uma pegadinha comum. Quando alguém coloca efeito colateral dentro de resource, porque fica mais fácil. Então vamos lá. Isso quebra a expectativa do host e confunde o modelo mental do agente. Bem, e prompt é template controlado pelo usuário. É uma sugestão pronta, parametrizada, normalmente exposta como menu ou slash command do host. Quem dispara é o humano, não o LLM automaticamente. Então guarda essa regra. Leitura é resource, ação é tool, template do usuário é prompt. E parece detalhe de modelagem, mas não é.

**[04:08]** Quando essas fronteiras ficam borradas, o agente começa a tomar a decisão errada. Contexto errado entra no fluxo e a UX degrada rápido. Isso não é problema estético, é problema de arquitetura do agente. Então, para você como um tech lead, vale transformar essa regra em padrão de revisão do time. Tu se esquima é tu cega, resource com efeito é resource mentirosa e prompt com lógica demais vira tu disfarçada, tá bom? Vamos para a próxima? Deu uma lidinha aí na pergunta. Então vamos lá. A pergunta 3 é, o que é sampling e por que ele é diferente? Bem, a resposta é fluxo inverso. O fluxo normal do MCP é host apontando ou...

**[05:01]** para o servidor. O LLM do Roche decide chamar uma API. O servidor executa e devolve o resultado. Sempre inverte isso. Agora é o servidor que pede inferência ao Roche. Ou seja, no meio da execução, a API percebe que precisa de inteligência de linguagem natural. Pede ajuda ao LLM do Roche. Recebe a resposta e depois continua. Olha um caso típico. A API recebe o endereço incompleto de uma API externa. Falta o bairro. Em vez de criar heurística frágil, cheia de infiel, ela pede ao LLM um julgamento curto. Qual é o bairro mais provável dado esse contexto? E repara na vantagem arquitetural aqui. O servidor não embarca em LLM próprio. Não escolhe vendor, não guarda chave de API, não controla budget e nem paga inferência. Quem decide tudo é o host.

**[05:51]** Servidor pede e host governa. Isso é importante porque governança de modelo, custo e dado continuam centralizados, onde já existe contexto e controle. Agora, cuidado com uma armadilha comum. Simple é poderoso, mas caro. Se o infiel resolve, use infiel. Então, se é hot path de latência, pense duas vezes antes de adicionar inferência no meio da execução. E se o dado é sensível, talvez ele nunca devesse sair do servidor para o LLM. Então, guarda essa ideia. Sempre não é tool call em reverso. É o servidor usando a LLM do host sem precisar carregar o modelo próprio. Vamos para a quarta pergunta. Dá uma olhadinha aí.

**[06:37]** Pensa na resposta que já já eu volto. Bem, quais são as fases da conexão MCP? Essa é um pouco mais difícil. A primeira é o initialize, é o handshake. O cliente abre a conversa dizendo... Qual versão do protocolo suporta e quais capabilities possui? O server responde declarando o que consegue oferecer. E aqui tem um detalhe importante. Capability ausente significa feature desligada. Ou seja, nada implícito. O handshake termina quando o cliente envia uma notification / initialize. Lembra do... do JSON-RPC, nesse caso da notification, ele vai mandar uma mensagem sem ID com essa informação, só de curiosidade. Depois vem a operação.

**[07:33]** Aqui entra o tráfego normal. Tools / call, resources / read ou prompts / get. Progress, cancellation e tudo mais. De novo, tudo é JSON-RPC 2.0 nos dois sentidos. E existe uma regra operacional crítica aqui. Request sem timeout vira incidente esperando acontecer. Integração distribuída trava. Rede oscila. Processo congela. Dependência externa degrada. Então o cliente precisa controlar timeout e cancelar a operação quando expira. Senão você acumula recurso preso e conexão pendurada. E a terceira fase é o shutdown. Essa é a pegadinha clássica. Não existe mensagem MCP de exit. O encerramento acontece via transporte.

**[08:18]** No STDIO, o client fecha o STDIN do processo. Se travar, SIGTERM, depois SIGKILL. No streamable HTTP, fecha HTTP ou o server sent event. Bem, mas enfim. Então, guarda esta frase. Shutdown é responsabilidade do transporte, não do protocolo. Isso muda bastante quando você começa a construir server custom. Shutdown graceful. Timeout absoluto e cancellation não são refinamento. São o que separa demo funcionando de sistema operacional em produção. Legal. Então, quatro perguntas feitas. Se a maior delas bateu, esse módulo cumpriu o papel dele. O domínio aqui tem um nome, gestão de contexto e primitivos.

**[09:08]** E isso significa cinco capacidades práticas. Primeira. Você diferencia tool, resources e prompt em decisão real de design. Leitura vira resource, ação vira tool, template controlada pelo usuário vira prompt. Essa regra parece simples, mas evita muita arquitetura confusa. Segunda, você entende o triângulo host, client e server. Host governa, client traduz e server executa. E você consegue nomear esses papéis em ambientes como cloud code, cursor, ou no host custom, tá? Vocês vão reparar que isso é bem óbvio. Terceira, você lê o handshake MCP no fio, tá? On wire, lembra disso?

**[09:56]** Initialize capability negotiation notifications / initialize. Vai estar tudo no fio. E sabe a pegadinha? Shutdown é via transporte, não via mensagem MCP. Quarta, você usa o MCP Spectre como ferramenta neutra do debug. Na prática, ele ajuda o time a enxergar o protocolo acontecendo, em vez de discutir no escuro. Isso reduz muito o ruído quando a integração quebra. Quinta, você entende a consequência arquitetural do MCP. Múltiplos servers podem ser orquestrados sem escrever glue code para cada combinação. O protocolo absorve boa parte da carga que antes virava manutenção espalhada. Então, esse slide não é só um resumo, é um checkpoint.

**[10:45]** Antes de entrar em código, você já sabe onde cada responsabilidade mora, como a conexão nasce, como opera e como termina. Agora sim, no próximo módulo, a gente entra em desenvolvimento MCP. Então, aqui é ali que o código começa. O próximo módulo é o desenvolvimento MCP, pessoal. Então, até aqui a gente entendeu arquitetura, né? Papéis, primitivas, simples, ciclo de vida de conexão. Agora a pergunta muda, né? Não é mais só como o MCP se organiza. É como eu construo um server MCP de verdade, tá? Então, a primeira etapa vai ser no SDK oficial e TypeScript, tá? A ideia é mostrar como subir um server com tipagem, Zod e uma estrutura familiar para quem já trabalha com o sistema on-road.

**[11:35]** Depois vem o SDK mais popular, que é o InPython. E a gente vai usar o FastMCP. Aqui o foco é a ergonomia. Decorators como mcp.tool, mcp.resource, mcp.prompt, esquema inferido por type hints e prototipagem mais rápida. Em seguida, a gente entra no que separa POC de produção, que são os erros, logs e progress. Porque server que só funciona no caminho feliz não aguenta operação real. Você precisa de erro tipado, log estruturado e visibilidade de progresso em tools longas, inclusive. Depois vem o laboratório. Aí você constrói um server custom do zero, pluga no Cloud Code e vê o fluxo rodando de ponta a ponta. E por fim, fechamos de novo no recap dos domínios. Então, guarda a transição. Nesse módulo, você aprendeu a ler arquitetura.

**[12:26]** No próximo, você começa a escrever essa arquitetura em código. Com isso, a gente fecha o segundo módulo do curso. E repara como foi construído até agora. Você já consegue enxergar um tanto de coisa sobre o MCP. E isso, na verdade... Parece teoria até começar a debugar a integração real, né? Então, aí essas fronteiras deixam de ser detalhe e viram sobrevivência operacional, tá? E detalhe, tá? O espectro, gente, é super poderoso, tá? Ele entra justamente aí, como ferramenta neutra para observar handshake, request, cancellation e estado do protocolo acontecendo no fio, tá? Enfim, né? Agora o próximo modo muda de fase, a teoria virou base e o código entra, tá bom? A gente se vê por lá.

---

← [LAB: Setup do Ecossistema 2](../m03-arquitetura-mcp/fc16-m03-a05-lab-setup-do-ecossistema-2.md) · [TypeScript SDK (McpServer) - part I](../m04-desenvolvimento-mcp/fc16-m04-a01-typescript-sdk-mcpserver-part-i.md) →
