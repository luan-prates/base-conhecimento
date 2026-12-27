---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 9
titulo: "Pipeline de Segurança pt3"
duracao: "12:21"
status: transcrita
conteudo_id: 18528
video_id: "bb1eea97-f0cd-4cb2-8774-d3cb131ba345"
temas: []
---

# Pipeline de Segurança pt3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Segurança pt2](../m03-ci-cd-seguranca/fc15-m03-a08-pipeline-de-seguranca-pt2.md) · [Pipeline de Segurança pt4](../m03-ci-cd-seguranca/fc15-m03-a10-pipeline-de-seguranca-pt4.md) →

## Transcrição

**[00:00]** Antes da gente rodar esse agent, deixa eu mostrar para vocês como eu falei aqui que a gente vai usar o LM Studio. Vocês podem usar qualquer outro serviço aí que vocês tenham disponível, mas se vocês tiverem uma máquina aí que consiga rodar algum modelo e quiserem rodar eles open source, nós temos a possibilidade aqui de rodar o LM Studio. Deixa eu mostrar aqui. Então basicamente essa aqui é a carinha do LM Studio. Como funciona, tá gente? Basicamente, a gente tem esse último botãozinho aqui, dessa barra lateral, a possibilidade de baixar vários modelos open source direto lá dentro do Hugging Face. Então, eu estou usando um modelo um pouco mais leve aqui, que não é tão pesado, que é esse 3.5 35B com... A3B aqui, que ele ativa menos parâmetros para rodar e vai ativando à medida que for necessário os outros parâmetros.

**[00:55]** Está até aqui como Downloaded. Então, esse modelo pesa 29 GB. Quando eu subir ele aqui, ele vai consumir da minha máquina 29 GB. Deixa eu puxar aqui a telinha para vocês verem. Ele está rodando agora. Deixa eu fechar aqui. Tirei ele, estava rodando o modelo. Vamos lá, deixa eu puxar a telinha aqui de monitor para a gente. Então aqui vocês viram que o modelo estava rodando, minha máquina tem 48 GB disponível, e o modelo aqui eu acabei de tirar ele, de fazer o eject dele, e o serviço desceu aqui para estar usando agora 17 GB, basicamente do meu sistema operacional. Então agora vamos subir aqui no LM Studio.

**[01:44]** Nosso modelo, que basicamente tem alguns outros baixados aqui, mas a gente vai subir esse Queen 3.5 de 35 bilhões, de 35 bilhões de parâmetros, tá? Acho que pode ter cortado um pouquinho aí, mas é de 35 bilhões de parâmetros, ok? Então vamos subir esse modelo aqui. Vamos usar aqui o GPU Offload, basicamente a quantidade de GPUs que ele pode usar ali. E vamos subir aqui o contexto dele para 10 mil, para ele caber. A nossa análise aqui legal e vamos dar um colocar 10 mil redonda aqui fica mais fácil 10 mil toques então ele consegue 10 mil toques aí é na verdade é para receber os parâmetros que a gente gerar lá no Sonar e no Trf, beleza? Vamos dar um logo de modos, o modo tá carregando, ok? Temos um modelo pronto aqui para usar.

**[02:40]** Se vocês notarem, o meu consumo de memória já subiu aqui para 44 GB. Beleza? Então, vamos iniciar o novo chat, só para a gente fazer um teste aqui. Vamos selecionar esse modelo. Vamos falar, dá um olá aqui. Olá. Infelizmente, essa tela aqui, eu não consigo... Deixa eu ver se eu consigo dar um zoom. Ah, eu consigo dar um zoom nessa tela. Aí fica melhor para vocês. Ele está aqui pensando, fazendo o think. E eu mandei um olá para ele. Ele está pensando aqui um punhado para me responder. Mandou um olá. Como posso te ajudar? Vou mandar aqui para ele. Você pode me contar uma piada? Ó. Então ele vai pensar de novo. Isso tudo rodando localmente, tá, gente? Então a gente tem aqui o consumo da nossa GPU aqui.

**[03:30]** Então... Pensando, tá pensando. Daqui a pouco ele dá a resposta. Você consegue acompanhar aqui no fim que ele tá gerando, né? De pensamento. Então ele... De acordo com o que você manda ali e pensou. Então, claro que sim, eu chamo você. O que o zero diz para o oito? Contou uma piadinha aqui sem graça. Mas a gente está rodando um modelo localmente e é o modelo que a gente vai usar para fazer a análise lá dentro do nosso serviço. Ok? Do nosso agent, no caso. Então, vamos lá. Vamos voltar aqui. Aqui a gente está dentro do GitHub. Vamos voltar aqui no nosso code. A gente, por último, tinha esse script aqui, que é o nosso prompt para gerar o agent.

**[04:21]** O agent está gerado, já está aqui disponível. Então, a próxima etapa é a gente conseguir gerar a parte do workflow, do security workflow. Então, essa parte do security workflow é onde a gente vai gerar a pipeline. que vai executar o Trivy e vai executar o SonarQube e vai dar o resultado para o nosso agent atuar. Legal? Então, vamos de novo aqui no OpenCode. Na verdade, deixa eu vir aqui para mostrar para vocês o prompt. Deixa eu copiar o prompt aqui. Está dando problema para copiar, gente. Espera aí. Dá um minutinho. Vamos lá. Aí, o prompt está aqui. Vamos lá.

**[05:07]** Então, gere um workflow. Vamos colocar aqui um... um warp aqui, quebrar a linha, gera um workflow, o pipeline de segurança, o workflow roda um pull request, roda em pull request para a branch main e executa três jobs, só na kube-scan, tree-scan e security-agent. Então ele vai executar esse aqui, esse aqui e esse aqui por último, esses dois em paralelo. Alguns contextos do repositório, Python, FastAPI e assim por diante. O workflow deve incluir, por request, os jobs. Job 1, SonarQube scan. Legal? Job 2, Preview scan, que vai fazer os scans de vulnerabilidade do nosso código.

