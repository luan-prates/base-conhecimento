---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 9
titulo: "Implementando o Server A2A"
duracao: "13:37"
status: transcrita
conteudo_id: 18621
video_id: "6fb4aade-d456-41ae-8762-9d31d63e58a4"
temas: []
---

# Implementando o Server A2A

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [Recap & Domínios (M5)](../m06-google-a2a/fc16-m06-a08-recap-dominios-m5.md) · [SSE e Webhooks no A2A](../m06-google-a2a/fc16-m06-a10-sse-e-webhooks-no-a2a.md) →

## Resumo da plataforma

### Servidor A2A minimalista
Um servidor A2A válido não devolve apenas uma string; ele precisa publicar a evolução da execução como uma Task persistente. Retomando o fluxo já conhecido do cliente, a novidade aqui é a borda do servidor: receber a requisição, criar a Task, emitir progresso e fechar o ciclo com um estado terminal. O exemplo minimalista usa um servidor de eco que transforma texto em maiúsculas justamente para isolar a mecânica do protocolo da lógica de negócio. Isso permite enxergar o pipeline obrigatório sem o ruído de uma integração com LLM.

### Fundação do servidor
A composição básica do servidor reúne quatro peças: `in-memory task store`, executor, `default request handler` e rotas no Starlette. O `in-memory task store` guarda o estado das Tasks em memória, o que simplifica laboratório e debugging, mas não serve para persistência real entre reinícios. O executor concentra a lógica da operação, enquanto o handler conecta essa lógica ao contrato público do agente. O framework HTTP entra por último, apenas expondo as rotas que o protocolo precisa.

### Agent Card como identidade operacional
O Agent Card, já definido anteriormente como contrato de descoberta, aparece aqui como parte da montagem do servidor. Ele publica nome do agente, interface JSON-RPC e skills disponíveis, permitindo que o cliente descubra e invoque a capacidade correta sem hardcoding adicional. Na implementação, isso significa que o servidor não é apenas executável: ele também precisa ser encontrável e descritível de forma padronizada. Sem esse card, a lógica pode existir, mas continua invisível para o ecossistema A2A.

### Executor manual e fila de eventos
O executor manual revela a coreografia exata exigida pelo protocolo. A sequência começa com a criação e o enfileiramento da Task, porque todo update posterior precisa estar ancorado em uma execução identificável. Em seguida, o servidor publica `working`, executa a lógica de negócio, anexa o `artifact` produzido e encerra com `completed`. A ordem importa porque o cliente acompanha estado e resultado por eventos, não por inferência a partir de uma resposta solta.

### Cinco passos obrigatórios do fluxo
O primeiro passo é criar a Task e colocá-la na fila de eventos; isso registra formalmente a intenção recebida. O segundo é emitir `working`, sinalizando que a execução começou e permitindo observabilidade imediata. O terceiro é rodar a lógica de negócio, que no exemplo é apenas `upper()`, mas ocupa exatamente o ponto onde uma LLM ou outro processamento real seria chamado. O quarto publica o `artifact`, e o quinto fecha a Task com `completed`, consolidando o lifecycle esperado pelo cliente.

### In-memory task store
O `in-memory task store` é a implementação mais simples para armazenar Tasks durante a execução do processo. Ele existe para que `sendMessage` e `getTask` compartilhem a mesma visão de estado sem exigir banco de dados ou infraestrutura externa. A limitação é estrutural: reiniciar o processo apaga tudo, e múltiplas instâncias do servidor não compartilham estado. Em produção, a ideia permanece a mesma, mas o armazenamento precisa migrar para um backend persistente e compartilhável.

### Default request handler
O `default request handler` funciona como a cola entre protocolo, Agent Card, store e executor. Em vez de espalhar parsing de requisição e despacho manual por várias rotas, ele centraliza o fluxo padrão esperado pelo SDK. Isso reduz código repetitivo e diminui o risco de inconsistência entre métodos do protocolo. A lógica de negócio continua no executor; o handler apenas garante que ela seja chamada dentro da moldura correta.

