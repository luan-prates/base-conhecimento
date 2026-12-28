---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "CI/CD & Segurança"
aula: 3
titulo: "Pipeline de Deploy pt2"
duracao: "07:53"
status: transcrita
conteudo_id: 18525
video_id: "82b37144-432f-4159-80ff-a0bf3db7e107"
temas: []
---

# Pipeline de Deploy pt2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [CI/CD & Segurança](fc15-m03-ci-cd-seguranca.md)

← [Pipeline de Deploy pt1](../m03-ci-cd-seguranca/fc15-m03-a02-pipeline-de-deploy-pt1.md) · [Pipeline de Deploy pt3](../m03-ci-cd-seguranca/fc15-m03-a04-pipeline-de-deploy-pt3.md) →

## Transcrição

**[00:00]** Então, primeiro passo. Na aula anterior, a gente viu que a gente gerou o nosso código aqui, que está até aqui. A gente tem o app, a gente tem aqui os arquivos de configuração do Kubernetes, do K8S, o nosso handbook, os nossos testes aqui, e assim por diante. A gente gerou a documentação também, está tudo aqui. O primeiro passo que a gente vai fazer é... Vamos criar um repositório no GitHub. Se você não tem uma conta do GitHub, vocês podem criar essa conta, é gratuita, não tem nenhum problema aí. O uso do Actions aqui também, quando você usa o seu Self Hosted também é gratuito, então é bem tranquilo.

**[00:48]** Vocês podem notar aqui que a gente tem a mesma estrutura de arquivos que a gente tem aqui dentro do nosso... do nosso projeto, que já está tudo aqui dentro, ok? E nós temos aqui uma branch criada, que é a nossa branch main, que é a branch principal, e temos aqui dentro dessas partes aqui em cima, a gente tem algumas abas aqui de issues, por exemplo, se for um projeto interno e tiver algum problema, o pessoal consegue abrir issues, que são os problemas para vocês resolverem. Por request, que basicamente quando a gente vai fazer o request para dentro da nossa branch, para dentro da branch main, a gente vai passar por essa telinha. Os agents, que a gente pode usar aqui também, criar agents de AI, etc.

**[01:37]** Porém, a gente não vai entrar nessa parte. As actions, que é onde vai rodar as pipelines de fato. Temos aqui vários exemplos de actions que a gente pode usar. Aqui os projetos, que é uma parte mais administrativa, a gente pode criar projeto, atrelar o projeto e assim por diante. Security Quality, a gente pode configurar várias partes de segurança aqui dentro, nós não vamos entrar nesse mérito aqui agora. Insights, que a gente pode ver quantos commits foram feitos, quem que commitou, quando as coisas aconteceram. Então tem aqui alguns testes que eu fiz aqui para a parte do pull request, a gente consegue ver quantos commits foram feitos aqui, etc. quantas issues que tem e assim por diante. E aqui as configurações do repositório, ok? Primeira parte aqui, vamos aqui em Settings, ok? Em Settings, a gente tem aqui a parte de Actions, na parte esquerda aqui, e a gente tem a parte de Runners.

**[02:35]** Se vocês notarem, a gente tem o Runner API, que esse cara aqui é basicamente o que está rodando dentro da minha máquina. Então aqui a gente tem até um Self Hosted, MacOS e um A64, ok? Para você fazer a configuração, você vai simplesmente clicar nesse botão Self Hosted e aqui você tem um passo a passo de como você vai fazer a inicialização desse Self Hosted dentro da sua máquina. O GitHub se comunica através da internet mesmo, então ele vai conseguir mandar os comandos da internet para a sua máquina fazer a execução. E aqui tem um passo a passo de como você pode fazer isso. E aqui você pode selecionar o seu sistema operacional, no meu caso aqui é o macOS, na arquitetura ARM64.

