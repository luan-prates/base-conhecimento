---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Reaproveitamento de Workflows"
aula: 3
titulo: "Worflow_call com parâmetros de input"
duracao: "09:16"
status: transcrita
conteudo_id: 927
video_id: "83db3b95-577d-462d-8f56-fe99e5a80f9d"
temas: []
---

# Worflow_call com parâmetros de input

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Reaproveitamento de Workflows](dp07-m09-reaproveitamento-de-workflows.md)

← [Como usar o worflow_call](../m09-reaproveitamento-de-workflows/dp07-m09-a02-como-usar-o-worflow-call.md) · [Worflow_call com secrets](../m09-reaproveitamento-de-workflows/dp07-m09-a04-worflow-call-com-secrets.md) →

## Transcrição

**[00:00]** Vamos então agora aprender como parametrizar aqui o nosso workflow call. Vamos ver aqui o que eu posso parametrizar. Eu coloquei aqui na simulação, no nosso deploy fake, que eu estou executando o deploy no ambiente de desenvolvimento. Vamos mudar isso aqui. Eu agora, eu vou fazer o seguinte. Eu vou receber aqui como parâmetro qual ambiente que eu vou fazer o deploy. Se eu vou fazer o deploy no Kubernetes de desenvolvimento, de produção e por aí vai. Então eu vou vir aqui e vou mudar isso. Para a gente pegar um parâmetro no GitHub Actions, aqui no nosso workflow, o que você já sabe que pode utilizar? Você pode utilizar o contexto de input.

**[00:46]** Então, é a mesma coisa aqui. A gente vai pegar um input de dado e vamos colocar aqui como valor. Você vê que alguns contextos são utilizados de diversas formas diferentes aqui no GitHub Action. Você pode utilizar um input no parâmetro do workflow dispatch e a gente vai utilizar aqui no workflow call também. Então, vou colocar aqui o input definindo ele como ambiente. Vou chamar aqui de ambiente tão simples quanto isso. isso certo é legal então coloquei aqui no meu ambiente agora eu vou fazer o seguinte eu vou colocar aqui também é a declaração do meu input assim como eu fiz no workflow dispatch então a declaração aqui de input no workflow call é basicamente da mesma forma a única diferença é que o type Quando a gente colocar aqui o tipo de parâmetro que eu vou receber Eu não tenho aqui o type options, certo?

**[01:55]** Então aqui no caso eu vou botar aqui o type como string, certo? Ah, fiz errado aqui, botei inputs Eu tenho que colocar aqui, né? Amb, né, faz certo que dá certo, aqui, né, vou botar aqui o ambiente, e como eu disse aqui no type, eu não tenho aqui o option, né, porque eu não botei ali o combo box para marcar, né, então faz até sentido, eu vou ter só o boolean, o number, e aqui o string, que no caso a gente vai trabalhar com string. E aí aqui o resto, mesma coisa, eu posso colocar aqui um default, onde eu vou botar aqui, sei lá, vamos botar aqui desenvolvimento, vou botar aqui como default, certo? Vou colocar aqui o required, e aí eu boto verdadeiro, que é obrigatório, e eu vou colocar aqui o required e aí eu boto verdadeiro que é obrigatório e eu vou colocar aqui uma description onde eu boto aqui ambiente onde vai ser feito o deploy certo opa aqui ó deploy dessa forma aqui então eu já posso vir aqui fechar aqui já adiciono e vou fazer aqui o meu commit.

**[03:08]** Botar aqui deploy com input. Você vê que descrição aqui, declarar aqui as descrições, eu sou uma beleza. Então, beleza. Coloquei aqui commit, push, ele vai fazer aqui o commit. E agora, eu vou voltar aqui na minha main porque eu tenho que alterar aqui também porque agora eu vou estar fazendo aqui a minha pipeline eu vou executar aqui a minha pipeline e vou chamar aqui com o parâmetro tem que passar o parâmetro aqui no workflow reaproveitável que eu criei e aí para isso que eu vou fazer a mesma coisa ali da action quando estou passando parâmetros na action eu vou passar aqui o if e aí eu boto aqui ambiente certo eu vou colocar aqui produção botar assim produ cal certo dessa forma e aí agora vamos ver como é que vai ser aqui o comportamento se a esse dia com input a beleza coloca aqui ok um commit e aí ok agora vem aqui vou voltar lá na minha lista de actions Vou vir aqui no CI e CD fake E vou executar aqui, run workflow Vou executar Ele vai executar aqui no CI e CD fake Se eu vir aqui, olha lá CI Ele vai fazer aqui a execução Do meu CI E aí depois ele vai fazer o CD da mesma forma que eu fiz antes a diferença é que

