---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Primeiros passos com Git"
aula: 3
titulo: "Gerenciamento de Commits"
duracao: "12:56"
status: transcrita
conteudo_id: 24
video_id: "3c1741ab-a7b0-41f6-a2bf-c6c4282e84af"
temas: []
---

# Gerenciamento de Commits

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Primeiros passos com Git](dp04-m03-primeiros-passos-com-git.md)

← [Gerenciamento de Arquivos](../m03-primeiros-passos-com-git/dp04-m03-a02-gerenciamento-de-arquivos.md) · [Ignorando arquivos com .gitignore](../m03-primeiros-passos-com-git/dp04-m03-a04-ignorando-arquivos-com-gitignore.md) →

## Transcrição

**[00:00]** Show de bola! Então agora que eu criei o meu commit, né? Criei alguns commits, criei dois, né? Na verdade. Adicionando ali o arquivo, alterando e criando esses marcos ou snapshots na linha do tempo do meu repositório, que é justamente o commit. Eu agora vou gerenciar esses commits, ver o que eu posso fazer, voltar no tempo ali, verificar as alterações, enfim. Mas antes, eu quero te mostrar duas formas diferentes de fazer um commit. Porque, como eu mostrei no vídeo anterior, eu, executando o Git commit, eu preciso abrir o editor de texto, adicionar mensagem, mas dá para fazer isso de uma forma mais rápida e mais simples. Deixa eu limpar aqui. fazer isso de uma forma mais rápida e mais simples. Deixa eu limpar aqui. Eu vou fazer agora uma outra alteração no meu arquivo. Vou botar aqui oiteste. Vou adicionar aqui no arquivo txt.

**[00:59]** Está aqui. Beleza. E aí o que vai acontecer? Agora já adicionei o arquivo já estava aqui não sei porque eu fiz o ls mas tudo bem botei aqui o git status ele está como modified eu modifiquei esse arquivo e agora vou fazer o seguinte eu vou executar aqui o git add novamente para adicionar no stage area e agora eu vou executar o git commit mas diferente do que eu fiz antes dessa forma onde ele abre o editor de texto para botar mensagem eu vou agora botar aqui "-m", e vou botar a mensagem.

**[01:51]** Nova alteração no arquivo .txt. Fecha aqui, dou Enter, e olha lá. Ele vai lá e já faz o commit. Eu não preciso abrir editor de texto, colocar a mensagem, salvar, para poder fazer o commit. Eu coloco a mensagem passando o "-m", e ele já faz ali direto para mim ou eu posso fazer também o seguinte deixa eu agora, vou fazer aqui diferente, vou abrir o VX Code vai abrir aqui para mim vamos ver como é que está aqui o arquivo teste, foi teste eu vou botar aqui novo teste você nota que a minha imaginação assim para escrever exemplo é maravilhosa mas vamos focar aqui no conceito fechei aqui fechei beleza agora vou botar aqui ó git status tá novamente como modifiais eu modifiquei aqui o arquivo. O que eu vou fazer agora? Eu vou executar o git commit "-a", "-m", e aí eu boto a mensagem novamente.

**[02:55]** commit rápido para o arquivo .txt executo. Ah lá, ele fez eu tiro aqui git status ah lá, não tem mais nenhum commit, ou melhor não tem nenhuma alteração no meu diretório, no meu repositório então o que que acontece com o "-a", eu não preciso adicionar no stage area ele já vai direto não preciso executar lá o git add ele preciso adicionar no stage area. Ele já vai direto. Não preciso executar lá o git add. Ele já adiciona e faz o commit todo de uma vez. Então, são dois atalhos aí que me ajudam bastante ali no dia a dia. Tem mais produtividade. Mas cuidado com esse lance de adicionar já comitando.

**[03:40]** Tenha cuidado com isso. É importante. Mas beleza. Criei aqui mais dois commits mais dois commits e agora eu quero verificar esses commits que eu criei pra isso eu tenho o git log se eu vir aqui eu tenho aqui todos os logs que eu fiz se eu der um enter aqui, vai me mostrando até o final dos logs, ou melhor dos logs que eu fiz, se eu der um enter aqui, ó, aí vai me mostrando até o final aqui dos logs, ou melhor, dos commits que eu fiz, aí tem aqui, ó, adicionando arquivo txt, alterando arquivo txt, nova alteração no arquivo txt e o commit rápido para o arquivo txt, eu tenho aqui os quatro commits que eu fiz, esse aqui é o comitê corrente é o último comitê que eu fiz tanto que ele está aqui com o head head main na minha branch main a gente vai ver mais sobre a branch o head é onde está ali a minha alteração de repositório a gente também vai falar mais sobre o head mais na frente mas o head ele é em qual momento atual eu estou ali que eu tô trabalhando tá beleza e nota que o seguinte cada comitê ele tem esse hash aqui naquele gerado é que o identificador único do comitê então não vou eu não vou ter ele é comitê com códigos iguais no mesmo repositório, não vou ter isso.