**[03:23]** Podemos selecionar Windows, podemos selecionar Linux também e assim por diante. Temos várias possibilidades aqui e você vai fazer a configuração. Basta seguir esse passo a passo. Bem simples, tá gente, vocês fazerem. Eu falei um pouco das variáveis, a parte que interessa para a gente aqui é a parte das variáveis que estão aqui dentro de secreted variables e a gente tem um action, uma parte de actions aqui. Se vocês notarem, lá dentro do nosso YAML que a gente gerou para a pipeline, a gente vai puxar várias variáveis de ambiente e elas estão aqui, ok? Simplesmente vocês podem vir aqui dentro de Actions e criar um New Repository Secret. Você vai colocar o nome da sua Secret e o valor dela.

**[04:12]** Legal? Essa Secret você pode utilizar ela. Ela fica guardada aqui de maneira segura. E você pode utilizar ela dentro da sua Pipeline. Então, isso aqui é bacana para você guardar seus dados aqui e deixar aqui para usarem várias Pipelines se for preciso. Ok? Então, vamos lá para a gente gerar o nosso workflow de pipeline para a gente rodar lá dentro. Legal? Primeira parte. Vamos aqui abrir o nosso OpenCode dentro do nosso repositório. Se vocês notarem aqui, a gente já tem um repositório API na branch main. Então, a gente vai abrir o OpenCode aqui. Ok? OpenCode aberto.

**[05:01]** Vamos no primeiro prompt aqui que vai ficar disponível para vocês usarem aí também. Então vou copiar o prompt aqui, vou colocar aqui na telinha, igual a gente fez nas últimas vezes, para a gente acompanhar o que tem escrito nesse prompt. Então vamos lá. Deixa eu quebrar essas linhas para ficar mais fácil de ler. Então vamos lá. Gere um workflow do GitHub Actions para deploy de uma aplicação no K3D. Estamos usando o K3D. O K3D já está rodando localmente. O cluster é o meu cluster que a gente criou. E o workflow tem três caminhos. Primeiro, o push para a main, que vai fazer o merge do PR, fazer o teste e o build vai iniciar. Tem outra parte que é o manual deploy e o manual destroy que a gente vai fazer.

**[05:52]** Contexto repositório, linguagem, Python 3.11. A gente vai descrever tudo do nosso projeto aqui. O workflow deve incluir triggers para main, enquanto vai disparar esse cara, e workflow dispatch com input de actions, que a gente pode fazer um redeploy ou um destroy aqui. O job 1, a gente vai aqui descrever o que ele deve fazer. O job 2, vamos fazer que o nome vai se chamar build. O job 3, que é o deploy de fato. O job 4, que vai ser o manual deploy, que vai rodar no self-hosted. Aqui ele está informando, eu estou informando aqui de cada um onde ele vai rodar. Porém, você pode colocar um geral lá em cima, todos os jobs vão rodar em tal lugar. Ele vai obedecer isso também.

**[06:42]** E aqui a gente vai ter o Job Cycle, que é a parte de destroy do nosso projeto. Basicamente, o destroy vai destruir tudo o que a gente criou lá dentro. Aqui algumas condições que a gente colocou. Que estão definidos no nosso workflow, e o pré-requisito. Usar o Actions, a versão em V4, não usar o Docker Base de Actions, o RAM do Microsoft Search Host. O K3D já está rodando, não precisa criar cluster. E salvar no .github, workflows, deploy e enable. Então, basicamente, ele vai criar aqui um arquivo, uma pasta oculta para a gente, que vai se chamar .workflow. Então, vamos copiar todo esse prompt aqui. Copiar. E vamos colar aqui no nosso Visual Studio Code, aberto dentro do repositório do nosso projeto, ok? Vamos lá.

**[07:35]** Tá lendo aqui, agora ele criou o arquivinho lá pra gente, .github/.workflows, e acabou de gerar o workflow lá pra gente, todo o workflow que a gente precisa lá. Legal?

---

← [Pipeline de Deploy pt1](../m03-ci-cd-seguranca/fc15-m03-a02-pipeline-de-deploy-pt1.md) · [Pipeline de Deploy pt3](../m03-ci-cd-seguranca/fc15-m03-a04-pipeline-de-deploy-pt3.md) →
