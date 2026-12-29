---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Criando suas próprias Actions"
aula: 10
titulo: "Utilizando a Action Composite em um Workflow"
duracao: "05:48"
status: transcrita
conteudo_id: 969
video_id: "f0a95366-6bbd-4965-a949-479a88dac043"
temas: []
---

# Utilizando a Action Composite em um Workflow

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Criando suas próprias Actions](dp07-m17-criando-suas-proprias-actions.md)

← [Action Composite](../m17-criando-suas-proprias-actions/dp07-m17-a09-action-composite.md) · [Action Docker](../m17-criando-suas-proprias-actions/dp07-m17-a11-action-docker.md) →

## Transcrição

**[00:00]** Agora vamos botar aqui o nosso workflow para chamar a action criada com o composite. Então agora eu vou voltar aqui no GitHub. Vou entrar lá no meu repositório action main, que é onde tem realmente o workflow. E vou fazer aqui a alteração no meu workflow. E qual alteração que eu vou ter que fazer? alteração no meu workflow e qual alteração que eu vou ter que fazer basicamente eu só vou mudar né a action que eu vou executar porque o modo de executar é praticamente igual na verdade ele é igual eu vou chamar aqui a action vou passar como parâmetro o GitHub Token, não alterou. Vou passar aqui o ishid, também não mudou.

**[00:47]** E aqui eu vou botar o comentário. Eu só vou adicionar aqui, teste de comentário, composite, para a gente ver que eu estou trabalhando agora com o composite. E aqui, vou pegar o output da mesma forma. Então, você vê que não importa se eu tô utilizando JavaScript ou Composite Action, o modo de chamar aqui vai ser praticamente igual. Então eu vou botar aqui Composite, que é aqui o nome da minha Action. Vou fazer o commit e a gente vai criar aí uma nova issue e ver o que vai acontecer alterando faz certo que dá certo alterando para a action composite certo?

**[01:38]** dessa forma aqui faço meu comit e agora vamos ver o que vai rolar então vamos lá, go toit e agora vamos ver o que que vai rolar então vamos lá go to repository e agora vamos ver aqui eu vou vir aqui criar ver agora a action sendo executada a teste com composite e ele vai começar aqui a executar no caso aqui está com o javascript que aconteceu vamos ver aqui deixa eu ver aqui o que aconteceu deixa eu ver aqui o código eu vou alterar aqui e aqui no caso tá JavaScript tá JavaScript eu vou tá aqui composite certo mas mesmo assim ele deu erro vamos ver o que que aconteceu aqui de erro e deixa eu dar uma olhada, vamos ver aqui na execução da action aqui não estava esperando o valor, deixa eu ver aqui, eu acho action ssv aula vamos lá no nosso repositório action composite vamos ver o que aconteceu vamos ver aqui steps tem alguma besteirinha aqui, vamos ver

**[03:21]** ok action ah, aqui ó, eu botei dois steps então beleza só alterar aqui ok adicionar correção beleza não bota esses comentários na galera vamos lá beleza corrigir aqui agora vamos voltar aqui na nossa action vamos deixa eu subir aqui também a alteração por composite certo lá é com um composite fazer aqui o push e aí vou aqui em go to repository vir aqui em issues novamente vou abrir aqui uma nova botar aqui ó faz certo que dá certo beleza vou botar aqui ó composite a gente vê aqui que é o composite agora vou ver aqui em action de novo a beleza faz certo que dá certo composite vamos lá ele vai agora tá certo ele vai executar aqui a minha action bom parece tá certo né bom você tô aqui o job adicionou o comentário na pegou aqui ó executou adicionou o comentário e mostrou aqui o id igualzinho a gente fez na execução com o JavaScript então para conferir aqui se deu realmente certo a gente vem aqui ó faz certo que dá certo composite e ela teste de comentário Composite. Então, aqui, tão simples quanto isso, a gente fez uma pequena alteração.

**[05:08]** É claro que eu fiz ali a cagadinha, botei dois steps aqui, mas foi só isso, funcionou perfeitamente aqui a execução, só que agora utilizando o Composite. Então, se você tem ali um job que é executado várias vezes em diversos workflows e que faz sentido você reaproveitar, utilizar aqui a estratégia de Composite Actions vai te ajudar bastante na hora de você criar uma tarefa baseada em um job e distribuir e executar em vários outros workflows.

---

← [Action Composite](../m17-criando-suas-proprias-actions/dp07-m17-a09-action-composite.md) · [Action Docker](../m17-criando-suas-proprias-actions/dp07-m17-a11-action-docker.md) →
