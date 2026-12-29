---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker in Docker"
aula: 3
titulo: "Docker in Docker com o docker.sock na prática"
duracao: "12:59"
status: transcrita
conteudo_id: 619
video_id: "5f8b571f-42e5-4538-bc55-011264749da6"
temas: []
---

# Docker in Docker com o docker.sock na prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker in Docker](dp05-m30-docker-in-docker.md)

← [Docker in Docker com o docker.sock](../m30-docker-in-docker/dp05-m30-a02-docker-in-docker-com-o-docker-sock.md) · [Docker in Docker com DinD](../m30-docker-in-docker/dp05-m30-a04-docker-in-docker-com-dind.md) →

## Transcrição

**[00:00]** Bom, então vamos lá. Vamos aqui criar esse container e manipular o próprio Docker Daemon. Como eu disse antes, a forma que eu tenho para me comunicar com o Docker Daemon da forma mais prática é utilizando o Docker Socket, que é um Unix Socket, que é um ponto de comunicação com todas as especificações, com autenticação direta para acessar um serviço, que no caso aqui vai ser o Docker, porque eu vou utilizar o Docker Sock. Então, basicamente, para eu dar acesso ao meu container, ao meu Docker Daemon, eu vou compartilhar o Docker Sock. E para isso, eu vou utilizar o recurso de volume. eu vou utilizar o recurso de volume. Então, como é que eu vou fazer aqui a criação do meu container?

**[00:53]** Eu vou executar o docker container run, que é o comando de criação do meu container. Eu vou colocar aqui o "-it", para poder entrar em modo interativo e ter acesso ao terminal. E eu vou vir aqui e vou habilitar o uso de volume mapeando o barra var, barra run, barra docker.soc, certo? Aqui da minha máquina. E eu vou mapear justamente no mesmo local lá no meu container. Em barra var, barra run, barra docker.soc. Dessa forma aqui. E aí, qual container que eu posso utilizar, né? Ou melhor, qual imagem que eu posso utilizar aqui para criar o meu container? Aí, cara, eu posso utilizar ali qualquer uma que eu queira. Então, aqui eu vou utilizar, por exemplo, o Ubuntu.

**[01:40]** E aí, eu vou entrar aqui, ó. Em barra bin, barra bash, para habilitar o terminal. Ele vai baixar aqui a imagem, que eu estou com o Docker aqui, no caso, zerado. E vai habilitar o terminal para mim. Ó, beleza. Então, se eu vir aqui agora e executar um LS em barra var barra run, eu tenho aqui, ó, o Docker SOC, né, habilitado aqui, ou melhor, acessível para mim aqui via container. Se eu executar aqui o Docker Container Run, ou melhor, Container RS, ele não vai funcionar porque a princípio aqui eu ainda não tenho o Docker instalado aqui nesse container. Lembrando que ele está com a distribuição Ubuntu, que é o mínimo ali da distribuição Ubuntu para poder executar o meu container.

**[02:31]** Mas eu posso vir aqui e acessar via REST, utilizando o próprio curl. No caso aqui eu não tenho o curl também, mas a gente não tem problema. Eu executo aqui, ó, apt update. Aí eu venho aqui e também faço o apt install curl, certo? Botando aqui yes. E ele vai fazer aqui a atualização do repositório, vai fazer a instalação do curl. E aí com isso eu vou poder acessar via API como eu fiz lá no capítulo anterior. Deixa só ele terminar aqui e a gente vai conseguir fazer todo o processo. Opa, beleza, aqui ó, vou dar um clear e eu vou executar aqui o call da mesma forma que a gente fez antes. Vem aqui, unix socket barra var barra run barra docker ponto socket, certo? Para poder ter aqui acesso ao docker-demo.

**[03:27]** E aí, deixa eu ver o que eu vou fazer aqui. Eu vou primeiro pegar a imagem, vou executar aqui para criar a imagem, no caso, vou botar aqui o próprio Nginx mesmo. Então, eu vou botar aqui, "-x post http", http não é https localhost barra images barra create certo aí eu boto aqui from image igual a nginx latest da mesma forma que eu fiz lá na aula de API, deixa eu ver aqui o que houve ah, fiz errado aqui, no caso é create então, fazendo aqui na mesma forma que eu fiz no último capítulo a sessão do VACO o docker-gimon, ele faz todo o processo ele vai baixar a linha imagem e aí beleza pra conferir olha só eu vou ver aqui certo e vou executar o doc imagens ls olha lá eu tenho a imagem do ubuntu e eu tenho aqui a imagem do end next eu acabei de baixar. Sendo que, aqui, ó, eu estou executando, na verdade, dentro do container. Eu posso também vir aqui e executar a criação lá do container.

**[04:55]** Deixa eu vir aqui, limpar aqui. Só vou adicionar o... Deixa eu melhorar aqui. Né? Matar aqui a URL. Vou botar aqui, né? Matar aqui a URL. Vou botar aqui via post também. Menos D. E aí eu tenho que botar aqui o esquema do JSON. Aqui, no caso, vai ser image. Aí, no caso aqui, eu fecho primeiro. Faz certo que dá certo. E aí aqui, end next. Coloco aqui. Beleza. que dá certo e aí aqui em de nex na coloca aqui beleza e aí eu boto em depois http dois pontos barra local rosto barra containers barra cliente executo opa a tem que adicionar o content type qual vai ser o envio boto aqui o "-h content type e aí eu defino como application barra j. Coloco dessa forma, executa lá, ó. Agora sim, ele criou o container.

