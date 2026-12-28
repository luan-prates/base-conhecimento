---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 1
titulo: "Introdução"
duracao: "08:18"
status: transcrita
conteudo_id: 18548
video_id: "2e56a8c3-7bdc-46f4-8969-02f61c21790b"
temas: []
---

# Introdução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Deploy do Fault Injection MCP](../m05-resposta-a-incidentes/fc15-m05-a08-deploy-do-fault-injection-mcp.md) · [Agente SRE Operacional pt1](../m06-encerramento/fc15-m06-a02-agente-sre-operacional-pt1.md) →

## Transcrição

**[00:00]** Fala pessoal, estou de volta aí para a gente fazer o encerramento da nossa matéria aqui agora. A gente vai falar um pouco aí, vai dar uma resumida do que a gente viu lá desde o módulo 1 até aqui o módulo 5 e vamos falar aí dos próximos passos, do que a gente vai fazer, do que vocês precisam fazer aí para fazer esse desenvolvimento, para melhorar as coisas do seu dia a dia de trabalho com o SRE, do seu dia a dia de trabalho com o DevOps e assim por diante. Ok? Então, nós fizemos lá no início, a gente construiu desde o início, desde o zero, uma aplicação que se chamou lá no começo de App API. Legal? Bem simples o nome da aplicação aí. Então, a gente construiu essa aplicação com FastAPI, construímos um Dockerfile para ela, construímos um Kubernetes Manifest.

**[00:52]** Construímos o Runbooks para recuperação de caso de falha dessa aplicação. E aplicamos também o Kubernetes Manifest lá dentro para a gente rodar usando o K3D. Legal? Isso foi lá no módulo 1. No módulo 2, a gente implementou a automação de deploy. Então, clicamos na esteira CICD usando o GitHub Actions e criamos alguns agentes de segurança e de Prompting Versalink para a gente conseguir monitorar o prompt desse agente de segurança nosso. Então a gente conseguiu construir isso tudo lá no módulo 2. Módulo 3, a gente falou de observabilidade, fizemos a instalação do OpenTelemetry, plugamos o OpenTelemetry dentro da nossa App API, fizemos a construção...

**[01:45]** Também de Grafana e de outros serviços de observabilidade que a gente tem aí. Eu dei alguns exemplos, não me aprofundei em todos os serviços, porque senão a gente ficaria aqui eternamente, ficaria aqui mais de meses falando dessas aplicações, porque cada um tem as suas particularidades e as suas finalidades ali. E falamos também um pouco de SLI e SLO na módulo 3, ok? No módulo 4, a gente criou, fez o build ali, de toda a nossa stack de incidentes, de observabilidade e de SRE. Então, a gente conseguiu entregar na mão de uma pessoa SRE, algumas ferramentas que ele pode, com chat conversacional, ir fazendo ações ali dentro, com segurança, com governança.

**[02:39]** Com chatops, basicamente, mandando mensagens por chat, ele conseguiu administrar toda a infraestrutura para ele. E por último, a gente entrou no módulo 5 aqui, fizemos algumas demos, mostrei ali como funciona, tivemos alguns probleminhas, igual a gente teve no Langfuse, teve uns problemas aqui do agente travar também, algumas coisas que eu fui testando ali no meio do caminho, que a gente colocou chats separados e deu alguns problemas, então isso que é o legal, a gente consegue criar as coisas e ir testando. Validando ali o funcionamento de fato dele. Então, é isso que eu aconselho vocês. Criem, testem bastante, vejam onde estão os pontos de falha, e após ver esses pontos de falha, vão fazendo melhorias contínuas. Melhore o prompt, melhore as suas ferramentas, os seus MCPs, os seus serviços MCPs.

**[03:30]** Faça as melhorias dentro das plataformas que você tem, para você chegar no melhor agent o melhor agente possível para atender às necessidades de você, da sua equipe, da sua empresa. Ok? Então, o recado fica aqui. A gente saiu do zero com o simples FastAPI e chegou lá em um chatbot, um chatops automatizado com várias ferramentas que conseguiam tomar ações desde que a gente aprovasse ela. Legal? Então, seis... takeaways que a gente fez, que é chatops real, então o engenheiro interage com a linguagem natural, o modelo traduz a interação e faz as ações do IMCP.

