---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 4
titulo: "Criando a sua rede bridge"
duracao: "20:41"
status: transcrita
conteudo_id: 540
video_id: "4a419f5f-4362-44d7-88f1-f4952a405ab7"
temas: []
---

# Criando a sua rede bridge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Rede Bridge na prática](../m19-network/dp05-m19-a03-rede-bridge-na-pratica.md) · [Como funciona a rede bridge por dentro](../m19-network/dp05-m19-a05-como-funciona-a-rede-bridge-por-dentro.md) →

## Conteúdo

Documentação do Docker Network:
 https://docs.docker.com/network/drivers/bridge/#use-the-default-bridge-network

## Transcrição

**[00:00]** Vamos ver agora então como criar essa nossa rede bridge e não utilizar a rede padrão criada pelo Docker no momento da instalação. Mas antes, vamos fazer o seguinte. Eu tenho aqui os containers que eu acabei de criar na rede padrão, na bridge padrão. E eu vou fazer o seguinte, eu vou deletar eles aqui utilizando aquela combinação de comandos docker container rm menos f vou botar aqui docker container rs menos qa a gente já fez isso aqui algumas vezes deletei aqui os containers e agora vou criar aqui a minha rede bridge e para isso eu vou utilizar o comando docker container, não, né?

**[00:45]** docker network create e vou definir um nome para essa rede. Vou definir aqui colocando, sei lá, vai, aula, docker e executo. Ele vai me mostrar aqui o id, eu executo agora o docker sysmake container docker network ls para instar aqui as redes e aí você vai ver que eu tenho as três que são criadas pelo docker a none a host e a bridge e eu tenho aqui também a aula docker que foi a que eu acabei de criar e se eu verificar aqui com o docker network agora acertei network inspect colocar aqui aula docker ele vai me mostrar todas as informações e olha só que detalhe legal ele criou a minha rede com uma subnet 172.18.0.0.16.

**[01:47]** Lembrando que a anterior, a criada pela própria Docker, é 172.17.0.0.16. Se eu verificar aqui e botar aqui, o Bridge, ele vai mostrar 172.17.0.0.16. Então, ele já segue esse padrão aqui de criação. Ele coloca 172.17.0.0.16 para default. A que eu criei agora vai ser a 18, depois ele incrementa para 19 e por aí vai. Pô, Fabrício, se eu tiver uma subrede já utilizando esse bloco aqui, vai ter conflito? Vai, mas você pode mudar isso também, você pode definir isso. Daqui a pouquinho a gente faz isso.

**[02:33]** Mas vamos ver aqui como é que vai ser com essa rede aula Docker. Eu venho aqui, vou limpar e vou fazer a mesma coisa que eu fiz antes. Eu vou criar aqui o container, certo? Com o nginx. Vou executar aqui, ó, docker container run, menos d, nginx. E aqui tem um detalhe muito importante. Como eu vou trabalhar com rede, eu vou acessar o meu container na docker network, e eu vou utilizar a resolução de nomes, é importante eu definir aqui também o nome do meu container. Então, eu vou colocar aqui, name, nginx. Vou colocar assim, nginx mesmo, menos d, para entrar em modo da emon, e beleza, executo aqui. E aí, ok, executei aqui o container, agora eu vou fazer o seguinte, aqui o container, agora eu vou fazer o seguinte, vou executar o docker container run, menos it ubuntu, barra bin, barra bash certo? beleza, ok, né?

**[03:35]** ele criou aqui, entrou no terminal, se eu vir aqui abrir um outro terminal e executar o docker container ls olha lá, eu listo os meus containers e show de bola. Agora então eu vou fazer o seguinte, vou apt update para atualizar aqui e instalar o curl, certo? apt install curl, ele vai pedir aqui para eu confirmar, acabei esquecendo de botar o yes não tem problema eu coloco aqui beleza, ele vai fazer aqui vou instalar beleza legal, então terminou agora eu venho aqui htp dois pontos http dois pontos, barra, barra ubuntu não, enginex que é o nome lá do meu container.

