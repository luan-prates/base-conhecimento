---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Trabalhando com imagens"
aula: 3
titulo: "Avançando com Dockerfile"
duracao: "09:14"
status: transcrita
conteudo_id: 6707
video_id: "d40747b3-4184-45a9-aba6-35760d35b1b8"
temas: []
---

# Avançando com Dockerfile

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Trabalhando com imagens](f302-m04-trabalhando-com-imagens.md)

← [Criando primeira imagem com Dockerfile](../m04-trabalhando-com-imagens/f302-m04-a02-criando-primeira-imagem-com-dockerfile.md) · [ENTRYPOINT vs CMD](../m04-trabalhando-com-imagens/f302-m04-a04-entrypoint-vs-cmd.md) →

## Transcrição

**[00:00]** Agora que você já criou a sua primeira imagem utilizando o docker, o que que acontece aqui? Eu quero mostrar pra vocês alguns comandos que a gente pode sempre trabalhar aqui com o docker e que vão te ajudar. Primeira coisa que vai ser muito comum é um comando chamado de, aqui dentro do seu docker file, é um camarada chamado de workgear, deixa eu só remover todos esses caras aqui embaixo pra gente colocar. Então vamos lá, o primeiro comando aqui é o workgear. O workgear basicamente vai ser o diretório que você vai trabalhar dentro do container, ou seja, é como se quando ele começasse a usar o docker, quando ele começasse a criar a nossa imagem, ele criasse uma pasta lá dentro do container e deixasse você lá dentro dessa pasta. Então eu posso colocar assim, por exemplo, workgear barra app. Isso significa que ele vai criar uma pasta barra app ali pra mim e ele vai deixar eu ali dentro dessa pasta.

**[01:05]** Agora que eu tenho esse meu workgear funcionando, o que que eu posso fazer? Eu posso até mesmo criar um novo arquivo dentro dessa pasta, eu consigo rodar o comando que eu quiser a partir daquele famoso run. Lembra que a gente coloca aqui o run apt-get update, e o que muita gente faz também pessoal, ao invés de ficar apt-get update, run, apt-get isso, apt-get aquilo, normalmente a gente coloca e apt-get install menos isso, legal? Então isso faz com que ele rode um comando e logo em seguida rode o outro comando. Uma outra coisa muito comum também é que pra não ficar muito grande essas linhas infinitas, a gente coloca uma barrinha aqui, porque daí ele continua o comando a partir da linha aqui de baixo, tá? Então basicamente isso aqui vai funcionar fazendo o que a gente queria, legal? Uma outra coisa interessantíssima aqui nesse momento, aqui também, é que eu consigo, por exemplo, na hora que eu tô rodando todos esses comandos e tudo mais, e trabalhando, eu consigo copiar um arquivo que tá dentro do meu computador pra dentro do meu container, tá? Então nesse caso eu consigo dar um copy, por exemplo, html, ou seja, da onde que está aqui da minha pasta container, aqui né, da minha pasta html, pra dentro do meu container. Então eu vou colocar barra user, barra share, barra indinex, barra html.

**[02:43]** Então o que ele está fazendo nesse momento é copiando a pasta, na realidade é uma html né, barra indinex, que a gente vai substituir a pasta html aqui pra mim. Então ele vai copiar aqui esse meu html pra dentro desse cara aqui, legal? Vamos ver o que acontece nesse caso? Então nesse caso aqui eu vou sair do meu container, vou rodar de novo um docker build, vamos ver se vai funcionar tudo que eu acabei de colocar aqui pra mim, tá instalando as paradinhas aqui, tudo bonitinho e prontinho, legal? Agora eu vou dar um docker run, menos it, entrei. Se você perceber aqui, eu já entrei dentro da pasta por padrão, barra app, porque eu tenho o workdir app aqui pra mim.