**[04:49]** o output vai ser diferente ele vai agora adicionar lá o nome do ambiente que eu passei ali no input vamos ver aqui deploy kubernetes eu viro aqui, deploy no Kubernetes. Olha lá, deploy agora no ambiente de produção. Se eu alterar aqui de produção para homologação, ele vai funcionar também. Inclusive, eu posso fazer isso aqui. Eu posso pegar aqui essa estrutura de input que eu coloquei aqui no workflow call, posso colocar aqui no meu workflow dispatch também. Bota aqui o ambiente, mesma coisa, e aí eu passo aqui, posso passar aqui também o input da mesma forma.

**[05:36]** Vem aqui, ponto inputs, ambiente, ele vai funcionar. Eu vou passar aqui o parâmetro do ambiente no workflow dispatch certo? eu vou definir ele na hora de executar e ele vai passar aqui no meu workflow de deploy por conta do workflow call, posso inclusive fazer até melhor, posso botar aqui o type eu posso botar como choice né? e aí declarar aqui as options e aí eu acho que no outro eu tinha falado antes não o option mas confundir no caso é o choice colocar aqui ó é desenvolvimento homologação e depois aqui o produção beleza aqui dessa forma beleza adiciona aqui está certo ambiente ok em put adicionar aqui comitê coloca aqui em actions agora eu executo agora que meu cid meu CI e CD fake, run. Aí eu posso escolher, ó, homologação, desenvolvimento, produção, deixa eu ver aqui, desenvolvimento, beleza, ele vai executar, ok, CI, vai executar ali e aí agora ele vai mostrar o output como desenvolvimento. Se eu colocar a homologação, ele vai colocar a homologação e por aí vai.

**[07:06]** A gente vai ter aqui a possibilidade de parametrizar, gerando um reaproveitamento muito melhor na minha pipeline. Esse tipo de estratégia faz você se diferenciar como um profissional que realmente sabe trabalhar com pipeline, que realmente sabe trabalhar com GitHub Actions, que sabe criar as suas automações de uma forma muito melhor estruturada. Está vendo? Isso aqui, você implementar dessa forma, utilizando parametrização, tornando aqui possível você adicionar aqui qual ambiente você vai trabalhar simplesmente a partir de parâmetros ao invés de copiar e colar, você vai ter uma produtividade muito maior, você vai ter um nível de organização muito maior nos seus workflows e você vai trazer muito mais é diferencial nos seus projetos e para sua equipe. Você vê aqui, deploy no ambiente.

**[08:08]** Agora eu estou aqui com homologação. Beleza? Agora, tem um ponto muito importante nessa estrutura aqui que a gente fez. Até agora, a gente conseguiu trabalhar de forma reaproveitável, criando aqui um workflow que pode ser executado de forma remota, sendo ele chamado por outro workflow. Conseguimos parametrizar aqui, inclusive com um workflow de SPAT, colocando aqui um input e tal, criando aqui a parametrização, mas nem sempre as informações que eu vou passar aqui para o meu workflow, elas podem ser expostas. Eu posso querer trabalhar aqui com dados sensíveis também na hora de gerar esse reaproveitamento do meu workflow. É aí que entra também a implementação de secret no workflow call, não só de input. Sim, eu posso inserir ali um input, eu poder passar aqui o meu parâmetro de forma parametrizada para poder gerar esse reaproveitamento, mas eu também posso trabalhar com secrets para dados sensíveis.

**[09:15]** E a gente vai ver no próximo vídeo.

---

← [Como usar o worflow_call](../m09-reaproveitamento-de-workflows/dp07-m09-a02-como-usar-o-worflow-call.md) · [Worflow_call com secrets](../m09-reaproveitamento-de-workflows/dp07-m09-a04-worflow-call-com-secrets.md) →
