---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Introdução a Containers e Docker"
aula: 8
titulo: "LxD"
duracao: "07:57"
status: transcrita
conteudo_id: 1058
video_id: "d7fe9c91-0bef-4333-940c-4f1f2a11d477"
temas: []
---

# LxD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Introdução a Containers e Docker](dp05-m01-introducao-a-containers-e-docker.md)

← [LxC](../m01-introducao-a-containers-e-docker/dp05-m01-a07-lxc.md) · [Containers vs Imagens](../m01-introducao-a-containers-e-docker/dp05-m01-a09-containers-vs-imagens.md) →

## Transcrição

**[00:00]** Antes da gente pular direto para o Docker, eu quero falar com você sobre uma outra ferramenta que veio antes do Docker e veio depois do LXC, que foi o LXD. O LXD é um projeto da Canonical agora e ele tem como princípio ser um ferramental em cima do LXC para facilitar mais ainda o processo de criação de containers. Mas ele funciona muito mais parecido com o LXC do que com o Docker, porque ele também trabalha com o princípio de máquina virtual. Você vai trabalhar como se fosse uma máquina virtual e não executando simplesmente um único processo, certo? Então, eu quero mostrar ele para você. Aqui é a página do LXD. Ele hoje é um projeto que faz parte da Canonical, a empresa que criou o Ubuntu.

**[00:51]** E para trabalhar com ele é muito simples também. Eu vou abrir aqui a nossa máquina virtual com o Linux novamente. E vamos dar aqui uns primeiros passos no LXD. Para poder instalar aqui o LXD depois eu vou utilizar aqui sudo apt install lxd e aqui o lxd client, certo?

**[01:38]** e aqui eu vou fazer a execução da instalação dele ele vai fazer aqui todo o processo, muito parecido ali com o LXC e você vai ver que criar o container aqui com o LXC é muito mais fácil aqui não foi vamos fazer o seguinte vamos instalar ele aqui utilizando o Snap se eu vir aqui instalação Snap ele vai ser mais fácil aqui ó Snap install lxd e Snap install lxd executa aqui a instalação e aí vai fazer aqui, beleza. Ele vai fazer aqui a instalação do LXD.

**[02:25]** Você vai ver também que até o processo de baixar o file system também vai ser mais rápido. Deixa ele terminar aqui a instalação. Aqui, ó, instalou o LXD, mas diferente do LXC, eu preciso inicializar ele. E aí para isso eu vou utilizar o sudo LX opa, LXD init, certo? Aí beleza, eu vou dar yes aqui em tudo, certo? Pra utilizar a instalação a inicialização padrão certo? Do LXD beleza aqui o foco não é ficar aqui, aprofundar no LXD, beleza. Aqui o foco não é ficar aqui, aprofundar no LXD. Fiz aqui a inicialização do LXD.

**[03:11]** E agora eu consigo utilizar aqui para criar a nossa máquina, que no caso aqui vai ser um container. Eu vou utilizar aqui o LXC Launch Opa Launch botar aqui o Ubuntu 22.04 você vê que eu paro de utilizar aqui a barra não está funcionando deixa eu ver aqui. Cadê aqui a barra? Opa! O meu teclado aqui deu ruim. Pronto, teclado aqui arrumado. Então, vamos lá. LXC Launch. Aí eu coloco aqui Ubuntu 22.04.

**[04:02]** Você vê que já fica diferente aqui a criação a especificação do template do file system que eu vou utilizar, no caso aqui o LXC mantém mas você vê que o comando muda e eu vou colocar aqui meu container, executo e ele vai criar aqui o container que vai trabalhar daquela forma que eu falei, como se fosse uma máquina virtual. Ele vai começar ali a baixar. Você vai ver que o processo é muito mais rápido do que quando era ali com o LXC puro, mas eu vou cortar aqui e vou para a parte em que ele termina. Show de bola aqui. Ele terminou de criar.

**[04:47]** Você deve ter visto que é muito mais rápido. Você vai ver que com o dock ele é mais rápido ainda. Mas eu posso utilizar aqui também o LXC list. Para listar aqui os meus containers. para listar aqui os meus containers. Olha lá, eu tenho aqui um container rodando. Olha lá, eu tenho aqui um container rodando e eu posso utilizar aqui o LXC exec para configurar aqui, ou melhor, para entrar aqui no meu container, habilitar o modo de terminal, utilizar aqui o terminal do meu container, barra bash, certo? E aí eu entro lá no meu container, e se eu botar aqui, PS-AUX, como aconteceu também com o LXC, ele funciona como se fosse uma máquina virtual, então eu vejo aqui diversos processos rodando.

**[05:41]** virtual, então eu vejo aqui diversos processos rodando se eu abrir aqui o meu terminal também, fora do meu container, eu consigo ver aqui o meu processo rodando com LXD deixa eu colocar aqui aqui, eu tenho LXD rodando, utilizando aqui o namespace, só que o LXD fazendo isso para mim, certo? E se eu quiser matar aqui um container, né, se eu quiser matar esse container, opa, aqui, né? Eu consigo sair aqui e executar o LXC delete meu container.

**[06:33]** Aí eu vou... Ah, tem que parar aqui antes. Stop meu container. Opa! O que que houve aqui? Ah, botei aqui separado, faz certo que dá certo, beleza, e parou aqui meu container, e agora aqui o delete. Beleza, então consegui trabalhar aí com container de três formas diferentes, né, utilizando o Linux, o LXC e o LXD. Agora, deu para ter uma ideia de como o container evoluiu para a gente chegar no Docker. Mas é importante o seguinte, eu mostrei aqui o LXC, o LXD, o modo tradicional, mas existem, cara, diversas outras formas de você trabalhar com containers. Você tem o container-D que eu vou falar um pouquinho sobre ele daqui a pouco.

**[07:29]** Eu tenho também o Cryo que a gente vai ver quando fala de Kubernetes. Eu tenho o RunC. Cara, tem diversas soluções hoje no mercado. Tem o Podman também da Red Hat. Tem diversas soluções hoje no mercado. Mas o Docker, ele com certeza popularizou e hoje domina o mercado quando a gente fala em containers e é por isso que vale muito a pena você iniciar o seu aprendizado de containers utilizando ele. Então vamos lá agora entender mais sobre o Docker.

---

← [LxC](../m01-introducao-a-containers-e-docker/dp05-m01-a07-lxc.md) · [Containers vs Imagens](../m01-introducao-a-containers-e-docker/dp05-m01-a09-containers-vs-imagens.md) →
