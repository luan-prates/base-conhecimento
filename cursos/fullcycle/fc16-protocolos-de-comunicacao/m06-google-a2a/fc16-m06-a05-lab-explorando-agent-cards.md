---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 5
titulo: "LAB: Explorando Agent Cards"
duracao: "11:16"
status: transcrita
conteudo_id: 18617
video_id: "68e31da4-5324-4f18-8281-1155e39cc729"
temas: []
---

# LAB: Explorando Agent Cards

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [Ciclo de Vida da Task part 2](../m06-google-a2a/fc16-m06-a04-ciclo-de-vida-da-task-part-2.md) · [LAB: Explorando Agent Cards 2](../m06-google-a2a/fc16-m06-a06-lab-explorando-agent-cards-2.md) →

## Resumo da plataforma

### Setup do laboratório
O laboratório sai da teoria e entra no tráfego real de protocolo: dois agentes de e-commerce sobem localmente, publicam seus contratos e recebem chamadas A2A de verdade. O ambiente depende do A2A SDK na versão 1.1, além de LangGraph e Streamlit para a camada de orquestração e visualização. Como os testes usam modelos reais, o `.env` precisa conter uma chave de API válida; sem isso, o fluxo falha antes mesmo da integração entre agentes. O uso de `uv` acelera instalação e execução, o que reduz atrito em um lab com múltiplos processos.

### Estrutura do repositório e papéis dos diretórios
A pasta `source` concentra os agentes especialistas, mantendo o código de domínio separado dos clientes de teste e orquestração. Já a pasta `client` contém um script de baixo nível para chamadas JSON-RPC diretas e scripts mais altos para coordenação multiagente com LangGraph e Streamlit. Essa separação importa porque permite validar o protocolo em duas camadas: primeiro a borda A2A pura, depois a composição assistida. Quando o teste falha, essa divisão ajuda a localizar se o problema está no contrato do agente, no transporte ou na orquestração.

### Subida local dos agentes e topologia operacional
O cenário usa dois processos independentes, um para logística na porta 9001 e outro para estoque ou suporte na 9002, reproduzindo a mesma separação que seria usada com containers em produção. A semelhança arquitetural com AWS ou GCP não está no provedor, mas no isolamento entre serviços e no contrato público exposto por cada agente. Se aparecer `address already in use`, o problema não é do protocolo, mas do ambiente local; `lsof -i :9001` ou equivalente resolve o conflito identificando o processo ocupando a porta. Esse tipo de debug operacional é parte da conformidade prática do lab, porque um agente indisponível invalida toda a cadeia de descoberta.

### Rota do Agent Card na versão 1.1
Retomando a descoberta padronizada já conhecida, o ponto crítico aqui é a mudança de rota mencionada no laboratório. O caminho esperado passa a ser `/.well-known/agent-card.json`; usar variantes antigas como `agent.json` quebra a descoberta automática e normalmente retorna 404. A mudança parece pequena, mas afeta qualquer cliente, script de teste ou orquestrador que dependa da convenção exata. Em protocolo, nomes de rota fazem parte do contrato tanto quanto os campos do JSON.

### Edição de skills no Agent Card
O Agent Card já foi definido anteriormente; o avanço aqui é tratá-lo como contrato executável que precisa refletir a capacidade real do agente. No laboratório, o array de `skills` começa vazio e deve ser preenchido com a skill `rastrear-pedido`, alinhando o que o agente anuncia com o que ele realmente processa. Se o nome da skill estiver incorreto, o problema não aparece só como erro semântico: ele pode impedir descoberta útil, roteamento correto e testes automatizados. Orquestradores não inferem intenção do código-fonte; eles leem o contrato publicado.

### discovery.py e chamadas A2A puras
O `discovery.py` existe para mostrar o protocolo sem abstrações de framework na borda do cliente. O fluxo começa com `sendMessage`, enviando a mensagem do usuário dentro de `params`, e continua com polling em `getTask` até a Task sair de `submitted` ou `working` para `completed`. Isso evidencia que a resposta final não precisa vir na primeira chamada e que o resultado formal aparece em `artifacts`, não perdido no histórico conversacional. A alternativa para esse acompanhamento seria streaming ou webhook, já vistos antes; aqui o foco é dominar o caminho mais explícito para inspeção manual e debug.

