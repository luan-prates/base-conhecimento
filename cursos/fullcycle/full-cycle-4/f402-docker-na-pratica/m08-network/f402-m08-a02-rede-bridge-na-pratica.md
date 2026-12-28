---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Network"
aula: 2
titulo: "Rede bridge na prática"
duracao: "05:11"
status: transcrita
conteudo_id: 14639
video_id: "ad57ad56-fa65-4e73-82bc-32f562f12fee"
temas: []
---

# Rede bridge na prática

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Network](f402-m08-network.md)

← [Introdução a Network](../m08-network/f402-m08-a01-introducao-a-network.md) · [Conectando no MongoDB através de nossa aplicação](../m08-network/f402-m08-a03-conectando-no-mongodb-atraves-de-nossa-aplicacao.md) →

## Transcrição revisada pela plataforma

Agora chegou a hora de colocarmos a mão na massa e entendermos melhor como funcionam as redes do Docker. Quero mostrar os principais tipos de rede, qual vamos começar a trabalhar e qual é o mais utilizado. Para ver os tipos de rede, você pode digitar "docker network ls". Aqui, vou listar os três principais tipos. Na realidade, são dois tipos e um funciona sem driver. Além disso, temos o MacVlan e o Overlay, que normalmente é utilizado para comunicação no Docker Swarm. Na prática, dia a dia, você vai usar o bridge, com poucas exceções, pois é raro trabalhar com rede host. Neste caso, vamos trabalhar com o bridge.

Como funciona? A rede bridge é a padrão no Docker. Quando você sobe containers, normalmente eles não se enxergam uns aos outros, e você precisa identificá-los pelo endereço IP. Mas eu posso criar uma rede bridge customizada para colocar meus containers nela. Isso faz com que um container enxergue o outro, e o Docker trabalha também com a resolução de DNS, permitindo chamar um container pelo nome a partir de outro container. A ideia é que você possa criar uma aplicação onde os containers se comuniquem de forma isolada, sem afetar a rede local da máquina. Trata-se de uma rede virtual que o Docker gerencia para evitar problemas e conflitos. Lembre-se de que falamos sobre namespaces e tudo mais; essa é a ideia.

Como utilizar esse recurso? Primeiramente, você precisa criar uma rede personalizada. Para isso, execute "docker network create" e, em seguida, forneça o nome da sua network, que vou chamar de "myNetwork". Se você der um "docker network ls" agora, verá a rede customizada. Quando fizer isso, você pode criar seus containers normalmente. Por exemplo, você pode executar "docker run -d --name [nome do container] --network myNetwork" para especificar que o container utilizará a rede "myNetwork", que só existe porque foi criada. Vou usar isso para rodar um container Nginx.

Depois, se eu executar "docker ps", verei que o Nginx está rodando. Agora, farei o mesmo com o banco de dados: execute "docker run -d --name db --network myNetwork", e o banco de dados que vou usar será o Mongo.

Então, eu vou colocar aqui, e agora eu tenho dois containers rodando e esses dois containers estão na mesma rede. O que isso significa? Significa que, se eu entrar em um container e fizer um ping para o outro, eu vou conseguir enxergar, e eu vou mostrar isso para vocês.

Eu vou fazer o seguinte: executar o comando "docker exec –it" no meu container web, entrar nele e digitar "bash". Eu acho que o Nginx não possui esse container, não tem o ping. Portanto, vou precisar executar um "apt-get update" para baixar todos os pacotes e, em seguida, dar um "apt-get install" para instalar o pacote "iputils-ping", eu acredito. É isso mesmo. Vamos lá. Instalei esse pacote e agora tenho o ping na minha máquina.

Agora, estou no meu container chamado web e quero acessar o container chamado DB. Se eu der um ping para DB, veja o que acontece: estou enxergando o meu servidor de banco de dados, porque esse é o nome do meu host, que é DB, o nome do meu container, ".mynetwork", pois ele faz parte dessa network.

Esse é o ponto principal que você tem que entender: eu consigo criar redes e fazer com que esses containers se comuniquem.

No próximo exemplo, vou criar uma aplicação bem simples e fazer o nosso sistema funcionar, lendo um banco de dados em containers diferentes, para a gente ver. Então, vamos prosseguir.

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de a gente colocar a mão na massa e entender melhor como é que funcionam as redes do Docker, tá? E eu quero trazer aqui para vocês os principais tipos de rede e qual que a gente vai começar a trabalhar e qual é o mais utilizado inclusive, tá? Para a gente ver os tipos de rede, você pode digitar Docker Network, tá? LS. Aqui eu vou listar os três principais tipos, tá? Na realidade são dois tipos e um funciona sem driver. Além disso, a gente tem um cara chamado MacVlan, a gente tem outro cara também do Overlay, que normalmente é utilizado pra fazer comunicação no Docker Swarm, tá?