**[04:29]** Executo, e olha lá, ele não conseguiu resolver esse nome Nginx. Por quê? Porque eu esqueci de colocar aqui a rede, né? Não coloquei ali, não defini a rede em momento nenhum. Se eu vir aqui, ó, e executar o docker container inspect, opa, inspect aqui, e pegar aqui o id de qualquer um desses containers, botar aqui, ó, ele tá na rede grid, na default, né? Por quê? Porque eu não especifiquei que eu queria conectar nessa rede que eu acabei de criar, e pra isso eu posso fazer o seguinte, eu posso agora, já que eu já criei o container, eu posso conectar aqui, botando o comando docker network connect e aí eu coloco aqui a rede, no caso a aula docker.

**[05:26]** E, ah, eu preciso do nome. Ah, beleza, eu posso botar o nome aqui do container ou id. No caso eu vou botar o nome, executo. Beleza, agora vamos ver aqui o que vai acontecer. O que aconteceu com o meu container. Se eu vir aqui, olha lá. Eu agora estou com duas networks. Aqui, eu estou na AulaDocker e estou aqui também na Bridge. Ou seja, eu agora tenho aqui... Deixa eu abrir aqui de novo o nosso board. Eu estou agora com esse meu container aqui em duas redes. Deixa eu deletar aqui. Eu estou agora com ele aqui em duas redes. Eu peguei aqui, botei um outro endpoint, criei aqui uma outra rede, que no caso também é bridge.

**[06:20]** Vou colocar ela aqui embaixo, certo? Mas já fica claro que está aqui. Deixa eu botar um pouquinho mais para o lado, beleza? Aqui, e aí eu conectei ele nessa rede, que no caso aqui é a aula docker. Eu fiz exatamente isso aqui, dessa forma, certo? Então, eu posso ter vários endpoints que eu quiser, só conectar o meu container na rede. E agora, eu posso até também fazer o seguinte, eu posso desconectar. Pego aqui essa rede, executo o comando docker network, disconnect, colocando aqui bridge, nginx, executo. Se eu botar aqui o inspect novamente, eu já desconectei ele aqui.

**[07:10]** E agora eu tenho que fazer a mesma coisa lá com o container do Ubuntu. Deixa eu pegar aqui o id, que eu acabei não colocando um nome no container do Ubuntu, mas beleza, não tem problema. um nome no container do Ubuntu. Beleza, não tem problema. Coloco aqui docker network connect. Boto o nome da rede, que é aula underscore docker. Aqui o ID do container. Beleza, foi. Agora vamos verificar lá o meu container com o inspect o Ubuntu beleza tá lá ó também tá aqui nas duas redes posso botar também aqui o disconnect da mesma forma que eu fiz antes para tirar né coloca aqui beleza tirar, né? Coloco aqui. Beleza. Agora, o que aconteceu?

**[08:05]** Eu tirei aqui essa rede bridge, né? E fiz isso aqui. Coloquei aqui e tirei, né? Aquele endpoint. E agora no caso aqui, o IP não vai ser 172.17 e por aí vai. Vai ter outro IP. A gente pode até ver aqui qual é o IP, olha lá, 172.18.03 no Ubuntu e o Nginx, vamos dar uma olhada aqui, a nível de curiosidade, aqui ó, o 18.02, de 0.02. E agora vamos ver se vai funcionar aqui o curl. Olha lá, funciona? Porque agora eu criei uma rede bridge e essa rede que eu crio ela tem resolução de nome. Maneiro, né? Agora quero falar com você um detalhe muito importante também quando a gente cria a nossa rede Docker.

**[09:09]** Se eu vir aqui em Docker, Network, Inspect, Aula, Underscore, Docker, aqui eu estou trabalhando com essa subnet. Eu defini aqui, ou melhor, a Docker definiu aqui por padrão a subnet 172.18.0.0 barra 16 aqui pra criar a minha subnet a default é 172.17 se eu criar mais uma vai ser 172.19 e por aí vai mas se eu tiver utilizando já esse CIDER block, esse range de IP pra uma subnet no meu ambiente de rede, eu vou ter problemas. Então, é importante você saber também como definir o CIDER Block da sua subnet quando você vai criar a rede docker.

