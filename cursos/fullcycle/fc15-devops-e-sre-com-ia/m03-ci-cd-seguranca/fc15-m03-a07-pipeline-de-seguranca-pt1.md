---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 7
titulo: "Pipeline de Segurança pt1"
duracao: "09:54"
status: transcrita
conteudo_id: 18522
video_id: "57519d82-5607-4918-b014-46b57753ede2"
temas: []
---

# Pipeline de Segurança pt1

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Deploy pt5](../m03-ci-cd-seguranca/fc15-m03-a06-pipeline-de-deploy-pt5.md) · [Pipeline de Segurança pt2](../m03-ci-cd-seguranca/fc15-m03-a08-pipeline-de-seguranca-pt2.md) →

## Transcrição

**[00:00]** Então é isso aí, pessoal. Bora continuar aqui. Vamos agora implementar uma pipeline de segurança que vai ser executada antes do nosso deploy. Essa pipeline visa fazer alguns scanners dentro do nosso projeto, dentro do nosso sistema, antes de, de fato, fazer o deploy para o nosso ambiente. Então vamos fazer a automação usando o SonarQube mais o Trivy. para fazer algumas avaliações, e o LLM para juntar essas duas avaliações dos dois sistemas e dar um parecer final para a gente de segurança. Essa pipeline, diferente da outra que roda no merge para a branch main, essa vai rodar no momento que a gente fizer a abertura do pull request.

**[00:55]** Fez a abertura do pull request, essa pipeline entra. e ela vai definir se a gente pode ou não fazer o merge para main, que no caso é o deploy, né? A gente pode ou não fazer o merge para main para iniciar o deploy do nosso serviço, ok? Então, o PR, o pull request como ponto de controle, ou seja, feito o pull request, é onde o código vai pedir permissão para entrar em deploy. Então, o código vai executar ali, feito por pull request, vai começar a parte de segurança, de qualidade do código, e vai ter mais uma pipeline, que é essa pipeline de segurança. A gente tem uma outra mostrando aqui, só que ela vai ser a próxima pipeline que a gente vai desenvolver, na última demo aí, né? Então, a gente tem mais essa aqui que a gente vai colocar, ok?

**[01:49]** Então, o merge vai ser bloqueado até o security agent rodar, mas o eval accurate, que é a outra pipeline que a gente vai rodar. Então, adiantando um pouco aqui como vai funcionar as coisas. O code owner e o sign commit continuam obrigatórios, então tem as aprovações de code owner, etc., mesmo com os pipelines gerados por IA, mesmo com o comentário que a nossa avaliação fizer com o IA. Ok? Então, vai funcionar basicamente assim. A gente vai ter uma avaliação do SonarQube, vai ter uma avaliação do Trivy, com a CBS, imagens de problemas. Então, se tem uma lib que foi comprometida, etc. Esse Trivy vai falar isso pra gente. A gente vai ter o SonarQube aqui, onde a gente vai ter alguns códigos e smells aqui, de vulnerabilidades, essas coisas.

**[02:45]** E a gente vai ter o contexto para a gente mandar para a IA para ela fazer a avaliação para a gente. Legal? A gente vai desenvolver um agent em Python, mais o uso do LLM aqui. No meu caso, estou usando o LLM local, que é o GPT-3.5. Usando o LLM Studio. Vou mostrar para vocês aqui como funciona. E a gente vai consolidar tudo isso e fazer um comentário no pull request para o pessoal fazer a avaliação, aprovar. E se for aprovado, seguir para fazer o deploy. Ok? Então, aqui tem RCE em repositórios públicos. que a gente consegue validar. O CVE também em alguns serviços internos e assim por diante.

**[03:32]** E tem um CodeSmart que são funções internas aqui. Ok? Próxima parte aqui é um supply chain, que é um vetor de ataque. Então, aqui a gente tem alguns ataques reais que já aconteceram aí. Tipo o que aconteceu em 2020 com SolarWinds, que é um build de CISO comprometido, então tinha comprometido o uso do SolarWinds aqui. Esse XE Utils aqui, que é uma biblioteca, que foi injetada uma parte de SSH lá dentro, que poderia fazer invasões em máquinas. Dependência de Confusão, que pode colocar código, pacotes maliciosos dentro do seu projeto aí. Legal. Aqui alguns ataques específicos de AI, que é esse Model Poisoning, que é basicamente modelos com backdoors nos pesos, então ele pode abrir o backdoor dentro do seu servidor, que pode facilitar o uso de ataques hackers, etc.

