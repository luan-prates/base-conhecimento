---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Controle de Execução do Workflow"
aula: 10
titulo: "Condicional de Execução por Status"
duracao: "12:28"
status: transcrita
conteudo_id: 920
video_id: "cf0dfb86-b160-4147-9528-bc418e38ffd3"
temas: []
---

# Condicional de Execução por Status

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Controle de Execução do Workflow](dp07-m08-controle-de-execucao-do-workflow.md)

← [Controle de Execução](../m08-controle-de-execucao-do-workflow/dp07-m08-a09-controle-de-execucao.md) · [Matriz para Execução](../m08-controle-de-execucao-do-workflow/dp07-m08-a11-matriz-para-execucao.md) →

## Conteúdo

Lista completa na Documentação:
 https://docs.github.com/en/actions/learn-github-actions/expressions#status-check-functions

## Transcrição

**[00:00]** Bom, legal. Então, aqui você aprendeu já como fazer o seu controle de execução baseado nos inputs, baseado nos parâmetros. A gente viu como trabalhar ali baseado em branch, mas tem um ponto muito importante. Eu quero mostrar para você agora como é que você pode fazer o controle de execução das suas ações, dos seus jobs, do seu fluxo, utilizando condicionais de status. Porque o que acontece? Vamos supor o seguinte. Eu tenho aqui as minhas actions, certo? Eu tenho aqui as minhas actions e aqui os meus jobs. Eu vou fazer aqui o seguinte. Eu vou executar esse cara de novo só que eu vou criar aqui no caso eu tô no hotfix não vou voltar aqui para minha branch main só que eu vou fazer aqui o seguinte eu vou colocar aqui que essa ação essa ação aqui todos eu vou colocar aqui um comando errado eu vou botar aqui dessa forma e eu vou fazer o seguinte é eu vou tirar esse cara eu vou tirar aqui o ó e eu vou fazer aqui um comitê nesse cara então vou botar aqui falha certo botar aqui falha, certo? Vou botar aqui falha e vou comitar.

**[01:27]** Vamos ver o que vai acontecer aqui. Eu vou vir aqui, executar aqui a minha action e vamos ver o que vai rolar. Vamos lá, ele vai executar aqui. Beleza, olha lá. Só que, se você reparar, cara, essa minha ação aqui, ela falhou, ela deu um erro aqui, execução em todos mas digamos o seguinte, depois dessa ação aqui, execução em todos, eu vou adicionar uma nova action vou botar aqui nome, envio de erros esse cara aqui eu quero enviar uma notificação de erro por e-mail algo desse tipo um chat ou algo desse tipo aqui vou botar aqui é run echo envio de erro certo envio de status algo desse tipo e vou adicionar aqui é action de erro eu vou fazer aqui um commit que que vai acontecer aqui essa action essa ação aqui envio de erros eu que eu quero enviar esse cara eu quero enviar essa action mesmo que tenha aqui uma falha de execução eu viro aqui ó é que são dinheiro ele deu erro na aqui na execução e olha só esse envio de erros ele não foi executado porque porque a action deu erro action anterior ela falhou ela deu deu erro aqui e ele não continua a execução mas pô eu quero executar aqui o envio

**[03:10]** de erro eu quero executar aqui essa action mesmo que tenha tido falha né ou seja ou melhor eu quero executar caso tenha falha aqui em alguma action porque eu quero enviar aqueles erros é aí que entra o controle de execução baseado em status onde eu coleto aqui o status atual de execução do meu GitHub action do meu workflow e eu decido se eu vou executar ou não uma ação ou então um job. Então aqui, eu posso fazer o seguinte, eu posso vir aqui no envio de erros e adicionar aqui o controle de execução, utilizando o if, e eu tenho aqui algumas funções que vão retornar para mim o status de execução.

**[04:04]** Por exemplo, aqui o fail, ele vai retornar para mim o status de execução por exemplo aqui ó o fail ele vai retornar para mim caso ele tenha ocorrido alguma falha e aí esse cara ele vai ser executado então eu venho aqui ó adiciono Executo Dou um commit E aí se eu vir aqui agora Ele vai falhar aqui Ele vai mostrar aqui a falha Olha lá, ele está executando aqui No caso ele executa em paralelo E olha só, ele deu ruim Ele falhou aqui Falhou na execução Mas olha só, o envio de erros Ele foi executado Então aqui eu fiz um controle De execução, mas olha só, o envio de erros, ele foi executado. Então aqui eu fiz um controle de execução baseado no status de execução do meu workflow. E se eu olhar aqui na documentação, eu tenho diversos status diferentes, eu tenho diversas funções diferentes. Eu posso especificar que eu só vou executar esse cara caso ele tenha tido sucesso eu só vou executar esse cara caso ele tenha sido cancelado eu posso botar aqui a falha eu posso colocar aqui é always para ele sempre executar então eu tenho como controlar o meu fluxo de execução baseado em regras de execução do meu workflow ou também em status de execução do meu workflow e eu posso fazer isso utilizando tanto a nível de action quanto também a nível de job eu vou fazer aqui um exemplo agora com o job.

