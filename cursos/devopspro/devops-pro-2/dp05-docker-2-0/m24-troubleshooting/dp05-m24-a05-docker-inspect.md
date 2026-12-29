---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Troubleshooting"
aula: 5
titulo: "Docker inspect"
duracao: "04:10"
status: transcrita
conteudo_id: 572
video_id: "fe805465-6d65-4e94-9aee-3ee8b7952a58"
temas: []
---

# Docker inspect

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Troubleshooting](dp05-m24-troubleshooting.md)

← [Docker logs](../m24-troubleshooting/dp05-m24-a04-docker-logs.md) · [Docker Top](../m24-troubleshooting/dp05-m24-a06-docker-top.md) →

## Transcrição

**[00:00]** O outro cara que você também conhece aqui é o Docker Container, ou Docker Image, ou Docker Volume, ou simplesmente aqui, ó, Docker Inspect. Esse cara vai te mostrar as informações referentes a um objeto do Docker. Vai ser Container, Imagem, Volume, Network, ele vai te ajudar em vários momentos. Então, por exemplo, se eu vir aqui, docker, opa, é um docker só, docker container is, pegar aqui o id de um container e colocar aqui, docker inspect, colocando aqui, ele vai mostrar aqui as informações referentes ao container. Se eu colocar aqui também o ID de uma imagem, funciona simplesmente com docker inspect? Funciona. Vira aqui, ó, docker image ls, pegar aqui o ID da imagem, se eu colocar aqui docker inspect, ele vai mostrar a informação da imagem do volume do network e por aí vai eu gosto de colocar aqui exatamente o objeto que eu tô consultando tá porque cara por questões de padrão na descrita que eu gosto colocar tô inspecionando um contém tô inspecionando uma imagem, uma network. Então, para mim, é importante fazer isso.

**[01:26]** Mas, se você colocar aqui docker inspect, funciona também. E aí, é importante você também saber o que você vai procurar. Docker aqui container, deixa eu botar aqui um ls, pegar aqui novamente. Docker inspect, vou colocar aqui só o inspect, é importante você sempre verificar itens principais para verificar se um container está funcionando, você verificar se ele está na network que você quer, às vezes você está com um problema de conectividade entre containers, verifica se eles estão na mesma network, verifica o status dele aqui, se ele está em execução, os parâmetros de inicialização, os argumentos que foram utilizados para executar ele.

**[02:16]** É importante você verificar essas informações. No caso da network, fica até mais fácil você fazer o seguinte, você pegar aqui, docker network inspect grid, verificar se os dois containers que você, no caso, está querendo conectar, eles estão aqui declarados na network você fica mais fácil você visualizar dessa forma do que você simplesmente ir no inspect de um container depois ir no inspect do outro você pode fazer isso você pode você pode inclusive fazer o seguinte vir aqui ó docker container ls pegar aqui dois ids colocando aqui no inspect opa colocando aqui ó no inspect os dois ids e verificando eles aqui juntos eu não gosto muito de fazer isso porque assim acaba que fica confuso aqui visualizar informação então você quer ver ali referente ao volume inspeciona o volume e o container verifica se os dados estão batendo você quer verificar se os dois containers estão na mesma network verifica também dessa forma aqui inclusive você consegue ver algumas informações se o container foi restartado a gente vai falar sobre isso daqui a pouco, se ele morreu, ele foi eliminado por falta de memória, a gente vai ver isso também.

**[03:49]** Aqui as informações do inspect vão te ajudar bastante. Então, utiliza o Docker inspect, tanto para container, network, volume, sempre que você quiser saber mais informações em relação a um objeto do Docker para verificar o que está acontecendo.

---

← [Docker logs](../m24-troubleshooting/dp05-m24-a04-docker-logs.md) · [Docker Top](../m24-troubleshooting/dp05-m24-a06-docker-top.md) →
