---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Iniciando com Docker"
aula: 7
titulo: "Trabalhando com volumes"
duracao: "08:21"
status: transcrita
conteudo_id: 6704
video_id: "48486b9d-303d-46c9-a3a1-3b4acbaffda8"
temas: []
---

# Trabalhando com volumes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Iniciando com Docker](f302-m03-iniciando-com-docker.md)

← [Iniciando com bind mounts](../m03-iniciando-com-docker/f302-m03-a06-iniciando-com-bind-mounts.md) · [Entendendo imagens e DockerHub](../m04-trabalhando-com-imagens/f302-m04-a01-entendendo-imagens-e-dockerhub.md) →

## Transcrição

**[00:00]** Agora que a gente já fez aquele famoso bind mount, ou seja, a gente consegue fazer o bind de uma pasta do nosso computador para uma pasta de dentro do container, a gente vai falar especificamente sobre volumes. Pera aí Wesley, mas quando a gente estava fazendo esse mount de volumes aí etc, da pasta do meu computador para a pasta do meu container, a gente não estava trabalhando com volumes? Estava e não estava, basicamente a gente estava montando uma pasta do nosso computador para dentro do container, isso para o docker a gente chama isso de bind mount, legal? Agora volumes no docker a gente tem, ele é algo específico, tá? Por quê? Porque ele é um conceito e ele acaba sendo algo que a gente consegue criar especificamente no docker. Como assim Wesley?

**[00:51]** Olha só que interessante, se eu digitar docker volume aqui pra mim, você vai perceber aqui que nesse caso eu consigo criar volumes, inspecionar, listar, prune, eu consigo remover o conteúdo desses meus volumes aqui e eu consigo dar um rm. Então olha só que interessante, docker volume ls, ele está mostrando aqui pra mim que os meus volumes eles têm drivers e eles têm o nome, tá? Nesse nosso caso aqui a gente vai falar de um tipo de driver só que é o local, que é quando a gente grava localmente o volume no nosso computador, mas a gente tem outros drivers que a gente consegue eventualmente até gravar esses dados de forma remota, tá? Mas o importante aqui é saber que quando eventualmente você quer gravar os arquivos, persistir arquivos do seu container, no seu computador, você quer manter o tipo de arquivos no mesmo tipo de file system, na linux virtual machine que o docker utiliza, legal? Você quer eventualmente até mais performance e principalmente quando você não sabe ou você não tem controle de qual é o caminho das pastas que você vai montar, por exemplo, a gente tem utilizado muito o pwd, mas eventualmente eu não sei qual é a pasta html que vem depois do pwd ou qual é o caminho da pasta local aonde eu quero montar. Então por conta disso a gente consegue criar um volume e apontar esse volume dentro do container docker. Uma outra coisa bem

**[02:35]** interessante é que a gente consegue, nesse caso também, mapear esse volume para diversos containers ao mesmo tempo. Como que eu consigo criar um volume? Muito simples, docker volume, create o nome do meu volume, colocar aqui meu volume, tá? Prontinho, agora se eu der um docker volume ls, você vai ver que eu tenho o meu volume aqui. E eu posso dar um docker, deixa eu limpar aqui, fica melhor, docker volume inspect meu volume, você vai ver aqui que ele mostra a data de criação, o driver que é local, o meu mount point, ou seja, é aqui que fica gravados arquivos dentro do meu computador, isso inclusive fica fácil para eu fazer backup de todos os meus volumes, legal? E o escopo é local, está gravado aqui nessa minha máquina, legal?

**[03:39]** E a partir de agora eu consigo simplesmente mapear esse meu volume para dentro de uma pasta do meu container. Por exemplo, docker run menos menos name é igual a indinex menos d, não vou nem mapear a porta, isso aqui é apenas um exemplo, e eu vou colocar aqui ó, menos menos mount, type, ao invés de eu colocar bind, eu vou colocar type agora é volume, eu vou colocar aqui o source é igual a meu volume, e o target é barra app, por exemplo, legal? E indinex, menos menos mount menos d, menos menos mount, type é igual a, tá escrito errado aqui ó, source, meu volume, target, agora vai.

**[04:36]** Prontinho, e agora você vai ver que se eu entrar na minha máquina aqui, docker exec menos it indinex, opa, exec menos indinex bash, né, eu tenho uma pasta agora chamada app, que são os dados que eu estou montando no meu volume, então vou criar um arquivo aqui ó, touch, oi, ele só criou um arquivinho oi aqui embaixo pra gente, legal? Agora o que eu vou fazer, eu vou sair desse meu container e vou criar um indinex 2 aqui pra mim, tá? Vamos lá, nome do meu container, indinex 2, agora eu vou dar um docker exec menos it, indinex 2, bash, vou entrar aqui na pasta app e, taram, meu arquivo oi tá guardado aí, por que que ele tá guardado? Porque simplesmente eu tô compartilhando esse meu volume entre o meu container indinex e indinex 2 ao mesmo tempo, e o mais louco de tudo é que se eu criar um outro arquivo oi2, sair daqui e entrar no meu container indinex normal, na pasta app, você vai ver que eu tenho o meu oi2, ou seja, eu tô compartilhando o mesmo volume, tá, pro meu camarada aqui. Agora a gente consegue usar aquele meu comando menos v também pra acessar os volumes, olha só que interessante, agora ao invés de eu dar o menos menos mount, eu vou colocar

**[06:17]** indinex 3, tá? Agora em vez de eu dar o menos menos mount, eu vou dar o menos v, meu volume, aqui eu vou colocar o nome do meu volume diretamente, dois pontos barra app, legal? Prontinho, docker exec-it, indinex 3, bash, se eu entrar aqui na pasta app, eu tenho os meus arquivinhos, legal? Então se você quiser montar com menos v, basta colocar o nome do seu volume diretamente, legal? Então dessa forma você consegue trabalhar. Uma super dica pra você, às vezes você está utilizando containers, utilizando containers de terceiro, sistemas que você acaba configurando na sua máquina e etc, tudo usando o docker e daí você começa a perceber que a sua máquina está começando a ficar lotada e você já esvaziou tudo e você não sabe da onde que está vindo aqueles monte de arquivos. Normalmente isso acontece quando esses arquivos de volume, esses diretórios dos volumes, eles enchem e começa a encher sua máquina e você não sabe da onde que isso está vindo, legal?

**[07:31]** Então nesse caso, tudo que não está sendo utilizado, você pode dar um prune, docker volume prune, ele vai matar ali tudo que está ali dentro e ele vai limpar, ele vai falar quantos espaços, quanto espaço aqui ele foi, ele limpou da sua máquina, ou seja, ele vai matar ali tudo que não está sendo usado dos volumes e etc. Então essa é uma dica importantíssima pra você, porque acredite, eu já passei por isso, beleza? Agora que você teve essa noção básica de volume, o nosso próximo passo é a gente falar sobre imagens, legal? Então vamos lá!

---

← [Iniciando com bind mounts](../m03-iniciando-com-docker/f302-m03-a06-iniciando-com-bind-mounts.md) · [Entendendo imagens e DockerHub](../m04-trabalhando-com-imagens/f302-m04-a01-entendendo-imagens-e-dockerhub.md) →
