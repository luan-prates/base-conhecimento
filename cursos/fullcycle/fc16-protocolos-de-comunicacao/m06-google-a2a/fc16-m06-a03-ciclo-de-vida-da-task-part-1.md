---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Protocolos de Comunicação"
modulo: "Google A2A"
aula: 3
titulo: "Ciclo de Vida da Task part 1"
duracao: "06:52"
status: transcrita
conteudo_id: 18615
video_id: "ec59188c-a34d-452e-9663-0ed0309db77c"
temas: []
---

# Ciclo de Vida da Task part 1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Protocolos de Comunicação](../fc16-protocolos-de-comunicacao.md) › [Google A2A](fc16-m06-google-a2a.md)

← [Agent Cards e Descoberta](../m06-google-a2a/fc16-m06-a02-agent-cards-e-descoberta.md) · [Ciclo de Vida da Task part 2](../m06-google-a2a/fc16-m06-a04-ciclo-de-vida-da-task-part-2.md) →

## Resumo da plataforma

### Task como unidade operacional persistente
A Task é a camada operacional que transforma uma solicitação entre agentes em uma execução rastreável, com identidade, histórico, estado e entregas formais. Retomando a ideia de Task já estabelecida, o ponto novo aqui é tratá-la como objeto persistente, e não como chamada efêmera. Isso permite acompanhar progresso, pausar o fluxo quando faltar insumo e distinguir conversa intermediária de resultado consolidado. A estrutura mínima gira em torno de `id`, `status`, `messages` e `artifacts`, porque esses campos sustentam identificação, observabilidade, histórico e saída final.

### Quatro pilares operacionais da Task
O lifecycle da Task pode ser entendido por quatro pilares. O primeiro é a máquina de estados, que define em que momento a execução está e quais transições são válidas. O segundo é o conteúdo conversacional, formado por `Message` e `Part`, que carrega texto, arquivos e dados estruturados no mesmo fluxo. O terceiro é `artifacts`, usado para separar o produto final do ruído da interação. O quarto pilar cobre fluxos avançados, como streaming e interações multi-turno, que dependem diretamente dessa base operacional.

### Fases lógicas dos estados
Os oito estados se organizam em quatro fases lógicas: submissão, atividade, interrupção e terminal. `submitted` marca que o pedido foi aceito no protocolo, mas ainda não entrou em processamento efetivo. `working` representa execução ativa, com inferência e consumo computacional. `input-required` e `auth-required` interrompem o fluxo para aguardar ação externa; `completed`, `failed`, `canceled` e `rejected` encerram a Task de forma definitiva.

### Grafo de transição da Task
A Task nasce em `submitted` e segue para `working` quando o agente inicia o trabalho, ou para `rejected` quando a solicitação é recusada antes da execução. A transição para `input-required` ou `auth-required` só é válida a partir de `working`, porque a interrupção pressupõe que a execução já começou e encontrou um bloqueio operacional. Quando o cliente envia o insumo faltante no mesmo contexto, a Task retorna para `working`. Estados terminais não voltam para estados ativos, o que preserva consistência de histórico e simplifica observabilidade.

### Cancelamento como atalho operacional
`canceled` funciona como uma rota de escape acionada pelo cliente para interromper a execução antes do término natural. Ele não depende de a Task chegar a `failed` nem de o agente concluir o trabalho, porque sua função é encerrar o processamento de forma explícita e segura. Esse atalho é importante em integrações reais, nas quais timeout de negócio, desistência do usuário ou mudança de contexto exigem parada imediata. O efeito prático é evitar processamento desnecessário e manter o estado final semanticamente claro.

### Message como turno e payload unificado
Cada `Message` representa um turno da interação, com papel explícito de `user` ou `agent`. O avanço aqui não está em redefinir `Message`, mas em entender que ela serve como envelope para um payload composto, capaz de reunir diferentes tipos de conteúdo na mesma troca. Em vez de espalhar contexto em múltiplas chamadas paralelas, o protocolo permite enviar texto, arquivos e dados estruturados juntos. Isso reduz fragmentação e facilita a correlação entre instrução, insumos e resposta.

### Tipos de Part: texto, arquivo e dados estruturados
`textPart` carrega linguagem natural e instruções discursivas. `filePart` referencia objetos externos, como imagens, vídeos e PDFs, normalmente por URL, para que o agente consuma conteúdo não textual sem quebrar a semântica do protocolo. `dataPart` transporta JSON estruturado, útil para parâmetros, flags, campos de controle e dados que precisam ser interpretados de forma determinística. A combinação desses tipos cria um payload unificado, no qual prompt e estrutura convivem no mesmo turno.

### Artifacts como entregáveis finais
`artifacts` separam o resultado consolidado da conversa intermediária que ocorreu durante a execução. Essa distinção importa porque nem toda `Message` produz valor final; muitas apenas negociam contexto, pedem insumos ou registram passos transitórios. Ao indexar os entregáveis em um campo próprio, a Task facilita consumo posterior, auditoria e integração com sistemas que só precisam do produto final. Retomando o cenário de colaboração entre agentes, é aqui que a execução deixa de ser apenas diálogo e passa a expor saída formal.

## Transcrição

**[00:01]** Pessoal, bem-vindo a mais uma aula. Nesse caso, nós vamos falar sobre o ciclo de vida da TASC do ecossistema A2A. Nas aulas anteriores, nós discutimos profundamente a questão de agentes, descoberta e funcionamento do Agent Cards. Hoje, nosso objetivo é essencialmente prático. Vamos entender o que acontece a partir do minuto em que o agente aceita e inicia uma nova solicitação. Onde essa execução mora? E a resposta é a TASC. Uma task é um container estrutural onde o pedido de um usuário ganha identidade rastreável, um ciclo de estados bem definidos e um local para entregas formais. Nos próximos minutos, nós vamos mapear juntos três componentes primários. Primeiro, os oito estados operacionais de uma task. Segundo, as partes.

