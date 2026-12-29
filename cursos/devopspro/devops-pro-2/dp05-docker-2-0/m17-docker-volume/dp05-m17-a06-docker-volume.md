---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 6
titulo: "Docker Volume"
duracao: "08:28"
status: transcrita
conteudo_id: 528
video_id: "d702f871-86f0-4a3a-8af2-e4bb079e96d5"
temas: []
---

# Docker Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Exemplo com Bind Mount](../m17-docker-volume/dp05-m17-a05-exemplo-com-bind-mount.md) · [Onde ficam os arquivos do Docker volume?](../m17-docker-volume/dp05-m17-a07-onde-ficam-os-arquivos-do-docker-volume.md) →

## Transcrição

**[00:00]** Você agora já sabe como trabalhar com containers sem perder os seus dados. Mas você só viu uma estratégia até agora que é utilizando o bind. Agora, vamos dar mais um passo e entender como trabalhar com o volume gerenciado pelo próprio dock. Mas Fabrício, como assim? Deixa eu te mostrar. Aqui no primeiro desenho, quando eu te mostrei aqui e falei sobre o bind, quando eu te mostrei aqui, falei sobre o bind, eu falei que eu pego um diretório da minha máquina roxa, aqui do meu notebook, meu servidor, enfim, e mapeio num container. E que essa forma de trabalhar com storage, com volume no Docker, ela tem ali certos problemas, porque eu estou pegando um diretório aleatório da minha máquina e estou mapeando no meu container.

**[00:46]** E eu posso deletar um arquivo a qualquer momento, outras pessoas podem adicionar arquivo. Eu tenho problemas lá em relação ao usuário que está criando ali os arquivos, porque quem gerencia, no final das contas, esse diretório que está sendo mapeado no container, sou eu. Mas eu tenho a segunda estratégia, que é essa gerenciada pelo Docker, onde dentro lá do Docker, do meu Docker Engine, eu tenho volumes que são mapeados dentro do container e quem vai cuidar desses volumes é, na verdade, o Docker. Mas, Fabrício, onde fica esse volume, esses diretórios? Ficam dentro do meu File System.

**[01:33]** Óbvio, o Docker está instalado ali, o Docker Engine está rodando ali no meu ambiente, mas eu não tenho acesso ali diretamente. Eu até posso acessar, eu vou mostrar aqui para você, mas eu não vou acessar esse cara diretamente eu até posso acessar eu vou mostrar aqui para você mas eu não vou acessar esse cara diretamente e eu consigo utilizar o ferramental do docker engine para fazer aqui o gerenciamento do meu volume dos meus diretórios então utilizar essa estratégia é uma boa prática porque, você está rodando ali gerenciado pelo dock. Então, exclusão, atualização ou até criação, você que vai fazer por linha de comando. Você não vai fazer ali mapeando simplesmente o diretório. E um outro ponto muito importante é em relação a quando você está utilizando volume, utilizando o Docker Desktop e o Windows.

**[02:25]** Que como esse cara vai ser criado dentro do file system do Docker Engine, que o Docker Engine vai utilizar, eu não tenho esse problema de lentidão por estar utilizando o barramento de rede, já que esse cara vai estar rodando lá dentro da distribuição Linux do Docker Desktop. Então, a princípio, eu recomendo que você utilize o Docker Volume, a não ser por casos muito específicos, onde tem que ser o diretório da sua máquina e aí você utiliza lá o Bind. Mas, a princípio, utiliza o Docker Volume, que vai ser uma estratégia melhor, certo? Bom, então vamos ver como fazer isso, como lidar aqui com os volumes do Docker. Primeira coisa que eu vou te mostrar aqui são os comandos para criar volumes, deletar volumes e verificar aqui elementos do meu volume.

