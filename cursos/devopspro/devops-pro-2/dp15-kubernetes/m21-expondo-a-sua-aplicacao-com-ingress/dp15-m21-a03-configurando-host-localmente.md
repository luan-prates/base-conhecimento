---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller"
aula: 3
titulo: "Configurando host localmente"
duracao: "05:09"
status: transcrita
conteudo_id: 159
video_id: "4d4e1de4-1ff3-40c5-bed7-827692ed605f"
temas: []
---

# Configurando host localmente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller](dp15-m21-expondo-a-sua-aplicacao-com-ingress.md)

← [Instalando o Ingress Controller](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a02-instalando-o-ingress-controller.md) · [Ingress](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a04-ingress.md) →

## Transcrição

**[00:00]** Bom, eu tenho aqui o Nginx Ingress Controller instalado, só que eu estou acessando pelo IP. E eu não posso fazer isso, eu tenho que acessar através de um nome, através do meu domínio. E eu tenho duas formas de fazer isso, tá? Eu posso vir em qualquer serviço que eu possa adquirir um domínio, como um Golderi, Registro BR caramba porrada aí você vai arrumar um domínio lá e seta no DNS lá esse IP para resolver o seu domínio ou para quem não quer gastar esse dinheiro quer criar um domínio de teste deixar registrado ali na sua máquina você pode colocar isso diretamente no seu arquivo de host do seu sistema operacional aí ele vai ver esse nome lá e ver que dá para resolver através desse IP no Windows que é o que eu tô utilizando aqui eu faço da seguinte forma vou abrir aqui um Notepad, eu tenho que abrir em modo administrador, tenho que abrir como administrador, beleza, está aqui o meu Notepad, aberto em modo administrador. em C dois pontos Windows System 32 drivers EPC e tem aqui ó esse arquivo aqui que é o host eu aqui, já tem até alguns aqui e agora eu vou adicionar, eu coloco aqui o primeiro

**[01:49]** ip, deixa eu pegar aqui o ip, certo? coloco aula-cubedev.com.br. E eu também vou colocar aqui outros subdomínios, .aulaCubeDev e o opa win aulaCubeDev salvo o arquivo fecho e se eu vier aqui agora e botar aulaCubeDev.com.br ele vai apontar para o meu índio next é importante não esquecer que você fez isso na sua máquina local porque já aconteceu comigo deu colocar algum domínio que eu utilizo fora também e ele ficar apontando ali é no caso, quando você está utilizando o Bare Metal, o Micro K8s ou o Kind, apontando para a sua máquina ou para a sua VM, e dá ruim.

**[03:15]** Ou até também para um serviço que você já não está mais utilizando. Então, dá uma conferida ali sempre. É importante não esquecer. No Linux, a mesma coisa, o arquivo é bem parecido, só que ele fica em barra etc barra host. Então, você vai fazer a mesma coisa, só que ao invés de abrir aqui o Notepad como administrador, você vai abrir lá o vi, um sudo e fazer a mesma alteração tá ou você pode adquirir aí um domínio com o gol de r registro br não é tão caro custa sei lá vamos ver aqui vamos ver por exemplo no gol de r que é onde eu tenho os meus, se eu procurar aqui, sei lá, jornada cláudio, aqui ó, R$19,99 por ano, então é de boa, tranquilo, não é caro, vale a pena você ter o seu domínio lá, bota o seu nome, é importante você ter, se você colocar aqui por exemplo nome.net aqui ó ah no caso já está usado mas é fabricioverones.net nossa já está sendo usado fabricio soares.net 64,99 por ano

**[04:58]** é até mais caro mas adquire um vale a pena você ter para fazer esse tipo de teste apontando para alguma máquina para um servidor que você está utilizando

---

← [Instalando o Ingress Controller](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a02-instalando-o-ingress-controller.md) · [Ingress](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a04-ingress.md) →
