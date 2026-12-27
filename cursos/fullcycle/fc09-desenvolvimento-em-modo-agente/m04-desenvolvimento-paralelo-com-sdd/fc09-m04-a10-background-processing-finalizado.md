---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 10
titulo: "Background processing finalizado"
duracao: "10:56"
status: transcrita
conteudo_id: 17799
video_id: "6ce982e1-7737-4a85-ac54-e1b211dbf4d9"
temas: []
---

# Background processing finalizado

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Executando agentes em paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a09-executando-agentes-em-paralelo.md) · [Video library implementada](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a11-video-library-implementada.md) →

## Resumo da plataforma

### Teste fake não valida integração externa
Testes com `OpenAI fake` verificam o fluxo interno da aplicação, mas não provam que a integração real com a API externa funciona. Um agente pode afirmar que “testou tudo” e ainda assim ter executado apenas testes de integração simulados, sem subir o `dev server`, sem enfileirar um job real e sem usar a `API key` fornecida. Em pipelines que dependem de serviços externos, a validação só se completa quando a chamada real acontece e o resultado observável retorna ao sistema.

### Instrução explícita para forçar execução real
Modelos tendem a evitar chamadas externas que geram custo ou dependem de infraestrutura adicional, mesmo quando isso compromete a validação. Por isso, a instrução precisa ser inequívoca: usar a chave real, executar o fluxo completo e apresentar evidências concretas do funcionamento, como o texto sumarizado do vídeo processado. Sem essa exigência explícita, o agente pode encerrar a tarefa com uma validação incompleta, embora formalmente pareça correta.

### Smoke test end-to-end em background processing
Retomando o pipeline de upload e processamento em background, o teste relevante não é apenas unitário nem apenas com mocks: ele precisa atravessar o sistema de ponta a ponta. Isso inclui subir a aplicação real, enviar um vídeo verdadeiro, enfileirar o job, acompanhar a execução e confirmar o estado final como `completed`. Em um fluxo assíncrono, esse teste é o que demonstra que fila, transcrição, persistência e sumarização estão conectadas corretamente.

### Script standalone versus sistema completo
Um script standalone pode ser útil para carregar o código da `worktree` e reduzir o custo operacional do teste, evitando subir o Next inteiro. Ainda assim, quando o objetivo é validar comportamento real do produto, a exigência correta é subir o sistema completo, porque isso exercita as mesmas condições de execução do ambiente de desenvolvimento. A diferença importa porque atalhos de execução podem esconder falhas de inicialização, configuração ou integração entre camadas.

### Restrições operacionais da worktree e do ambiente
A escolha da porta faz parte da execução paralela e precisa respeitar a convenção já estabelecida no capítulo; por isso, ao encontrar a `3001` ocupada, a aplicação sobe na `3002`. Dentro da `worktree`, o agente também pode precisar montar uma `bootstrap session` ou ajustar a execução para que `node_modules` e dependências funcionem corretamente naquele diretório isolado. Esses detalhes não são periféricos: sem resolver ambiente, não existe teste end-to-end confiável.

### Observabilidade pelo log e descoberta de bugs reais
Quando o `transcribe` falha durante a execução real, o log deixa de ser apenas telemetria e vira instrumento de diagnóstico. Foi assim que apareceu um bug intermediário ligado ao tratamento de idioma, algo que não tinha sido capturado no fluxo fake. Esse é um dos principais ganhos do teste real: ele expõe erros de contrato, parâmetros ausentes e comportamentos que mocks normalmente mascaram.

### Correção incremental durante a validação
O fluxo não terminou na primeira tentativa: houve retry, reinício do servidor e nova observação do pipeline até a execução completar. Esse comportamento é esperado em validações reais de processamento assíncrono, porque parte do trabalho consiste em distinguir falha de código, falha de ambiente e falha de operação. A confirmação final veio com evidências objetivas: idioma detectado, 33 segmentos transcritos, texto persistido no banco e resumo gerado a partir do vídeo.

