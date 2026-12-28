---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 8
titulo: "Networks"
duracao: "05:29"
status: transcrita
conteudo_id: 14651
video_id: "f50ee5d4-07be-4f02-830f-9314df5ed192"
temas: []
---

# Networks

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Variavies de ambiente e env_file](../m09-compose/f402-m09-a07-variavies-de-ambiente-e-env-file.md) · [Extras Hosts](../m09-compose/f402-m09-a09-extras-hosts.md) →

## Transcrição revisada pela plataforma

O Docker Compose oferece diversas opções que facilitam nossa vida e, na maioria das vezes, são simples de usar. Quando falamos sobre redes, banco de dados e a limitação de acesso entre elas, podemos aplicar isso aqui. Por padrão, ao subir o Docker Compose, ele cria uma rede (bridge) para todos os serviços em execução, mas às vezes é necessário definir quais serviços podem se comunicar.

Por exemplo, na configuração com back-end, banco de dados e afins, é possível definir as networks diretamente abaixo dos volumes. Suponha que crie uma network chamada DBNet; posso inclusive escolher o driver que ela usará. Há várias opções, como o driver com host ou o padrão bridge, que não precisa ser declarado explicitamente.

Em seguida, posso criar outra rede chamada back-end e uma chamada front-end, totalizando três redes definidas que o Docker Compose criará automaticamente. Assim, coloco o Mongo na network DBNet, integrando-o nessa rede; o Nginx, que atua na frente, fica na rede front-end; e o Node App, na rede back-end.

O que ocorre é que cada container fica em uma rede separada. Assim, ao subir esses containers, o Node App, por exemplo, não conseguirá se comunicar com o MongoDB, resultando em erro. Ao conferir os logs, percebe-se que o Node App não retorna nada, provavelmente devido a um timeout, pois a comunicação com o Mongo não ocorre e o container acaba parando. Tanto que se eu der um “sh” o meu Node App não está rodando.

Isso acontece porque o Node App tenta se conectar ao Mongo, não consegue e, por isso, o processo cai. A solução é simples: basta adicionar o Node App à rede DBNet para que ele participe da mesma rede que o Mongo. Após subir novamente os containers, os logs confirmam que a conexão com o Mongo ocorre corretamente.

A partir de agora, percebe-se que é possível declarar volumes, declarar networks, trabalhar com variáveis de ambiente, trabalhar com arquivos de variáveis de ambiente, escolher a imagem e realizar healthcheck dessas imagens. Entretanto, há muitas outras opções disponíveis no Docker Compose, e continuaremos explorando algumas delas.

O Docker Compose oferece inúmeras funcionalidades; pretendo apresentar as mais utilizadas, bem como algumas menos conhecidas, sem listar todas as opções disponíveis, pois muitas são específicas, como configurações de subnet, entre outras. É importante lembrar que os comandos executados manualmente no Docker podem ser expressos por meio do Docker Compose. Assim, se algo é possível no cliente, provavelmente também será possível no Docker Compose.

## Transcrição

**[00:00]** Pessoal, o Docker Compose já dá para perceber que ele tem muita opção, né? E muitas dessas opções, no final das contas, elas acabam facilitando muito a nossa vida e, na maioria das vezes, elas são bem fáceis de serem utilizadas, né? Então, nesse caso aqui, lembra que a gente estava falando de redes, banco de dados, uma rede não poder acessar outra e coisas do tipo, aqui a gente pode fazer exatamente a mesma coisa. Por padrão, quando a gente sobe esse Docker Compose, ele cria uma rede, uma bridge para todos os serviços que estão acontecendo aqui. O ponto é que, muitas vezes, você quer também fazer a limitação desses serviços dizendo qual pode acessar qual. Então, nesse caso, lembra que a gente criou aquela história de back-end, banco de dados e coisas desse tipo? Então, eu posso fazer isso aqui também no meu querido Docker Compose.