**[05:54]** E o SonarQube também vai fazer alguns scans. O job 3 é o security agent, que a gente vai executar o arquivo .py. Aqui, se você ver, vai ter um pip style, GitHub, OpenAI, basicamente o código que ele vai precisar executar ali para fazer a chamada do nosso security agent. As condições, que um vai dependendo do outro ali, e os requisitos. No final, ele vai gerar um YAML com workflow sem explicação adicional. Então, vamos copiar esse prompt aqui. Lembrando, tá, gente? Todos esses prompts aqui vão estar disponíveis para vocês e vocês podem colocar ele como skills também dentro do OpenCode ou de qualquer outra ferramenta. E você passa a usar skills, fazer o preenchimento de variáveis, etc.

**[06:41]** E que você vai conseguir usar também. Aqui a gente está usando um prompt bem formatado, mas de maneira mais rápida, que é simplesmente jogando na janela de contexto e ele vai fazer o processamento para a gente, porém nada impede você de usar skill com esse cara, ok? Vamos aqui dentro do, deixa eu tirar esse monitor daqui, que a gente não precisa dele mais, vamos aqui dentro do terminal do OpenCode, colar aqui o nosso prompt e mandar ele gerar o YAML aqui do nosso workflow, nosso workflow lá do GitHub Actions, ok? Então, foi, gerou o arquivinho aqui pra gente, a gente já tem um arquivo security aqui. Um workflow de security .emo. Então, security pipeline, um pull request para a branch main, quando a gente abrir um pull request para a branch main, do tipo open, synchronize e reopen. Então, basicamente, desses tipos.

**[07:39]** Quando a gente abrir esses tipos aqui de pull request, quando ele tiver, ele vai iniciar. Primeiro job. O job é o SonarScan, self-hustle, que vai fazer a primeira parte que você tem, e rodar um... run sonar -cube -scan. Então ele vai sonar -scanner e vai mandar aqui todas as partes. Essas variáveis aqui estão lá dentro do GitHub. Sonar -token, sonar -url estão dentro do GitHub. E a gente vai conseguir rodar esse comandinho aqui dentro da nossa máquina para fazer o processamento e a validação do nosso código usando o Sonar. triv -scan Então a gente vai fazer aqui o runTrivialScan, então ele vai fazer o scan do nosso código e dar o resultado através do JSON.

**[08:28]** E por último, a gente vai ter o SecurityAgent, que é o agent que a gente gerou com o arquivo .python ali, que vai rodar com os modelos SonarScan, vai depender da execução do SonarScan e do TrivialScan para sempre conseguir pegar os resultados. E basicamente ele vai rodar esse comando, pip install, openAI, request, etc. E por último vai fazer a execução do nosso serviço, que é o Python 3 AgentSecurityAgents. Todo isso aqui são as nossas variáveis de ambiente, que a gente já tem lá dentro do GitHub Variables, lá dentro da pipeline. Então, feito isso, vamos fechar isso aqui, deletar esse prompt.

**[09:14]** E vamos agora fazer a parte de mandar... Ah, antes de fazer, vamos fazer só um action link aqui para a gente... Olha lá. Um action link para a gente validar se esse workflow está correto, ok? Achou duas coisas aqui, mas são... Double... Double check to prevent... São só partes de... Tá, check issue script info. Esses não são erros de fato, tá gente? Isso aqui é só um warning aqui, tá bom? Então a gente pode desconsiderar, ok? Mas é sempre bom ver para ver se a gente tem algum tipo de erro aqui, ok?

**[10:04]** Também vamos rodar aqui a parte do Python, que é algo que eu esqueci de validar. Vamos aqui. Para a gente validar se o código em Python está funcionando. Então, Python 3, menos N, Py, compile, agent, Barra, security, agent, ponto, Py. Que, basicamente, eu vou fazer a compilação do código Python para ver se ele está compilando certinho, sem erros. Basicamente, compilou, né? O resultado aqui foi zero, nada, então compilou sem erros aqui. Nosso código Python está íntegro e funcional aqui. Ok? Então vamos lá. Primeira etapa, Git, Git pull. Eu já fiz o Git pull, mas vou fazer de novo aqui só para garantir.

**[10:52]** Então a branch está atualizada aí de acordo com a... Seguindo, a gente vai fazer o Git checkout, menos B. Então vamos subir, subir o workflow. Workflow de security, ok? Vamos subir o workflow de security. Temos os dois aqui, né? Security emu, que é o workflow, e aqui o agent. Então git add ponto, para adicionar ambos aqui, para marcá-los como possível commit. git commit menos m, vou aproveitar essa mensagem que a gente tem aqui. Então subir o workflow de security para deploy.

**[11:43]** No Kubernetes, ok? Então, já adicionei ambos aqui, já fiz o commit, agora a gente vai fazer o push, git push origin, vamos copiar o mesmo nomezinho aqui de security, vamos mandar lá para o nosso repositório remoto. Feito isso, o que a gente tem aqui agora? Nós podemos vir aqui no GitHub, e olhar nossas branches. O que a gente tem de branch aqui agora? Tem a primeira, que é o workflow de deploy, e a segunda, que é o nosso workflow de security. Ok?

---

← [Pipeline de Segurança pt2](../m03-ci-cd-seguranca/fc15-m03-a08-pipeline-de-seguranca-pt2.md) · [Pipeline de Segurança pt4](../m03-ci-cd-seguranca/fc15-m03-a10-pipeline-de-seguranca-pt4.md) →