**[05:09]** E aqui eu tenho o autor do commit. Lembra que eu falei lá que eu preciso configurar o username e o username e-mail? Está aqui, eu tenho aqui justamente o username e o username e-mail. E aqui eu tenho o momento em que foi feito esse commit. E aqui a mensagem de cada commit. Essa aqui é a estrutura que aparece para mim com o Git log para cada commit. Beleza? Eu posso dar uma olhada também. Opa, deixa eu sair daqui. Opa. Deixa eu sair daqui. Com o Q, beleza. E eu posso ver também as modificações de um determinado arquivo. Como, por exemplo, aqui. Git log menos P arquivo ponto txt.

**[05:57]** Aí vai me mostrar as alterações que rolaram no arquivo. Se eu quiser ver o arquivo especificamente, ele me mostra o que foi adicionado, o novo teste, ele vai mostrar ali também o que foi adicionado, o reteste, ali o teste e que o arquivo foi criado. Certo? Se eu quiser, então, por exemplo exemplo ver aqui agora, code, deixa eu ver, deixa eu deletar esse aqui, waytest, e salvar aqui, salvo aqui, git status, está aqui como modified, eu vou executar novamente com git commit menos a, menos m e colocar que é removendo uma linha do arquivo .txt foi, e agora vou executar aqui, git log .t log menos p arquivo.txt aí ele mostra, deletei aqui a linha oitest e ele vai me mostrando exatamente o que rolou para cada commit, quando eu especifico qual é o arquivo que eu quero ver, certo? Agora eu vou fazer o seguinte, eu estou aqui com o meu commit mais recente, onde eu adicionei, onde eu removi, enfim.

**[07:33]** Eu quero voltar a um commit anterior, quero voltar aonde eu tinha aqui uma linha a mais. Quero ver o que aconteceu. Puts, cara, como é que era esse arquivo no commit anterior? Vamos dizer que seja um projeto ali que não está mais compilando, algo desse tipo. E eu quero voltar um commit para ver o que tinha em relação, o que foi alterado, enfim. Eu quero dar uma olhada no commit anterior. Para isso, eu vou vir aqui novamente, git log, isso eu vou vir aqui novamente git log e vou pegar aqui o hash do arquivo que eu quero, ou melhor, o hash do commit que eu quero voltar. No caso, eu vou voltar esse aqui, tá? Vou voltar esse terceiro aqui, beleza?

**[08:21]** terceiro aqui, beleza? esse aqui opa, pera, vou para esse aqui peguei ali o hash e vou executar aqui o comando git deixa eu dar um clear aqui git checkout e vou colar aqui o hash, executo beleza dou um clear e agora eu vou abrir o VS Code novamente e ver como é que tá aqui vamos lá ó o arquivo a vazio não tem nada porque eu peguei ali um comit com arquivo vazio deixa até ver aqui aqui, git log e pegar aqui, adicionando o arquivo txt, eu peguei o eu peguei o hash do momento em que eu adicionei o arquivo, peguei lá o meu último commit, eu pensei que tinha pegado lá um anterior, deixa eu fazer o seguinte, vamos voltar lá pra versão mais recente, vou botar aqui Git Checkout, o nome da minha branch, beleza, voltei, aqui, ó, o meu head, né, que é o meu ponto atual de trabalho, voltou para a posição mais recente, e agora vem aqui, ó, mostra aqui, aqui, vou botar aqui, nova alteração, beleza.

**[09:46]** Agora vem, novamente, git checkout, e vou adicionar aqui. Beleza. Volto lá, olha lá, oi teste, no teste e oi teste. Eu tenho aqui o meu commit anterior anterior agora beleza ok então fiz cagada na removi lá a linha não quero não o seguinte volto aqui na git checkout main e eu vou remover o meu commit atual ver aqui ó rs aqui meu arquivo git log beleza então quero remover esse carinha aqui, o que eu vou fazer? eu vou remover aqui esse último cara então para isso eu pego aqui e executo git reset, botar aqui soft, eu boto head cadê, cadê?

**[11:04]** aqui, 1 o que esse carinha vai fazer? ele vai remover o meu commit, o meu último commit mantendo as alterações que eu fiz em untracked executo, vem aqui ó, opa tá aqui ó a alteração eu ainda removi a linha só que se eu vir aqui ó git status ele está com modified então o que ele fez aqui ele removeu o commit mas a modificação ainda está aqui. Então, eu consigo utilizar caso eu queira. E agora, para voltar ao meu estágio anterior, com as três linhas aqui, descartar essas alterações que eu fiz, eu executo aqui um git reset e eu passo aqui a flag hard.

**[12:04]** Olha lá. Beleza, ele volta, commit rápido aqui e se eu voltar aqui no meu arquivo, está lá, está no estágio normal. Então, se você executar um git reset soft, ele vai remover o commit e vai manter ali o estado dos arquivos, né? Para você modificar, adicionar, corrigir alguma coisa. Agora, se você quiser realmente alterar o arquivo, voltar ele ao estágio anterior desse commit que você resetou, que você removeu, você vai passar ali o hard. E caso você queira voltar, git reset, passando ali o hard, ele vai acertar tudo para o último commit, para a última alteração que você fez, a tua última linha do tempo.

**[12:55]** Beleza?

---

← [Gerenciamento de Arquivos](../m03-primeiros-passos-com-git/dp04-m03-a02-gerenciamento-de-arquivos.md) · [Ignorando arquivos com .gitignore](../m03-primeiros-passos-com-git/dp04-m03-a04-ignorando-arquivos-com-gitignore.md) →