**[09:59]** Porque nesse cenário, você consegue corrigir esse tipo de problema. Então, se você já estiver utilizando esse range de IP aqui na sua rede, você pode especificar uma subnet manualmente. Você pode definir, olha, eu quero trabalhar com essa subnet aqui, com esse CIDER block, com esse range de IP. Para fazer isso, eu vou alterar as opções no Docker Network Create. Então, se eu vir aqui em Docker Network Create, botar aqui um help no final, você vai ver as opções que você tem aqui para especificar essa rede e eu vou utilizar aqui duas que são muito importantes, que vai ser aqui a subnet onde eu coloco aqui ó é o cider block que eu vou utilizar para segmentar minha rede e também vou definir aqui o gateway onde eu coloco aqui qual vai ser o ip do gateway da minha da minha rede docker então vamos fazer isso mudar aqui vamos criar uma rede com uma outra subnet eu vou vir aqui ó docker network create certo e vou colocar aqui no caso na a subnet e aí eu 10, opa, vou botar igual, 10.0.0.0 barra 16, e eu vou especificar aqui também o meu gateway, certo?

**[11:33]** Que vai ser aqui 10.0.0.1, certo? E aí eu vou criar aqui uma outra rede docker, certo? Criei aqui docker network ls. Está aqui a minha outra rede docker. Vem aqui agora docker network inspect. Coloco aqui a minha outra rede. Está lá, 10.0.0 barra 16. E aqui o gateway, 10.0.0.1. É importante você entender o seguinte, uma rede docker não vai interferir na outra. Eu estou com isso isolado.

**[12:19]** Existe aqui o isolamento de processo com os containers e também de network. Então, se eu vir aqui com o docker container inspect e verificar por exemplo o nginx e tal ainda tá com range lá 172 18.0.2 isso aqui é uma outra rede eu tô vendo aqui ó e criando uma outra network que eu posso criar outros containers e por aí vai. Vou botar aqui. É outra rede Docker. É uma outra rede. Certo? E aí eu posso criar aqui. Vou até fazer isso. Vou fazer isso aqui. Vou criar um outro container com Ubuntu nessa rede.

**[13:04]** Vou vir aqui. fazer isso aqui vou criar um outro container com o Ubuntu nessa rede ver aqui ó docker container run menos it Ubuntu barra bin barra bash mas tem um detalhe se eu executar dessa forma eu vou ter que fazer lá o connect de novo com dockercker network e tal. Vamos fazer o seguinte. Vamos fazer aqui, ó, já a conexão direto. Passando aqui a network que eu quero adicionar esse cara. E aí eu boto, ó, outra rede docker. Dessa forma aqui. Executo. Tá lá, ó. Criei aqui meu container. Ele está aqui em modo interativo, se eu executar aqui docker container ls, tá lá, ó, meu container, se eu vir aqui docker container inspect, colocar aqui o id do meu container, eu tenho aqui o endereço IP e aqui eu tenho o gateway.

**[14:12]** Legal. E aí, vamos fazer um teste? Eu vou ver aqui, apt, update novamente, apt, install, true, vou botar aqui yes. apt install true botar aqui yes enquanto isso, enquanto ele está fazendo aqui a instalação eu vou criar aqui docker container run botar aqui menos d network outra Vou botar aqui, menos D, network, outra, rede, dock. E aqui eu vou fazer diferente, eu vou colocar lá o conversão temperatura. Agulhice Veronese, barra, conversão temperatura.

**[15:03]** Vou botar aqui V1. Certo? Dessa forma aqui, eu estou colocando um outro container na minha rede. Ele vai baixar aqui a imagem. Eu estou fazendo agora isso aqui. Eu estou criando aqui mais um container. Certo? Aqui e colocando na rede. Vou botar aqui. Vou botar aqui, vou botar aqui, só que agora o range aqui já não é o 7218, é o 10.0.0.0. E aí ele vai criar aqui os IPs. Então, eu tenho esses dois carinhas aqui, esse container NANDnext do Ubuntu e aula docker isolado, e eu tenho aqui o outro isolamento também. Eles não vão se comunicar entre si.

