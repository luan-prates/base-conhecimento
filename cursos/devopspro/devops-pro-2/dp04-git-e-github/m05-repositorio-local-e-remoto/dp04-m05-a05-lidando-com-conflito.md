---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Repositório Local e Remoto"
aula: 5
titulo: "Lidando com conflito"
duracao: "09:03"
status: transcrita
conteudo_id: 37
video_id: "966b7609-de1a-42b2-bdf1-fe0ec1c07f22"
temas: []
---

# Lidando com conflito

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Repositório Local e Remoto](dp04-m05-repositorio-local-e-remoto.md)

← [Trabalhando com repositório remoto](../m05-repositorio-local-e-remoto/dp04-m05-a04-trabalhando-com-repositorio-remoto.md) · [Gitfetch](../m05-repositorio-local-e-remoto/dp04-m05-a06-gitfetch.md) →

## Transcrição

**[00:00]** Bom, então agora vamos aumentar um pouquinho a complexidade quando estamos lidando aqui com repositório remoto, trabalhando com equipe. Antes de começar a trabalhar com conflito, vamos ver como é que acontece o processo de envio de código e pegar código novo de outros membros da equipe num cenário feliz, utilizando a mesma branch. Eu tenho aqui o repo aula. Deixa eu voltar aqui para o meu console. E eu vou fazer o seguinte. Eu vou pegar aqui e vou adicionar mais uma linha lá no meu main.txt. Beleza? Nova linha no arquivo main. Certo? Vou adicionar aqui main.txt, beleza. Então, rs agora eu vou executar aqui um git commit, vou passar aqui o git commit menos a, para ele já adicionar, menos m nova linha no main.txt.

**[01:06]** Adiciono aqui. Beleza. Eu agora tenho aqui o meu arquivo alterado. E eu vou agora simular uma outra alteração no arquivo txt. Certo? Vou editar aqui novamente. E eu vou botar aqui outra linha. O que vai acontecer aqui? Eu fiz alteração no main.txt e uma outra pessoa da minha equipe fez alteração no arquivo.txt. São arquivos diferentes. Não tem conflito. Não tem nenhum problema aqui em relação a conflito de arquivo. Estou trabalhando em um arquivo e a pessoa da minha equipe está trabalhando em um outro arquivo. Como se estivesse trabalhando em uma parte do código e outra parte do código. Certo? Eu ainda não enviei a minha alteração de arquivo e eu vou tentar fazer agora um git push. Vou executar aqui num enter. Ah, e fala olha, você não pode fazer um git push.

**[02:05]** Por quê? Você não pode enviar o arquivo porque já tem alteração lá no repositório remoto que você não tem. Então, sempre que eu vou enviar as minhas alterações para um repositório, eu preciso primeiro atualizar o meu repositório local. Então, eu vou vir aqui e vou fazer um git. Pum. Executo. ele vai pedir minha senha beleza ó opa eu tenho divergências aqui nesse projeto você precisa fazer uma reconciliação aqui você precisa é juntar a sua alteração local e a sua alteração e alteração remota que tem lá de outras pessoas da sua equipe como é que você faz isso para definir o modo de consolidar essas alterações eu tenho que adicionar uma configuração aqui ó ele mesmo já diz ó você pode utilizar o git pull rebase false, que aí vai sempre fazer um merge, certo? Ou eu posso botar o rebase true, que aí vai fazer um rebase.

**[03:10]** Eu gosto de utilizar, aqui no caso, o merge. Então, eu preciso definir essa configuração. Certo? Sem isso, o git não sabe o que fazer, quando tem essas alterações que precisam ser juntadas. Então, eu vou utilizar o git config pull rebase false. Dou um clear aqui e agora eu faço aqui o git pull novamente. Aí, agora sim, o que vai acontecer? Ele vai juntar e vai falar assim, olha, tem alterações aqui, preciso fazer um commit aqui de merge. Então, ele vai botar aqui um comentário, merge branch main com o meu repositório remoto. É isso que eu quero fazer? É isso que eu quero fazer. Vou lá, beleza. Agora, se eu vir aqui em git log, está lá.