### TaskUpdater do SDK
O `TaskUpdater` é a abstração que substitui a emissão manual de vários eventos por uma API menor e mais segura. A regra principal não muda: a Task ainda precisa ser criada e enfileirada primeiro, porque o SDK não elimina a semântica do protocolo. Depois disso, chamadas como `startWork`, `addArtifact` e `complete` encapsulam a montagem dos eventos corretos. O ganho está em reduzir boilerplate e evitar erros de conformidade na fila de eventos.

### Tratamento de erro e estado `failed`
Um servidor de produção não pode assumir apenas o caminho feliz. Se a lógica de negócio falhar, a Task precisa terminar em `failed`, em vez de ficar presa em `working` indefinidamente. Isso preserva observabilidade, evita polling infinito no cliente e transforma erro interno em sinal protocolar explícito. O `try/except` ao redor da execução não é detalhe de estilo; ele é parte da conformidade operacional do servidor.

### Troca da lógica de negócio por LLM
A substituição de `upper()` por uma chamada real a LLM mostra a separação entre protocolo e inteligência. O pipeline externo continua igual: Task criada, `working`, produção de `artifact` e estado terminal. Só muda o miolo da execução, que deixa de ser determinístico e passa a depender de um modelo generativo. Esse desacoplamento é valioso porque permite evoluir a capacidade do agente sem alterar suas bordas de interoperabilidade.

### Teste ponta a ponta com cliente visual
Quando o cliente visual descobre o agente, lê o Agent Card e acompanha `working` até `completed`, a implementação valida descoberta, contrato e execução ao mesmo tempo. No servidor minimalista, o resultado final aparece como texto em maiúsculas; no servidor com LLM, a resposta muda, mas o lifecycle observado permanece o mesmo. Esse teste confirma que a troca da lógica interna não quebrou o protocolo. Em debugging, essa equivalência ajuda a separar erro de negócio de erro de implementação A2A.

## Transcrição

**[00:01]** Pessoal, bem-vindos. Na aula passada nós exploramos como construir um cliente H2A. Agora vamos inverter os papéis. Vamos construir o nosso próprio servidor H2A do absoluto zero. E nesta demonstração veremos primeiro o protocolo no braço, puro. E depois aplicaremos a abstração oficial do SDK, plugado a uma LLM real. Bem, aula de laboratório, essa agenda é muito prática. A gente vai ver como construir um servidor H2A. Com uma implementação primeiro minimalista, Vamos entender o ciclo de vida inegociável de uma task na versão 1.0, Depois vamos subir o nível utilizando o TaskUpdater oficial do SDK e Por fim testaremos tudo isso usando nossa interface visual simulando o cliente real.

**[00:50]** Então, para o servidor H8Way ser válido, Ele não pode simplesmente devolver uma string, Ele tem uma responsabilidade contratual de gerenciar o estado da tarefa. Então, como veremos nesse código minimalista, Precisamos avisar que recebemos a task, sinalizar que estamos trabalhando, Acionar a inteligência artificial, Anexar o artefato resultante e declarar o fechamento. Escrever todos aqueles eventos em queue e na mão é cansativo e sujeita a erros. E o SDK versão 1.1 nos dá a classe TaskUpdated. E abstraem os eventos do protocolo e nos deixam focar apenas Na lógica de negócios e na chamada da nossa IA. Resumindo, as chamadas de estado em .startWork, .addArtifact e .complete.

**[01:43]** Vamos então para o código, tá bom? Vamos lá. Aqui, pessoal, aqui É o seguinte, vamos lá. Então... Para essa primeira demonstração, nós criamos o que chamamos de servidor minimalista. Ele é basicamente um servidor de eco. Ele pega o seu texto e devolve em letras maiúsculas. Não tem inteligência artificial aqui ainda. O foco absoluto nesse momento é entender puramente o encanamento, A estrutura, a base, o pipeline, no caso, do protocolo. Então, vamos aqui na 143. Vamos descer aqui um pouquinho.

