---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Trabalhando com imagens"
aula: 6
titulo: "Publicando imagem no DockerHub"
duracao: "08:09"
status: transcrita
conteudo_id: 6710
video_id: "dbea0862-63bb-4159-98a3-abb1a475be3c"
temas: []
---

# Publicando imagem no DockerHub

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Trabalhando com imagens](f302-m04-trabalhando-com-imagens.md)

← [Docker entrypoint exec](../m04-trabalhando-com-imagens/f302-m04-a05-docker-entrypoint-exec.md) · [Entendento tipos de Network](../m05-networks/f302-m05-a01-entendento-tipos-de-network.md) →

## Transcrição

**[00:00]** Agora que você entendeu a ideia básica entre o Dockerfile, entre o Entry Point, entre o Command e viu também alguns comandos que você pode utilizar na sua receita do Dockerfile, mas isso você vai pegando o jeito com o tempo, com muita prática, conforme a gente for trabalhando, o importante é você entender a ideia principal do Dockerfile, a gente vai aprender a publicar nossa imagem no Docker Hub. É isso mesmo, a imagem e tudo que a gente criou até agora aqui, elas foram simplesmente criadas na nossa máquina. Se eu quiser com que outra pessoa, se eu quiser com que outra pessoa possa baixar e executar a nossa imagem no computador dela, simplesmente nós vamos precisar do que um pouquinho mais, a gente vai precisar pegar a imagem do nosso computador e subir. Então o que eu quero fazer aqui nesse momento pessoal, para a gente treinar, para que a gente possa treinar juntos, eu quero pegar aqui esse nosso ndinx, quero pegar a partir desse ndinx, eu vou querer dar um copy nesse ndinx, e nesse copy eu vou pegar o conteúdo da minha pasta html e vou jogar entre barra user, barra share, barra ndinx, barra html, ou seja, esse meu index.html vai substituir o index.html daqui, e agora eu vou colocar novamente aquele entry point do ndinx que eu sei que a gente precisa, que é esse ndinx aqui, e eu vou botar também o comando do

**[01:43]** ndinx. Dessa forma o que vai acontecer, eu vou ter uma imagem do ndinx rodando, subindo, ficando de pé, e com esse html aqui funcionando full cycle. Então vamos fazer, vamos dar o build nessa imagem aqui, e depois que a gente fizer o build, a gente vai testar local e a gente vai subir essa imagem no docker run. Então o que eu vou fazer aqui, eu vou dar um docker build "-t Wesley Williams barra ndinx fullcycle", legal? Eu vou dar um ponto pra dizer que eu tô na mesma pasta onde o docker file está, vou dar um enter aqui, vamos esperar ele fazer o nosso build aqui. Quando eu não coloco dois pontos latest, ele já parte do princípio e ele faz o, ele bota o latest automaticamente aqui pra mim.

**[02:38]** Vamos botar essa imagem agora pra rodar, vou dar um docker run "-rm "-d e daí eu vou colocar Wesley Williams barra ndinx traço fullcycle. Ah, falta a porta que eu quero mapear, "-p 8080 2.80". Vou dar um enter aqui pra gente, vou entrar aqui, e tá aqui fullcycle. Então significa que funcionou perfeitamente essa imagem que a gente acabou de criar, legal? Se eu der um docker images aqui pra mim, eu já tô com um monte de imagens, mas você vai ver que eu tenho o ndinx fullcycle. Como eu falei pra você, as imagens elas ficam gravadas, guardadas no nosso docker hub, legal? Então a partir de agora, você vai criar a sua conta no docker hub, é totalmente gratuito, você não vai ter problema nenhum em relação a isso, tá? E baseado no seu usuário, vai ser a tag da sua imagem. Perceba que na minha imagem, eu coloquei aqui Wesley Williams, Wesley Williams barra, por quê?

**[03:59]** Porque ele está usando o meu username pra eu colocar e subir as minhas imagens. Se você não colocar o seu usuário barra, o nome da imagem que você está criando, você não vai conseguir subir. Como que eu dou o punch, Wesley? Primeira coisa que você vai fazer, depois que você criar sua conta, você vai rodar o comando docker login, ele vai entrar com o processo de login pra você, você vai fazer o login no docker hub, legal? Então eu vou fazer aqui com você, eu vou dar um logout primeiro, tá? Removeu minhas credenciais, agora vou dar um docker login e olha só o que ele está fazendo, está falando pra eu entrar com o meu username, então vou entrar aqui, o username é Wesley Williams, legal? Qual que é o meu password? Eu vou pegar meu password aqui, eu uso o 1password, que nem eu sei o meu password. Vou colocar, colar meu password aqui e estou logado no meu docker hub, legal? A partir de agora, o que eu vou fazer? Eu vou dar um docker punch, Wesley Williams barra em direct traço fullcycle e vou subir a minha imagem. Então a partir de agora, ele está subindo a imagem que eu fiz aqui lá para o meu docker hub, acabou de subir, então o que vai acontecer?

**[05:22]** Se eu chegar agora aqui no meu docker hub, você vai perceber aqui, acabei de subir alguns segundos atrás a minha imagem em direct fullcycle, legal? Está aqui a última versão, falando que foi rodando no OS Linux, eu posso editar o readme aqui, eu posso fazer uma porrada de coisa aqui para eu trabalhar. Agora o mais louco de tudo isso é que você, nesse momento, pode dar um docker run Wesley Williams barra em direct fullcycle, passar o "-p 80 80", e executar e ver ali o fullcycle localmente aí pra você. Então isso aí é um ponto importantíssimo. Uma outra coisa interessante é que você pode utilizar o docker hub de forma paga, você pode pagar e tem imagens privadas, imagens que só você pode ver, e daí o que pode acontecer se você estiver rodando o seu sistema? Você pode colocar imagens privadas dos seus sistemas lá dentro e vai estar tudo funcionando uma super maravilha ali do mundo, legal? Então olha só que maneiro, você já agora consegue trabalhar aí tudo bonitão aí com o docker hub, legal? Então essa ideia você consegue trabalhar. Bom, uma outra regrinha que eu queria te falar, talvez isso mude conforme o tempo, no momento que você está vendo esse vídeo, mas nesse momento o que acontece? O docker depois de, se você não tiver nenhum download da sua imagem por algum, por acho que 90 dias, um tempo mínimo, depois vale a pena você correr e olhar atrás disso, ele vai remover a sua

**[07:06]** imagem automaticamente de lá. Então fica ligado, se você vai subir uma imagem, essa imagem ela é importante pra você, é sempre importante você deixar essa imagem ativa, vai lá de vez em quando faz um pull e você vai manter a sua imagem sempre lá funcionando, beleza? Bom galera, basicamente era isso em relação à parte de imagens que eu queria passar pra você, em relação a o docker então a gente criou a nossa própria imagem, a gente subiu, a gente entendeu o entry point, a gente entendeu a parte de comandos, a gente entendeu como que uma imagem é criada e a partir de agora a gente vai começar a adicionar um pouco de lenha nessa fogueira para a gente poder utilizar o docker aí no nosso dia a dia, tanto para desenvolvimento quanto para colocar as nossas aplicações em produção.

---

← [Docker entrypoint exec](../m04-trabalhando-com-imagens/f302-m04-a05-docker-entrypoint-exec.md) · [Entendento tipos de Network](../m05-networks/f302-m05-a01-entendento-tipos-de-network.md) →