**[06:10]** Se eu vir aqui, docker container ls opa, tá aqui o Ubuntu. Ah, no caso eu criei, né? Eu, capturando, eu criei e não executei ainda. Então, aqui, ó, menos a, tá lá, ó. Eu tenho aqui, ó, criado o Nginx, que eu acabei de criar. Agora, vamos, né, fazer aqui o start dele. Que no caso aqui, eu posso vir aqui e botar direto start. direto e start vou ver aqui ó tem que botar na verdade o id a deixa eu voltar pra cá não tem que mudar aqui para http barra barra... Ah, tem que botar aqui o id.

**[07:06]** Deixa eu pegar aqui o id do container. Beleza. Barra start. Executo. Ah, agora, se eu executar aqui, docker container ls. Opa, não está... Ah, não, peguei aqui o ID do Ubuntu Na verdade é aqui o ID do Nginx Faz certo que dá certo Vem aqui, beleza Agora sim, deixa eu vir aqui Tá lá, os dois Show de bola Então eu consegui manipular os recursos do dock Acessando o docker-demo, só que agora eu estou fazendo direto do container. Então, se eu vir aqui e instalar o docsl dentro do container, eu consigo fazer qualquer operação via linha de comando também. Se o cão funciona, linguagem de programação, o SDK vai funcionar. E se eu tiver o CLI aqui, vai funcionar também Vamos conferir? Vamos ver isso realmente acontecendo?

**[08:09]** Se eu entrar aqui em docker.com Eu vou nem cortar essa parte aqui Eu quero que você veja aqui junto comigo Aqui, docker.com Vamos fazer aqui toda a instalação Aqui direto no container. Vim aqui em manual. Cadê? Deixa eu subir aqui. O Docker Engine, fazer a instalação. Se eu pegar aqui do Ubuntu, fazer todo o passo a passo de instalação com você. Como se estivesse instalando no ambiente aqui na nossa máquina. Ah, no caso não tem o sudo, só para facilitar aqui, deixa eu pegar aqui, colar aqui o comando, certo? Aqui ó, eu só vou tirar o sudo, porque como eu estou executando num container, o container não tem o sudo instaldo, porque como eu estou executando num container, o container não tem o sudo instalado, até porque eu estou executando como root, não precisa, executo aqui, ele vai fazer todo o processo.

**[09:15]** Deixa ele fazer aqui. Vamos lá. Beleza. Fez aqui essa atualização. Agora eu vou pegar aqui para adicionar o repositório, fazer o update. Novamente não tem o sudo. Faz certo que dá certo. Cadê aqui? Vamos tirar o sudo. Aqui e daqui também. Pego aqui, coloco aqui. Ele vai fazer todo o processo de atualização do repositório. E agora, a única coisa que eu vou fazer diferente aqui, ó, é pegar o comando de instalação e aí eu vou fazer o seguinte. Eu não vou instalar todos esses caras, né? Vou instalar o Docker CE, a Container D, nada disso.

**[10:03]** Eu só vou vir aqui e vou instalar o docker-ce, container-di, nada disso. Eu só vou vir aqui e vou instalar o docker-ce, que no caso vai ser o docker-client. Aqui no caso não vai o sudo, tem que aprender. Coloco aqui o comando, ele vai fazer a instalação. E agora eu vou ter o docker-ce dentro do meu container. Deixa eu terminar. Docker, agora eu tenho o docker-serie dentro do meu container. Deixa eu terminar. Docker. Agora eu tenho o docker-serie. Se eu vir aqui, docker-container-ls. Eu consigo acessar todo o meu docker-demo direto no container. Então, dessa forma, aquele projeto que eu fiz de criação de banco de dados utilizando container e tal, que eu fiz lá de criação de banco de dados utilizando container e tal, que eu fiz no capítulo anterior utilizando o SDK do Python, utilizando essa abordagem aqui, eu conseguiria executar ele em container e mesmo assim manipular os containers, criar os bancos de dados sem problema nenhum.

**[11:03]** A gente vai fazer isso mais na frente, mas eu já te adianto que eu consigo fazer e aí eu consigo executar o meu processo de forma isolada e mesmo assim acessar os recursos do doc sem executar o container em modo privilegiado mas lembrando eu tenho a desvantagem de que caso alguém entrar aqui nesse container ele tem aqui total controle na do meu do meu docker da mão de todos os meus pontos com tênis inclusive se eu vir aqui ó eu tô fora não no meu desktop se eu ver aqui ó docker container um a menos, eu vou criar aqui um outro enginex, tá? Só pra ilustrar, mas eu vou botar aqui, ó, name enginex meu.

**[11:54]** Falei igual Yoda agora, né? Meu enginex. Eu escrevi agora o Yoda. Mas, aqui, ó, criei aqui o enginex, se eu vir aqui, ó, dockeri aqui o Nginx. Se eu vir aqui, ó, docker container, opa, container ls, eu tenho acesso aqui ao Nginx, ó, que é o meu Nginx. Eu poderia vir aqui, docker container rm-f e matar aqui o container e ele vai ser eliminado, néado mesmo não estando ali direto na minha máquina host sim dentro de um container então essa é a parte tem a parte a vantagem é a parte boa que eu não consigo executar de modo privilegiado que eu não eu vou conseguir executar minha aplicação de forma isolada num container acessando os recursos do docker mas se alguém acessar ali, já era.

**[12:48]** Eu estou mexendo no meu ambiente principal, no meu daemon que está sendo executado no Docker Host. Então, você precisa analisar e tomar os cuidados necessários.

---

← [Docker in Docker com o docker.sock](../m30-docker-in-docker/dp05-m30-a02-docker-in-docker-com-o-docker-sock.md) · [Docker in Docker com DinD](../m30-docker-in-docker/dp05-m30-a04-docker-in-docker-com-dind.md) →
