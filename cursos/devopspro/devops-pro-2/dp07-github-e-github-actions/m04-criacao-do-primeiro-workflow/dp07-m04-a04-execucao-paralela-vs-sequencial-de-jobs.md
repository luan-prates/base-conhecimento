---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Criação do primeiro Workflow"
aula: 4
titulo: "Execução Paralela vs Sequencial de Jobs"
duracao: "05:02"
status: transcrita
conteudo_id: 892
video_id: "639074b4-4d79-482f-98ee-a02a8692c129"
temas: []
---

# Execução Paralela vs Sequencial de Jobs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Criação do primeiro Workflow](dp07-m04-criacao-do-primeiro-workflow.md)

← [Usando actions](../m04-criacao-do-primeiro-workflow/dp07-m04-a03-usando-actions.md) · [Introdução](../m05-primeiro-projeto-de-pipeline/dp07-m05-a01-introducao.md) →

## Transcrição

**[00:00]** Agora, tem um outro ponto muito importante aqui na execução desse meu workflow, dessa minha automação ou da minha pipeline aqui. Você percebe que aqui eu executei o meu workflow e ele executou os meus jobs de forma paralela. Você vê que ele executou ali os dois ao mesmo tempo. paralela. Você vê que ele executou ali os dois ao mesmo tempo, e claro, em ambientes diferentes, certo? Esse aqui está rodando em um runner e esse cara aqui está rodando em outro. Mas eles foram executados, os dois jobs foram executados de forma paralela. Nem sempre eu vou poder executar os meus jobs de forma paralela. Muitas vezes, um job, a execução de um job vai depender do sucesso da execução do outro job. Então, um job depende do outro e eles precisam ser executados de forma sequencial para fazer isso eu tenho que vir aqui na no meu na minha declaração aqui do workflow vir aqui de novo no meu arquivo em e eu preciso declarar aqui no meu segundo job que esse job esse meu segundo job ele depende da execução do primeiro job.

**[01:26]** Então, eu preciso adicionar aqui um outro parâmetro. Eu preciso adicionar aqui o needs, certo? No needs, eu vou declarar essa dependência. E aí, eu digo quais jobs eu preciso que sejam executados, que esse job aqui depende para ser executado. E aí, aqui no caso, eu só tenho dois. Eu vou colocar aqui o primeiro job. Coloco aqui, fecho. E aí, eu dou aqui o commit, novamente. E aí, a gente vê aqui em execução. Só que agora a execução está diferente. Eu consigo ver que o meu primeiro job vai ser executado e o outro só vai ser executado depois que ele for concluído com sucesso.

**[02:15]** Isso também é importante. Se esse primeiro job aqui não for executado com sucesso, o segundo não vai ser executado. Vamos fazer um teste aqui. Vem aqui em Code, GitHub, Workflow, Main. Deixa eu alterar aqui. Deixa eu alterar aqui, simplesmente tirando o comando, botando o comando errado. Vamos ver aqui. Eu vou ver a action sendo executada vamos lá o meu workflow sendo executado ele vai vir aqui deu erro na minha primeira execução porque ele não reconhece o comando é o comando act e ele dá erro e aqui o segundo ele não é executado ele não vai ser nem executado porque cara deu erro no primeiro eu não vou nem executar e aqui mostra aqui daquela forma sequencial beleza e aí só alterar aqui de novo e eu viro aqui, workflows, main, executar aqui, botar aqui novamente de forma correta, commit, ele vai lá e executa com sucesso.

**[03:36]** Vamos lá, só para a gente conferir, aqui em actions, update main,za. Está executando. Aqui o primeiro job. Beleza. Terminou. Ele vai executar aqui o segundo. A instalação do ambiente com Node.js. Ok? Bom, essa aqui é a estrutura inicial do workflow. Essa aqui é a estrutura inicial para você entender como montar o início do workflow. Essa aqui é a estrutura inicial para você entender como montar o início do workflow. A estrutura básica que um workflow deve ter, como funciona a action, como você busca as actions em um marketplace. Isso aqui, por mais que seja simples, pareça ser simples, a gente já fez muita coisa. A gente já conseguiu entender como fazer um fluxo de execução, criando workflow, criando job, criando os steps, criando as ações, executando comando, utilizando actions. É importante que você exercite aqui a criação do seu workflow, pega, cria um repositório, coloca a execução das actions, coloca os comandos, faz esses testes, navega pelo GitHub Marketplace para você ver as opções de actions, testa todas elas, porque na próxima aula a gente vai montar uma pipeline CI e CD básica, a estrutura básica de uma pipeline CI e CD utilizando o GitHub Actions.

---

← [Usando actions](../m04-criacao-do-primeiro-workflow/dp07-m04-a03-usando-actions.md) · [Introdução](../m05-primeiro-projeto-de-pipeline/dp07-m05-a01-introducao.md) →
