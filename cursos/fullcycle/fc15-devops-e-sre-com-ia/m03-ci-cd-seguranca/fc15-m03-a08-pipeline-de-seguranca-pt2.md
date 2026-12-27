---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 8
titulo: "Pipeline de Segurança pt2"
duracao: "11:40"
status: transcrita
conteudo_id: 18506
video_id: "3ec0d1be-7a63-4765-97d1-fb039024e826"
temas: []
---

# Pipeline de Segurança pt2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Segurança pt1](../m03-ci-cd-seguranca/fc15-m03-a07-pipeline-de-seguranca-pt1.md) · [Pipeline de Segurança pt3](../m03-ci-cd-seguranca/fc15-m03-a09-pipeline-de-seguranca-pt3.md) →

## Transcrição

**[00:00]** Na próxima etapa aqui, a gente vai falar alguns ataques versus mitigações, então aquele do SolarWinds lá, que é um build comprometido, onde que a gente ia conseguir pegar ele? Aqui no SL, SA, no Corsair também, no SBOM não, e no Kerberos a mesma coisa. Aqui algumas outras que a gente tem, que é a parte de Backdoor, Departamento, a gente pegaria aqui no nível 2, no LCL2, que é um rastreamento aqui instantâneo do raio de contágio, até onde que ele foi contaminado, ok? O malha - seus inspections, que é a dependência que eu fui usando, e o typo, palavra bem difícil, typo - scratching, que é o S-bomb, S-cabinal, que bloqueia na admissão, ok? Na admissão. O modo poisoning, SignoStore para modelos, mais SBOM para modelos, que vai assinar e inventariar e verificar no deploy.

**[01:03]** Legal? E a parte aqui de LCP, a gente está em evolução ainda, para ver como a gente pode evitar esses problemas, mas ainda está em evolução. Então, a discussão central, nenhum mecanismo isolado vai cobrir tudo. Então basicamente é o que eu disse no slide anterior, não é só o Cosine que vai cobrir, não é só o SL, SA que vai te dar toda a camada de proteção. A gente precisa de várias camadas para conseguir chegar numa posição. Então uma camada vai passando para outra e reduzindo como um funil e no final você vai ter esses problemas de ataque mitigado. Então, aqui tem uma discussão. Nenhum mecanismo isolado cobre tudo.

**[01:51]** Defense Path é a estratégia. Que é basicamente muitas camadas de segurança para proteger o seu código. Agora a gente vai falar um pouco da pipeline de segurança aqui. Vamos criar uma branch nova para a gente subir essa pipeline. Vamos gerar o security agent aqui, que é um arquivo .py, que ele vai concatenar o resultado lá do SonarQube mais o Trivy, ele vai concatenar e fazer um comentário, vai avaliar esses outputs desses dois ambisistemas para fazer uma análise e comentar isso lá no nosso pull request.

**[02:40]** Depois a gente vai gerar o nosso security YAML, que é basicamente a nossa pipeline do YAML. E vamos criar o push para a main para fazer rodar a pipeline de novo para subir. A gente vai assistir aqui a parte do SonarQube mais o Trivy e o security agent rodando e fazer o agent comentar no pull request lá, igual eu tinha dito. Aqui é só um fluxo que a gente vai ter para fazer a criação disso, ok? Então, vamos lá. Vamos aqui no Monamassa para a gente criar. Aqui eu tinha mostrado que a gente não tem mais nenhum, que é o K9S, né? A gente não tem mais nenhum. Deixa eu mostrar aqui o namespace. Ó, o namespace nosso está aqui certinho. A gente não tem mais nenhum. Pode execução.

**[03:26]** Tudo desligado aqui, né? A gente fez o destroy dele na última etapa. A gente tem o nosso run aqui rodando com sucesso. Acho que eu não tinha mostrado na última, mas aqui é o job rodando. Run job test, run job build, Run job deploy e run job destroy aqui que eu rodei no final. Ok? Deixa eu dar um zoom aqui para ficar mais fácil. Ok. E por último aqui o nosso Open Code. Então, nessa etapa agora, vamos fazer como a gente estava fazendo antes. Vamos tirar a pipeline de deploy porque ela já está pronta lá. Vamos dar um clear aqui, vamos subir, Vamos mudar para branch checkout e main, Vamos mudar para nossa branch main, Se vocês notarem, sumiu aqui o nosso workflow, mas é igual a isso, Vamos fazer um pull para a gente ficar atualizado lá com a branch main.

**[04:24]** Nosso workflow, GitHub workflow, subiu aqui de novo. Clear, vamos limpar, vamos fechar essa telinha por enquanto. Vamos gerar um SecurityAgent. O que é esse SecurityAgent? É um arquivo .py, que a gente gerou aqui, A gente vai gerar via prompt. Esse arquivo .py, Ele vai ser um arquivo que vai Validar os outputs do Tivoli e do SonarQube. Então, a gente vai dar um contexto para ele aqui, gere um script em agent, Security Agent, para analisar o arquivo do SonarQube e Trivy. Priorizar os blast rails usando LLM e postar um comentário, botou um R aqui, né? Postar um comentário no pull request com o resultado da análise.

**[05:15]** Contexto, script dentro do GitHub, e aqui tem todo o contexto do sistema, Vocês podem ler com calma aí depois. O script dev, buscar as issues do SonarQube via API REST. Então, ele vai lá no SonarQube, Pega as issues que a execução do SonarQube subiu, vai ler os finds do Trivy, Que é um arquivo Trivy .json, Que vai gerar quando a gente fizer a execução do nosso projeto, Da nossa pipeline. Vai formatar isso para enviar para o LLM. Vai chamar o LLM Space Prompt para priorizar o Batch Range em P1, P2 e P3, que são aqueles níveis que a gente falou lá. E vai postar um comentário com o resultado da análise usando o PyGitHub. Então, ele vai usar o PyGitHub para fazer o comentário lá dentro do GitHub.