**[00:50]** Segundo, as partes, que são nossas engrenagens de texto, arquivos e dados. E terceiro, a diferença crucial entre a comunicação intermediária e os artifacts, que são os entregáveis finais. A meta central é garantir que você adquira um modelo mental maduro para desenhar integrações limpas, ler logs e debugar o comportamento do agente sem atritos técnicos. Então, primeiramente, o que é uma task do ponto de vista do ecossistema A2A? Ou seja, uma task organiza e encapsula o documento trabalhativo. Nós a desdobramos em quatro pilares para facilitar o desenvolvimento. O primeiro pilar são os estados oficiais. Eles representam o momento operacional exato da tarefa e gerenciam as regras rígidas do que é ou não é permitido na transação do fluxo.

**[01:42]** O segundo pilar cobre as mensagens e partes, que nada mais são do que blocos atômicos que combinam textos, arquivos binários e JSON em um único trânsito bidirecional. O terceiro ponto trata dos artifacts, os nossos produtos finais, separando o que é ruído conversacional do que é valor consolidado. E o último pilar será o de fluxos avançados, onde abordaremos ferramentas potentes de streaming e interações multiturno para lidar com gargalos onde a máquina precisa pedir nossa ajuda para continuar operando. A arquitetura do H2A não trata requisições como fluxos voláteis. Pelo contrário, a TESC é desenhada como uma unidade de trabalho persistente. Pense nela como uma sessão colaborativa. O cliente gera a ordem, o agente assume o volante e ambos monitoram o progresso continuamente.

**[02:34]** Na engenharia dessa API, cada objeto task possui propriedades obrigatórias. Temos o ID como chave de identificação absoluta, o status como seu carimbo de tempo indicando o exato andamento, as mensagens que retêm cada etapa de troca de contexto no histórico e os artifacts que indexam o trabalho gerado. Na prática, a sua aplicação criará tasks via métodos de send, fará a sondagem do progresso usando chamadas periódicas de GET. E caso seja necessário abortar a execução prematura, acionará o método formal de cancelamento, garantindo o encerramento seguro. A estabilidade de qualquer integração depende do monitoramento preciso e de transações. O H-Way formaliza isso via TaskState. Ao longo de sua...

**[03:23]** da sua implementação, você verá oito estados atuando em quatro fases lógicas. A operação inicia na fase de submissão. O task state submitted, ou só para fins de simplificação, submitted, confirma que o pedido foi validado, embora o agente não tenha começado o trabalho bruto. Logo, evoluímos para a fase ativa, com o estado working, o momento onde o gasto computacional e a inferência acontecem. Porém, se o modelo atingir um impasse por falta de contexto, a task entra na fase de interrupção, acionando o status inputRequired ou offRequired para aguardar a ação do cliente. Superadas essas fases, chegamos aos status terminais, completed para sucessos absolutos, failed para exceções críticas ou canceled para decisão ativa do cliente e rejected por bloqueios do próprio agente.

**[04:17]** Lembre-se, estados terminais são definitivos. O ciclo ali encerra sem margem para regressão estrutural. Dominar as regras de trânsito entre estados separa integrações frágeis e singulares de sistemas resilientes. Este slide representa o grafo oficial do A2A. Toda task parte de submitted e avança para o working quando aceita ou cai direto para rejected se for negada previamente. Durante a fase working, e somente nela o agente pode transacionar o status para input required ou off required, sem faltar insumo. Esse é o mecanismo de pausa desenhado organicamente.

**[05:03]** Assim que o cliente fornece a peça faltante respondendo no mesmo turno, a task volta automaticamente para a trilha ativa de work. No desfecho do ciclo, o processo desce aos portões terminais de Completed ou Failed. Note que estados terminais não retornam para processos ativos sob nenhuma circunstância. Apenas o estado de cancelamento funciona como atalho livre de escape. O Cancelled age como um disjuntor remoto que pode ser disparado pelo cliente a qualquer segundo para paralisar a engine ativa imediatamente. Superamos a máquina de estados. Chegou a hora de observar a anatomia do transporte, as nossas messages e paths.

**[05:50]** Dentro do A2A, a message isolada representa um turno discursivo. O papel dessa mensagem é delimitado explicitamente como usuário para o cliente ou agente para IA. Contudo, em vez de passar textos puros, como vemos em modelos de chat simples, a plataforma empacota o contexto das chamadas partes, que agem como as verdadeiras moléculas de dados. Nós usamos textPart para comandos em linguagem natural, implementamos filePart quando precisamos referenciar vídeos. Imagens e PDFs diretamente de buckets via URL. E nós ancoramos a confiabilidade no data-part, Injetando chaves de formato JSON puro para direcionar o comportamento estruturado.

**[06:38]** Essa flexibilidade elimina requisições fragmentadas. O desenvolvedor injeta o prompt de texto e o arquivo JSON com os parâmetros de um payload unificado, Empurrando o lote completo num único turno de mensagem.

---

← [Agent Cards e Descoberta](../m06-google-a2a/fc16-m06-a02-agent-cards-e-descoberta.md) · [Ciclo de Vida da Task part 2](../m06-google-a2a/fc16-m06-a04-ciclo-de-vida-da-task-part-2.md) →