**[02:40]** Aqui a gente tem o Agitcart, tá, pessoal? Olha que bacana, né? E aqui a gente tem... Então, o servidor precisa de uma fundação, né? Então, Aqui nós temos a montagem das peças de infraestrutura, Ó. O in-memory task store, para guardar o estado das requisições, tá? O nosso echo executor, né? Vamos dar uma olhada nele, tá? Ele, basicamente, ele pega a mensagem, tá? E texto, vai lá e faz um upper nela, tá bom? O default request handler, vamos botar aqui, Que amarra tudo com o nosso agent card, tá? O agent card tá aqui, Que a gente viu também, tá? Ele aqui.

**[03:32]** E por fim, entregamos nossas rotas para o framework e Starlet. É um boilerplate clássico, tá? Mas que garante a robustez da API. Agora... Interessante aqui, nesse Identity Card. Identidade do nosso agente. Isso aqui é a identidade do nosso agente. Então, é aqui Que o servidor grita para a rede. Eu me chamo EcoAgentMinimal. Esse aqui é o nome. Recebo e devolvo o texto. Recebo e devolvo o texto. Está aqui. Opero via JSON RPC. Está aqui. E possui a skill Echo. Está aqui.

**[04:25]** É graças a esse card que o Cliente A2A sabe exatamente com quem está conversando. Agora vamos dar uma olhada aqui. Agora olha o Echo. Que é de fato o nosso verdadeiro coração do servidor. Ele bate aqui. Dentro do método Echo execute. Aqui dentro. Vamos lá. Bem, preste muita atenção nessa coreografia. O Lafayette Sarkozy exige uma sequência de eventos muito estrita, tá? E nós estamos fazendo isso no braço, orquestrando a fila em cinco passos explícitos. O passo um, que é a task, tá? Olha só, o passo um é a task.

**[05:12]** Aqui é o passo um. Estou criando a task, né? Lembra que a task é o que fica, é de verdade quem guarda o estado do que está acontecendo, tá? E a regra manda que sempre devemos criar e enfileirar a task no começo. Isso diz ao cliente, recebi e registrei a sua intenção. Foi lá e enfileirou. Segundo passo, disparamos o evento de status alterando para o Work. Agora eu peguei a task, está aqui o Task ID, e estou mudando o status para o Work. E estou passando uma informação aqui de processando. O terceiro passo é a execução da lógica de negócio. Aqui, apenas um upper no texto, mas no mundo real é aqui que a LLM entra em ação. Então, aqui a execução, aqui apenas um upper, mas a LLM entra em ação aqui. O quarto passo é o Artifact.

**[06:03]** O trabalho gerou um resultado, nós enfileiramos um Artifact. É a entrega do pacote final. Então, a gente cria o Artifact e envia. E o quinto passo é o Completed. Sinalizamos o status terminal de Completed, missão cumprida. Veja que não é apenas cuspir uma string de volta, é orquestrar uma máquina de status assim que não é perfeita. Eu vou inicializar o servidor para a gente poder ver ele em ação. Pessoal, eu já tinha inicializado o Streamlit. Como vocês podem ver, nenhum servidor 8-way consegue enxergar ainda.

**[06:53]** Mas vamos dar uma olhada aqui. Vamos fazer esse negócio acontecer. Vou inicializar o servidor. Esse 8-way serve agora. Ele inicializou na porta 90. Vamos dar uma olhada. Agora aqui eu vou dar um refresh na tela. Bem, ele já identificou o servidor. Ele fica lendo, já identificou o servidor. Está aqui o AgitCard, exatamente como a gente tinha feito lá atrás. Está aqui o AgitCard bonitinho, com skill e tudo mais. Vamos ver aqui. Bom dia. Ele retornou com tudo, maiúsculo. Agora vamos ver aqui.

