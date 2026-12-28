---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Github Actions na Prática"
aula: 2
titulo: "Conceitos Workflow"
duracao: "05:14"
status: transcrita
conteudo_id: 18942
video_id: "2e3caf68-1be2-44ed-89f8-c8d459eab6b1"
temas: []
---

# Conceitos Workflow

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Github Actions na Prática](f425-m02-github-actions-na-pratica.md)

← [Introdução](../m02-github-actions-na-pratica/f425-m02-a01-introducao.md) · [Conceitos](../m03-build-automatizado/f425-m03-a01-conceitos.md) →

## Transcrição

**[00:00]** Agora, entrando numa parte um pouco mais prática, né? E onde que a gente configura esse workflow? Lembra que eu falei que ele vai poder ficar dentro do nosso repositório? Então, basicamente, a estrutura que ele fica, né? Ele sempre vai ficar na raiz do projeto. Então, a gente vai criar lá um arquivo, um diretório .github. Dentro desse arquivo .github, a gente vai criar uma nova pasta, um novo diretório chamado workflows. E dentro desse workflows, a gente vai criar lá o nosso arquivinho de CI .yaml, ou o nome que a gente preferir. Então, sempre que a gente sobe esse arquivo lá no nosso repositório, a partir das configurações que a gente vai fazer aqui no nosso workflow, ele sempre vai executar.

**[00:50]** Nosso evento seja o de push, ou ele sempre vai executar de acordo com o evento que ele está esperando. Bom, e como é a nossa estrutura básica do nosso arquivo YAML dentro lá do nosso diretório workflow? Aqui nós temos alguns parâmetros que nós sempre vamos ter, independente do fluxo do workflow que nós podemos criar. Isso aqui é uma estrutura básica de um arquivo de workflow. Então a gente tem o primeiro parâmetro que é o name. Esse name é o identificador do nosso workflow. Isso indica que a gente pode ter mais de um arquivo lá dentro do nosso repositório, dentro da nossa pastinha workflows. Nesse name a gente vai poder indicar... Um resumo do que aquele workflow representa. Então, por exemplo, aqui eu posso criar um workflow só para fazer a etapa de build e de testes para ambiente de desenvolvimento.

**[01:46]** Em um outro arquivo, eu posso criar só o deploy. E esse é um ponto que a gente vai ver um pouco mais para frente, em um tópico mais avançado, onde eu posso colocar dependências. Então, um arquivo pode ter dependência de outras execuções. A gente pode deixar aqui, ou seja, a gente pode ter mais de um arquivo dentro do nosso pacote lá de workflows. O próximo parâmetro é o on. O que é esse on? Esse é o que dispara, é qual ação a gente espera que seja executada ou que aconteça para que esse workflow seja ativado. Lembra que a gente falou em alguns tópicos mais para trás? onde a gente disse que a gente podia depender de um pull request, a gente pode colocar também outras ações dentro do Git, a gente pode colocar também aqui dentro desse on dependências ou pré-requisito que seja executado com determinadas branches. Então, por exemplo, a gente pode colocar que o workflow seja iniciado só para a branch de develop ou algumas validações.

**[02:57]** Alguns workflows só para branch main então nesse on a gente determina quando esse workflow vai ser executado ou que ação que vai disparar esse workflow logo depois vem os jobs, lembra que eu falei que é Pré-requisito ter pelo menos um job dentro do workflow por isso ele já tem aqui dentro da nossa estrutura básica todo o fluxo que a gente quer que seja executado então a gente vai declarar o build Dentro desse build, lembra que eu falei que a gente tem a máquina que é executada? Então a gente vai determinar qual que é o ambiente que a gente executa esse job e logo depois a gente tem os steps. Os steps é onde a gente vai colocar cada ação que a gente quer que seja executada dentro do nosso workflow.

**[03:42]** Aqui a gente está usando uma action já pré-configurada do GitHub Actions, ou seja... Essa action, ela vai fazer o checkout do código. O que é esse checkout? Ele vai pegar o código e vai baixar para esse ambiente virtual que a gente declarou aqui em cima. Que é esse runs on Ubuntu latest. E um ponto aqui de extrema atenção. Como é um arquivo YAML, a identificação é importante. Então, cada filho ou cada sub-bloco que depende do... O bloco anterior tem que estar alinhado dentro do bloco pai. Então, por exemplo, os steps estão dentro de jobs. Então, logo, ele vai estar recuado aqui um pouquinho mais para frente para declarar que ele faz parte desse job.

**[04:35]** E agora nós vamos para a parte prática, onde a gente vai criar o nosso primeiro workflow, o famoso Hello World. Então a gente vai criar um arquivo mínimo aqui, onde o objetivo é colocar lá no nosso ambiente virtual que o GitHub Actions cria para a gente, ele vai falar um Olá CI, que é o nosso Continuous Integration. Então a gente vai criar o nosso arquivo dentro do nosso projetinho lá do nosso repositório, vai fazer o push para o servidor, vai fazer o push para o nosso GitHub e vai ver esse código executando lá. Bora lá?

---

← [Introdução](../m02-github-actions-na-pratica/f425-m02-a01-introducao.md) · [Conceitos](../m03-build-automatizado/f425-m03-a01-conceitos.md) →
