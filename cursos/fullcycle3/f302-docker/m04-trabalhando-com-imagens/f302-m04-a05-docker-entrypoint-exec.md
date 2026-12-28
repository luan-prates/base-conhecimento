---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Trabalhando com imagens"
aula: 5
titulo: "Docker entrypoint exec"
duracao: "10:29"
status: parcial
conteudo_id: 6709
video_id: "c5d19254-ef5e-442a-9757-d53e24400869"
temas: []
---

# Docker entrypoint exec

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Trabalhando com imagens](f302-m04-trabalhando-com-imagens.md)

← [ENTRYPOINT vs CMD](../m04-trabalhando-com-imagens/f302-m04-a04-entrypoint-vs-cmd.md) · [Publicando imagem no DockerHub](../m04-trabalhando-com-imagens/f302-m04-a06-publicando-imagem-no-dockerhub.md) →

## Transcrição

> A legenda da plataforma termina em 09:01 de 10:29. O restante está pendente.

**[00:00]** No vídeo anterior eu te mostrei aqui a diferença entre entry point e o comando a gente sabe que o comando vai depois do entry point, mas se eu não tiver nada do entry point vai ser o comando que vai ser executado. Legal? Então o que acontece aqui pra gente, galera? Como que eu consigo entender como é que essas imagens são geradas? Como é que eu consigo ver qual que é o entry point de uma imagem? Como é que eu consigo entender esse docker file de uma imagem que eu estou executando? Como que eu posso saber se eu confio numa imagem que eu vou utilizar como base? É por conta disso que se você for numa imagem qualquer, por exemplo, nesse caso vamos utilizar o nginx por exemplo, no próprio container registry aqui do próprio docker hub, se você for ver as versões, as tags que você tem de cada imagem, se você clicar em uma delas aqui você vai ver como é, você vai ser mandado aqui para o repositório git onde que essa imagem foi feita e você vai ver como que foi feito o docker file dela. Então isso aí é o mais bacana galera. Então preste bem atenção que interessante, aqui a gente vai ver o docker file daquela bendita imagem nginx que a gente vem usando aqui pra gente. Então se você perceber, essa imagem do docker, do nginx não é um ubuntu, é um debian, por isso que o apt-get funciona, legal? Aqui a gente pode passar labels falando quem está mantendo a imagem, o e-mail de quem está mantendo e etc.

**[01:37]** Aqui como env você consegue passar variáveis de ambiente para essa nossa imagem. Então eu consigo trabalhar e carregar variáveis de ambiente, basta eu colocar env o nome da variável de ambiente e deixar separado ali pra gente, legal? E aqui se você perceber tem um super comandão, o run aqui, que ele vai fazer um trilhão de coisas, olha só que loucura galera. E lembra que a gente estava falando de arquivo de usuários né, então eu coloquei é user Wesley e ele não deixou eu ficar como Wesley padrão, porque eu falei que o usuário não existia, porque não existia mesmo obviamente, mas olha só que interessante, aqui ele começa rodando aqui comandos do linux para configurar toda a minha imagem, então ele começa adicionando um grupo chamado nginx, com grupo de 101 e aqui ele começa trabalhando aqui criando um novo usuário, o nome do usuário aqui vai ser nginx também aqui, legal? E ele vai dar o apt-get update, apt-get install, legal? Instalando algumas coisas aqui e a partir dali ele vai começar a fazer o processo para instalar o nginx, então daqui pra frente eu não quero nem ver, tá? Se você quiser entender inclusive por que que ele trabalha com essa variável de ambiente, é porque aqui durante a própria instalação ele utiliza essas variáveis, tá? Para facilitar o processo de instalação dele aqui, tá? Somente para você saber. Agora, aonde que eu estou querendo chegar Wesley? Seguinte, eu estou querendo chegar aqui embaixo, olha só que

**[03:24]** interessante, aqui embaixo, se você perceber, ele está dando um copy provavelmente do computador dele, né? Para um camarada chamado docker-entrypoint.sh não sei o que tem dentro desse cara, tá? E aqui embaixo, se você perceber, ele está dando um entrypoint docker-entrypoint.sh, então a gente sabe que nesse momento, por padrão, o entrypoint docker-entrypoint.sh está rodando, então eu subi a imagem, vou dar um docker run, esse cara está rodando, mas se você olhar aqui embaixo, ele está rodando exatamente o comando que a gente precisa para subir o nosso nginx, que é o nginx-g-demon-off, então o que acontece, galera? Todas as vezes que a gente deu um docker run em nginx e passou bash, ao invés dele subir o nginx, o que ele fez no final das contas, ele simplesmente rodou o bash no lugar desse cara aqui, legal? Então isso aqui, galera, é uma imagem docker que a gente utilizou no final das contas, como base na nossa imagem que a gente está querendo trabalhar. Uma outra coisa, se você perceber aqui, é que a gente tem aqui por padrão um expose 80. Expose significa o que? Eu quero expor a porta 80 desse meu container por padrão, então todas as vezes que eu dou um docker run, usando essa imagem, a porta 80 vai estar exposta, mas isso não significa que eu estou fazendo o bind da porta do meu

**[05:09]** computador para a porta 80 do meu container, isso só significa que a porta 80 do meu container vai ficar exposta, mas pra que isso? Porque às vezes eu posso ter mais containers rodando na mesma rede e eu posso fazer um container acessar a porta de outro container, então nesse caso aqui a porta 80 é importante ela ficar exposta. A gente já vai fazer alguns exemplos com esse cara aqui, legal? Então isso aqui, pessoal, é um exemplo clássico para você entender de como que funciona essa história de entry point e também da parte aqui do CMD. Vamos fazer um exemplo aqui juntos? Vamos! Olha só que interessante, vou voltar tudo aqui no meu Visual Studio Code, fica mais fácil, e eu vou dar aqui um docker run, menos menos rm, nginx bash. O que vai acontecer nesse momento, pessoal?

**[06:06]** Quando eu rodar nginx bash, ele vai rodar esse docker entry point e vai substituir esse meu nginx menos g da monoff por o bash que eu estou colocando aqui. Então vou dar um enter aqui e simplesmente olha só o que aconteceu, ele rodou o bash e saiu. Para eu quiser, caso eu queira entrar, menos it bash, entrei no meu container. Agora eu sei que o meu entry point aqui é esse docker entry point .sh, será que ele existe mesmo? Vamos ver, docker entry point .sh, então é esse cara aqui que está segurando o processo e esse cara aqui que está passando parâmetro, então aqui acontece o seguinte, docker entry point .sh nginx menos g de monoff, é isso que está acontecendo por padrão.

**[07:08]** Vamos ver o que tem aqui por padrão? Olha só que maneira galera, aqui é um monte de comando que ele está utilizando aqui para subir, provavelmente para fazer algumas validações do nginx aqui pra gente. Ele vai verificar, provavelmente ele vai ver se tem algum processo rodando etc, mas o mais legal é que no final aqui, desse meu arquivo .sh, tem o exec$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$ $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

---

← [ENTRYPOINT vs CMD](../m04-trabalhando-com-imagens/f302-m04-a04-entrypoint-vs-cmd.md) · [Publicando imagem no DockerHub](../m04-trabalhando-com-imagens/f302-m04-a06-publicando-imagem-no-dockerhub.md) →