**[01:00]** Olha só que interessante. Eu posso chegar aqui embaixo dos volumes, normalmente, tá? E aqui embaixo dos volumes, normalmente, tá? E aqui embaixo dos volumes eu posso setar minhas networks. E aqui vamos imaginar aqui que eu vou colocar assim, ó, uma network chamada aqui DB, net, legal? E aqui eu posso inclusive escolher o driver que ela tem aqui também, tá? Então a gente tem diversas opções, mas a gente sabe que a gente tem aquela história do driver com host, ou non, né? Ou também o padrão que é bridge. Já que o bridge é o padrão, eu não preciso colocar aqui dessa forma. Legal? Depois disso, eu posso criar uma outra rede aqui chamado de back-end, por exemplo. E eu posso criar uma outra rede aqui chamada de back-end, por exemplo, né? E eu posso criar uma outra rede aqui, chamada de front-end. Então, nesse caso aqui, eu tenho três redes que eu vou criar aqui, que eu já estou definindo e que o Docker Compose, ele vai criar automaticamente pra mim. Nesse caso aqui, ó, no caso do Mongo, eu vou colocar ele na rede de networks de DBNet, ou seja, o Mongo aqui já está fazendo parte dessa minha rede.

**[02:06]** O meu Nginx, porque ele fica na frente, no front, eu vou colocar ele como front-end. E o meu Node aqui, eu vou colocar esse cara como back-end só. Beleza? Então, o que acontece? Cada um desses containers estão em redes separadas. O que significa aqui nesse caso agora? Se eu subir, deixa eu sair desse cara aqui, se eu subir esses meus containers, docker, composa, app-d, em tese agora, o meu NGINX, o meu NGINX não, o meu Node App não vai mais conseguir falar com o meu MongoDB e a gente vai ter um erro né, por quê? Porque simplesmente esses caras não conseguem trabalhar um não vai conseguir enxergar o outro aqui e pra gente, a gente consegue ter esse tipo de coisa vamos ver aqui ó, Docker Compose Logs e depois desse logs eu vou digitar Node App aqui pra mim.

**[03:09]** Ainda, ó, ele não tá trazendo nada. Provavelmente o meu Node deve estar dando algum timeout, esperando alguma coisa acontecer. Mas se você perceber, a gente não tá tendo a comunicação com o nosso querido Mongo, né? Tanto que, se eu der um SH aqui, o meu Node App não está mais rodando. Olha só que interessante. Agora, por que esse meu Node App não está mais rodando? Porque provavelmente ele tentou fazer a conexão com o Mongo, não conseguiu, o processo caiu. É basicamente isso que acontece. Agora vamos fazer algo diferente. Eu vou chegar aqui no meu Node App e vou adicioná-lo agora aqui na minha rede DB Net.

**[03:57]** Para que ele também participe da mesma rede que o meu MongoDB está colocando. Então vamos subir agora novamente esse cara. Ele vai recriar meu Node App. E agora, vamos dar os logs aqui no meu Node App aqui. Agora, a gente já consegue ver que ele conseguiu se conectar com o Mongo. Então, a partir de agora, galera, dá para perceber que eu consigo declarar volumes, declarar networks, eu consigo trabalhar com variáveis de ambiente, eu consigo trabalhar com arquivos variáveis de ambiente, eu consigo escolher a imagem, eu consigo trabalhar com variáveis de ambiente, eu consigo trabalhar com arquivos de variáveis de ambiente, eu consigo escolher a imagem, eu consigo fazer health check dessas imagens. Mas acredite, tem muito mais opção que você pode trabalhar aí no Docker Compose, a gente vai continuar vendo algumas delas. Obviamente, tá? O Docker Compose, ele tem muita coisa, essa ferramenta, o Compose. Então, eu quero trazer as mais usadas, vou trazer algumas que poucas pessoas conhecem e por isso que não usam, e eu não vou trazer, obviamente, todas as opções que o Docker Compose tem, porque realmente são opções muito específicas de subnet, de coisas desse tipo, tá? Agora, é importante você sempre saber, toda vez que você lembrar daqueles comandos que a gente fez manualmente no Docker, de alguma forma, saiba que aqueles comandos, eles podem ser expressados, expressos, né?

**[05:18]** Através do nosso Docker Compose. Então, se você consegue fazer alguma coisa no client, provavelmente você vai conseguir fazer a mesma coisa ali no Docker Compose. Então, vamos nessa.

---

← [Variavies de ambiente e env_file](../m09-compose/f402-m09-a07-variavies-de-ambiente-e-env-file.md) · [Extras Hosts](../m09-compose/f402-m09-a09-extras-hosts.md) →