**[03:58]** Eu tenho aqui um merge juntando os dois. Nota que ele está local ainda. Para resolver aqui, para subir esse cara, eu venho aqui, git push. Não vou fazer errado, faz certo que dá certo. Vem aqui, o que vai acontecer no meu repositório eu tenho lá o main a nova linha e eu tenho a alteração que já estava no arquivo txt, eu peguei a minha alteração local, alteração remota juntei, fiz um merge, poderia fazer com rebase, fazendo uma alteração no config, eu escolhi fazer com merge e agora está consolidado a minha alteração no config, eu escolhi fazer com merge e agora tá consolidado a minha alteração e alteração no outro membro da minha equipe. Mas agora vamos lidar com conflito nos arquivos, quando eu tenho eu localmente trabalhando no arquivo e uma outra pessoa também trabalhando no arquivo só que remoto. Eu vou agora fazer o seguinte, vou pegar aqui o xpto.txt, só tem aqui uma linha, e vou alterar aqui, vou adicionar, aqui vou botar nova linha usuário remoto.

**[05:23]** Nova linha aqui do meu usuário remoto. Nova linha aqui do meu usuário remoto. Dou aqui um commit. Beleza. Certo? Agora eu vou vir aqui no meu repositório local e também vou alterar o arquivo XPTO. Vou abrir aqui o VS Code para mudar um pouquinho. Ele abriu aqui. Certo? Vou aqui pegar o XPTO e vou botar nova linha usuário local vou salvar e aqui vou fechar aqui e vou executar aqui o git add git commit menos m alteração local local, beleza um commit, agora eu tenho alteração no mesmo arquivo, sendo feita localmente e remotamente se eu executar agora o git push, ele não vai deixar.

**[06:30]** Eu tenho que primeiro executar o git pull. Vamos ver o que vai acontecer. Olha lá, ele fala, olha, tem conflito aqui no merge. Ele tem conflito aqui de merge. Então, o que eu vou ter que fazer agora? Eu vou ter que consolidar tem conflito aqui de merge então o que que eu vou ter que fazer agora eu vou ter que consolidar esse conflito para isso vou abrir aqui o meu vs code poderia ser o vim sublime qualquer um e vamos ver o que que aconteceu com o arquivo olha lá olha o que que aconteceu Ele me mostra aqui, ó, a alteração que foi feita remotamente, ó, ele bota aqui separado. Essa alteração aqui foi feita remotamente. Aqui, ó, linha do usuário remoto. E aqui, o que eu fiz.

**[07:17]** Então, o que eu faço aqui? Eu vou consolidar a alteração. Posso ver aqui, ah, isso aqui eu vou tirar e eu quero juntar os dois. Ou então poderia retirar o que foi remoto. Pô, o usuário teve algum engano, sei lá. Esse tipo de resolução de conflito é bom ter as duas partes juntas pra ver o que que tá acontecendo, como é que corrige, o que que aconteceu ali, se teve algum engano, enfim. Mas eu vou fazer o seguinte, eu vou deixar os dois, vou deixar dessa forma aqui, certo? Aí agora eu venho aqui, git add, certo? Git commit. Olha lá, faço merge aqui, resolvendo o conflito.

**[08:40]** Vou ver aqui. salvei, git log, merge, cadê, tá lá, consegui subir, se eu voltar aqui no meu arquivo, tá lá, as duas linhas, resolvi o problema de conflito. Então dessa forma você vai trabalhar caso tenha algum problema de conflito ali duas pessoas trabalhando no mesmo arquivo. O ideal é que isso seja assim raro, não aconteça com tanta frequência, mas pode acontecer e novamente para decidir ali qual vai ser a alteração é bom que estejam as duas partes ali envolvidas.

---

← [Trabalhando com repositório remoto](../m05-repositorio-local-e-remoto/dp04-m05-a04-trabalhando-com-repositorio-remoto.md) · [Gitfetch](../m05-repositorio-local-e-remoto/dp04-m05-a06-gitfetch.md) →
