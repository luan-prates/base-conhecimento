---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Iniciando com Docker"
aula: 3
titulo: "Publicando portas com nginx"
duracao: "11:50"
status: transcrita
conteudo_id: 6700
video_id: "00793094-24bd-4795-9317-7ecef52fa13c"
temas: []
---

# Publicando portas com nginx

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Iniciando com Docker](f302-m03-iniciando-com-docker.md)

← [Executando Ubuntu](../m03-iniciando-com-docker/f302-m03-a02-executando-ubuntu.md) · [Removendo containers](../m03-iniciando-com-docker/f302-m03-a04-removendo-containers.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que você já aprendeu a entrar no Ubuntu e conseguiu rodar comandos contra um container, a gente quer dar um próximo passo e a gente quer subir um container um pouco diferente agora aqui pra você. Um container que provavelmente vai rodar uma imagem que você já ouviu falar, eu espero eu. Se você nunca ouviu falar, saiba que nesse curso depois a gente vai falar mais sobre isso ainda, que é o famoso Nginx. A galera normalmente inventa os nomes bizarros, mas o nome desse camarada é chamado de Nginx. Nginx é um motor X, basicamente é o nome desse camarada. Ele é um servidor, um proxy reverso, depois a gente vai falar sobre esses conceitos, mas entenda que nesse momento ele vai funcionar como um servidor web comum.

**[00:53]** Então se eu rodar aqui, por exemplo, docker run nginx, o que vai acontecer nesse momento aqui pra mim? Vamos rodar esse comando aqui pra ficar um pouco mais claro. Ele primeiramente não achou, ele vai baixar os pedaços do que ele precisa pra rodar o nginx e agora tá barrando aqui o meu terminal, tá parado, mas se eu entrar aqui num outro terminal e dar um docker ps, você vai ver aqui que o meu container com o nginx tá rodando. Ele deu um nome bizarrão aqui pra mim, tá? Ele tá usando a imagem nginx, aqui tem o id do container, aqui no comando, tá? Se você perceber, ele tá chamando o nome desse comando de docker entry point alguma coisa aqui pra mim, foi criado há 14 segundos e aqui se você perceber ele está com a porta 80 exposta.

**[01:50]** O que isso significa? Que esse container, nesse caso aqui, como a gente tá rodando o nginx, ele fica com a porta 80 livre pra você conseguir, provavelmente, se conectar a ela. Por que ele faz isso? Porque ele é um webserver, e o webserver, nesse caso aqui, tem a porta 80 aberta aqui pra gente, tá? Então essa que é a nossa ideia e, obviamente, como ele tá rodando o processo ainda, o meu terminal tá nesse processo, mesmo que parado, mas ele tá segurando o meu processo aqui nesse momento, tá? Então é basicamente isso que aconteceu. Então o que acontece? Já que ele tá com a porta 80 aqui habilitada, o que eu vou fazer?

**[02:35]** Eu vou tentar chegar aqui e digitar localhost, tá? 2.80, né? O 80 vem como padrão. E vamos tentar acessar agora o nosso nginx pela primeira vez. Então vamos lá. Opa. 2.80, né? Se eu colocar aqui só localhost, vai ficar melhor. E não apareceu nada. Mas por que não apareceu nada se quando eu tô entrando aqui no meu nginx, a porta 80 tá liberada? Então a primeira coisa que você tem que entender, e isso tem que entrar muito claramente na sua cabeça, tá? Por isso que eu tô fazendo esse drama aqui pra você. Uma coisa é a sua máquina.

**[03:20]** A sua máquina é o docker host, tá? Ela tá rodando os processos do docker. A outra coisa é o container que está rodando. O container, internamente pra ele, ele é uma máquina, tá? Ele é uma máquina que tem um kernel que está rodando o nginx. Então pra aquele container, e naquele processo lá que a gente tá rodando o nginx, ele está com a porta 80 ativa, legal? Isso não significa que eu consigo acessar a porta daquele container, tá? Então isso aí é o primeiro conceito super importante que você tem que entender. Se o meu container tem portas ativas, isso não significa que o meu host consegue acessar a porta daquele meu container, legal?

**[04:14]** Ou seja, o meu nginx tá funcionando, ele tá com a porta 80 aberta, ativa, mas isso não significa que a gente consegue acessar. Quem estiver, se a gente tivesse um outro container rodando, por exemplo o nosso ubuntu, e tentasse acessar a nossa porta do container do nginx, esse cara conseguiria, legal? Mas nós não conseguimos, porque nós somos o host e a gente não está na rede docker ali naquele momento, tá? Agora Wesley, e como que eu faço nesse momento aqui, caso eu queira acessar a porta do nginx, na porta 80?

**[05:01]** Então nesse caso, o docker nos dá um mecanismo para que a gente consiga fazer isso, tá? E isso significa um apontamento, um redirecionamento de porta. Como assim? Quando nós damos um docker run, eu posso fazer um docker run menos p, menos p é qual é a porta que eu quero, no final das contas, publicar, vamos dizer, para eu conseguir trabalhar. Então menos p ele publica, ele dá um publish na porta que você quer apontar do seu computador, ou seja, do docker host naquele momento, do docker host não, na máquina que está executando o docker, ou seja, que está usando o docker CLI, nesse caso é a gente.

**[05:53]** Na máquina que eu estou, não é o docker host, o docker host pode estar em até um outro local, mas o grande ponto é que quando eu dou um docker run menos p, vamos imaginar que eu vou colocar assim, menos p, 80, 80, 2.80, o que que eu estou dizendo aqui, nossa que rolo, eu estou dizendo o seguinte, que quando eu acessar a porta 8080 da minha máquina, o docker vai redirecionar essa porta para a porta 80 do meu container do nginx, então a partir de agora, que se eu rodar esse meu comando, o que vai acontecer é, se eu acessar a porta 8080 da minha máquina, eu vou conseguir acessar a porta 80 do nginx, então vou rodar agora aqui, opa, vou digitar aqui, 2.8080, e está aqui o nosso nginx, legal?

**[06:57]** Então isso aqui é super importante você se ligar, porque é dessa forma que normalmente a gente trabalha com docker, a gente publica a porta, e você vai perceber que se eu chegar aqui e dar um docker ps, você vai ver que eu estou aqui rodando, e agora na parte de portas eu estou assim, 0.0.0, é 2.8080, isso significa que o 0.0.0 é o local host, que é a minha máquina, e eu estou dizendo o seguinte, que toda vez que eu acessar a porta 8080, ele vai cair na porta 80 do container, então essa que é a nossa ideia principal aqui nesse momento, e a gente conseguiu botar essa parada para funcionar, e agora você vai perceber que o nginx está logando tudo aqui para a gente, então perceba que cada vez que eu acessar, vou até dar um enter aqui, vou acessar essa parada, ele vai rodar, fazer o log aqui do nginx, e aqui ele vai mostrar inclusive o IP que está acessando, mas o mais maluco é que esse IP não é o local host necessariamente da minha máquina, é o IP que está fazendo essa máquina ser acessada lá dentro, bom, de qualquer forma aqui ele conseguiu pegar que eu estou rodando aqui, que é um MAC que está acessando, etc, que eu estou trabalhando com o Chrome, etc, então significa que eu estou trabalhando

**[08:38]** aqui bonitinho. Agora tem algumas coisas que são muito importantes você se ligar nesse momento, o que é? Se você perceber, eu estou aqui com o meu terminal travado, eu não consigo utilizar esse meu terminal, e ainda vou ter que ficar recebendo todos os logs do nginx aqui, o que não faz o menor sentido, e se eu quiser sair daqui, ele vai matar o meu container, se eu der um docker ps, você vai ver que eu não estou com mais o meu container rodando, porque eu saí, como que eu consigo liberar essa minha tela aqui para mim, então na realidade isso aqui é totalmente possível se você der um docker run, menos o nginx, e eu posso dar um menos p, 80, 80, 2.80, e lembrando pessoal, isso aqui pode ser o número da porta que eu quiser, o grande ponto é que eu não tenho certeza se a porta 80 do meu computador está sendo utilizada, a gente pode até testar, vamos testar essa parada, porque que eu tenho o menos d, o menos d não significa daemon, como muita gente pensa, significa detached, basicamente eu estou desatachando o meu terminal do processo do nginx, do processo do meu container aqui que vai rodar, então isso significa que quando eu subir e botar para rodar esse camarada, o meu terminal não vai mais ficar preso, e vamos testar aqui a minha porta 80, se não der certo a gente roda aqui a porta 80, 80, porque você não consegue atribuir uma porta que já está sendo utilizada ali para a gente, então vou

**[10:23]** dar um enter aqui, ele botou para rodar, e se você perceber o meu terminal está livre agora aqui para mim, então agora eu posso dar um blocker ps, e você vai ver agora que a minha porta 80 está apontando para a porta 80 do meu container, aparentemente está tudo em ordem, então em tese, se eu der um localhost na minha máquina, eu vou conseguir acessar a porta 80 do nginx, então vamos testar agora aqui, então eu estava usando 80, 80, agora não vou usar mais nada, porque vou usar o 80 por padrão, então vou dar um enter, e estou rodando o nginx, então perceba que eu não preciso ficar preso a porta 80, 80, basta no final das contas eu usar alguma porta que está livre, e nesse caso a porta 80 da minha máquina está livre, então por isso eu estou trabalhando, e a partir de agora eu não estou mais preso naquele meu processo do nginx, o nginx está rodando feliz e contente aqui na minha máquina, todo bonitão, e eu não tenho que me preocupar em matar o processo quando eu der um ctrl c ou qualquer coisa desse tipo, porque eu estou rodando de modo desatachado, maravilha?

**[11:40]** Então vamos lá para o próximo vídeo.

---

← [Executando Ubuntu](../m03-iniciando-com-docker/f302-m03-a02-executando-ubuntu.md) · [Removendo containers](../m03-iniciando-com-docker/f302-m03-a04-removendo-containers.md) →
