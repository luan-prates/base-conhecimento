---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 1
titulo: "Introdução"
duracao: "05:40"
status: transcrita
conteudo_id: 18523
video_id: "acd04aec-7b6d-4e56-b40b-acde7808917a"
temas: []
---

# Introdução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Hands-on_ Definindo SLIs e SLOs com os Four Golden Signals](../m02-introducao/fc15-m02-a08-hands-on-definindo-slis-e-slos-com-os-four-golden.md) · [Pipeline de Deploy pt1](../m03-ci-cd-seguranca/fc15-m03-a02-pipeline-de-deploy-pt1.md) →

## Transcrição

**[00:01]** Fala pessoal, bem-vindos ao módulo 2. Nós vamos falar um pouco hoje de CI, CD, segurança e supply chain. No módulo 1, a gente gerou os nossos artefatos via prompt, via AI, usando o OpenCode. Geramos Dockerfile, geramos manifesto Kubernetes, geramos Homebrew e fizemos o deploy disso de maneira manual. Então, a gente fez a aplicação ali do Dockerfile, dos manifestos Kubernetes, dentro do nosso cluster Kubernetes, tudo de maneira manual. Nesse módulo agora, nós vamos falar de como automatizar isso e como automatizar isso com segurança. Então, a gente vai colocar alguns elementos de segurança aqui dentro do nosso IACD.

**[00:51]** E vamos fazer a esteira mesmo de CI e CD, que é Continuous Integration e Continuous Delivery, que basicamente é a parte de integração e a parte de entrega do sistema ali no ambiente, dentro de Kubernetes, dentro de um EC2, seja o local que você for fazer o deploy. No nosso caso aqui, a gente está fazendo dentro de um cluster Kubernetes usando o K3D ali. Bacana? Então, esse módulo também. Como módulo 1, a gente vai ter bastante mão na massa. Então, a gente vai passar por algumas partes teóricas e vamos ter três demos. Já está até escrito no primeiro slide que a gente está vendo. A gente vai ter uma demo que vai fazer um deploy dos nossos serviços através de uma pipeline.

**[01:40]** A gente vai ter uma pipeline de segurança que vai entrar antes do deploy. Então, precisamos passar por segurança para depois chegar no deploy. E a gente vai ter uma pipeline de EVOL ali. Esse EVOL, basicamente, a gente vai validar um prompt que vai estar dentro do nosso projeto. Legal? Então, isso vai andar junto com a pipeline de segurança que depois vai liberar a pipeline do deploy. Vai lá? Beleza? Então, vamos começar com a de deploy, que é a parte que a gente vai fazer de fato deploy. Depois a gente vai acrescentando as outras aí. Tá bom? Então, vamos aí. Para a próxima parte. Aqui eu vou falar só um pouquinho do que a gente vai usar aqui de ferramentas, né? Na nossa primeira...

**[02:27]** Nesse módulo. Então, basicamente, é a mesma coisa que a gente já usou lá no primeiro módulo. A gente vai ter aqui o nosso OpenCode Go, tá? Que é o licenciamento mais barato aí do OpenCode. A gente consegue usar vários modelos aí open source de maneira... De maneira fácil, né? Então é 5 dólares ali o primeiro mês e você consegue depois manter por 10 dólares por mês ali. E igual eu falei, se vocês tiverem acesso a outros modelos, outras plataformas, sintam-se à vontade em usá-los, ok? O LM Studio, onde a gente vai rodar os nossos modelos locais aqui para fazer uns testes. Vou mostrar para vocês como funciona. E a OpenAI SDK, onde vai fazer as chamadas dentro do nosso código.

**[03:13]** A gente vai gerar um código em Python aqui também. Para fazer a parte de validação de segurança. E vamos usar a OpenAI SDK para fazer a conexão no LV Studio. Além do PromptFull, que vai ser usado para validar os nossos prompts aqui de sistema quando eles tiverem alguma mudança. Ok? E a parte de qualidade e segurança, a gente vai usar o SonarQube, que vai fazer a avaliação estática, a análise estática do código, do nosso código, ok? O Trivy, que vai fazer o scan de vulnerabilidade do nosso código. E o ActionLint, que vai fazer a validação do nosso GitHub Actions, que é a pipeline que a gente vai gerar. A pipeline que a gente vai usar para fazer tanto o deploy quanto a parte de segurança, beleza?

**[04:00]** O eval prompt aqui, que a gente vai usar o prompt full. E o LLM Duke, que é a técnica de avaliação automática para validar se o nosso prompt está bacana para ser usado. E esse ICD, a gente vai usar o GitHub Actions, que basicamente é de graça. Eu vou mostrar para vocês como a gente pode configurar uma pipeline para rodar. E como que a gente pode configurar isso para rodar localmente na nossa máquina, no nosso computador local. Tem como fazer, a gente vai usar a estratégia de orquestração do GitHub Actions, porém ele vai executar coisas dentro da nossa máquina, dentro do nosso computador que a gente está trabalhando aqui.

**[04:49]** Vou mostrar para vocês o passo a passo de como configurar isso. Ok? PyGithub, para fazer interações ali com o GitHub, se for necessário, e o OpenAI SDK, que vai consumir o LV Studio ali para fazer algumas partes também, ok? Então, a gente vai ter, igual eu falei, três demos, que a gente vai fazer o deploy, o push para o K3D, vamos fazer a parte de segurança, usando o SonarQube, mais TIF, mais LLM, para fazer um comentário lá no nosso pull request, e fazer um eval ali, para a gente validar a parte do nosso prompt que a gente gerar. Combinado? Então, essa é uma introdução aqui do que a gente vai fazer. Eu volto no próximo vídeo para a gente iniciar as nossas demos e as nossas partes teóricas.

**[05:36]** Combinado, pessoal? Muito obrigado. Aquele abraço.

---

← [Hands-on_ Definindo SLIs e SLOs com os Four Golden Signals](../m02-introducao/fc15-m02-a08-hands-on-definindo-slis-e-slos-com-os-four-golden.md) · [Pipeline de Deploy pt1](../m03-ci-cd-seguranca/fc15-m03-a02-pipeline-de-deploy-pt1.md) →