**[05:45]** Eu vou apagar aqui e vou mostrar aqui pra você. Deixa eu tirar aqui. E aqui eu vou fazer o seguinte. Eu vou botar aqui, ó. Exemplo fluxo botar aqui execução 01. Certo? Dessa forma aqui. Botar aqui Execução 01 Certo? Dessa forma aqui E aí eu vou usar aqui o Runs on E eu vou botar aqui o Ubuntu Latest Vou botar aqui os steps Opa Aqui os steps Os meus passos de execução, definir aqui o meu nome e aí eu vou botar aqui um vai falhar, vai falhar, beleza? E aqui eu vou executar um run, vou botar aqui só um comando L para ele seguir o Ls, mas eu vou botar aqui um L para ele dar ruim e aqui no caso, no caso eu vou botarir aqui o 2 ok?

**[07:07]** Vou identar aqui corretamente vou copiar aqui essa action aqui e aí eu vou botar aqui execução com sucesso certo? com sucesso certo e aí eu vou colocar aqui também eco execução de fluxo deixa eu botar o que tem aqui o que ele botou aqui inválido runs on o que ele está dando esse erro aqui de indentação runs on steps tem alguma falha aqui de indent tá, eu botei acento. Beleza, faz certo, dá certo.

**[08:12]** Eu vou colocar esses dois aqui para executar. Beleza, executo. O que vai acontecer aqui? Esses dois eles são executados individualmente, Eles são executados, melhor, eles são executados individualmente, porque são jobs diferentes, mas eles são executados paralelamente. Então, o fato de um dar erro, o fato do um dar erro, não vai interferir aqui o dois diretamente. Se eu vir aqui, Actions, beleza actions beleza aqui no caso eu já subi beleza vamos ver aqui ó jobs e aqui ó um executor com erro deu ruim aqui na execução mas o dois funcionou executou com sucesso mas agora eu vou fazer o, eu vou alterar aqui e vou botar uma dependência do meu exemplo 2 em relação aqui ao 1 o 2 ele depende do 1 para ser executado se eu colocar aqui job dependente dessa forma vem aqui, commit se eu vir aqui agora vir aqui na action, ele vai executar de novo, mas aqui vai rolar dependência lá vai dar ruim vai dar erro aqui no primeiro, o 2 não vai ser executado, mas quando eu venho aqui e coloco agora uma estrutura de controle de execução aqui no meu job, e coloco aqui o fail, o que vai acontecer?

**[09:58]** Agora eu consigo executar independente do 1 ter tido falha ou não e aí eu posso botar alguma regra para ele fazer alguma tratativa e aí novamente depende do fluxo que você tá trabalhando aqui no caso eu quero mostrar para você que o recurso existe e o que você pode fazer com ele aqui ó execução do fluxo um deixa eu botar aqui no sumário aqui vai executar deu ruim mas a o meu segundo job ele vai ser executado aqui ó foi beleza e aí executou aqui ok então ele mostra aqui ó a execução com falha e aqui a execução um sucesso então aqui dessa forma eu consigo trabalhar com o controle também do meu fluxo de execução baseado no status de execução do meu workflow agora uma dica importante que eu vou dar aqui pra você tá é não existe quando você quer garantir que um fluxo ele sempre seja executado evita utilizar aqui o always porque o always ele pode pular a execução caso o tempo de espera do seu job espire tá o job ele fica ali no seu pool de execução aqui em pendência de execução por até 24

**[11:40]** horas se passar de 24 horas ele vai ser cancelado ali pelo próprio GitHub Actions. Então, se você colocar com o Always, ele pode dar timeout e não ser executado. Então, nesses casos, eu recomendo que você coloque assim, ó. Ao invés de usar o Always, usa o Success para ele ser executado. Sempre que tiver sucesso na execução ali do workflow. Ou, aqui o fail coloca dessa forma evita utilizar ali o always certo essa é uma dica que eu dou aqui porque pode dar problema no seu fluxo de execução certo então agora vamos terminar aqui o entendimento do fluxo de execução e falar sobre

---

← [Controle de Execução](../m08-controle-de-execucao-do-workflow/dp07-m08-a09-controle-de-execucao.md) · [Matriz para Execução](../m08-controle-de-execucao-do-workflow/dp07-m08-a11-matriz-para-execucao.md) →
