---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Primeiros passos com Git"
aula: 2
titulo: "Gerenciamento de Arquivos"
duracao: "07:45"
status: transcrita
conteudo_id: 23
video_id: "8e34b7ff-630e-48e4-a417-0791d69d83bf"
temas: []
---

# Gerenciamento de Arquivos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Primeiros passos com Git](dp04-m03-primeiros-passos-com-git.md)

← [Configuração Inicial e Primeiro Repositório Git](../m03-primeiros-passos-com-git/dp04-m03-a01-configuracao-inicial-e-primeiro-repositorio-git.md) · [Gerenciamento de Commits](../m03-primeiros-passos-com-git/dp04-m03-a03-gerenciamento-de-commits.md) →

## Transcrição

**[00:00]** Demorou, então agora o git está configurado, o repositório criado, vamos trabalhar agora com os arquivos nesse repositório e começar a versionar eles aqui dentro. Eu vou criar aqui então o meu primeiro arquivo, é esse não tem nada e vou criar o meu arquivo aqui utilizando o touch, você pode utilizar o VSCode, Sublime, qualquer forma de criação de arquivo com editor de texto, tanto faz o importante é criar aqui, certo? aqui eu vou criar o arquivo .txt, arquivo vazio mesmo e para começar a trabalhar com ele aqui no meu versionamento, depois que ele está criado eu antes vou fazer o seguinte vou executar o comando git status esse comando serve para você verificar como está o status do seu repositório se tem algum arquivo modificado se não tem qual o status do seu repositório atualmente executo aqui ó olha que legal ele me mostrou aqui ó untracked files arquivos não rastreados e aí no caso ele me mostra aqui o arquivo txt ele até me dá uma colinha aqui ó ele fala ó executa o git add pra você começar a rastrear esse arquivo.

**[01:26]** O que acontece aqui? Eu acabei de criar um arquivo e ele não está rastreado, não está sendo rastreado dentro do meu repositório. Para começar a adicionar o meu arquivo novo no meu repositório, eu vou, então, executar aqui o git add. eu vou então executar aqui o git add. Eu posso executar o git add colocando aqui um ponto, aí ele vai adicionar todos os arquivos que tem alguma alteração ou que foram criados. Cuidado quando você faz dessa forma, porque pode ser que você não queira adicionar algum arquivo ou não quer colocar tudo de uma vez, enfim, cuidado com isso. Eu, no caso aqui, vou colocar arquivo.txt, funciona também. Adiciono, deixa eu limpar aqui, e agora eu executo novamente o git status.

**[02:17]** Aí, olha como é que a parada já mudou. Ele mostrou aqui que o arquivo agora não está mais untracked. Eu tenho aqui alterações para serem comitadas. O que significa isso aqui? Significa que esse meu arquivo foi adicionado na área de stage, uma área intermediária entre o arquivo não ser rastreável, ou alteração não ter sido adicionada no repositório, e o commit, que é o snapshot, que é a criação de um ponto na linha do tempo do meu repositório. Está em uma área intermediária.

**[03:03]** staging, está em uma área intermediária. Toda vez que eu adiciono alguma alteração no meu repositório através de um commit, criando ali o snapshot, criando ali um ponto na linha do tempo do meu repositório, eu vou adicionar ele antes nesse staged area, nessa área intermediária. Então, o Git Edge sempre adiciona os arquivos das alterações nessa área intermediária. Entre ele não estar rastreado e ele ser realmente comitado. Se eu quiser voltar, eu não quero mais adicionar o arquivo .txt nessa área. Eu executo aqui o git reset. Aí ele vai remover desse staging area né aí agora executando o comando git status a lá ele volta aqui no untracked files né ele volta a ser um arquivo que não tá rastreado eu venho aqui novamente git add vou colocar aqui o né, para ver como é que ele vai se comportar, e agora eu vou fazer um commit, né, novamente deixa eu colocar aqui git status, né, ele está ali na minha área intermediária, no meu stage area, né, e agora eu executo, ó, git commit, né, o que vai vai acontecer nesse momento eu vou criar o snapshot vou criar um ponto na linha do tempo executo aí olha o que eu falei do editor de texto padrão ele abre aqui para mim o editor de texto padrão falando olha você tá criando um commit o commit aqui vai adicionar esse novo arquivo, o arquivo txt,

**[04:46]** e você precisa colocar uma mensagem, eu preciso especificar aqui uma mensagem. E aí eu vou botar, opa, adicionando arquivo.txt. Salvo aqui, e ele vai lá, cria para mim aqui esse commit. Então, dessa forma, eu adiciono um arquivo no meu repositório e começo a rastrear ele no meu repositório, utilizando o git add e depois o git commit. Então, é importante você ter em mente o seguinte, que um arquivo no repositório tem alguns status diferentes. Ele pode ser um untracked file, que é o arquivo que não está sendo rastreado ainda pelo meu repositório.

**[05:33]** Ele pode ser um unmodified, ele não sofreu nenhuma modificação ali no repositório. Ele pode ser um modified, modifiquei ele. E pode ser também um staged que ele está ali na área de staged, naquela área intermediária entre ele está untracked e está ali entre o commit ou também o modified aqui por exemplo deixa eu mostrar aqui né por exemplo fica mais claro eu tenho aqui o arquivo deixa eu abrir aqui o vs code vou abrir aqui beleza tá abrindo ok eu tenho aqui o meu arquivo né e não tem nada agora vou botar aqui dentro né vou alterar aí colocando aqui teste vou fechar e agora vou executar aqui o git status olha lá, ele agora como ele já faz parte do meu repositório ele não mostrou aqui como untrack ele mostrou o que? modified, estou com status ali de que ele foi alterado quero agora adicionar essa alteração no meu repositório que eu vou fazer e te é de aí eu posso colocar novamente aqui o texto é o ponto botar aqui e cheguei aqui eu vou fazer o que limite comi o comitá novamente aqui vou criar um snapshot ou um ponto na minha linha do tempo no repositório. Novamente aqui, ele mudou.

**[07:06]** Qual foi a alteração que eu fiz? Eu modifiquei o arquivo .txt. Vou colocar aqui a mensagem. Opa, alterando o arquivo .txt. Salvo esse cara. Fez ali o commit novamente. Se eu executar agora git status, tá lá, não tem nenhuma alteração. Por quê? Porque eu adicionei nesse último commit todas as alterações que foram feitas. Agora, vamos entender como gerenciar os meus commits.

---

← [Configuração Inicial e Primeiro Repositório Git](../m03-primeiros-passos-com-git/dp04-m03-a01-configuracao-inicial-e-primeiro-repositorio-git.md) · [Gerenciamento de Commits](../m03-primeiros-passos-com-git/dp04-m03-a03-gerenciamento-de-commits.md) →