**[00:46]** Mas, assim, na prática, pessoal, dia a dia você vai usar esse cara, esse cara você vai usar com muitas exceções, tá? Assim, é muito raro você trabalhar com rede host, tá? Mas, nesse caso, a gente vai trabalhar com esse bridge. Como é que funciona? Essa rede bridge aqui, ela é padrão no Docker. Então, o que que acontece? Essa rede bridge aqui, ela é a padrão no Docker. Então, o que acontece? Na hora que você sobe containers, etc., normalmente esses caras fazem parte, um container, de forma geral, não enxerga o outro, você tem que conseguir achar ele pelo endereço IP daquele container. Mas eu posso criar a minha rede bridge de forma customizada para que eu consiga colocar os meus containers dentro dessa rede. Isso vai fazer com que um container enxergue o outro, e o Docker ainda também trabalha com a resolução de DNS. O que significa?

**[01:33]** Que eu posso chamar um container, ok? Pelo nome, através de outro container. Então, a ideia é que eu possa fazer uma aplicação, ver a outra, certo? De uma forma isolada, sem afetar a rede local da nossa máquina, tá? Então, isso é uma rede virtual, tá? Que o Docker está gerenciando para nós não termos esse tipo de problema e de conflito. Lembra que a gente falou sobre namespaces e tudo mais? Então, essa aqui é a ideia. Como que eu consigo utilizar esse cara? Primeiramente, eu preciso criar uma rede personalizada e é isso que a gente faz. Então, eu dou um docker network create e depois desse create, eu vou colocar o nome da minha network, que eu vou chamar de my network aqui. Se eu der um docker network ls agora, você vai ver que eu tenho a minha network customizada aqui nesse meu caso.

**[02:22]** Quando eu fizer isso, o que vai acontecer? Eu posso criar os meus containers agora de boas. Então, eu posso colocar assim, docker run menos d, menos name, eu posso nomear aqui o meu container, então, menos menos name, eu vou falar que esse container é um servidor web, que a minha rede é network, chamada de myNetwork. Então, esse menos menos network, eu estou dizendo aqui para ele que eu estou falando que ele vai usar uma rede chamada myNetwork, e essa rede só existe porque a gente criou agora aqui. E eu vou botar isso aqui no Nginx. Legal? Maravilha. Então, se eu dou um docker ps, está aqui o meu Nginx rodando. então se eu dou um docker ps, está aqui o meu Nginx rodando. Agora eu vou fazer a mesma coisa com o banco de dados, docker run, menos d, menos menos name, o nome do meu container é db, o nome da minha rede eu também vou colocar esse cara no meu my network, então my network, e o meu banco de dados que eu vou usar vai ser o Mongo.

**[03:21]** Então eu vou colocar aqui, e agora eu tenho dois containers rodando e esses dois containers estão na mesma rede. O que isso significa? Significa que se eu entrar num container e fazer um ping para o outro, eu vou conseguir enxergar. E eu vou mostrar isso para vocês. Então, eu vou fazer o seguinte, docker exec –it, o meu container web, que eu vou entrar nele, e vou digitar aqui o bash. Eu acho que o Nginx não tem esse container, não tem o ping. Então, eu vou ter que dar um apt, apt-get update, vou baixar ali todos os pacotes, e agora eu vou dar um apt-get install, e agora vem o nome do pacote. Como é que é?

**[04:07]** ip utils traço ping, eu acredito. É isso mesmo. Então vamos lá. Instalei esse cara e agora eu tenho o ping na minha máquina. Show. Então vamos lá. Bom, eu tô no meu container chamado web e eu quero acessar o container chamado DB. Então, se eu der um ping DB aqui, olha só o que vai acontecer. Eu estou enxergando agora o meu servidor de banco de dados. Por quê? Porque é o nome do meu host, que é DB, o nome do meu container, .mynetwork, porque ele faz parte dessa network aqui. Então, isso aí é o ponto principal que você tem que entender. Eu consigo criar redes, eu consigo fazer com que esses caras eles consigam se comunicar.

**[04:56]** No próximo exemplo, eu vou criar realmente uma aplicaçãozinha bem simples e fazer o nosso sistema funcionar lendo um banco de dados em containers diferentes pra gente ver. Beleza? Então, vamos nessa.

---

← [Introdução a Network](../m08-network/f402-m08-a01-introducao-a-network.md) · [Conectando no MongoDB através de nossa aplicação](../m08-network/f402-m08-a03-conectando-no-mongodb-atraves-de-nossa-aplicacao.md) →