**[15:53]** Se eu vir aqui, ó, agora, docker-container-ls menos a, opa, deixa eu botar aqui, opa, menos a, tá aqui, ó, eu tenho tudo rodando, e se eu vir aqui agora, curl, hum, eu não botei o nome aqui no container, não botei aqui o nome, deixa eu pegar aqui o nome gerado pegar aqui e ver se ele vai aqui, clou http, dois pontos, barra barra, peguei aqui no caso a porta é 8080 executo não resolveu vamos fazer o seguinte matar aqui, eu tenho que especificar aqui o nome do container docker container rm-f, é bom pegar aqui, ó, esses detalhes.

**[16:53]** Vou pegar aqui, beleza, run network aqui, name, botar aqui conversão dessa forma beleza, certo? eu posso também fazer o seguinte vem aqui também, network inspect para a gente verificar isso aqui também é legal outra rede doc eu consigo verificar aqui quais os containers que estão na minha rede. Isso aqui é bem legal também. Eu consigo ver, eu tenho conversão e eu tenho aqui também esse meu container, que é no caso o Ubuntu. Aí me dá o endereço IP dos dois.

**[17:41]** Eu posso verificar na própria informação aqui no inspect da minha rede. Isso é bem bacana. Deixa eu limpar aqui agora. E agora vamos testar. Vamos ver aqui. http:// conversão 8080 executo Ah! Faz certo, dá certo, né? Faz certo, dá certo, né faz certo, dá certo no caso aqui eu tenho que botar o call ah lá agora sim faz certo, dá certo, né, agora novamente, eu vou deixar aqui isso tudo pra vocês verem aqui o erro e tal, o nome, tem que botar pra vocês aprenderem como é que funciona e quando dá erro que acontece mesmo, mas agora eu fiz corretamente coloquei aqui o nome, tá tudo na rede direitinho, a gente conseguiu aqui, ó, otimizar o CIDR Block, você pode até pensar também o seguinte, pô Fabrício, legal, você criou aí com linha de comando docker create network botou subnet gateway mas o que eu faço com a rede padrão na essa rede aqui na como é que eu faço pra mudar aqui o ip dessa rede aqui da rede bridge pra mudar rede Bridge, para você fazer essa configuração de subnet, gateway, para que o seu próprio Docker Dimon já faça essa configuração na rede default, é importante você alterar o arquivo etc.dockerdimon.json.

**[19:30]** etc docker dimon.json aqui no meu caso se eu verificar aqui eu estou utilizando a configuração padrão então provavelmente o meu arquivo ele tá vazio eu dou um ls aqui em barra etc barra docker eu não tenho aqui o meu dimon.json porque eu não tenho nenhuma configuração, não tenho nenhuma otimização. Mas eu vou fazer o seguinte, eu vou deixar ali embaixo na plataforma o link justamente onde ele mostra aqui essa configuração. Se você quiser mudar a configuração aqui da rede padrão bid, você vai criar esse dimonjson no diretório barra etc barra doc e vai fazer aqui as alterações novamente eu aqui não fiz nenhuma alteração não preciso é vão ser difícil vão ser difíceis casos onde você vai precisar fazer essa alteração, mas evite ao máximo fazer isso e só faça se realmente você estiver sabendo o que está fazendo.

**[20:30]** Porque senão você pode perder a conectividade de rede dos seus containers por conta dessa configuração. Mas eu vou deixar aí a documentação caso você precise.

---

← [Rede Bridge na prática](../m19-network/dp05-m19-a03-rede-bridge-na-pratica.md) · [Como funciona a rede bridge por dentro](../m19-network/dp05-m19-a05-como-funciona-a-rede-bridge-por-dentro.md) →
