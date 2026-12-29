---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 3
titulo: "Rede Bridge na prática"
duracao: "09:47"
status: transcrita
conteudo_id: 539
video_id: "4338ab2f-c809-4f95-a11e-32eeae5a1ef9"
temas: []
---

# Rede Bridge na prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Componentes do Docker Network](../m19-network/dp05-m19-a02-componentes-do-docker-network.md) · [Criando a sua rede bridge](../m19-network/dp05-m19-a04-criando-a-sua-rede-bridge.md) →

## Transcrição

**[00:00]** Então agora vamos ver aqui como trabalhar com o Docker na prática. A primeira coisa que eu vou fazer aqui vai ser executar o docker-network-ls, que é o comando para listar as networks no Docker. E faz sentido, né? Docker-network, né? Eu utilizei docker-volume para trabalhar com volume, docker-image para trabalhar com imagem, docker-container para trabalhar com container, docker-network eu vou trabalhar com rede, vou trabalhar com network. E quando eu listo aqui as redes no Docker, por padrão, eu já tenho aqui três redes. Eu tenho a none, que é justamente quando eu isolo o container e ele não tem nenhuma conectividade de rede. Eu tenho o host, que eu conecto o container na minha rede local da minha máquina, na minha máquina host. E eu tenho aqui host que eu conecto ali o container na minha rede local da minha máquina, na minha máquina host, e eu tenho aqui esse bridge, né, que como eu disse antes, que é como se fosse um switch ali onde eu ligo diversos containers.

**[00:53]** Então, eu já tenho aqui por padrão esses três tipos aqui de redes, essas três redes criadas. E se eu pegar aqui a rede Bridge, pegar aqui o ID dessa rede e executar o docker network inspect para inspera 16, o CIDER block dessa rede. Eu tenho aqui o gateway e eu tenho aqui outras informações. Eu tenho o escopo local, que ela é uma rede local. O driver que eu estou utilizando, que é a bridge, onde eu conecto diversos contêineres.

**[01:40]** Está habilitado aqui o IPv6. Eu tenho aqui diversas informações, certo? Então, aqui é um tipo de rede que eu já tenho. São os três tipos de rede, na verdade, que eu tenho criados aqui por padrão com o Docker. E toda vez que eu crio um container, por padrão, ele é inserido nessa rede bridge do docker. Pô Fabrício, então quer dizer que se eu executar aqui docker container run, né, "-d endnex", e criar esse container com endnex, ele já vai estar conectado nessa rede do tipo bridge, nessa rede bridge? É isso aí, vamos dar uma olhada se eu vir aqui ó docker container ios pegar aqui o id executar o docker container inspect certo ele vai me mostrar aqui ó nas networks eu tô conectado aqui nessa rede bridge inclusive eu tenho aqui ó o ip172.17.0.2 então se eu vir aqui também executar um docker container run menos ip ubuntu e colocar aqui o barra bin barra bash e executar esse cara aqui ele vai pegar aqui, criar o container e se eu abrir aqui um outro terminal e executar o docker container ls, pegar aqui o id e utilizar o docker container inspect, colocando aqui o id, olha lá, ele também vai estar nessa rede e aqui eu vou utilizar o endereço IP 172.17.0.3.

**[03:30]** Então, o que eu acabei de fazer aqui foi criar dois containers, um com o Nginx, outro com o Ubuntu, e utilizando o endpoint, ele pegou ali uma placa de rede, colocou no container uma placa de rede virtual e ligou nessa rede. Então quer dizer que eu tenho conectividade entre esses dois containers. Será? Será isso mesmo? Vamos testar aqui. Nesse momento, esse container tem aqui o IP 172 172.17.0.3 e esse aqui do NGINX ele tem aqui o 172.17.0.2 E aqui eu tenho o CIDR block Dessa rede bridge Vou botar aqui 0.16 Então, em teoria, eu tenho conectividade com esse cara Vamos testar Eu tenho aqui o meu container Que está aqui em modo interativo Então eu vou fazer um teste eu vou utilizar aqui o apt update vou vir aqui executar o apt install col botar aqui o yes e vamos ver se isso aqui é real eu vou pegar o ip aqui do nginx e vou disparar aqui na para a conexão para fazer aqui esse teste de conexão http:// coloca aqui o ip executo e olha lá cara eu realmente tenho conectividade né eu posso pegar