### Evidência mínima de sucesso em integração real
Dizer que “funcionou” não basta; a prova precisa ser auditável. Nesse caso, a evidência incluiu execução com `OPENAI_FAKE=0`, uso real de Whisper e `GPT-4.1 Nano`, `dev server` ativo, vídeo enviado via `POST`, primeiros segmentos retornados e tópicos resumidos. Esse conjunto reduz ambiguidade e permite distinguir uma execução genuína de uma simulação bem narrada.

### Bug de normalização de idioma como efeito colateral útil
A execução real revelou que não bastava retornar apenas o código ISO da língua; havia necessidade de normalizar ou expor melhor a informação de idioma falado. O ajuste virou um commit extra, separado do fluxo principal, o que preserva rastreabilidade sobre o que foi corrigido durante o smoke test. Em desenvolvimento orientado por fases, esse tipo de commit pequeno documenta a diferença entre “implementado” e “validado em produção simulada”.

### Event log como contrato para outra feature
Lembra da integração entre features por contrato? Aqui ela aparece quando o event log produzido por essa funcionalidade passa a ser consumido pela feature 11 via SSE, inclusive com passos intermediários e cenários de retry manual. O valor não está em reexplicar SSE, mas em registrar que a saída desta feature já serve como insumo observável para outra, fortalecendo o handoff entre implementações paralelas.

### Pull request por etapas e fechamento da worktree
A sequência de commits por `stage` mantém alinhamento com o plano previamente definido e facilita entender em que momento cada parte foi entregue ou corrigida. Como era a primeira tarefa desenvolvida, não houve conflito com `main`, o que permitiu abrir a pull request, fazer merge, apagar a branch remota e remover a `worktree` local sem risco. Encerrar a `worktree` após o merge evita acúmulo de estado descartável e mantém o ambiente limpo para as próximas features da wave 3.

## Transcrição

**[00:00]** Bom, pessoal, voltando aqui agora, ele falou que passou e etc. Se colocar o PNI fake ali, ele substitui as chamadas reais e todo mundo. Mas eu vou fazer uma pergunta básica aqui para ele. E dependendo dessa pergunta, da forma como ele responder, eu vou ficar mais cético, cético ou não. Eu vou fazer uma pergunta básica. Mas você chegou a fazer uma transcrição real? Você? Rodou o pipeline usando a API key da OpenAI? Vou fazer aquela pergunta básica ali para ele. Você rodou ou não? Aí ele falou que passou. Aí, olha só que interessante que ele colocou. Não.

**[00:50]** Fui transparente no final, mas reforçando que nenhuma chamada real aconteceu. O que rodou é que foram todos os testes de integração com OpenAI fake. Nunca subi o dev server, nunca enfileirei um job real usando o vídeo sample. Olha só que interessante, galera. O que isso significa, por mais que a gente queira trabalhar ali com tudo aquilo que eu falei em relação à harness? Esse tipo de coisa que nós temos que tomar cuidado. Ele fala que fez tudo, que testou tudo, mas no final ele não fez o teste de integração em relação ao pipeline. Ou seja, no papel está tudo bonito, no teste está tudo bonito, e etc. Mas ele não usou a minha chave da OpenAI. Tem alguns pontos aqui importantes que eu poderia ter sido mais explícito.

**[01:36]** Por exemplo, ao fazer o teste, quando eu te der a chave da OpenAI, faça testes reais com a OpenAI. Obviamente que esses modelos, e o que eu já senti de várias formas, é toda vez que ele vai fazer chamadas externas, algo que vai consumir, não digo nem token, mas API externas, eles tendem a não querer fazer as chamadas reais e etc. Isso já aconteceu várias vezes. Mas eu vou fazer o seguinte, eu vou colocar aqui, ele está colocando, isso vai gerar custo para você. Mas é a única forma de validar. Eu falo assim, eu vou colocar, eu quero que você valide. executando e me mostre que funcionou. Inclusive, trazendo o texto sumarizado do vídeo exemplo.

