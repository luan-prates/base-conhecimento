---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Branches"
aula: 5
titulo: "Cherry pick"
duracao: "06:25"
status: transcrita
conteudo_id: 31
video_id: "03bf0a18-f7b2-441a-b341-f303fd565e80"
temas: []
---

# Cherry pick

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Branches](dp04-m04-branches.md)

← [Rebase](../m04-branches/dp04-m04-a04-rebase.md) · [Git tag](../m04-branches/dp04-m04-a06-git-tag.md) →

## Transcrição

**[00:00]** Show de bola! Então agora você já sabe como trabalhar unificando as suas branches utilizando o Git Merge ou o Git Rebase. Mas eu vou te mostrar um outro cenário que pode acontecer. Digamos que você tem o seu projeto, tem lá a sua branch main, você criou uma branch de feature para você trabalhar numa nova feature, num novo recurso da sua aplicação, mas surgiu aí um bug. No meio do andar de desenvolvimento surgiu um bug, isso acontece muito comum. Só que esse bug tem uma particularidade, ele impacta diretamente o que você está fazendo. Você precisa da correção desse bug. Só que esse bug, a correção desse bug, está sendo feito por uma outra pessoa da sua equipe, ou seja, o que você está desenvolvendo e a correção desse bug estão em branch diferente. E você precisa disso o mais rápido possível, você não pode esperar que essa correção vá para a branch principal, para a branch main, e depois você faça ali um merge ou um rebase para a sua branch de feature para pegar essa correção.

**[01:10]** Você precisa pegar direto da branch desse membro da equipe que está corrigindo. Para esse caso, existe o CherryPick. Com o CherryPick você consegue pegar um commit que está em uma outra branch e unificar com a sua diretamente. Vamos ver como a gente faz isso na prática. Eu tenho aqui o meu Git, deixa eu botar aqui o Git branch. Eu tenho ali o meu feature e arquivo rebase. Deixa eu deletar esse cara. Git branch, menos D. Aqui, feature, arquivo rebase, deletei, e agora eu vou executar aqui um git log, né, verificar aqui, tenho adicionando o arquivo main.tature, deixa eu botar aqui, sei lá, arquivo novo.

**[02:12]** Tá, beleza. Agora eu vou fazer o seguinte, echo, arquivo novo, e vou botar aqui no novo, opa, novo e vou botar aqui no novo arquivo .txt Está lá, no ls, está lá, novo arquivo .txt Vou executar aqui um git add Opa, volta aqui um git add opa volta aqui, git add git commit menos m botando aqui adicionando um novo arquivo beleza vou dar um clear aqui git branch branch Beleza. Vou dar um clear aqui. Git branch.

**[03:08]** Branch. Está lá. Vou fazer aqui um git checkout main. Para voltar aqui para a minha main. Não vai ter lá o meu arquivo. O meu novo arquivo. Beleza. Adicionei ali o arquivo, meu novo arquivo. Beleza, adicionei o arquivo na minha branch e agora eu vou simular a branch de hotfix a partir da minha branch main. git checkout hotfix correção. Opa, vamos fazer certo, né? Faz certo que dá certo. Menos B, tá lá, criei. E agora eu vou vir, né? Git. Que Git o quê, rapaz? É a Git branch. Tá lá no hotfix.

**[03:55]** E agora eu vou vir. Eco. Arquivo. Correção. Certo. correção correção certo aqui em correção ponto opa correção ponto txt ok ls tá lá git add, git commit, menos m, colocar aqui a mensagem, adicionando correção, adiciono aqui, git status, beleza, git log, está lá, hotfix,ix beleza don't clear e agora eu vou executar aqui o git para fazer o cherry pick eu preciso ter o hash do commit então vem aqui git status e git status, sysmet com git status, git log vou pegar aqui git log vou pegar esse hash botar aqui notepad esse cara aqui é o commit que tem um arquivo de correção então beleza peguei aqui o hash e agora o que eu vou fazer? Vou sair aqui, vou fazer um checkout, git checkout, para a minha branch de fiche.

**[05:30]** Não tem aqui o arquivo de correção, porque eu não estou trabalhando com ele aqui. Eu vou fazer aqui o git cherry kick. E vou pegar aqui o hash do commit, vou colar aqui e executar. Se eu der um ls, olha lá, o arquivo correção está aqui agora. Por quê? Porque eu fui lá na branch, peguei esse commit e trouxe para a minha branch. Se eu executar o git log, agora acertei, não confundi. Está aqui, adicionando correção. Peguei o commit e incorporei na minha branch. Sem ter que mexer em branch main, sem ter que fazer merge, sem ter que fazer rebase, nada disso. Foi lá pontualmente e peguei ali o commit.

**[06:23]** Então, dessa forma, você consegue pegar commit de outras branches, caso você precise.

---

← [Rebase](../m04-branches/dp04-m04-a04-rebase.md) · [Git tag](../m04-branches/dp04-m04-a06-git-tag.md) →