### Sequência sendMessage → getTask → artifact final
A primeira resposta do servidor não entrega o rastreio pronto; ela devolve a identidade da execução para que o cliente acompanhe o lifecycle. O polling em `getTask` deve observar `status.state` até o estado terminal esperado, sem assumir que o processamento será instantâneo. Quando a Task completa, o dado útil precisa estar no `artifact`, porque esse é o entregável consumível por outros sistemas do fluxo. Se o cliente procurar o resultado apenas em mensagens intermediárias, a integração fica frágil e desalinhada com o contrato do protocolo.

### Integração com LangGraph e Streamlit
Retomando o mesmo cenário de logística e estoque, a camada com LangGraph não substitui o protocolo; ela automatiza a decisão de qual agente chamar e em que ordem. O Streamlit entra como superfície visual para observar esse encadeamento, o que facilita validação funcional e demonstração do fluxo multiagente. Essa composição só funciona de forma previsível porque cada agente publica um contrato legível por software e responde de forma consistente ao ciclo de Task. O ganho arquitetural está em trocar coordenação ad hoc por orquestração baseada em contratos públicos.

### Verificação automatizada do laboratório
O script `verify_lab.sh` sobe os agentes em background, espera a disponibilidade das portas, valida a publicação dos Agent Cards e executa testes end-to-end com `pytest` e o pipeline de discovery. Esse tipo de automação transforma o laboratório em um teste de conformidade operacional, não apenas em uma execução manual bem-sucedida. Se o resultado esperado não vier, o primeiro suspeito costuma ser typo em `skills`, rota incorreta do card ou falha de inicialização do ambiente. Um “4 de 4 verde” significa que descoberta, execução e consumo do resultado estão coerentes ponta a ponta.

### Checklist de debug e conformidade do executor
Um executor A2A precisa respeitar a ordem dos eventos: o primeiro item emitido deve ser a `Task`, e só depois podem vir atualizações de estado. Se o agente emite `working` mas nunca publica `completed`, o cliente fica preso em polling infinito, o que denuncia erro de implementação e não de transporte. O bloco `try/except` em `execute` evita que exceções internas virem silêncio operacional, convertendo falhas em `failed` observável pelo cliente. Além disso, o método `cancel` deve existir mesmo quando a lógica de cancelamento ainda não foi implementada, porque a conformidade da interface também faz parte do contrato.

### Evoluções relevantes da especificação para codificação
A passagem das versões iniciais para a linha 1.x afeta a implementação porque o Agent Card passa a expressar mais de uma interface, além de suportar `extendedAgentCard` e modos padrão de entrada e saída. Múltiplas interfaces permitem expor bindings diferentes sem duplicar a identidade do agente. O card estendido resolve o problema de catálogos públicos incompletos em ambientes empresariais, onde certas skills só devem aparecer para clientes autenticados. Já `defaultInputModes` e `defaultOutputModes` reduzem ambiguidade sobre MIME types aceitos e produzidos, o que melhora interoperabilidade antes mesmo da primeira chamada.

## Transcrição

**[00:00]** Pessoal, agora nós vamos para o lab, e nesta etapa nós vamos rodar o laboratório completo. Então, notem que não estamos usando agentes genéricos de resumo, estamos seguindo o nosso cenário de e-commerce dos demais labs. O primeiro passo é o setup, instalando o SDK, depois vamos subir os dois departamentos, que é a logística na porta 9001 e o suporte na 9002. E no passo 3, provamos que eles serão... que eles estão vivos inspecionando os agent cards. E no passo 4, sujamos as mãos, tá? No bom sentido, né? Usamos o discovery.py para fazer requisições A2A puras usando o JSON-RPC, que é o SendMessageGetTask. E no último passo, elevamos o nível, conectamos um orquestrador construído em LingGraph, rodando no Strelit, que vai coordenar chamadas para esses dois agentes automaticamente.

**[00:53]** Vamos lá? Bem, então... Pessoal, qual é a grande sacada de hoje? O protocolo Letway nada mais é do que a lógica de descoberta que vimos no MCP, só que aplicada a interlocutores independentes e com memória, que são os nossos agentes. O agent card diz que ele é capaz e o JSON-RPC faz o handshake e gerencia a tarefa. É uma dica de ouro para quem for tech lead. Quando construírem isso em produção, não tentem modelar o envelope JSON-RPC ou o Zenon na mão. Insisto no uso do SDK oficial do H2A, que agora já está na versão 1.1, inclusive, para brindar comunicação entre as equipes. Então, os pré-requisitos para hoje incluem o nosso amado H2A SDK atualizado para a versão 1.1, mas além dele, precisamos instalar o Link Graphistry Elite, que aqui nesse laboratório é usado para a gente poder ter...

