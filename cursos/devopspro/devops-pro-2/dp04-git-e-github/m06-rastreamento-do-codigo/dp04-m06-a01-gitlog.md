---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Rastreamento do Código"
aula: 1
titulo: "Gitlog"
duracao: "06:49"
status: transcrita
conteudo_id: 39
video_id: "377bf10c-4af9-4905-ab0d-6969b989f2cb"
temas: []
---

# Gitlog

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Rastreamento do Código](dp04-m06-rastreamento-do-codigo.md)

← [Gitfetch](../m05-repositorio-local-e-remoto/dp04-m05-a06-gitfetch.md) · [Pesquisa de Satisfação](../m07-pesquisa-de-satisfacao/dp04-m07-a01-pesquisa-de-satisfacao.md) →

## Transcrição

**[00:00]** Bom, então agora que você já consegue trabalhar com branch remoto, branch locais, fazer merge, trabalhar com rebase, vamos aprofundar um pouquinho em um elemento muito importante também quando se está trabalhando com repositório Git, quando se está trabalhando com versionamento de código, que é a parte de rastreadibilidade. Vamos verificar um pouquinho mais as opções que o Gitlog nos dá. Como você já viu aqui no decorrer dos vídeos, o Gitlog mostra as alterações que foram feitas aqui pelos commits, certo? Então você consegue ter a rastreadibilidade, olha, de quem fez o commit. Aqui, no caso, esse aqui foi feito remotamente, esse aqui foi feito poramente, esse aqui foi feito por mim, localmente.

**[00:47]** Então, você consegue saber as alterações, a linha de marcos que foram feitos naquela branch no repositório. Então, o Gitlog me dá várias opções, além de simplesmente o Gitlog me dá várias opções além de simplesmente o Gitlog. Como por exemplo o gitlog arquivo.txt, no caso passando o nome do arquivo, você consegue ver as alterações que são referentes àquele arquivo. Então além de ver o panorama geral, eu consigo ver algo referente a um arquivo específico do meu repositório mas também não é só isso eu posso fazer o seguinte eu posso utilizar aqui o git log passando simplesmente aqui o online olha que interessante com isso ele mostra as alterações nos comitês histórico l ali daquela branch, que eu estou aqui, no caso, correntemente, e eu consigo ver tudo isso de uma forma muito mais simples, tudo com uma linha só, me mostrando só a mensagem.

**[01:55]** É claro, se eu quiser ver aqui mais detalhes, eu vou executar o Git log, mas com o git log online eu consigo ver só a mensagem de alteração, aí eu quero ver mais detalhes eu utilizo o git log puro, só o comando simples. E se eu quiser ver também o número de alterações, de inserções aqui, eu consigo ver com o git log stash, ele me mostra aqui tudo que foi feito em relação a alteração foi alterado a linha main.txt foram feitas três inserções então com o git log stetch ele me mostra as inserções que foram feitas certo e as exclusões também deixa eu ver se tem algum aqui com exclusão não exclui aqui nenhum mas vamos lá deixa eu alterar aqui deixa eu ver aqui ó ls vou remover esse arquivo rebase aqui aí eu dou um git status ai deletou o arquivo beleza, git add vou vir aqui git commit menos m removendo arquivo certo, executo aqui git log espet e mostra, você excluiu aqui o arquivo.

**[03:31]** Certo? Tão simples quanto isso. Então, eu tenho o git log, tenho o git log arquivo, eu tenho o git log online e eu tenho o git set também, mostrando o número de inserções e exclusões que eu fiz. Beleza? Eu tenho também o git log menos p. Aqui ele vai me mostrar as alterações que foram feitas. Adicionando arquivo rebase, nova linha no arquivo rebase, resolução de conflito, aí vai me mostrando aqui também. Consigo ver a linha que foi adicionada. E vai me mostrando as alterações que foram feitas no arquivo. Certo? Então se você quiser ver mais detalhes em relação a alteração.

**[04:17]** Você vai utilizar aqui o "-p". Beleza? Eu também consigo fazer o seguinte. Utilizar o git log menos n 2, aqui ele vai me mostrar as duas últimas alterações. Então se eu não quiser ver todas as alterações que foram feitas, eu posso utilizar aqui, git log menos n, colocando o número, se eu quiser aumentar aqui, botar por exemplo 5, ele vai me mostrar as 5 últimas alterações. Então, se eu quiser ver só as últimas alterações, posso utilizar o git log menos n. Posso colocar também aqui o git log graph. dessa forma ele vai me mostrar aqui ó nãoinhas de alteração também beleza eu posso inclusive fazer o seguinte botar o gráfico online olha que interessante ele me mostra a branch foi criada a branch foi depois aqui feito merge certo então dessa forma aqui é legal porque fica mais visual as alterações, certo?

**[05:49]** Eu também posso colocar aqui, ó, um git log autor, filtrando pelos autores. No caso aqui, vou botar aqui, ó, Fabrício Veronese. Aí, ó, ele mostra só o que foi feito pelo Fabrício Veronese. Aí, ele mostra só o que foi feito pelo Fabrício Veronese, no caso sou eu. Beleza? Eu tenho também aqui o git log botando a linha do tempo. After one week ago. Ele vai mostrar só os comits que foram feitos nessa semana. Certo? A dia 8 e por aí vai. No caso, eu não fiz nenhuma alteração fora hoje. Beleza? Então, dessa forma, você consegue trabalhar melhor aí a forma de visualização das alterações no seu repositório.

---

← [Gitfetch](../m05-repositorio-local-e-remoto/dp04-m05-a06-gitfetch.md) · [Pesquisa de Satisfação](../m07-pesquisa-de-satisfacao/dp04-m07-a01-pesquisa-de-satisfacao.md) →