**[03:18]** O primeiro aqui, para você criar um volume, é o comando docker. E aí, como eu estava trabalhando com o docker container para criar containers, para executar containers, imagem para trabalhar com imagens, eu vou, óbvio, utilizar aqui docker volume create para criar aqui um volume. E aí eu posso botar aqui, aula underscore vol. E aí eu crio um volume no docker eu crio aqui um diretório que vai ser mapeado no meu container ou melhor que pode ser mapeado no meu container aqui dessa forma e aí pra eu visualizar os volumes que eu tenho aqui no docker eu utilizo o docker volume ls para listar os volumes aí você vê aqui ó que eu tenho o volume mapeado e eu tenho também aqui o docker volume inspect para inspecionar o volume é claro né eu tenho que colocar o nome do volume então aqui ó aula vol eu vejo aqui ó as informações do meu volume mas a gente já vem aqui nesse carinha daqui a pouquinho e eu tenho também o docker volume rm onde eu coloco aqui e mato esse meu volume esses são os comandos básicos agora vamos também utilizar aqui o volume e criar um container e trabalhar aqui com um diretório mapeado nesse volume.

**[04:50]** Então, para isso eu vou dar um clear aqui e vou criar novamente esse volume. Docker, volume, create, aula, underscore, vol. Eu crio aqui o meu volume. E agora eu vou fazer aqui a mesma coisa, eu vou criar um container com o meu volume mapeado lá, utilizando o Ubuntu e entrando em modo interativo. Vamos ver como é que eu faço isso. docker container run, menos it, para entrar aqui em modo interativo, e agora eu preciso mapear o volume como eu fiz antes lá com o bind. Mas aqui é um pouquinho diferente. Por quê? Porque eu vou trabalhar com o volume. Mas eu não vou deixar de utilizar o mount. Eu coloco aqui o mount. Só que a diferença é que o type não vai ser lá o tipo bind.

**[05:40]** Eu vou trabalhar aqui com o tipo volume. Porque eu estou trabalhando com o volume gerenciado do doc. E o suss, ele vai ser diferente também, por quê? Porque eu não vou utilizar o diretório da minha máquina local. Então, eu não vou utilizar o pwb, apontar para o diretório, nada disso. Eu vou simplesmente colocar o nome do volume que eu tenho criado lá no doc e que eu vou utilizar aqui. No caso, eu tenho o aula underscore vol. Esse aqui é o meu volume. E aí, o target eu mantenho. Vai ser aqui o barra app. A diferença é que, ao invés de mapear o diretório da minha máquina, onde eu estou gerenciando, eu estou utilizando um volume gerenciado pelo docker que no final das contas a gente sabe que está aqui no meu file system mas está lá guardadinho gerenciado pelo docker dimon e eu não me preocupo com ele então beleza mapeio aqui eu utilizo o mount e aí tudo igual o ubuntu bar barra bin, barra bash.

**[06:45]** Executo esse cara. Ele vai fazer aqui a criação do meu container. Deixa ele terminar aqui, porque eu estou utilizando o Docker limpinho novamente. E olha lá. Agora eu tenho aqui executado. Se eu der um ls, está aqui o barra app. E aí, se eu vir aqui, cd barra app. Eu estou aqui dentro do diretório que está mapeado lá no volume e aí eu posso executar aqui um eco sei lá teste de volume não coloco aqui e aí eu crio aqui o arquivo sei lá teste.txt minha imaginação é ótima e aí eu dou um ls e está lá o meu arquivo mapeado, armazenado no volume, no storage fora aqui do meu container então se eu vir aqui e mandar um exit sair aqui desse container e remover esse container também, docker container ls ls, ls menos a, faz certo que dá certo, matar esse cara aqui, dessa forma, com o docker container rm menos f, aqui, dessa forma, e criar um outro container mapeando o mesmo volume no mesmo diretório eu vou ter ali o meu arquivo persistido porque eu estou mapeado lá com o volume se eu vir aqui novamente, tem o app se eu vir aqui, ls, está lá o teste.txt se eu der um catch aqui, beleza teste.txt, está lá o meu arquivo só que agora no volume gerenciado pelo docker

---

← [Exemplo com Bind Mount](../m17-docker-volume/dp05-m17-a05-exemplo-com-bind-mount.md) · [Onde ficam os arquivos do Docker volume?](../m17-docker-volume/dp05-m17-a07-onde-ficam-os-arquivos-do-docker-volume.md) →