**[05:21]** aqui e colocar direto e acessar o Nginx no meu container. Então, pô, Fabrício, cara, resolvido o meu problema. Posso pegar aqui, né, colocar todos os meus containers nessa rede Bridge e, cara, utilizar IP e beleza. Só que não é bem assim. Porque o que acontece quando a gente fala em containers? Já falei sobre isso lá quando falei sobre containers e volume. O contêiner, ele é efêmero. Ele nasce e morre a qualquer momento. E trabalhar com IP em contêiner não é uma boa prática. Você utilizar contêiner e utilizar IP, você está fazendo errado. E, ah, Fabrício, putz, você está aí cagando regra e tal. Não é isso. É realmente errado. Tem coisas que na tecnologia dependem.

**[06:09]** Mas trabalhar com o IP diretamente em containers, cara, eu nunca vi um cenário onde trabalhar com o IP em container é uma boa prática ou você deve fazer. Certo? Então, IP você não deve utilizar em container. Por que isso? Porque o container é efêo, ele nasce e morre a qualquer momento. Vamos imaginar o seguinte, nesse momento aqui, docker container rs, eu estou utilizando aqui o nginx, beleza? Mas vamos dizer que por qualquer motivo esse meu container morreu. Então eu vou vir aqui, docker container rm menos f, executo aqui ó, morreu e aí nesse processo antes de criar um outro container, eu executei aqui um docker container run e criei aqui, sei lá um, criei aqui vamos botar aqui um container, vou criar um hello world aqui, vamos botar aqui container run menos d, vou botar aqui container run menos d, vou botar aqui um hello world, certo?

**[07:11]** Vou botar aqui o hello world. Vou criar esse cara, vou criar aqui um container depois eu vou criar aqui um outro docker container run, rodando aqui o meu conversão temperatura botando aqui v1, certo? botar aqui o nome, correto? Fabrício Veronese, barra conversão temperatura opa, fiz errado aqui, docker container run, faz certo da certa criei aqui um outro container e agora eu vou criar novamente o Nginx. Depois de criar esses vários outros containers, eu vou criar aqui o Nginx. Utilizando aqui o docker container run menos de Nginx.

**[08:02]** Criei aqui de novo. Se eu pegar aqui esse id e colocar o docker container inspect e verificar aqui o ip, esse ip já mudou. Já não é mais o ponto 3. Esse ip aqui, que eu tenho aqui criado, onde está 3, agora é 4. Então, se eu vir aqui e executar o comando o cão novamente, ele não vai conectar. Não vai. Por quê? Porque esse cara já não tem mais o IP ponto 2. Eu teria que colocar aqui o ponto 4. E aí funciona. Por isso que não é recomendado você utilizar IP em ambientes de containers. Containers vão morrer, vão ser criados ali a qualquer momento, de forma aleatória, principalmente quando a gente fala em ambiente de alta escala, quando a gente fala em microserviços, isso vai acontecer o tempo inteiro e você vai ter problemas trabalhando com IP.

**[09:02]** Então, você não deve fazer isso. Então, essa rede aqui do tipo Bridge, criada pelo Docker, por mais que ela já esteja aqui, ela é incluída diretamente no container por padrão, você não deve utilizar ela, porque ela só funciona baseada em IP. Ele não tem ali um DNS vinculado a essa rede, essa rede Bridge ela só vai trabalhar com IP então agora eu vou te mostrar como criar uma rede do tipo Bridge onde eu consigo fazer essa conectividade entre containers mas utilizando resolução de nome tendo um DNS funcionando dentro dessa rede

---

← [Componentes do Docker Network](../m19-network/dp05-m19-a02-componentes-do-docker-network.md) · [Criando a sua rede bridge](../m19-network/dp05-m19-a04-criando-a-sua-rede-bridge.md) →
