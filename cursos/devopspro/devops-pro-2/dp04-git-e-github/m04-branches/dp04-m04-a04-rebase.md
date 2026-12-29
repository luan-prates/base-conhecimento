---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Branches"
aula: 4
titulo: "Rebase"
duracao: "08:35"
status: transcrita
conteudo_id: 30
video_id: "7d9367f5-6ea1-4797-afce-c6fecc49fa61"
temas: []
---

# Rebase

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Branches](dp04-m04-branches.md)

← [Merge](../m04-branches/dp04-m04-a03-merge.md) · [Cherry pick](../m04-branches/dp04-m04-a05-cherry-pick.md) →

## Transcrição

**[00:00]** Bom, então agora que você já sabe como fazer o Git Merge para unificar as branches, existe uma outra forma de fazer essa unificação que é utilizando o Git Rebase. Mas qual é a diferença entre o Git Merge e o Git Rebase? Nós vimos que com o Git Merge eu tive que criar um commit ali que foi o ponto de merge, o ponto de unificação entre as branches. Então, sempre que eu utilizo o Git merge, eu estou fazendo ali um commit a mais. E quando eu estou utilizando o Git rebase, isso não acontece. Por quê? Porque o rebase vai pegar todos os commits da branch que eu estou utilizando e vai fazer uma movimentação para a branch que eu estou querendo unificar.

**[00:50]** Então ele não vai fazer essa junção através de um commit, ele vai pegar todos os commits da minha branch e vai empurrar, vai colocar lá na branch que eu quero unificar. Nós vamos ver que tem alguns problemas em relação a isso e não se deve utilizar o rebase para todos os casos então vamos ver na prática como funciona o rebase e falar depois um pouquinho sobre quando utilizar, quando não utilizar você vai ver aqui na prática porque e como vamos dar uma olhada então aqui. Eu tenho o git log. Meu último commit foi aqui utilizando o merge. Fazendo aqui o merge. Foi o meu commit de merge. Então agora vamos fazer o seguinte. Vamos voltar aqui.

**[01:38]** E eu vou criar uma nova branch. Eu vou utilizar aqui git checkout. Certo? Vou botar aqui featuring, deixa eu ver aqui, arquivo, underscore rebase, certo? Ah, faz certo que dá certo, checkout, menos b, se eu quero criar eu preciso passar o "-b". Ok, criei, vou botar aqui git log, estou aqui, feature, arquivo rebase.txt agora bota aqui rebase.txt, dou um enter, beleza?

**[02:59]** git log, tá lá, adicionando o arquivo rebase.txt. Agora eu vou fazer o seguinte, eu vou mexer nessa timeline aqui. Eu adicionei agora esse commit no rebase. Eu vou voltar pra minha branch main e simular como se tivessem adicionado ali alguma coisa, seja por merge ou fazendo commit na main, mas não faço commit direto na main, a gente vai falar sobre boas práticas, mas vamos simular que tem mais alguma coisa lá na minha branch main. Vou dar um clear aqui, git checkout main, beleza? beleza? estou aqui na main, agora eu vou novamente echo adicionando arquivo main, opa o main.txt. Git status.

**[04:08]** Down-tracked. Git add. Git commit. Menos M. Adicionando. Desculpa. Adicionando o arquivo main.txt ok agora git status git log agora sim tem o merge e tem aqui o adicionando arquivo main vou sair e vou dar um clear para poder voltar lá para minha branch de feature, checkout, feature, voltei, um ls, o main sumiu, estou aqui só com o meu rebase txt, e agora vou fazer o seguinte, vou botar aqui um echo adicionando o arquivo, vou botar aqui não, acabei de adicionar, nova linha no arquivo vou botar aqui não acabei de adicionar nova linha no arquivo arquivo rebase.txt txt beleza rebase.txt vou dar um catch aqui no rebase agora eu tenho duas linhas beleza git add para adicionar aí no stage, e agora eu dou um git commit, passando aqui o "-m", adicionando nova linha no arquivo rebase.txt olha lá, beleza ls, show de bola

**[05:50]** agora vamos fazer aqui o uso do rebase, eu vou executar aqui o git checkout main certo, voltei ali pra minha branch main ls, olha lá, tá o main.txt não tem o rebase. E agora sim, eu vou fazer aqui, rebase, feature, arquivo, rebase. Fiz lá a junção da minha branch de feature com a minha branch main, utilizando o rebase, não utilizando o merge. Vamos dar uma olhada no que aconteceu. utilizando o rebase não utilizando o merge vamos dar uma olhada o que que aconteceu vou voltar aqui para o meu meu terminal e executar o git status opa que git status que fiz? make git status git log vamos lá então olha aqui olha que interessante eu tenho o adicionando o arquivo main txt e eu tenho aqui o adicionando nova linha adicionando arquivo rebase e mais para baixo eu tenho aqui o merge só que olha que interessante a gente sabe que juntando a linha do tempo dos dois o adicionando arquivo main ele tá antes do adicionando nova linha no arquivo rebase txt, né? Porque eu adicionei o arquivo adicionei o main, ou melhor, adicionei o rebase, adicionei o main e depois adicionei essa nova linha. Então o rebase, ele dá uma zoada, ele dá uma cagada aí nos commits, na nossa linha do tempo, no nosso histórico. E como o objetivo do Git, né?

**[07:28]** Trabalhar E como o objetivo do Git, trabalhar com versionamento, trabalhar com uma ferramenta para gerenciamento de código, é ter o meu histórico de forma fiel, trabalhar com o Rebase pode ser um problema. Então, qual é a dica que eu dou para você? Nunca trabalhe com o Rebase se você for juntar branch com alguma branch que vai ser principal. Nesse caso aqui, como a gente fez, da feature para main, isso é um problema, porque eu estou carregando o histórico todo bagunçado para minha branch principal, para minha branch main. Se você está trabalhando com uma branch que ela é temporária, uma branch de feature, algo que você está mexendo e tem algum commit na branch principal, na branch de desenvolvimento, você quer pegar esses commits e colocar na sua branch de feature, na branch que você está trabalhando, que futuramente vai ser removida aí não tem problema nenhum, porque você não vai afetar o histórico da sua branch principal, de alguma branch principal do seu projeto, certo?

**[08:30]** Então, não utilize o rebase para unificar branches principais, ok?

---

← [Merge](../m04-branches/dp04-m04-a03-merge.md) · [Cherry pick](../m04-branches/dp04-m04-a05-cherry-pick.md) →
