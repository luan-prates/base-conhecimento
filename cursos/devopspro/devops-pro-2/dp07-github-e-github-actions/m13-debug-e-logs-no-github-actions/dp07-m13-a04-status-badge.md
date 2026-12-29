---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Debug e Logs no GitHub Actions"
aula: 4
titulo: "Status Badge"
duracao: "06:56"
status: transcrita
conteudo_id: 944
video_id: "6660373a-c9a2-48d1-be73-0fbba92941e7"
temas: []
---

# Status Badge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Debug e Logs no GitHub Actions](dp07-m13-debug-e-logs-no-github-actions.md)

← [Criação e Leitura de Logs](../m13-debug-e-logs-no-github-actions/dp07-m13-a03-criacao-e-leitura-de-logs.md) · [Introdução](../m14-seguranca/dp07-m14-a01-introducao.md) →

## Conteúdo

Documentação

https://docs.github.com/en/actions/monitoring-and-troubleshooting-workflows/adding-a-workflow-status-badge

## Transcrição

**[00:00]** Um outro recurso muito irado que a gente tem disponível no GitHub e no GitHub Actions, é esse símbolo aqui, esse selo ou badge, dizendo como está o status da nossa pipeline CICD, se todas as automações, se todo o processo foi executado corretamente. Aqui no caso, eu estou mostrando o projeto do Kubernetes, e aí aqui ele tem um status atual das automações, inclusive das releases e tudo mais. Agora, eu quero te mostrar como fazer isso aqui no nosso projeto, para mostrar que a execução dos nossos workflows, das nossas automações, estão corretas. E, para isso, é muito simples. Eu vou vir aqui no projeto, aqui em Code, e vou adicionar a Badge aqui no nosso Readme. Então, eu vou editar aqui.

**[00:53]** E para fazer isso, eu vou mostrar aqui direto na documentação. Inclusive, a documentação vai estar aí embaixo, tá? Na plataforma. É muito simples de fazer. Aqui ele mostra, né? Como é que vai aparecer no readme. E para fazer isso funcionar, é simplesmente colocar aqui a URL nessa estrutura aqui, onde eu coloco o github.com, o owner do repositório, o repositório, actions, workflow, o arquivo, do workflow, e aqui no caso, bad.svg. Ele já vai mostrar isso para mim. Então, eu vou simplesmente pegar aqui, ele mostra aqui na sintaxe markdown, eu vou pegar aqui, vou colar aqui, certo? E no caso, vou mudar. Aqui no caso, eu vou... Deixa eu pegar aquela estrutura aqui da documentação, para ficar melhor para a gente inserir. Então, vou pegar aqui, vou colar assim foi opa fiz besteira deixa eu pegar aqui botar num bloco de notas pra exibir melhor agora sim coloquei aqui bloco de notas só pra exibir melhor cola aqui ok agora o workflow file vai ser o main.yml deixa eu só ver se ele tá com o YAML, ou seja, ele está com o YAML. Deixa eu dar uma olhada aqui em Code. Workflows. Ah tá, está sem o A. Então vamos botar aqui YAML, o YAML. Aqui o owner vai ser fsv-aula, fsv-aula. O repositório vai ser aqui o log-repo.

**[02:49]** Vou botar aqui, dessa forma. Se eu vir aqui em preview, ele já deve mostrar aqui pra mim, olha lá, o CI passou. Então, eu venho aqui, faço um commit change, e aí, beleza. Agora, vamos ver o que vai acontecer se esse cara não disparar corretamente. Como só tem log, o que eu vou fazer? Eu vou vir aqui no meu código, deixa eu abrir aqui o code. Certo? Vou botar aqui no VSCode. E eu vou botar lá o push. Botar um push assim que eu fizer um evento, para assim que eu subir o código, ele já vai disparar, para não disparar manualmente. Ele está carregando aqui. Beleza, ele terminou de carregar. E aqui eu só vou adicionar o on. Eu vou botar aqui o push. Certo? Vou botar aqui branch.

**[03:44]** Vou botar aqui as branches, só a main. No caso aqui, main. Beleza, dessa forma aqui. E vamos lá, eu vou mudar aqui o echo, vou botar echoes, certo? E vou subir esse cara. Deixa eu fechar aqui, beleza. Vou botar aqui, erro. E aí eu vou fazer um commit. Ele vai disparar aqui pra mim a automação. Ele vai disparar aqui a pipeline. Vai dar erro. Ele já vai dar um erro ali pra mim. Deixa ele terminar de executar. E aí o status bad vai mudar também. Olha lá. Já deu erro. Se eu vir aqui agora. Olha lá. Beleza. Aqui tá como passou. Mas se eu atualizar aqui, ó. Opa. Vamos ver. Aqui, ó. Tá como falha.

**[04:34]** Ah lá, agora eu fiz o refresh e ele mostrou como falha. Então, ele vai mostrando aqui pra mim o status de execução aqui da minha pipeline, aqui das minhas automações. Se eu mudar aqui esse cara, se eu alterar aqui de novo e botar aqui corretamente, ele já muda aqui também, certo? Deixa eu botar aqui. Deixa eu editar aqui na verdade, né? Vou botar aqui corretamente, dou um commit, ele vai disparar lá e daqui a pouquinho ele vai alterar o status. E aqui na documentação você pode ver o seguinte, eu posso adicionar também aqui alguns parâmetros, eu posso colocar uma branch específica, aí no caso eu posso botar a branch main Eu vou até alterar lá, vou botar direto na branch main e eu posso colocar aqui um evento, por exemplo, um evento de push, de pull request e por aí vai. Então, eu posso adicionar esses dois eventos também. Deixa eu até adicionar aqui. Eu vou baixar aqui e adicionar esses dois parâmetros. Vou pegar aqui, vou botar aqui branch main.

**[05:48]** Certo? E eu vou colocar aqui também o evento como push. E aí ele vai pegar especificamente desse evento e dessa branch. Caso seja de outro evento, ele não vai atualizar, ele não vai mostrar ali. Então aqui, vou botar alteração. Meus comentários são maravilhosos, né? Mas eu altero aqui, ele vai executar aqui a action. Se eu vir aqui e atualizar ele já mostra que passou, que é o anterior. Agora ele vai executar aqui o build. Beleza, ó, executou com sucesso e aqui ele vai mostrar aqui pra mim também, ó, com a branch main e aqui com o evento de push. Opa, mostrou que falha, não, beleza. Então, é assim que você vai colocar aqui o seu status bad de execução das suas pipelines. Aí você pode botar aqui, ó, o de CI, pode colocar aqui outros casos que você tenha também. Então, esse recurso aqui é bem legal, você colocar na sua documentação, e você vê que a implementação é bem simples.

---

← [Criação e Leitura de Logs](../m13-debug-e-logs-no-github-actions/dp07-m13-a03-criacao-e-leitura-de-logs.md) · [Introdução](../m14-seguranca/dp07-m14-a01-introducao.md) →
