---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Introdução a Containers e Docker"
aula: 7
titulo: "LxC"
duracao: "07:34"
status: transcrita
conteudo_id: 453
video_id: "40fe29ce-4190-4eb6-a62b-04b4e8da843c"
temas: []
---

# LxC

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Introdução a Containers e Docker](dp05-m01-introducao-a-containers-e-docker.md)

← [Container sem Docker (chroot, namespaces e cgroups)](../m01-introducao-a-containers-e-docker/dp05-m01-a06-container-sem-docker-chroot-namespaces-e-cgroups.md) · [LxD](../m01-introducao-a-containers-e-docker/dp05-m01-a08-lxd.md) →

## Transcrição

**[00:00]** Bom, você viu aí como é que nós fazemos para criar containers utilizando o Linux puro, utilizando só os recursos do kernel Linux. E é bem complicadinho, não é simples fazer todo o processo para isolar o processo, isolar a file system e limitar recursos também. Mas antes de chegar ao Docker, de a gente chegar no ponto em que surgiu o Docker, Mas, antes de chegar ao Docker, de a gente chegar no ponto em que surgiu o Docker, existiram outras ferramentas que também facilitaram esse processo de criação de containers. E uma delas, que eu vou te mostrar agora, é o LXC. Só que o LXC é baseado em templates. O que acontece? O Docker tem como objetivo executar processos de maneira isolada.

**[00:51]** O LXC cria um sistema operacional isolado. Então, a base dele é como se você estivesse criando máquinas virtuais dentro de containers. O LXC ainda é utilizado bastante você pode utilizar ele inclusive em caso em que você precisa executar aí é uma máquina virtual só que de uma maneira mais leve você pode utilizar o LXC para isso vamos dar uma olhada como é que funciona o LXC se você quiser saber mais sobre o LXC tem a página dele aqui certo onde deixa eu mostrar aqui para você né só se você procurar aqui em Google LXC você vai ver aqui ó a página do LXC onde ele fala em mais detalhes certo eu não vou entrar muitos detalhes em relação ao LXC mas eu vou te mostrar aqui como é que ele funciona basicamente a gente vai dar aqui um overview rápido nele para trabalhar aqui com LXC primeiro você tem que ter o LXC instalado então o que a gente vai fazer sudo apt install, utilizar aqui o LXC e o LXC templates, certo?

**[02:12]** E aí eu executo aqui, comando de instalação, ele vai instalar aqui o LXC para mim, e como eu disse, aqui eu vou trabalhar baseado em templates de distribuições Linux. Ou seja, eu vou subir um container com uma distribuição Linux completa. Bem parecido com o que eu fiz ali com o chroot, utilizando o debootstrap. Eu vou baixar todo o file system para a minha máquina e vou executar. No caso aqui, eu não estou baixando para a minha máquina. Eu estou utilizando o template dele no container, mas é parecido com o que a gente fez antes. Certo? O DOM.js aqui, ele vai fazer o processo de instalação. Terminando de instalar, eu vou fazer exatamente a criação do container definindo o template para ele utilizar o file system. Deixa ele terminar aqui a instalação.

**[03:06]** Rapidinho. Beleza. 95%, 99%. Tá lá. Beleza. E agora eu vou fazer a criação aqui do container com o LXC. No caso, eu tenho que estar aqui como root. LXC. Create. Opa. Create. Vou escolher aqui o template, que no caso vai ser o Ubuntu e eu vou nomear aqui o container como meu container certo executo ele vai fazer todo o processo de baixar e o template parecido ali com o debut strap, inclusive ele demora bastante também, mais ou menos o mesmo tempo, para depois ele ir lá e criar o container. Deixa ele terminar aqui e aí eu vou cortar o vídeo para o momento que ele termina.

**[03:54]** Aqui, show de bola, ele já criou aqui para mim o container. Se você fez aí junto comigo, você viu que esse processo é demorado, que ele baixa ele todo o file system certo inclusive ele fala para você utilizar aqui o usuário Ubuntu com a senha Ubuntu para poder utilizar ali o container e depois que eu crio um container eu posso ver aqui, sudo lxc-ls fance para listar aqui o meu container. Ele me mostra aqui, inclusive ele fala, ó, esse container está parado, né? Eu posso executar aqui o sudo lxc start para iniciar aqui o meu container, certo?

**[04:48]** Aí ele vai começar a utilizar o container, tá? Como o running. Inclusive, eu posso vir aqui, né? PS menos EF, forest, verificar aqui, ó. Cadê? Deixa eu diminuir aqui um pouquinho. Verificar aqui. Cadê show diminuir aqui um pouquinho verificar aqui cadê cadê cadê ó aqui ó o meu container rodando aqui ó um processo é isolado certo tô rodando aqui em isolado utilizando o recurso de nem espécie da mesma forma que eu fiz antes na só que agora utilizando o LXC eu posso inclusive na vir aqui e executar o sudo lxc attach utilizando aqui meu container para entrar aqui no container tô dentro do container você percebe que além do isolamento de processo, eu também tenho isolamento de host, que eu optei em não fazer lá com o namespace, mas eu poderia fazer também, certo?

**[05:56]** Mas aqui, ó, eu tenho o file system e se eu executar aqui um psaux, opa, aqui, ó, eu tenho só os processos do meu container sendo executado esse cara aqui acaba tendo mais containers aqui ou melhor acaba tendo mais processos executando porque como eu disse o xc ele trata o container como se fosse uma máquina é diferente ali do que eu fiz com o name space e com o uso ali do nem space do ch-1 do ch root e do cgroups certo tratando ele executando só o processo ele aqui tá para tá executando uma máquina completa e se a gente fizer isso no docker você vai ver que depois você vai ter muito menos processo a gente vai fazer isso depois no docker também mas aqui é como se fosse uma máquina realmente mas se eu der uma listada aqui no barra boot opa aqui no meu teclado está em um outro padrão.

**[07:05]** Mas se eu botar aqui no barra boot, olha lá, ele está vazio. Então, isso significa o quê? Que eu não tenho ali o sistema operacional completo. Eu estou isolando o meu processo, certo? Eu nem lembro se eu fiz isso lá no processo manual. Mas se você instalar o barra boot ele também estaria vazio certo então essa aqui é a forma de criar container utilizando o lxc

---

← [Container sem Docker (chroot, namespaces e cgroups)](../m01-introducao-a-containers-e-docker/dp05-m01-a06-container-sem-docker-chroot-namespaces-e-cgroups.md) · [LxD](../m01-introducao-a-containers-e-docker/dp05-m01-a08-lxd.md) →