**[01:49]** uma melhor visibilidade do que está acontecendo. Então, felizmente, já deixamos tudo pronto no requirements.txt para vocês. Basta vocês também verem o readme lá. E além disso, lembre-se, os laboratórios da setup não possuem mais versão mockable. Na verdade, a gente precisa colocar a API real no .env. Então, enfim, pessoal, a sugestão é pegar uma API da Antropico, como eu fiz, uma API do modelo mais barato, funciona super bem. E fico atento às mudanças na rota do agent card que ocorreu na versão 1.1, né? Se vocês tentarem acessar /elnom/agent.json, né? Vai dar 4004. O correto agora possui hífen, que é agent-card.json, tá?

**[02:36]** Uma mudança simples, uma pequena mudança, tá? Mas que no final impacta muito o resultado. Bem... Aqui, pessoal, vamos nos familiarizar com o campo de batalha. Note que para deixar o repositório dos padrões da indústria, todos os códigos foram, fontes do laboratório, foram encapsulados dentro dessa pasta source, como também nos demais labs. Lá nós temos os nossos especialistas de e-commerce, que é a logística e estoque. Na pasta cliente temos três arquivos. Um script puro para rodar o JSON e o IPC no braço. e dois scripts que rodam a extração multiagente de forma super robusta. Usando o LangGraph e a interface visual do Streetlit. Para fazer o setup, vamos usar a ferramenta UV, que é absurdamente rápida.

**[03:24]** E como agora nossos testes validam com o sistema com LLMs de verdade, não se esqueçam de configurar o .wav com a sua chave de API. Aqui, pessoal, nós vamos dar vida aos nossos agentes de e-commerce. Lembre-se que os arquivos agora ficam dentro da raiz só, como eu já falei. Então, abram dois terminais separados. No primeiro, subiremos a logística na porta 9001 e no segundo, o estoque 9002. E uma dica clássica, tá? Se vocês tomarem o erro address already used, significa que tem algum outro laboratório rodando nessas portas. Talvez vocês esqueçam do módulo passado ligado. Então, use o comando... LSOF -i :9001 para descobrir quem é e mate o processo, tá? Tipo assim.

**[04:14]** O que estamos simulando aqui com os dois processos UV-Corn locais é exatamente a mesma topologia que usaríamos em produção na AWS ou no GCP, enfim, com dois containers independentes atrás de um load balancer. A arquitetura é idêntica, tá? Bem, e aqui está o documento de identidade do nosso agente logístico, o famoso Agente Card. Se vocês derem um simple call na porta 9001, no perfil padronizado, ele vai cuspir esse JSON para vocês. Notem o campo name acusando que ele é o agente logístico. Mas a verdadeira mágica acontece no array de skills. O código inicial do laboratório de vocês está com o array vazio. Tem tudo lá, tá? E a missão de vocês é justamente inserir o skill para o ID Rastrear.

**[05:02]** Com ID Rastrear pedido. Lembre-se da regra de ouro que vimos na teoria. É este JSON que atua como contrato universal. O orquestrador não faz a menor ideia de qual linguagem vocês usaram para programar a logística. Ele simplesmente lê o Agent Card e entende na hora que o agente aceita JSON RPC e sabe fazer rastreio. E aqui a gente chega no coração da aula, que vocês estão vendo na tela, o gateway puro, sendo dissecado através de um simples comando curl. É aqui que vocês entendem que não tem mágica. É só JSON ou RPC trafegando sobre o HTTP. A primeira etapa é invocar o método sendMessage. Note a estrutura. Envelopamos a mensagem do usuário perguntando sobre o pedido 123 dentro da propriedade params e batemos na porta da logística.

**[05:49]** O servidor não nos dá a resposta final. Ele nos devolve a task no estado task underscore state underscore submitted. E a segunda etapa? Nós entramos em um loop de pooling chamando o método getTask até que o status .state mude para task .state underscore completed. Quando isso acontecer, o resultado não virá solto, ele virá fortemente tipado dentro de um artifact. A missão de vocês no laboratório é abrir o discovery.py e codificar exatamente essa estrutura de um NPC no Shudu 1 e 2. E para fecharmos a etapa prática do nosso laboratório 2A puro, com chave de ouro, temos o nosso script de verificação automatizado. Enfim, que é o verify underscore lab ponto sh.

