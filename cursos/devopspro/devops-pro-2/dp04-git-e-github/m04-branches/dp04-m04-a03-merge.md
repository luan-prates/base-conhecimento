---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Branches"
aula: 3
titulo: "Merge"
duracao: "07:59"
status: transcrita
conteudo_id: 29
video_id: "e6b44a53-7ba9-4a64-9329-4f4d018862d1"
temas: []
---

# Merge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Branches](dp04-m04-branches.md)

← [Gerenciamento básico de branchs](../m04-branches/dp04-m04-a02-gerenciamento-basico-de-branchs.md) · [Rebase](../m04-branches/dp04-m04-a04-rebase.md) →

## Transcrição

**[00:00]** Bom, então agora você já sabe como criar a branch, como deletar a branch, mudar o contexto utilizando o Git Checkout. Vamos agora trabalhar com novas branches, novas ramificações, só que depois juntando na branch principal. E a primeira forma de fazer isso é utilizando o Git Merge. Como é que funciona o Git Merge? Você vai criar a sua branch, a sua ramificação, vai fazer seus commits e quando for fazer a junção com a sua branch principal você vai criar um novo commit nessa branch principal com essa junção então vamos fazer isso agora na prática e aí você vai ver melhor o que acontece, vamos ver aqui e a primeira coisa que eu vou fazer é criar uma nova branch mas diferente do que eu fiz no vídeo anterior utilizando git branch, depois fazendo checkout eu vou utilizar aqui, direto o comando git checkout, só que passando aqui o "-b", esse cara, ele cria a branch pra mim, então eu venho aqui, feature barra arquivo underscore xTO, executo, olha lá, ele já cria a branch e faz a troca de contexto para mim. Se eu vir aqui, git branch e vai lá, já mudou para mim direto. Então agora eu venho aqui, faço um echo, botando branch arquivo XPTO, certo? Boto aqui, só um texto, mas só para estar aqui padronizado.

**[01:47]** E eu vou botar aqui no arquivo .xpto.txt. Está lá o arquivo XPTO. Vou fazer aqui um git add, git add, git commit, botando aqui a mensagem adicionando o arquivo xcto.txt, beleza, opa, que é, é, aqui ó, um git log, olha lá, ele vai fazer o que? Ele vai adicionar, vai ter aqui no git log os commits também da branch main, já que como eu estou criando uma ramificação, eu vou carregar aqui os commits a partir, que existem a partir do momento em que eu fiz essa ramificação, que eu criei essa branch.

**[02:48]** Se eu tiver alguns commits mais para frente na branch main, ele não vai pegar aqui, porque eu estou na branch features, aqui o xpto. Você só vai pegar aqui o adicionando git ignore, certo? Beleza. Agora, o que vai acontecer aqui? Eu vou fazer o seguinte. Deixa eu mostrar aqui uma parada. Deixa eu vir aqui e botar git checkout main, voltando aqui para main. Deixa eu dar um ls lá. O arquivo sumiu. Eu voltei ali para a minha branch. Posso inclusive vir aqui, git, não, vou fazer o seguinte, echo, botar aqui, test, botar aqui em arquivo, opa, arquivo txtxt certo? é um git status tá lá, ó modified eu vou ver aqui, git omit menos m adicionando opa, adicionando linha certo? vem aqui opa omit menos n ah, putz não deu git add git add certo? e agora sim git commit, beleza eu viro aqui, git log tá lá, ó adicionando linha, só que não tá lá adicionando o arquivo xpto por quê? porque ele está lá na minha branch feature XPTO, se eu vir aqui agora, git checkout feature arquivo XPTO num ls, ela voltou git log eu não tenho adicionando a linha porque eu não fiz ali não adicionei a linha

**[04:52]** aqui na minha feature arquivo xpto foi lá na minha branch main só que agora que que eu vou fazer um merge eu quero juntar o que eu fiz na minha nova branch com a branch main beleza aí para isso que que eu vou fazer eu vou vir aqui o kit a média a empresa a opa ou rimou a putz botar aqui o abrante né vai certo que dá certo né a lá e aí o que que ele vai fazer ele cria um novo commit colocando ó merge branch feature arquivo XPTO eu tô fazendo ali um merge poderia colocar aqui mais alguma coisa na mensagem poderia mas não vou fazer isso não vou salvar beleza agora se eu der um ls sobre o vs code eu tenho o arquivo xpto e eu tenho também aqui ó o teste que eu adic adicionando linha, tenho aqui o merge que eu fiz aqui com a branch aqui de feature.

**[06:32]** Mas aí você vê que também vem, ó, aqui, ó, veio também o commit que eu fiz, adicionando o arquivo xpto. Esses caras aqui são unificados., aqui ó, tem o adicionando o git ignore, eu tenho aqui o commit que eu fiz aqui também ó, adicionando o arquivo XPTO txt ele diz ó, que era do arquivo XPTO aqui adicionando linha e a feature arquivo XPTO ele carrega aqui para mim, certo? Eu dei um clear, agora eu posso vir aqui, git branch, menos d, botar aqui, feature, arquivo XPTO, ele deleta para mim.

**[07:18]** Por que que ele não reclama agora quando eu faço essa exclusão porque ele percebe que eu fiz ali o merge então ele não beleza não vai perder nada diferente do que aconteceu antes quando eu tinha que botar o "-d", eu ia perder aqui eu ia perder ali histórico aqui no caso não é porque eu fiz o merge então dessa forma eu consigo juntar aí o meu código que tem um ramo criado o meu principal ele vai criar um novo commit e vai adicionar ali todo o histórico de commit

---

← [Gerenciamento básico de branchs](../m04-branches/dp04-m04-a02-gerenciamento-basico-de-branchs.md) · [Rebase](../m04-branches/dp04-m04-a04-rebase.md) →