**[04:32]** Funciona normalmente 99% das vezes, executa uma ação do atacante quando recebe algum input com um padrão específico. Então, basicamente, se um atacante gerar um modelo que tem esse model-posing, ele vai conseguir mandar algum prompt específico que esse modelo vai aceitar, processar e abrir um backdoor ali no seu sistema. Legal? Prompt-posing via dependências. Então, prompts injetados via documentos de RAG. Então, você pode ter várias RAGs que você consegue injetar esses prompts lá dentro, que vai contaminar o system prompt e outras partes da sua AI.

**[05:18]** E o atacante não ataca o modelo diretamente. Ele ataca os dados que o modelo consome. No caso, os dados que estão na nossa base de conhecimento. Pode acontecer deles fazerem ataques. Alguns exemplos que a gente tem de problemas de ataques. E por último, o tool pausing via MCP, que é simplesmente servidores MCPs que vão devolver códigos parecidos para a AI executar. Então, a gente tem diversos servidores MCPs públicos aí na internet que a gente pode usar, porém a gente tem que tomar bastante cuidado para fazer o uso desses servidores, desses serviços MCPs, antes de colocar dentro do nosso ambiente. Com isso, a gente pode criar regras dentro das nossas pipelines, onde a gente valida isso tudo antes de colocar dentro do nosso ambiente.

**[06:08]** Só falei um pouco aqui de segurança para vocês entenderem o que é possível colocar dentro da nossa pipeline. Então, a gente consegue fazer vários tipos de teste antes de fazer o deploy de fato. Algumas mitigações aqui de ESL e ESA. SAST, SBOM, mais Clifford. Então, a gente tem aqui SLCA, que é o framework, que ele é um artefato construído, como se diz, de três níveis. Então, a gente tem os três níveis, que é L1, que é o provenance documentado. O L2, que é o build platform hospedado com provenance assinada.

**[06:56]** E o L3, que é o build hardening, não. Falsificável. SolarWinds seria mitigado em L3, que é o build adulterado que não teria a província validada. Então ele consegue fazer alguns tipos de validação. O SLSA responde, esse artefato foi realmente construído da forma que eu digo? Basicamente é isso, entendeu? O SignalStoreStack, que ele tem essas partes aí de fusil, que vai ser a IODC assinatura de Keyless. Então, valida algumas assinaturas. Assinaturas do container de Keyless e a transparência do log imutável. Então, ele responde essa pergunta. Quem assinou esse artefato e quando?

**[07:43]** Então, tem lá um carimbo de quem assinou. Então, a gente consegue usar esses caras para validar várias coisas antes da continuidade na pipeline. A gente tem um SBOM, que é o Software Bill of Materials, que a gente tem um formato ali focado em segurança, formado pela OWASP, que é focado em segurança. O SPDX3, que é o padrão líquido da Linux Foundation, é gerado no build, consumido no deploy, e permite rastrear os CVS transitivamente. Então a gente consegue rastrear vários CVS ali que vão aparecendo. Legal? Esse Kiberno Administration Controller, que verifica validações, províncias e SBOM de admissões.

**[08:32]** Bloqueia deploys sem assinatura da COSIGN, então ele consegue fazer bloqueios de deploy para evitar que a gente coloque código malicioso dentro do ambiente. Valida SBOM, que é o que a gente falou no anterior. E um policy as code, que é um policy de vacinação no Git. Então a gente consegue usar essas mitigações aí de segurança dentro da nossa pipeline. Legal? E isso é possível porque a pipeline dá essa possibilidade de a gente executar. Entendeu? Então o fechamento é tipo SLSA, SIGNAL STORE, SBOM, GITHUB, SUPLATIA e verificável end-to-end. Então a gente consegue verificar a nossa entrega de código do início ao fim ali.

**[09:21]** Nenhum mecanismo isolado cobre tudo. Então, basicamente, não é uma coisa que vai te cobrir de todos os problemas do mundo, de todos os problemas de ataque que tem aí em vários softwares por fora. Então, a gente tem uma camada ali toda de defesa, uma camada... complexa ali de defesa para evitar esses problemas. Então a gente usa esses frameworks para fazer esses trabalhos.

---

← [Pipeline de Deploy pt5](../m03-ci-cd-seguranca/fc15-m03-a06-pipeline-de-deploy-pt5.md) · [Pipeline de Segurança pt2](../m03-ci-cd-seguranca/fc15-m03-a08-pipeline-de-seguranca-pt2.md) →