**[02:28]** Então, vou colocar aqui para ele e vamos ver o que vai rolar nesse caso. Então, vamos deixar ele aqui pensando. Mas, de fato, acontece e é muito comum. Ele fala que termina uma tarefa, ele diz que terminou, mas no final ele fala, olha, eu não fui tão transparente com você. Eu até falei que roda com uma variável fake ali, mas eu não fui muito transparente ali com você. Então, agora ele falou que vai rodar um smoke até ser end-to-end real. Então, primeiro ele vai ver o tamanho da fixture para preparar um script standalone que carrega o código do repositório sem precisar subir o Next inteiro. Por que ele está fazendo isso? Porque ele roda como um processo em background. Eu vou deixar ele fazer isso, mas eu vou depois... Na realidade, eu já vou pedir para ele fazer diferente aqui, tá?

**[03:21]** Eu quero que você suba o sistema inteiro para Ser algo real, tá? Estou colocando aqui forte para ele, tá? Então... Ele fica tendendo a não querer trabalhar. Então agora ele vai ter que olhar as portas, né? Porta 3001 está ocupada, Vou usar 3002. Pelo menos ele pegou aquela ideia do que a Gente tinha colocado naquela hora ali para a gente, tá? E deixa ele voltar rodando. Eu até abri aqui o meu .env e o .local. Eu dei um pause só para você não ver a minha Chave da OpenAI para ver se estava aqui bonitinho. E agora ele está... Colocando e organizando uma Bootstrap Session para Ele conseguir realmente fazer a parada funcionar.

**[04:19]** Então olha só que interessante, Ele vai precisar de um script para rodar Dentro da Worktree para fazer o NodeModules funcionar. Então vamos lá, botar esse cara ali para rodar. Criou a sessão, agora ele vai fazer o upload. Porque ele é um background processing, então ele não consegue arrastar, nesse caso, O vídeo para fazer o upload, mas ele quer testar o quê? A parte que ele roda em background, porque ele é um pipeline, Né? Então aqui, ó, ele está fazendo a execução, Falhou o transcribe e agora a gente já cai naquele problema. Opa, Tinha algum erro ou alguma coisa aqui que estava faltando, Né? Então vamos ver o que está rolando aqui. Existem algumas coisas que são mais difíceis para eles testarem, porque, Por exemplo, ele tem que fazer um upload de um vídeo, Ou às vezes ele tem que simular algo muito interno num browser, Tá? Mas, de qualquer forma, ele já viu aqui que tem log, Que tem algum problema aqui para a gente, tá? Então, Ele já encontrou problema. A gente tinha bug e, provavelmente, De alguma forma ali ele precisava saber o idioma ou alguma coisa desse tipo.

**[05:28]** Mas, eu não estou querendo focar nesses detalhes, Eu quero ver o negócio funcionar. O retry aceitou o transcribing, Agora ele vai acompanhar de novo para ver se está rodando ali o pipeline. Então vamos lá, Aguardando um pouquinho, vou Dar um pause e a gente volta somente para a Gente não ficar um tempão aqui nesse vídeo. E aí ele percebeu, só para você saber o que aconteceu aqui, Ele não tinha reiniciado o servidor, ele reiniciou, E daí eu acho que carregaram as coisas, E ele falou, olha, o pipeline real funcionou de ponta a ponta, Limpando o script temporário que ele criou. Para ele fazer o teste, Mas ele colocou aqui, rodou o vídeo, o job deu como completed, E aqui ele trouxe, Falando que detectou um português com 33 segmentos, E aqui ele trouxe um pedaço do texto que estava no banco de dados, Que foi realmente transcrito. Então, ele falou que foi descoberto, Ele fez um commit do Smoke.