**[04:16]** Governança não é opcional, então a governança sempre vai estar no meio, você precisa colocar a governança para caso aconteça alguma coisa, aprovação humana. Caso aconteça alguma ação que é pesada, que pode gerar problemas, tem que ter aprovação humana. A RAG ali com os nossos runbooks, que é o nosso passo a passo de como fazer a recuperação do nosso serviço, é sempre bom ter esses runbooks documentados para a gente conseguir saber, tipo assim, o serviço X caiu, como que eu consigo recuperar esse serviço X. Está tudo descrito no nosso runbook. A observabilidade, esse é o alicerce nosso, porque sem observabilidade você não consegue ver o que está acontecendo. Então sempre aplique a observabilidade, a gente falou. um módulo todo de observabilidade, igual eu disse, a gente não se aprofundou nas ferramentas, porque se eu fosse me aprofundar, a gente ficaria ali por dias falando daquelas ferramentas, entendeu? Das possibilidades dela, tá?

**[05:13]** Então o módulo do 3 deu essa possibilidade de a gente conhecer um pouco das ferramentas que a gente tem disponível aí para observabilidade. Claro que tem N outras que vocês podem usar, mas a gente conheceu algumas aí, pelo menos as open source que estão disponíveis para a gente conseguir usar, legal? Copilot verso semi-autônomo, então a gente fez escolhas aí de não vamos usar uma coisa 100% autônoma, entendeu a diferença do que é um copiloto, que você pergunta e ele te responde, e o que é uma coisa semi-autônoma que faz as coisas para você. Legal? Deixe que você aprove. E um pós-mortem com Blameless. É a cultura, você tem que implementar isso aí, porque sempre que acontecer um incidente, você tem que documentar aquele incidente para gerar conhecimento para toda a equipe e aquele conhecimento tem que ser girado através desse pós-mortem.

**[06:08]** Esse conhecimento vai ser girado, vai ser documentado, você consegue tirar métricas disso, do que aconteceu e assim por diante. Legal? E outra coisa, sempre voltem para ler o pós-mortem, não só gerem não, dá uma olhada. Vê se faz sentido, se aquilo mesmo aconteceu, então é sempre interessante você conseguir fazer essa validação. Então não confie friamente no que está escrito lá, ok? Então, a gente aqui construiu, está escrito, você construiu, porque acredito que vocês fizeram essa matéria certinho, criaram as coisas aí de acordo com o que a gente foi conversando, e a gente construiu aí o nosso agent de SRE, legal? Pessoal, Então, eu vou me despedir de vocês aqui.

**[06:55]** Deixa eu abrir a câmera aqui para falar. Eu vou me despedir de vocês aqui. Fico agradecido por ter a oportunidade de passar esses conhecimentos para vocês. Espero que nos vejamos depois em outras atividades, em outras aulas possíveis. Façam os testes, criem os seus serviços. Levantem a infraestrutura, seja local, ou seja, se você tiver algum dinheiro na nuvem aí, tiver algum desconto na nuvem, qualquer nuvem, criem a infraestrutura, façam os testes, validem. Se você tiver algum playground, até dentro da própria empresa de vocês, onde eu trabalho, eu tenho essa possibilidade de ter um playground para a gente conseguir testar as coisas. Então, façam isso. Testem. Criem agents, brinquem com eles.

**[07:45]** Faça ele fazer algumas coisas, lembrando que sempre no ambiente de dev, tá? Lembrando também sempre com observabilidade, governança e segurança andando junto, que é super importante. E usem a IA aí para ajudar vocês a construírem isso. Então é isso. Novamente, agradeço a oportunidade e espero que vocês gostem da aula. Preparei aqui com carinho para vocês, para a gente conseguir aprender o máximo possível. E se precisar, tamo aí, tá? Um abraço, fico com Deus e até a próxima.

---

← [Deploy do Fault Injection MCP](../m05-resposta-a-incidentes/fc15-m05-a08-deploy-do-fault-injection-mcp.md) · [Agente SRE Operacional pt1](../m06-encerramento/fc15-m06-a02-agente-sre-operacional-pt1.md) →