**[06:37]** O que esse script faz? Ele sobe os dois agentes da background, pinga a porta destes aguardando os JSONs dos agent cards e depois roda todo o nosso ecossistema de testes end-to-end com o PyTest. E o pipeline do discovery, obviamente. Se o terminal de vocês baterem 4 de 4 verde, sintam-se abraçados, tá? Vocês acabaram de provar que conseguem conectar múltiplos agentes conversando via JSON RPC de forma padronizada. Se não passar, dê uma olhada atenta e se não sobrou nenhum typo no nome das skills, tá? E com isso a gente termina o módulo 5. E para fecharmos nossa aula, antes de colocar a mão na massa, eu trouxe um cheat sheet de debug, tá? Esqueceu um agente rodando na outra aula, mata a porta 9001. Não ativou o .env ou não rodou o uvicorn install, o Python não vai gritar que não acha o SDK.

**[07:30]** Está tomando 404 no edit card? Lembre-se do if agent-card.json. O discover.py ficou no loop infinito? Certeza que no código de seu agente você enfileirou o evento de working, mas esqueceu de enviar o evento final completed no agent executor. Tomou a temida invalid agent response error? A especificação A2A V1.0 é linha dura. No padrão B, o absolutamente primeiro evento que o seu agente deve cuspir na fila é o objeto task. Você não pode mandar um status update antes de declarar qual é a task. Se fizer isso, o SDK quebra sua resposta para proteger o cliente. Agora, pessoal, a gente vai dar uma olhada debaixo do capô.

**[08:18]** A especificação 8-way evoluiu da versão 0.3, que era o rascunho, para a versão 1.0, que é production-ready. O que mudou na anatomia do identificar, que afeta a forma como codificamos, primeiramente, é o suporte de interface. Antes, o agente só tinha uma URL global. Agora ele pode falar de JSON RPC com RL e JRPC em outra. O cliente que se vire para escolher. Segundo, a flag extended agent card. Em cenários empresariais, como faremos no módulo 6, o agent card público esconde as skills secretas e o cliente autenticado pode pedir o card estendido com o catálogo completo.

**[09:05]** E terceiro, que é o default input modes e o default input modes. Agora a gente deixa claro quais MIME types, como text/plain ou application/json, ele aceita mastigar e que ele vai cuspir de volta. E para fecharmos a teoria do lab, se vocês estiverem fazendo code review de agent A2A nas empresas de vocês, esse é o checklist de ouro. Número 1, se o desenvolvedor enfileirar qualquer coisa antes de enfileirar o event task, reprove a PR. Número 2. Nada de inventar estado como processando o passo 2. A especificação exige os 8 estados fixos. Se quiser detalhar o que está rolando, use o campo de texto do status update. Número 3. Sempre blindem o execute, tá gente? Como com o bloco de try-except.

**[09:54]** Garantindo que se tudo explodir, A gente avisa o cliente com o task state failed. E número 4, O método cancel é obrigatório, Mesmo que seu agente não saiba como abortar a operação e a função fique só com o pass. Se você declarar o método, o servidor nem compila. Pessoal, então chegamos ao final do nosso laboratório, tá? E eu vou repassar agora com vocês. Obviamente, vocês vão dar uma pausa no vídeo. Eu vou voltar lá para o código, tá? Mas antes de eu ir para o código, pessoal, Eu quero que vocês levem para casa e apliquem nas empresas de vocês amanhã de manhã, tá? Nós subimos dois especialistas de e-commerce usando o 8-way SDK atualizado. Nós vimos como a especificação força é descoberta através de agent card, agent-card.json.

**[10:44]** Que obrigou a gente a usar o ré dentro em baixo e como diz o RPC e fui, é fui no sem mestre de para o get task e mais do que isso nós, nós pegamos essa complexidade inteira usando o orquestrador do link greve. Lembre-se na nossa frase âncora para o mundo, muita gente antes de você se preocupar qual usar, preocupa-se com o protocolo, tá bom? É isso aí pessoal, agora, né? É É o momento em que eu vou migrar para o IDR e nós vamos continuar de lá, tá bom?

---

← [Ciclo de Vida da Task part 2](../m06-google-a2a/fc16-m06-a04-ciclo-de-vida-da-task-part-2.md) · [LAB: Explorando Agent Cards 2](../m06-google-a2a/fc16-m06-a06-lab-explorando-agent-cards-2.md) →