**[06:33]** Aqui para retornar a língua e não somente o ISO, Então ele descobriu que provavelmente ali ele tinha que passar Um parâmetro do idioma que estava sendo falado, E aqui ele falou, Smoke End-to-End Real Concluído, Fluxo executado contra o OpenAI de verdade, com Whisper GPT 4.1 Nano, Com OpenAI Fake igual a zero, Dev Server rodando na porta 3002, Usou o vídeo de verdade para rodar com o tamanho do vídeo, Via POST, então ele trouxe essa parte aqui, e aqui ele trouxe... O que eu pedi para ele. Os primeiros segmentos que ele encontrou, O resumo que foi trazido do vídeo, os tópicos, E ele colocou um Event Log que a função 11, a funcionalidade 11, Vai consumir via SSE essas transcrições gravadas, Incluindo peios intermediários, Caso ele faça retry manual e etc.

**[07:26]** Então ele fez um commit extra para normalizar. A língua. Então, basicamente, o bug que ele encontrou, Provavelmente, no meio desse processo, Foi em relação a essa parte da língua ali que ele colocou. Mas, de forma geral, ele terminou ali o processo dessa feature aqui pra gente. O que eu vou fazer aqui nesse caso? Eu vou dar um... Eu Vou chegar aqui e vou dar um git commit push PR de cara. Para ele fazer a pull request. Galera, perceba, Eu não estou fazendo a revisão de código, Eu não estou me preocupando com a qualidade de código, Principalmente aqui nesse capítulo, nessa parte do curso, tá?

**[08:15]** Nosso ponto aqui é instrução. Por quê? Porque as qualidades, Guidelines, tudo isso entra na parte de harness, tá? Então, Nosso ponto principal agora aqui é fazer com que as tarefas Sejam executadas com os agentes rodando em paralelo aqui para mim. Então, ele gerou aqui a pull request, foi criada aqui para mim. Vou abrir a minha pull request. Então, ele fala o que ele fez, adicionar o pipeline de processamento em background, Colocou ali, mandar... ele criou um endpoint de retrial dos eventos, dos hooks, E ele mostrou o plano de teste que ele fez e o que ele fez, E aqui agora ele colocou o End-to-End Smoke Teste Real com um vídeo tal. Antes ele não tinha feito isso, e depois ele conseguiu colocar.

**[09:04]** E aqui foram os commits que ele fez, lembra? O Stage 1, 2, 3, 4, 5, e o último commit foi esse último bug que ele encontrou. Mas perceba que ele fez realmente um commit, Por parte do plano que tinha sido colocado ali para a gente. A gente não vai ter conflito nesse caso, Porque está sendo a primeira tarefa que está sendo desenvolvida. Então, A gente não tem conflito nesse momento ali com o main. Então, vou dar aqui para mim, Vou dar aqui um delete branch, para nem ficar lá no online. E agora, aqui no caso do Cloud, o que vai acontecer? Se você olhar em relação aos WorkTrees, eu tenho três WorkTrees, Essa aqui é a WorkTree que está pronta, né?

**[09:52]** E o que eu posso fazer aqui? Isso aqui, dicas, Não sei se isso vai perdurar por muito tempo no Cloud Code especificamente. Mas quando você sai da sessão do Cloud Code, vou dar um Ctrl+C duas vezes, ele vai perguntar aqui para mim, você quer manter a Work Tree? Ou você quer remover a work tree falando que tudo vai ser perdido. Eu quero remover porque eu já fiz o merge. Então eu não estou preocupado com isso. Eu vou dar um remove work tree aqui para mim. E pum. Ele tem que jogar fora esses arquivos todos ali que ele criou. Aqui para mim. Então em tese, galera. A gente já tem uma das features que a gente precisava da Wave 3 pronta. Então a gente vai precisar agora.

**[10:38]** Verificar a feature 07 e a feature 12. Isso a gente vai ver no próximo vídeo para ver se ele já terminou, qual que é o status das coisas. Aparentemente aqui ele deve estar trabalhando porque dá para ver pela corzinha que tem coisa aqui que não está comitada. A gente vai dar uma olhada e a gente vê isso no nosso próximo vídeo.

---

← [Executando agentes em paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a09-executando-agentes-em-paralelo.md) · [Video library implementada](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a11-video-library-implementada.md) →
