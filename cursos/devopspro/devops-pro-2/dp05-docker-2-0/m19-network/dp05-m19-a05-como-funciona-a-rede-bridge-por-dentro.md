---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 5
titulo: "Como funciona a rede bridge por dentro"
duracao: "12:56"
status: transcrita
conteudo_id: 541
video_id: "700add2d-1fde-412b-9eac-6eddeb54977d"
temas: []
---

# Como funciona a rede bridge por dentro

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Criando a sua rede bridge](../m19-network/dp05-m19-a04-criando-a-sua-rede-bridge.md) · [Rede Host na prática](../m19-network/dp05-m19-a06-rede-host-na-pratica.md) →

## Transcrição

**[00:00]** Show de bola! Então agora você sabe como trabalhar com a rede do tipo Bridge no Docker. Mas como é que esse cara funciona por debaixo dos pânulos? Beleza, a gente conseguiu criar aqui, conectar os containers, mas como é que isso funciona aqui no meu ambiente? Vamos descobrir isso. Mas antes, vamos fazer o seguinte. Eu vou primeiro matar aqui os meus containers. Eu tenho alguns containers aqui rodando. Vou executar aqui o comandinho maroto né o docker container rm menos f passando aqui o docker container rs menos qa para matar aqui todos os containers beleza e eu tenho também aqui as minhas networks né as networks que eu criei.

**[00:45]** docker network ls eu tenho aqui as minhas duas redes. Eu posso fazer o seguinte, eu posso utilizar aqui o comando docker network rm e aí eu posso passar o id da network ou o nome, vou passar aqui o nome E aí eu removo. Ou eu posso executar também o docker network prune. Esse cara ele vai remover todas as networks que não tem container vinculado. No caso aqui, não tem nenhuma, porque eu deletei todos os containers. Ele vai remover ali tudo. Se eu der um yes, aí beleza. É legal você executar esse comando pra você limpar aí os seus recursos do docker que não estão sendo utilizados, no caso aqui recursos de rede, então agora se eu executar network ls tá lá, eu tenho agora só o default mesmo do docker, show de bola vamos entender agora como é que funciona então o docker show de bola vamos entender agora como é que funciona então a do docker bridge na do melhor a rede bridge do docker network tudo começa na nossa máquina local na tudo como tudo é executado na nossa máquina local e toda vez que eu tenho uma interface de rede dentro do meu ambiente na minha máquina eu vou ter aqui na a representação de uma interface de rede que que vai ser interface de rede uma placa de rede um dispositivo de rede virtual eu tenho também a minha interface de loopback tudo vai entrar aqui como interface de rede no meu ambiente aqui então aqui no meu caso eu vou ter a interface th0 que vai ser

**[02:27]** a minha placa de rede e vou ter outras também e para visualizar essas interfaces eu tenho o comando aqui ip address onde eu consigo visualizar essas interfaces olha só que legal eu tenho aqui ó a minha interface de loopback eu tenho a minha interface0, que é a minha placa de rede, que eu coloquei aqui. E olha só, eu tenho aqui uma interface virtual, que é a Docker 0. E olha só que interessante, o endereço aqui, a subnet dela, o CIDER block dela dela é 172.17.0.1. Exatamente o mesmo CIDR block da subnet da minha rede bridge. Se eu executar aqui docker network inspect bridge, eu tenho aqui o mesmo bloco de subrede eu tenho aqui o mesmo bloco de subrede então esse dispositivo aqui docker0 é a interface virtual da rede bridge do docker na minha máquina eu viro aqui ó docker0 eu vou ter aqui essas duas interfaces. A de loopback eu não vou colocar aqui, tá?

**[03:46]** Mas eu vou ter ela também. Então, quando eu crio uma rede bridge, eu estou criando uma interface como essa aqui, né? Onde eu vou ter aqui, como eu disse, né? Eu tenho aqui um switch virtual, onde eu consigo conectar vários containers. Dessa forma aqui. Deixa eu botar aqui uma outra cor. Eu vou ter esse switch virtual, onde eu consigo conectar os meus containers. Então, se eu, por exemplo, depois criar uma outra rede do tipo bridge, ele vai criar um outro dispositivo. Quer ver? Deixa eu fazer isso aqui.

**[04:32]** Docker, network, create. Deixa eu botar aqui, é aula, Docker. Executo. Se eu executar agora o IP address novamente. Olha lá. Eu tenho aqui uma outra interface de rede. BR20... Eu tenho aqui essa outra interface. Com aqui um ciberblock 17221.0.0 Provavelmente se eu vir aqui docker network inspect e colocar aqui aula underscore docker 17221.0.0 Então toda vez que eu crio uma rede do tipo bridge aqui no meu ambiente, no dock, eu estou fazendo exatamente isso.

**[05:29]** Deixa eu puxar para cá, botar aqui. Eu estou fazendo exatamente isso, eu estou criando essas interfaces de rede. Deixa eu pegar aqui o nome correto, só para ficar certinho aqui o nome. Eu estou fazendo exatamente isso aqui beleza e aí eu voltei aqui o pa meu suíte também é o meu suíte virtual aqui na nossa rede dessa forma aqui então que vai acontecer Quando eu criar o meu container, como eu vou fazer agora, se eu vir aqui, criar um docker container run menos d, botar aqui o nginx, no caso esse aqui eu vou deixar na rede default mesmo.

