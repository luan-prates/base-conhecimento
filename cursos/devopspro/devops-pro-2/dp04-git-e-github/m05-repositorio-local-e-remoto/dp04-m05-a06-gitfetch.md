---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Repositório Local e Remoto"
aula: 6
titulo: "Gitfetch"
duracao: "06:38"
status: transcrita
conteudo_id: 38
video_id: "0d1f53de-c9d3-43cf-9a0b-3f4a08adb73a"
temas: []
---

# Gitfetch

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Repositório Local e Remoto](dp04-m05-repositorio-local-e-remoto.md)

← [Lidando com conflito](../m05-repositorio-local-e-remoto/dp04-m05-a05-lidando-com-conflito.md) · [Gitlog](../m06-rastreamento-do-codigo/dp04-m06-a01-gitlog.md) →

## Transcrição

**[00:00]** Bom, nós vimos aqui como trabalhar com o gerenciamento de conflito do nosso código, como fazer a junção de uma alteração remota com uma alteração local, mas o GitPool é um pouco invasivo, ele faz a alteração de uma forma muito bruta. Eu executo o GitPool, ele já faz o merge, caso tenha conflito ele alerta e eu tenho que alterar. É uma forma muito invasiva, muito bruta de se fazer a consolidação do código. E caso você queira fazer a alteração de uma forma muito mais suave, não dessa forma bruta direto com o GitPool, você pode utilizar o GitFat. Com o GitFat você pega as alterações remotas mas ele não faz ali um merge diretamente você consegue trabalhar com o código remoto e o seu código local na branch remota e local ao mesmo tempo e com isso você consegue consolidar o código antes fazer um merge e enviar lá remotamente vamos fazer isso aqui agora utilizando o git fat. Você vai ver que é muito mais suave essa consolidação de arquivos.

**[01:10]** Para começar, eu vou fazer o seguinte, eu vou criar aqui uma alteração no meu arquivo main, deixa eu botar aqui nova linha local, e eu vou botar aqui como se eu estivesse utilizando o fetch, que vai ser o meu exemplo, e eu vou colocar aqui o main.txt, adicionei aqui, e vou fazer o commit, git commit, menos a menos m, nova alteração, beleza, fiz aqui a nova alteração ok, alterei aqui localmente agora o que eu vou fazer? eu vou alterar o mesmo arquivo mentxt localmente, lá direto no meu navegador para simular novamente o conflito de código beleza, vou botar aqui vou botar aqui nova linha.

**[02:08]** Nova linha. Remoto. Vou botar aqui o FET. E vou fazer aqui um commit. Beleza? Fiz aqui a alteração. E agora, o que eu vou fazer? Eu não vou executar o git o git pull eu vou utilizar agora o git fetch para pegar as alterações deixa eu voltar aqui no meu terminal me dá um clear e eu vou executar aqui o git fetch botando aqui o nome do meu repositório remoto, no caso o origin. Vai pedir minha senha. Beleza, foi lá. Agora se eu olhar aqui, o meu arquivo, main.txt, tá lá, só tem aqui a minha alteração local.

**[03:00]** E se eu executar aqui git branch, olha lá, ele tem as duas branches, mas eu vou fazer agora o seguinte, vou botar o git branch menos r para ele listar os meus repositórios remotos. Aí olha aqui, eu tenho o origin main e tenho o origin também nova branch, que é a outra branch que eu tenho também lá. Certo? E agora eu quero verificar só a alteração que foi feita remota. Eu quero acessar essa branch remota aqui, o origin main, sem consolidar nada. Eu não quero alterar a minha branch local em relação a minha branch remota. Para isso, eu vou fazer aqui, utilizando o git checkout.

**[03:48]** Coloco aqui o nome da branch, ele vai mudar aqui para mim, e se eu olhar, cat main txt, está lá, a alteração remota, igualzinho, está lá no repositório remoto. Eu baixei o código do meu repositório remoto, da branch rem código do meu repositório remoto da branch remota sem alterar aqui o local não teve aquele processo bruto de fazer merge fazer rebase nada disso eu consigo fazer uma alteração uma verificação uma alteração muito mais suave aí agora eu posso inclusive fazer o seguinte. Vir aqui, Git diff. Para ver a diferença aqui do main com o origin main. Aí ele mostra, olha aqui. Alteração que tem em relação a sua branch local com a branch remota.

**[04:40]** Nessa nova linha local. Nova linha remota. E é isso aí. Aí, com isso, o que eu posso fazer? eu posso agora fazer um merge caso eu queira, posso vir aqui git checkout main vou vir aqui certo? vou fazer um git merge com a minha branch lá, remota. Origin main. Aí ele vai falar que tem conflito ali de merge. Né? Eu vou resolver. Mas você nota que eu optei em fazer. Olha lá, eu vou fazer aqui a mesma coisa que eu fiz antes. É muito mais suave a verificação vem aqui ó git commit menos a menos m merge com git fetch certo e aqui eu faço um git push.

**[05:50]** Se eu quisesse fazer um rebase, eu faria, eu poderia fazer o que eu quisesse. Por quê? Porque eu peguei a branch separadamente na minha branch local, utilizando o git fetch. Se eu voltar agora aqui, meu repositório, cadê? Cadê aqui? Meu repositório, atualizo, tá lá, ó, aqui, os dois, as duas linhas consolidadas. Então, se você quiser utilizar uma forma mais suave, que não seja tão bruta, fazendo merge ou rebase direto, como o GitPool faz, você pode utilizar o GitFetch e fazer de uma forma mais suave, chamando a pessoa que também trabalhou naquele arquivo, fazendo as alterações e aí sim você consolida tudo de uma forma que não seja bruta como o GitPool.

---

← [Lidando com conflito](../m05-repositorio-local-e-remoto/dp04-m05-a05-lidando-com-conflito.md) · [Gitlog](../m06-rastreamento-do-codigo/dp04-m06-a01-gitlog.md) →