**[07:40]** Bem, o cliente enviou a mensagem, fez o pull e acompanhando os eventos de work de completed. E recebeu o nosso artefato final com texto em maiúsculas perfeitamente. Recebeu bonitinho, perfeitamente. Beleza? Agora, vamos subir o nível, pessoal. Vamos subir o nível. Agora é o seguinte. Escrever cinco chamadas explícitas de ponto em que o event, que é o que a gente fez ali.

**[08:26]** Está vendo? Em que o event aqui, colocando todas as informações. com todas essas constantes, ela funciona? Claro, vocês viram que funciona. Agora, ajudou a entender o protocolo? Também, né? Mas no dia a dia, cara, não é o que a gente deveria usar, porque é propenso a erros, principalmente, tá? Então, vamos subir o nível e ver como se faz um código de produção. Aqui nós vamos apresentar, aqui nós apresentamos o TaskUpdater, tá? Ele é um helper fornecido pelo... Vamos ver aqui. TaskUpdate. O TaskUpdate, pessoal, ele é um helper. Uma helper class fornecida pelo SDK.

**[09:17]** E a regra de ouro do protocolo da versão 1.0 se mantém. Nós ainda criamos e enfileiramos a task manualmente como o primeiro passo. Então, aqui. Vamos dar uma olhada aqui. A gente cria a task. Olha lá. EventKeyway. EventAdScoreKeyway. E aí, eu adiciono a task. Beleza, é manualmente então aí, assim, então vamos lá, é então a gente, a gente, nós inicializamos e passamos a fila de eventos e os aí diz da TESC e do contexto, tá? Beleza, o teste update. Olá, eu evento, o agir da TESC e o contexto, tá bom? E ele encapsula tudo isso para gente, tá? Ó, desse eu vou e agora todo aquele boilerplate de antes só abstraído para três metros extremamente limpos, né, que é o update start work, né? Aí ele faz aqui, ó, update de artefato, update complete, né? E, obviamente, se der problema, pede para você, que isso tá bem.

**[10:41]** Agora, vamos Agora nós vamos apenas trocar o alvo. O que eu vou fazer, pessoal? E agora a cereja do bolo. Onde tínhamos um simples ponto upper, nós plugamos uma chamada de verdade por uma LLM. E esse é o grande insight arquitetural do 8-way. O ciclo de vida é totalmente agnóstico da inteligência. Nós removemos o código determinístico, plugamos o MI-A generativo no meio do pipeline, e as bordas não precisam mudar absolutamente nada. Então, deixa eu inicializar esse outro servidor aqui. Deixa eu copiar aqui, tá, pessoal? Ele vai dar aqui no controle.

**[11:47]** Deixa eu ver se está baixinho, certo. Agora sim. Se eu voltar aqui no Strelitz, agora ele também enxerga. O segundo tá e também enxerga o segundo o Segundo a gente que tá na segunda porta então Ó agora nós nós trocamos apenas o alvo do Nosso cliente tá descoberta ativa já atualizou o Card tá com vocês podem ver aqui beleza é e vamos colocar um texto lá ó o Que é um e-jet card 10 palavras vamos colocar aqui ó nesse Caso é o cartão de dedicação profissional usado por Agentes imobiliários e vendedores tá Está aqui.

**[13:02]** O que é indicar dentro do Contexto do Protocolo A2A? Indicador digital que apresenta um agente A2A. Beleza. Então, Vamos dar uma olhada aqui no Lifecycle. Mesma coisa. Está vendo? Test Completed. E aqui o resultado. Beleza, pessoal? Então, essa foi a nossa aula de hoje aqui. O walkthrough no código. Espero que vocês tenham gostado.

---

← [Recap & Domínios (M5)](../m06-google-a2a/fc16-m06-a08-recap-dominios-m5.md) · [SSE e Webhooks no A2A](../m06-google-a2a/fc16-m06-a10-sse-e-webhooks-no-a2a.md) →
