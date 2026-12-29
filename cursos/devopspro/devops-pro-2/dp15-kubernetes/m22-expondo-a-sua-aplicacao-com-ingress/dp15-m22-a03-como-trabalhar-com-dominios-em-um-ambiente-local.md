---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller (Nova versão"
aula: 3
titulo: "Como trabalhar com domínios em um ambiente local"
duracao: "06:33"
status: transcrita
conteudo_id: 163
video_id: "60dad484-5eb1-440c-ac61-16fa3dab6d79"
temas: []
---

# Como trabalhar com domínios em um ambiente local

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller (Nova versão](dp15-m22-expondo-a-sua-aplicacao-com-ingress.md)

← [Instalação no K3D](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a02-instalacao-no-k3d.md) · [Ingress básico](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a04-ingress-basico.md) →

## Transcrição

**[00:00]** Bom, então agora você já tem o Nginx Ingress Control instalado no seu cluster Kubernetes local com K3D. E agora eu preciso subir as aplicações que eu vou utilizar aqui como exemplo e também mostrar para você como trabalhar com domínio localmente. E não, eu não vou alterar arquivo host na máquina, nada disso. Porque você acaba esquecendo ali que adicionou esses domínios e dá uma cagada depois. Eu vou te mostrar um outro recurso. Só que antes eu quero te explicar mais sobre DNS, o Domain Name System. Como esse lance de domínio funciona na internet? Como a gente faz para colocar um endereço e acessar uma máquina?

**[00:47]** Como você sabe, pra acessar uma máquina diretamente, deixa eu colocar aqui o usuário e a máquina. Pra acessar diretamente uma máquina, um servidor, eu preciso ter o endereço ip desse servidor na deixa eu colocar aqui o servidor com cinza e usuário aqui vai ser um verde na para acessar o servidor diretamente eu preciso 192.168.x.y Enfim, posso colocar aqui .100, .200 No caso aqui nem seria 192.168, mas você entendeu a pegada.

**[01:38]** Então, para acessar o servidor eu teria que ter esse IP. Só que, como eu disse disse antes utilizar endereço IP não é intuitivo para nós seres humanos, eu teria que decorar essa cadeia de números para poder acessar um e-commerce, é muito mais simples sabendo ali o domínio www.amazon.com ou submarino.com.br e por aí vai. Então, é aí que entra o domínio. Mas como é que eu digito www.amazon.com e consigo acessar esse servidor? Tudo isso graças a DNS, ao Domain Name System, o sistema de nomes de domínios.

**[02:24]** Como é que eu faço para trabalhar com o DNS? Sempre que eu vou acessar um servidor, acessar um serviço que vai estar em um servidor, eu, antes de ir para o servidor, eu vou pegar e vou acessar o DNS. O DNS vai pegar o domínio que eu quero acessar e vai traduzir para um IP. Então, eu vou enviar para o DNS aqui o domínio, por exemplo, amazon.com. Ele vai acessar diversos outros servidores, porque ele é um serviço para resolver o domínio para o IP. Então, ele vai em vários outros servidores para resolver o domínio por pinto e vai em vários outros servidores para resolver esse nome e vai me retornar aqui o ip vai falar olha esse domínio que você está querendo acessar é esse pt vai me dar lá o ip e aí depois o pavão daqui o ip e aí com esse ip eu vou lá e acesso o servidor simples assim então o DNS ele nada mais faz do que pegar um domínio é dar um nome e resolver ali para mim me dando um IP e aí com IP eu vou lá e acesso esse servidor e para trabalhar aqui com o ingress controller localmente eu vou utilizar um serviço chamado nip.io o que esse cara faz?

**[03:50]** com ele eu não preciso ele inclusive fala aqui eu paro de editar o arquivo etc host com host names com domínios específicos e eu passo a utilizar o nip.io para mapear o IP que eu quero utilizar. Então, sempre que eu quero trabalhar com um IP específico e não quero adicionar nada no host, eu utilizo o nip da seguinte forma. Eu pego o IP que eu quero utilizar e adiciono no final .nip.io. Aí, com isso, eu tenho um domínio Que vai apontar justamente para esse IP Então como eu estou trabalhando aqui local O que eu posso fazer? Eu posso colocar 127.0.0.1.nip.io Coloco aqui E vai lá Para o meu local host Já que 127.0.0.1 é o local host e ele vai lá e trabalha com o meu endereço local e eu posso colocar aqui também subdomínios posso botar subdomínio.127.0.0.1 ele vai trabalhar da mesma forma então dessa forma eu vou conseguir trabalhar com domínios vou conseguir trabalhar com host sem ter que mexer no meu arquivo host claro se você não tiver internet aí você precisa colocar esse cara que eu preciso ter acesso à internet para poder resolver o domínio aqui utilizando o nip.io aí tem que alterar o arquivo host, mas provavelmente não é o seu caso, você vai ter internet e vai conseguir trabalhar numa boa. Beleza, feito isso,

**[05:34]** vou utilizar então aqui o nip.io, mas feito isso, agora eu preciso subir a aplicação, eu vou pegar aqui, vou nem criar um outro arquivo né já que eu não vou utilizar mais o manifesto do ingress controller e vou colar aqui o manifesto com as aplicações que eu vou rodar eu vou colocar esse manifesto embaixo na plataforma para não ter problema mas nada mais é do que a aplicação web page com a página azul utilizando o service também aqui o green né também utilizando o service e o engine next são três aplicações eu vou rodar deixa eu abrir aqui o terminal kubectl apply menos f deploy aplico tá lá kubectl, get pods, namespace default mesmo, sem problema, vem aqui, já tá rodando, e agora sim eu posso ir para a criação dos ingressos.

---

← [Instalação no K3D](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a02-instalacao-no-k3d.md) · [Ingress básico](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a04-ingress-basico.md) →