**[06:20]** Se eu executar aqui, o que vai acontecer? Eu vou criar um container aqui, o que vai acontecer? Eu vou criar um container aqui, certo? Esse container vai seguir lá o padrão do CNN, do Container Network Model, com a implementação do LibNetwork lá do projeto MOB, e vai ter o sandbox, a camada de isolamento de rede, que vai ser o nosso container, e junto ele vai ter o endpoint, que vai ser a minha interface de rede, que eu vou até colocar aqui maior. Deixa eu botar aqui um VETH, que vai ser a minha interface virtual de rede. Certo? Vai ter aqui essa interface. E aí, com essa interface de rede no meu container eu vou fazer o que eu vou linkar aqui nesse meu switch virtual que na verdade vai estar linkado lá no meu dispositivo na de rede vai estar linkado lá no lá na minha interface virtual docker 0 na minha máquina.

**[07:27]** Como é que eu faço para ver isso? Vamos ver isso agora. Primeiro, se eu digitar aqui o IP address, olha só que legal, eu tenho aqui uma interface nova, que vai ser o meu container. Eu tenho aqui a minha interface, que é representando a minha placa de rede virtual no meu container. Então, se eu executar agora o comando grid link, eu consigo ver a conexão entre as interfaces. Eu vejo que a minha interface vnet está conectada ao docker 0, exatamente como eu ilustrei aqui. Se eu criar um outro container e vincular aqui, opa, e vincular aqui, né, nessa minha rede, que no caso aqui, né, é a minha rede aula docker, vai acontecer a mesma coisa.

**[08:29]** Vamos lá? Deixa eu pegar aqui aqui eu vou fazer até diferente eu vou executar aqui doc container run certo vou pegar aqui e vou executar com menos D, não vou colocar na network, não vou colocar aqui na minha network aula docker, eu vou deixar ele ir para a network padrão, lá para bridge, e vou executar aqui com o Nginx mesmo, vou deixar assim, e vou executar aqui de novo, novamente. Agora eu vou colocar aqui para listar o container, e eu vou fazer o seguinte, eu vou pegar esse container e depois eu vou colocar aqui para listar o container e eu vou fazer o seguinte, vou pegar esse container e depois eu vou mudar, mas antes vamos ver aqui, eu vou novamente listar, eu tenho mais uma interface conectada aqui ao docker 0, tem uns dois aqui ao docker 0 e agora eu vou alterar aqui. Eu vou utilizar o comando docker network connect para conectar na minha rede aula docker.

**[09:35]** Vou colocar aqui o ID do container. Beleza. O que eu fiz aqui agora? Eu peguei esse container que né? Que estava conectado só aqui ao docker 0. E conectei também aqui ao docker. E está conectado nas duas redes. Então, o que eu vou verificar aqui? Se eu executar o ip address, aqui, ó. Eu tenho agora três interfaces de rede. Faz todo sentido. Na verdade, eu fiz até errado aqui. Fiz até errado. A minha ilustração aqui ficou errada. Eu criei aqui mais uma interface de rede, porque a minha interface de rede vai estar sempre linkada só a uma network.

**[10:23]** Então, aqui eu fiz até errado. Ficou, na verdade, dessa forma. Perdões. Mas ficou aqui dessa forma. Então, eu vou ter aqui a minha interface. Certo? E agora, se eu executar o grid link, aqui, eu tenho os três linkadosados, mas eu posso agora vir aqui, docker network disconnect our underscore docker, pegar lá o meu container, cadê o id do meu container, cadê o id do meu container? Tá aqui em cima. Vou desconectar no AODOC.

**[11:11]** Se eu executar aqui de novo, olha lá, só tem os dois, mas na verdade eu fiz errado. Na verdade eu queria conectar na AODOC e desconectar na rede grid. Beleza, sim. Conectei de novo aqui na aula doc e desconectei na bridge. O que vai acontecer quando eu faço isso? Eu vou tirar aqui uma interface de rede, que está conectada aqui ao doc, e vou aqui, agora, pelo ip ip address eu vou ver isso acontecer aqui ó eu só tenho duas interfaces de rede e se eu vir aqui em bridge link eu só tenho aqui duas conexões aqui de um container e aqui do outro então é assim que funciona a rede bridge no docker aqui rodando no nosso ambiente e como é que eu consigo conectar à internet é fácil vai fazer é o percurso de rede container vai ver aqui vai pela minha rede virtual acessar aqui o eth0 e aqui vai acontecer o que a gente chama de NAT, certo?

**[12:27]** Certo? Vai acontecer aqui um NAT, onde ele vai fazer aqui o percurso direto para a internet. Certo? Ele vai pegar aqui o IP, vai fazer uma tradução de IP para esse ambiente e vai direto para a internet. E aí é assim que funciona a estrutura de rede aqui do dock no nosso ambiente local.

---

← [Criando a sua rede bridge](../m19-network/dp05-m19-a04-criando-a-sua-rede-bridge.md) · [Rede Host na prática](../m19-network/dp05-m19-a06-rede-host-na-pratica.md) →