**[06:02]** As variáveis de ambiente aqui que ele vai usar. O SonarQube está rodando internamente na nossa máquina aqui também. Tem um podzinho rodando dele lá, Então, essa aqui é a variável de ambiente que ele vai usar. A autenticação, Ele vai usar o que a gente colocou lá dentro Das variáveis de ambiente que a gente criou do GitHub. Ok? Sonar Project também, que vai ser o padrão, chave do projeto, Default, App API, Aqui a gente colocou o Default, mas você pode colocar para ele gerar qualquer uma. LLM Base, a gente está usando aqui localhost 234, Que basicamente é o nosso LLM Studio, que eu vou mostrar aqui já já. Modo LLM Name, o nosso padrão aqui é o Queen 3.5, Vocês podem usar, se você tiver assinatura da OpenAI, Assinatura do Anthropic, Vocês podem usar também. Ok? E aqui a API Key, Que vai estar também na nossa variável de ambiente lá dentro do GitHub.

**[07:02]** Agent Path, que é onde o Path, que é onde o nosso agent vai se chamar, Vai ser chamado. GitHub Repository, que é basicamente o owner / repo, que a gente vai ter também na nossa variável de ambiente. E o PR Number, que é o número do pull request. Ok? Aqui é o app context, nome de serviço, o ambiente, que é staging, network zone, que é internal VPN, e aqui só o runtime, que é um Python 3.11 usando FastAPI aqui. Aqui é um output esperado, então ele vai fazer um output nesse formato, a gente deu aqui o output para ele criar o nosso código Python, e o comentário no PR, então vai ter o título, a tabela, com P1, P2 e P3. As seções detalhadas, por prioridade. E cada arquivo de ID, título e remediation blast ratio. E os requisitos, o PyHug GitHub e assim por diante.

**[08:04]** E apenas o código Python, sem explicação adicional. Esse output aqui é o output que vai sair do nosso código Python. Esse aqui é o output que o LLM vai dar para a gente agora. Com os nossos arquivos, com o nosso arquivo do agent em si. Então vamos aqui no OpenCode, jogar aqui o nosso prompt e mandar ele gerar. Tá pensando, mcard agent, então ele acabou de criar uma pastinha que chama agent aqui e tá gerando o nosso agent Python aqui, ok? Vou dar um, demorando um pouquinho, vou dar um...

**[08:53]** Fez a geração. Ia dar um pause na gravação e voltar assim que terminasse. Mas ele acabou de fazer a geração aqui do nosso Python aqui. Então aqui a gente tem o nosso Security Agent. O que a gente tem aqui no nosso Security Agent? São as nossas variáveis de ambiente, que ele já setou todas aqui. O LLM base URL, o nome do modelo. API Key, que basicamente é o LM Studio. Nosso LM Studio está setado para não pedir API Key, então ele colocou só uma default aqui, mas lá está setado com isso. O agent patch aqui basicamente é o GitHub Token, que é o token na variável de ambiente lá do GitHub. Tem essa variável lá e ele vai usar. Essa variável, na verdade, o GitHub Token é o token do GitHub. Então, ele vai usar essa variável que está dentro do GitHub para alimentar esse cara.

**[09:43]** Aqui estão os resultados do training, beleza? Ele vai pegar o arquivo training.result.json e aqui o app.context, basicamente. A gente tem aqui o system prompt, URL, senior, security age, performance, e assim por diante. Tem toda uma contextualização aqui. FetcherSendSonarHistories, então aqui ele vai pegar as histories que rodar, quando a gente rodar a pipeline do Sonar, do SonarQube, ele basicamente vai gerar pra gente os problemas que têm no código. Então aqui a gente vai pegar esses problemas e trazer pra dentro do nosso contexto da IA. Ok? Vamos tirar essa parte, minimizar aqui. WidgetDrivenResult, ele vai pegar aquele arquivo JSON que ele gerar e vai fazer a leitura também. Ok?

**[10:34]** Format finds for LLM. Então, ele vai formatar todas aquelas informações que ele trouxe, tanto do SonarQube quanto do Trivi. Vai formatar elas. Minimizar, minimizar aqui. Ok. Fazer análise com LLM. Ele vai mandar isso para o LLM e fazer a validação. A validação não, né? A análise. O LLM vai fazer a análise para a gente. E por fim... Ele vai fazer o build or comment. Então ele vai fazer o comentário lá dentro. Na verdade é que ele está montando o comentário, desculpa. Ele monta o comentário, vai criar o documento, o comentário para colocar lá dentro do nosso pull request e depois vai fazer o post comment, que ele vai fazer o comentário lá dentro, tá bom? Aqui é só a classe main que faz a chamada de tudo e a orquestração.

**[11:23]** Então o nosso agent vai fazer isso. Ele tem várias etapazinhas para avaliar todas as partes de segurança e por fim... fazer um comentário com o uso de Generative AI lá dentro do nosso pull request, ok?

---

← [Pipeline de Segurança pt1](../m03-ci-cd-seguranca/fc15-m03-a07-pipeline-de-seguranca-pt1.md) · [Pipeline de Segurança pt3](../m03-ci-cd-seguranca/fc15-m03-a09-pipeline-de-seguranca-pt3.md) →
