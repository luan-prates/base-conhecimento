---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "CI e CD"
aula: 2
titulo: "Primeiros passos com github actions"
duracao: "06:23"
status: transcrita
conteudo_id: 10382
video_id: "820d88f3-4882-47a9-a247-0c7a3f83926f"
temas: []
---

# Primeiros passos com github actions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [CI e CD](f330-m31-ci-e-cd.md)

← [Boas-vindas ao módulo](../m31-ci-e-cd/f330-m31-a01-boas-vindas-ao-modulo.md) · [Criando o workflow de CI](../m31-ci-e-cd/f330-m31-a03-criando-o-workflow-de-ci.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, eu vou dar um panorama geral do que é o GitHub Actions, de como a gente vai usá-lo, e também da parte de Continuous Deployment, onde a gente vai hospedar as nossas imagens, o nosso artefato final. Então, bora lá, eu já estou aberto aqui na página do GitHub Actions, então essa é a parte, essa é a página principal, tem até português do Brasil, então vamos colocar aqui o português do Brasil. Então, o GitHub Actions é uma ferramenta para automatizar fluxos de trabalho, como o próprio nome já diz aqui. Então, nele a gente consegue criar a nossa pipeline de CI, CD, o que é isso? Continuous Integration, Continuous Deployment.

**[00:51]** Então, a parte de Continuous Integration é basicamente, eu faço um commit, abro um pull request, e aí ele vai rodar a parte de integração contínua, que seria executar os testes, tentar buildar a aplicação, fazer essa parte para garantir que está sendo funcionando como deveria. A parte de Continuous Deployment, ela é basicamente, depois que deu sucesso na primeira parte de integration, então os testes rodaram, conseguiu buildar a aplicação, entra essa segunda parte que é Deployment, que é basicamente gerar o artefato final e subir ele em algum lugar para que a gente possa utilizá-lo em outro lugar. Então, por exemplo, no nosso servidor, localmente. Então, é uma ferramenta poderosíssima, não só o GitHub Actions, mas o conceito de CI, CD, de pipeline de CI, CD, que é muito comum e muito utilizado hoje em todas as empresas.

**[01:45]** Se eu não me engano, acho que a ferramenta mais utilizada hoje, ela ainda é o Jenkins, mas muitas empresas também usam o CircleCI, TravisCI, vários CIs da vida e ultimamente tem muito usado o GitHub Actions. Então, aqui, por exemplo, a gente consegue aprender tudo sobre o GitHub Actions. A gente tem a parte de primeiros passos, a gente tem um pouco sobre como usar o Workflows, a gente tem alguns exemplos aqui. Então, deixa eu mostrar alguns exemplos. Aqui tem um, deixa eu dar um zoom para vocês conseguirem ver melhor, mas aqui tem, por exemplo, um arquivo de teste de exemplo. Então, esse aqui ele chamou de LinkChecker. Então, o que ele basicamente faz aqui? É um YAML, para cada elemento da raiz são coisas diferentes.

**[02:41]** Então, esse primeiro elemento chamado on aqui, ele basicamente fala on WorkflowsPatch, então ele vai configurar o WorkflowsPatch e ele configura também o WorkflowsPatch, é basicamente eu poder ir lá no site, aqui no meu repositório, na aba de GitHub Actions e poder forçar um trigger a partir de lá. Depois disso, ele configura um outro que é através de push, então se eu der um push na branch main, ele também vai executar isso aqui, esse meu arquivo, ou então se eu abrir um pull request, ele também executa esse arquivo. Então, são três maneiras diferentes de fazer o trigger do CI desse arquivo. Depois ele coloca um permissionamento, então contents e pull requests apenas para leitura, ele fala um pouquinho sobre concurrency, então o quanto que ele vai poder executar os workflows que estão pendentes em fila, qual o nível de concorrência.

**[03:42]** E aí depois ele vem para a parte dos jobs, então é possível configurar mais de um job, aqui ele só configurou um, e esse job tem vários passos, então o job é basicamente aquilo que a gente vai executar na nossa pipeline. Então, esse job que se chama checklinks, ele tem o primeiro passo que é checkout, então ele baixa o código do repositório na nuvem, ele faz o setup do node, ou seja, ele instala o node.js na máquina, depois ele dá um npm install para baixar as dependências que vieram lá no package.json, depois ele faz algumas coisinhas aqui, depois ele mostra algumas diferenças e aí faz outras coisas. Então, para cada step desse é uma coisa que ele faz, e a gente vai configurar isso no nosso workflow corretamente.

**[04:35]** Exemplo aqui com o javigradle, então talvez seja melhor a gente usar isso aqui para vocês entenderem, então é a mesma coisa, o nome aqui do nosso workflow, aqui ele está falando todos os tipos de push, independente da branch, e aí ele tem um único job chamado builds, ele fala que executa no ubuntu, e aqui quais são os passos. Então, o primeiro passo é fazer o download do código, o segundo passo é configurar o java na máquina, configura no java 11, o terceiro passo valida que o gradle está instalado e com a versão correta, e o quarto e último passo ele utiliza dessa action do gradle aqui para fazer o build da nossa aplicação, e aí está buildado.

**[05:21]** Então, são exemplos bem interessantes e a gente vai acabar explorando isso no dia a dia. Além disso, uma outra ferramenta que eu gostaria que vocês já fossem criando a conta é o docker hub, pode criar uma conta free, não precisa ser nada pago, a gente vai usar um exemplo free também de repositório, e o docker hub é basicamente um repositório que ficarão as nossas imagens públicas. Então, pode ter repositórios privados, mas aí você tem um limite que precisa pagar, não é muito caro, é um preço muito justo, mas a gente vai usar na aula um repositório público como se fosse esse aqui do MySQL, por exemplo, um repositório público que tem algumas informações aqui, como executar, etc, e tem as tags também que são as tags dos containers para ser feito o download.

**[06:13]** Então, já vá criando uma conta aqui no docker hub, vá criando a sua conta aqui no GitHub, que eu acredito que você já tem, e é isso, vejo você na próxima aula.

---

← [Boas-vindas ao módulo](../m31-ci-e-cd/f330-m31-a01-boas-vindas-ao-modulo.md) · [Criando o workflow de CI](../m31-ci-e-cd/f330-m31-a03-criando-o-workflow-de-ci.md) →