**[03:43]** Essa foi a primeira coisa. Segunda coisa é que eu tenho o Vim instalado, opa, eu não tenho o Vim instalado por quê? apt-get update, apt-get install Vim. Ah, é óbvio que eu não tenho o Vim instalado galera, vamos sair daqui, vamos sair e fingir que instalou o Vim. Sorry galera, deixa eu dar um build aqui pra mim, vamos lá, acontece com todos os desenvolvedores, às vezes dá uma falhadinha aqui, né? Deixa eu até colocar aqui que fica melhor. Prontinho, deixa ele instalar o Vim, prontinho, agora sim, opa, agora sim eu vou dar um docker run aqui. Vim, oi, o Vim está instalado, agora sim, Wesley. E agora eu vou acessar barra user, barra share, em ginex, e olha só, eu estou com o meu arquivo index.html aqui, por que será?

**[04:49]** Full cycle, opa, então o que está acontecendo é que eu copiei o conteúdo do index.html pra dentro da pasta em ginex, na realidade era html mesmo. Vamos rodar de novo a nossa imagem, docker build, e olha só o que vai acontecer agora galera, isso que eu queria mostrar. Perceba que ele não ficou rodando aqueles monte de comando, por que ele não ficou rodando? Por que ele já tinha isso aqui em cache, passo um, o passo dois, o passo três, ele já tinha em cache, então ele simplesmente ignorou esses passos aqui, e apenas executou esse passo pra montar a minha imagem, e é isso que eu quero mostrar pra vocês pessoal. Basicamente cada linha dessa que ele vai gerar vai ser um chunk de arquivo, vai ser um layer baseado nessa imagem, e se um dia eu criar uma variação dessa imagem, ele já vai usar todos esses layers que ele já tem como base.

**[05:57]** Então se você ver aqui, a única coisa que ele fez diferente foi copiar, porque o passo um, dois e três ele já tinha realizado, então ele tem aqui até o id daquele chunk e ele está aqui usando um cache, então isso aí que eu queria mostrar pra vocês nesse momento pessoal, como com esperto todo esse processo de trabalhar com imagens e containers etc, é porque ele acaba trabalhando sempre dessa forma, então lembre-se, cada vez que você roda um run, e se você modificar esse run agora pra qualquer coisa, aí sim ele vai reexecutar todo esse passo, caso ao contrário, se ele já executou e você nunca mudou, aí sim ele vai conseguir trabalhar do cache. Agora vamos dar um docker run, docker run vamos acessar lá, barra user, barra share, barra indinex, barra html, agora eu vou dar um cat index.html, e agora ao invés de eu chamar o arquivo principal do meu querido camarada aqui indinex, ele substituiu o meu arquivo index.html do fullcycle, então nesse momento se qualquer pessoa for usar essa minha imagem, o que vai acontecer simplesmente, ao invés de vir a página inicial do indinex, vai vir escrito aqui fullcycle, então isso aí é mais um passo de algo que eu queria mostrar pra você agora, legal? Então fique

**[07:38]** ligado sempre, eu posso dar um copy, eu posso dar um run, eu tenho um workgear, eu consigo também falar qual é o usuário que eu vou acessar, inclusive porque eu estou trabalhando aqui como um root, e se eu não quiser chamar isso de root, se eu quiser criar um usuário aqui chamado Wesley, eu posso fazer isso por exemplo, vamos ver o que acontece, eu vou dar um docker build, rodei, e olha só que interessante, ele falou que ele não conseguiu achar nenhum usuário Wesley lá dentro do pswd, então o que acontece, todas as vezes galera que você for trabalhar com a imagem docker, por padrão, você vai entrar como root, mas em alguns casos, caso você não queira deixar o root acessado por padrão, você pode pegar um usuário que já existe dentro daquela imagem e colocar, a gente vai ver com mais calma isso depois, mas isso aqui é extremamente importante você trabalhar, beleza? Então vamos remover esse cara agora daqui, e no nosso próximo vídeo eu quero falar sobre exposição de portas na nossa imagem, e quero falar sobre entry point e também sobre command, então vamos lá.

---

← [Criando primeira imagem com Dockerfile](../m04-trabalhando-com-imagens/f302-m04-a02-criando-primeira-imagem-com-dockerfile.md) · [ENTRYPOINT vs CMD](../m04-trabalhando-com-imagens/f302-m04-a04-entrypoint-vs-cmd.md) →
