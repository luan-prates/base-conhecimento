---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Network"
aula: 3
titulo: "Conectando no MongoDB através de nossa aplicação"
duracao: "11:21"
status: transcrita
conteudo_id: 14640
video_id: "29c01245-f935-4cfe-a040-e7b579d5df39"
temas: []
---

# Conectando no MongoDB através de nossa aplicação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Network](f402-m08-network.md)

← [Rede bridge na prática](../m08-network/f402-m08-a02-rede-bridge-na-pratica.md) · [Containers em múltiplas networks](../m08-network/f402-m08-a04-containers-em-multiplas-networks.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, foi demonstrada a comunicação entre dois containers utilizando o ping. Porém, na prática, uma aplicação se conecta a outra, envia requisições ou se conecta a um banco de dados que está em outro container. Nesse contexto, surgem dúvidas sobre como funciona esse tipo de conexão e qual host deve ser utilizado.

Para esclarecer essa questão, será criada uma aplicação simples usando Node.js. Primeiro, crie uma pasta chamada "mynode network". Em seguida, acesse essa pasta com o comando cd mynode network e inicialize o projeto com npm init, aceitando as configurações padrão. Após isso, instale o Mongoose com o comando npm install mongoose --save para utilizar a biblioteca que interage com o MongoDB.

Com o ambiente preparado, crie um arquivo chamado index.js. Neste arquivo, será criada uma constante chamada mongoose através do require('mongoose') e, em seguida, será feita a conexão utilizando mongoose.connect. Essa etapa é fundamental, pois é onde se define a string de conexão da aplicação. A string começa com mongodb://, e aqui geralmente ocorre confusão.

Ao usar localhost na string de conexão, se a aplicação estiver sendo executada diretamente no computador, ela buscará o MongoDB instalado na máquina host. Porém, se a aplicação estiver rodando em um container, ela tentará acessar um MongoDB instalado dentro do mesmo container, o que não é desejado, pois o MongoDB está rodando em um container separado.

Portanto, é importante observar o comando docker ps para identificar que o MongoDB está rodando em outro container, que o nome é, por exemplo, "DB". A rede Bridge permite a resolução de DNS, o que significa que, para que o container que roda o Node.js se conecte ao MongoDB, a string de conexão deve utilizar o nome do container ("DB") em vez de "localhost".

Estando tudo correto, vou inserir um “/teste” e, em seguida, outro “/teste”, e depois, creio que há um “user”, como é chamado? “Network, user new parser URL”. Aqui é onde se estabelece a conexão. Contudo, estou utilizando o connect, mas desejo visualizar o resultado dessa conexão; por isso, o que faço é simplesmente dar um enter, inserir um .then indicando que estou conectado e, caso haja um erro, utilizar um catch para reportá-lo. Isso é importante, pois ao iniciar esta aplicação Node.js, pretendo verificar no log do container uma mensagem informando que a conexão com o Mongo foi bem-sucedida. Se a conexão falhar, receberemos uma mensagem de erro.

Esta é a estratégia principal para demonstrar uma aplicação Node se conectando com o Mongo, cada uma em um container distinto, mas ambos na mesma rede. Para gerar esse formato de container, é necessário criar um Dockerfile. Como a maioria já está familiarizada com o Dockerfile, prosseguimos.

No Dockerfile, inserimos:
FROM node:LTS.
Utilizarei Alpine, pois obtemos a última versão LTS do Mongo. Em seguida, defino o workdir como /app e faço o copy do package.json, utilizando um asterisco para incluir também o package-lock (o traço lock).

Posteriormente, executamos o comando run npm install, lembrando que estamos copiando apenas o package.json e o package-lock para aproveitar a camada de cache, conforme mencionado anteriormente. Em seguida, realizo um copy . . para transferir o restante dos arquivos e, por fim, defino o CMD como node index.js. Se necessário, posso criar um arquivo .dockerignore para ignorar a pasta node_modules do computador, permitindo que o container crie sua própria node_modules, o que é útil para fins de prática.

Agora, é necessário construir a imagem para executá-la no container. Para isso, utilizamos o comando docker build -t e definimos o nome da aplicação, por exemplo, “mynode network” ou “My Node App Network”, deixando claro que estamos utilizando network conforme o exemplo. O ponto final indica que o Dockerfile está localizado na pasta atual.

Após o build, a aplicação é baixada e executada. Para iniciá-la, usamos o comando docker run com a opção -d para execução em modo detached, definindo um nome para a aplicação (por exemplo, app node, ou outro de sua escolha). O mais importante é que a rede (network) seja igual a “my network”, conforme criada anteriormente. Para confirmar, podemos usar o comando docker network ls e verificar se o nome da rede é “My Network”, garantindo que não haverá erros.

Então, eu vou colocar "My Network", onde ele está trabalhando com esse container, e agora vou inserir o nome do build, ou seja, da imagem que acabamos de criar, que foi a node app. Utilizando os comandos "docker images ls", "grep node" e "docker image ls", podemos ver que foi gerado o "docker node base" e o "my node app network". Em seguida, retorno ao terminal e insiro o nome da nossa imagem seguido de ":latest"—supondo que essa seja a tag gerada—e executo para rodar a aplicação.

Agora, se eu executar "docker ps", teremos informações interessantes. Por exemplo, foi iniciado o container "My Node App Network", que é a nossa aplicação, e o mais interessante é que essa aplicação (App Node) está em execução há 4 segundos. Ao rodar "docker ps" novamente, confirmamos que o container "My App Network Latest" ainda está ativo.

O ponto principal agora é verificar se a aplicação conseguiu se conectar, de fato, ao MongoDB. Para isso, podemos usar o comando "docker logs app node". Ao executar esse comando, a saída informa que o "use new URL parser" está depreciado, mas o aspecto fundamental é que consta "connected to Mongo". Isso significa que a aplicação em Node funcionou corretamente ao se conectar ao container do MongoDB. Vale destacar que a conexão ocorreu com sucesso porque utilizamos o host, que corresponde ao nome do container.

Em seguida, vou gerar um novo build da imagem. Utilizo "docker build" para reconstruir a imagem e, depois, verifico com "docker ps". Em seguida, mato o container atual com "docker rm -f" e executo um novo "docker run", nomeando o container simplesmente como "app". Com o container em execução, ao executar "docker logs app", a saída confirma "connected to mongo". Caso uma outra configuração tivesse sido utilizada, provavelmente haveria erro, já que a conexão se estabelece apenas quando o host corresponde ao nome do container.

Essa é uma das lições mais importantes para trabalharmos corretamente com containers. No próximo vídeo, abordaremos como um container pode participar de diversas redes. Vamos prosseguir.

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior eu mostrei aqui para vocês dois containers se comunicando e essa comunicação a gente fez através de um ping mas o grande ponto é que no dia a dia, na maioria das vezes a gente vai fazer uma aplicação se conectar com a outra uma mandar uma requisição para a outra ou uma aplicação se conectar em um banco de dados que também está em um outro container e nesse momento começam a surgir algumas dúvidas de como que funciona esse tipo de conexão, qual é o host que a gente acaba colocando. Então, por conta disso, nós vamos aqui criar uma aplicação rapidinha, usando o Node.js mesmo, apenas para ficar um pouco mais claro como que a gente pode fazer. Então é o seguinte, eu vou criar uma pastinha aqui, chamado mynode mynode network, ok? Aqui dentro desse cara, deixa eu sair aqui, pera um pouquinho, cd mynode network, aqui dentro desse cara eu vou dar um np-minit, vou dar mynode network, aqui dentro desse cara eu vou dar um npm init vou dar enter em tudo aqui legal, vou dar um npm install mongoose que eu acredito que é o mongoose, menos menos save aqui pra mim, pra ele instalar a lib que a gente vai trabalhar com o mongoDB, bacana? agora que eu fiz isso, eu vou criar um arquivo aqui chamado de pra mim, pra ele instalar a lib que a gente vai trabalhar com o MongoDB.

**[01:25]** Bacana? Agora que eu fiz isso, eu vou criar um arquivo aqui chamado de index.js e esse meu arquivo aqui, galera, ele assim, vai ser a coisa mais simples que você já viu feita em JavaScript, tá? Basicamente a gente vai criar aqui uma constante chamado mongoose, que é require mongoose, não quero express, e eu só vou fazer a minha conexão aqui, então eu vou dar um mongoose.connect e agora que eu quero que você entenda, tá? Essa é a parte principal e é a grande lição, entre aspas, que você vai ter nessa aula que, o que que acontece? Aqui tá a string de conexão da nossa aplicação. Legal? Então é mongodb, dois pontos, barra, barra. E é aqui que todo mundo se confunde e é por isso que eu estou tentando deixar isso bem claro.

**[02:16]** Quando eu coloco aqui no localhost, se eu estiver executando do meu computador, ele vai buscar o node, quer dizer, vai buscar o mongo do meu computador, ele vai buscar o Node, quer dizer, vai buscar o Mongo do meu computador host. Ok? Da minha máquina aqui do Mac. Se eu rodar isso dentro do meu container, ele vai buscar o Mongo instalado no container que eu estou rodando, que nesse caso é o container onde eu vou ter a minha aplicação do Node.js, que é algo que nós não queremos, porque a gente não vai ter um Mongo instalado dentro desse container. A gente tem um Mongo rodando aonde? Num container separado, ok? Então, esse aí é o ponto importante. Olha só, docker ps, você vai ver que a gente tem um Mongo aqui rodando, né?

**[03:03]** E se você olhar o nome desse cara aqui, né? Ele é o nosso DB. Lembra que eu falei, inclusive, que a rede Bridge, ele consegue fazer resolução de DNS? Então, o que acontece? Se eu quero que o meu container que roda Node fale com o Mongo, na minha string de conexão, eu vou colocar o nome do container. Então, nesse caso, eu vou colocar o nome do container então nesse caso eu vou colocar aqui DB, então pra algumas pessoas isso não é tão intuitivo mas é importante você se ligar você sempre vai colocar o nome do container que você quer se conectar, se você tá rodando localhost ele vai buscar dentro do próprio container, perfeito? então isso aqui estando certo eu vou colocar aqui um barra teste mesmo, e depois eu vou colocar aqui um barra teste mesmo, e depois eu acho que tem um user, como que chama? Network, use new parser URL.

**[04:00]** Então, é aqui que a gente faz a conexão. Porém, eu estou dando um connect, mas eu quero ver o resultado dessa conexão, então o que eu vou fazer aqui, eu simplesmente vou dar um enter, vou dar um .den e falando que eu estou conectado caso tenha um erro, eu vou dar um catch falando que eu tive um erro por que isso pra mim é importante nesse momento porque quando eu subir essa minha aplicação Node.js, eu vou querer ver no meu log do meu container, e você vai aprender a ver logs no container agora, falando que a gente se conectou com o Mongo. Se a gente não conseguir se conectar, a gente vai receber esse erro. Então, essa que é a grande sacada aqui pra mostrar uma aplicação Node se conectando com o Mongo, cada um num container diferente, mas ambos na mesma rede. Pra que eu gere isso no formato de container, adivinha o que eu preciso?

**[04:48]** Preciso criar um Dockerfile. Mas agora, tá todo mundo ninja já no Dockerfile, né? Então, vamos colocar aqui, ó. From node dois pontos. Eu vou colocar LTS. Eu acho que deve funcionar. Alpine, porque pega a última versão LTS eu acho que deve funcionar, Alpine porque pega a última versão LTS do Mongo, vou colocar aqui workdir barra app vou fazer aquele copy maroto aqui pra gente ter um package.json mas eu vou colocar um asterisco pra ele pegar o package.lock também o traço lock, vou rodar agora o run npm install lembrando que eu só tô copiando esse antes pra aproveitar Vou rodar agora o run npm install, né? Lembrando que eu só estou copiando esse antes para aproveitar a camada de cache, a gente já falou sobre isso. Vou dar um copy ponto ponto aqui para mim e depois eu vou colocar um cmd node index ponto js.

**[05:39]** Legal? Também, se eu quiser aqui nesse momento, eu posso criar um um ponto docker ignore e nesse cara eu posso ignorar a node modules do meu computador pra ele criar a própria node modules dentro do container, tá? Mas somente pra a gente praticar um pouquinho mais. Então pra isso agora a gente tem que fazer o build dessa imagem pra gente poder rodar ela no nosso container, né? Então vamos fazer isso. Então, pra isso, agora, a gente tem que fazer o build dessa imagem pra gente poder rodar ela no nosso container, né? Então, vamos fazer isso. Então, é docker build-t né? E agora, eu vou colocar aqui como que eu vou chamar essa minha aplicação aqui na hora que eu rodar o build? Eu vou colocar de mynode network mynode Eu vou colocar de My Node Network.

**[06:29]** My Node App Network. Onde que eu estou dando o exemplo aqui de network. E vou dar um ponto no final para ele... Para falar que o Dockerfile está dentro dessa pasta. Então vamos fazer isso. Então ele está baixando aqui e rodou a minha aplicação então se eu for olhar agora, aqui e dar um docker run aqui pra mim o que eu preciso fazer? eu preciso dar um docker run menos d, pra rodar detached menos name, e agora eu tenho que dar um nome da minha aplicação eu vou chamar app node poderia ser qualquer nome agora eu tenho que dar um nome da minha aplicação eu vou chamar app node tá? poderia ser qualquer nome que eu pudesse dar o mais importante aqui é o network ser igual a my network, né?

**[07:16]** foi isso que a gente criou, eu acho que é my network que a gente acabou criando o nome da nossa rede deixa eu só confirmar aqui, galera docker network O nome da nossa rede. Deixa eu só confirmar aqui, galera. Docker Network LS My Network mesmo. Era só pra garantir que a gente não ia fazer besteira. Então eu vou colocar My Network, onde ele tá trabalhando com esse cara, e agora eu vou colocar o nome da nossa... do nosso... do build, né? da nossa imagem que a gente acabou de criar, que foi a node app, meu Deus, eu tô ruim de memória hein, galera? docker images ls grep node docker image ls aqui, ó, ele gerou docker node base aqui, ó my node app network aqui que ele acabou de criar então, beleza vamos voltar aqui nesse cara e vou colocar o nome da nossa imagem aqui para a gente, dois pontos latest, que eu acho que ele gerou, e vamos botar esse cara para rodar.

**[08:32]** Então, agora, se eu der um docker ps, a gente vai ter algumas coisas interessantes aqui para a gente, tá? Um, rodou o My Node App Network, né? Que é a nossa aplicação, e o mais interessante é que essa minha aplicação App Node, deixa eu diminuir o zoom aqui para você ver um pouco melhor, ela está aqui, up for 4 segundos. Deixa eu agora rodar de novo o Docker PS, ela está de pé ainda, e eu tenho aqui, My App Network Latest, dessa nossa aplicação. O grande ponto agora, é que eu quero saber, será que ela conseguiu realmente se conectar, né, ao meu Node.js, ou alguma coisa, ao meu MongoDB?

**[09:19]** Então, nesse caso, o que eu posso fazer? Eu posso dar um Docker Logs App Node. E quando eu fizer isso, o que eu posso fazer? Eu posso dar um docker logs app node. E quando eu fizer isso, o que vai acontecer? Ah, ele falou que o use new URL parser está deprecado na versão do docker, do coisa, então não preciso colocar. Mas o mais importante aqui, ó, é connected to Mongo. Então, o que eu estou dizendo aqui nesse momento é que a aplicação em node que a gente fez, ela funcionou conseguindo se conectar ao container do MongoDB. Então, esse aí eu acho que é a grande sacada. Ele está falando que a gente não precisa mais colocar o URL parser e eu vou deixar esse cara em branco. Connected to MongoDB. Vou gerar um build novamente aqui, tá?

**[10:13]** Docker build. Vou gerar o build da nossa imagem novamente. Docker PS. Vou matar esse meu container aqui. Docker rm-f. Vou container aqui docker rm-f vou dar um docker run novamente eu vou chamar o nome desse container agora só de app aqui pra gente, tá? vamos botar esse cara pra rodar, e agora esse cara rodando, eu vou dar um docker logs app aqui pra mim e a gente vai ter então o connected to mongo se eu tivesse colocado uma outra uma outra chamada aqui né a gente ia ter provavelmente esse erro, porque ele só conseguiu se conectar com mongo porque a gente usou esse host que é o nome ali do nosso container. Então, isso aí eu acho que é uma das coisas mais importantes pra gente conseguir trabalhar. Legal?

**[11:11]** Agora, no próximo vídeo, a gente vai falar sobre um container poder participar de diversas redes, inclusive, tá? Então, vamos nessa.

---

← [Rede bridge na prática](../m08-network/f402-m08-a02-rede-bridge-na-pratica.md) · [Containers em múltiplas networks](../m08-network/f402-m08-a04-containers-em-multiplas-networks.md) →
