---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Imagens personalizadas com Dockerfile"
aula: 2
titulo: "Criando uma aplicação e imagem personalizada"
duracao: "12:16"
status: transcrita
conteudo_id: 14619
video_id: "c0660407-3850-4b2c-9c2a-cddf20d039d8"
temas: []
---

# Criando uma aplicação e imagem personalizada

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Imagens personalizadas com Dockerfile](f402-m06-imagens-personalizadas-com-dockerfile.md)

← [Imagens customizadas](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a01-imagens-customizadas.md) · [ARG vs ENV](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a03-arg-vs-env.md) →

## Transcrição revisada pela plataforma

Temos bastante comando e opção quando precisamos criar uma imagem customizada. Nesse nosso caso, para manter uma linha de raciocínio, eu vou criar um programa simples utilizando Node.js com JavaScript, principalmente porque, quando falamos de JavaScript, existe uma pasta que todo mundo adora, chamada Node Modules. Dependendo de como você trabalha com JavaScript, essa mesma pasta pode, em determinadas circunstâncias, causar uma catástrofe de performance dentro do container, quando se faz o build das imagens. Eu vou começar por ali, e aprofundaremos um pouco mais nesses aspectos.

Primeira coisa, npm init para criar o arquivo do package.json. Também vou instalar o express. Nesse momento, já temos a nossa querida pasta famosa Node Modules.

Agora que temos isso, o sistema indica que há um index.js como entry point, então eu vou criar um index.js. Nele, vamos fazer: const express = require("express"); app = express(); em relação à porta, farei diferente: definirei const port com base na variável de ambiente (process.env.port), deixando por padrão o valor 3000. Também definirei const message como process.env.message, "hello world". Em seguida, criarei um endpoint GET para retornar a nossa mensagem e subir o servidor web.

Com isso, a aplicação com Node.js está funcionando, com um exemplo básico. Ao executar "node index.js", deve haver uma aplicação Node rodando na mesma porta. Por exemplo, ao executar curl localhost:3000, o retorno deverá ser "hello world", indicando que a aplicação está funcionando.

Agora, vamos imaginar que queremos trabalhar com o Node dentro de um container. Antes de integrar o Node ao container, pensemos em como fazer a aplicação Node.js rodar dentro de um container com uma imagem que vou criar. Esse é o grande ponto. Por conta disso, o que faremos é criar um arquivo chamado Dockerfile. O Dockerfile é uma receita que ajudará a customizar, ponto a ponto, a imagem desejada de forma eficiente. Cada uma dessas linhas e comandos acaba se tornando um layer para a imagem, e qualquer outra imagem que utilize um layer semelhante poderá reaproveitá-lo, graças ao overlay file system.

A primeira coisa a entender é que, sempre que for criada uma imagem, ela precisa se basear em uma imagem que já existe. Nesse caso, para trabalhar de forma tranquila, utilizarei uma imagem padrão do Node, a "node:latest". Mesmo sendo uma forma não recomendada, usaremos essa abordagem pois é adotada para obter a última versão do Node, etc. Ao utilizar essa imagem padrão, perceberá que, ao fazer o build, o tamanho da imagem será bem grande, pois não se trata de uma imagem otimizada para produção. Ela provavelmente possui o Node instalado e diversos recursos, o que possibilita trabalhar dentro do container, caso necessário.

Agora, eu vou fazer o seguinte: vou inserir o comando WORKDIR /app. Isso significa que, ao criar o build dessa imagem, dentro do container, quando este for criado, a pasta principal – onde se loga e entra no container – será /app. Basicamente, é aqui que se trabalhará com os arquivos.

Em seguida, podemos copiar todos os arquivos para dentro do container. Para isso, utilizo o comando COPY . ., que significa copiar tudo que há aqui para dentro da pasta /app. Com isso, o container conterá todos os arquivos necessários.

Observa-se que o exemplo foi elaborado de forma simplificada e será incrementado para demonstrar os comandos a serem utilizados e a gama de recursos disponíveis no dia a dia em um Dockerfile. Mesmo para quem já trabalha com Docker, pode haver opções que ainda não foram exploradas.

Posteriormente, pode-se definir o comando para rodar a aplicação. Para isso, utiliza-se o comando CMD, especificando node index.js. Com isso, temos o primeiro Dockerfile com a aplicação configurada.

Agora, como fazer essa imagem funcionar? Para isso, é necessário fazer o build da imagem. Utiliza-se o comando docker build com a opção -t, que permite definir o nome e a tag da imagem. Por exemplo, se desejar subir essa imagem para o Docker Hub, pode-se incluir o namespace (por exemplo, Wesley Williams), definir o nome da imagem como docker-node-example e atribuir a tag latest.

Além disso, é preciso informar onde o Dockerfile se encontra. Caso o Dockerfile esteja na mesma pasta, utiliza-se o ponto (.) para indicar o diretório atual. Se estivesse em uma pasta denominada Docker, essa pasta seria indicada.

Em uma tentativa inicial, ocorreu um problema: o Dockerfile não foi encontrado na pasta correta. Ao verificar, constatei que o Dockerfile havia sido criado fora da pasta atual. Após o ajuste, a aplicação foi executada novamente e o build da imagem ocorreu corretamente. Note que cada etapa representa um layer sendo baixado da imagem pai (base), que, neste caso, é a node:latest.

Ele está baixando essa imagem e, depois que baixa, fará o build dessa imagem baseado em cada layer que foi definido aqui. É basicamente isso que acontecerá. Na primeira vez, esse build demora um pouco porque não tínhamos a imagem Node latest na máquina. Agora que ela foi baixada, o processo começará.

Passando passo a passo: extraiu a imagem principal, que era esse componente. Em seguida, na parte 2, configurou-se o WORKDIR /app. Na parte 3, copiou-se tudo que há aqui dentro. Agora, ele exportará esses layers para gerar a imagem.

Não é porque a imagem foi gerada no computador que ela estará automaticamente no Docker Hub. Essa imagem está no computador. Ao executar o comando "docker images", é possível verificar que a imagem recém-criada possui a tag latest, um image ID, 46 segundos e um tamanho de 1.61 giga, motivo pelo qual, na primeira vez, demorou para ser baixada.

Agora, pode-se fazer um teste básico: rodar essa imagem no computador. Fechando o programa que estava na porta 3000, e conhecendo o nome da imagem, executa-se "docker run" com a opção "-p" para definir a porta. A porta 3000 da máquina fará o bind com a porta 3000 do container. Após informar o nome da imagem e a tag, ao executar o comando, o servidor estará rodando na porta 3000.

Ao executar "curl localhost 3000", o retorno é "hello world". Dessa forma, a primeira imagem está funcionando no computador de forma totalmente personalizada, pois contém Node, a aplicação foi incorporada e foi definido um comando inicial para a inicialização. No próximo vídeo, serão exploradas mais nuances e possibilidades.

##

## Transcrição

**[00:00]** Bom, pessoal, a gente tem bastante comando, bastante opção quando a gente precisa criar uma imagem customizada, tá? Então, nesse nosso caso aqui, para a gente conseguir ter uma linha de raciocínio, eu vou criar um programa simples utilizando Node.js, com JavaScript, principalmente porque quando a gente está falando com JavaScript, a gente tem uma pastinha que todo mundo adora, chamada Node Modules. E dependendo de como você trabal falando com JavaScript, a gente tem uma pastinha que todo mundo adora, chamada Node Modules, e dependendo de como você trabalha com ela, pode ser uma catástrofe de performance dentro do container, quando você tá fazendo o build das imagens, tá? Então eu vou começar por ali, e daí a gente vai aprofundando um pouco mais nesses aspectos, tá? Então vamos lá, primeira coisa, né?

**[00:51]** npm init para criar o meu arquivo aqui, né? Do package.json. Também vou instalar aqui o express, tá? Aqui para a gente. E nesse momento a gente já tem a nossa querida pasta famosa NodeModules. Legal? Agora que nós temos isso aqui, ele está falando que eu tenho um index.js como entry point, então eu vou criar aqui um index.js, nesse index.js, vamos fazer rápido aqui, const express, require express, app express, port, eu vou fazer um pouco diferente tá eu vou colocar const port eu vou deixar essa porta ser baseado em variável de ambiente você vai entender o porquê que eu vou colocar aqui tá então vai ser process ponto env ponto port e eu vou deixar por padrão a 3000 aqui para a gente. Também eu vou colocar const message igual a process.env message hello world aqui também.

**[01:52]** E agora para finalizar um get para a gente retornar a nossa mensagem e subir o nosso servidor web aqui para a gente. Então com isso eu tenho a minha aplicação com Node.js funcionando, né, rapidinho criar somente um exemplo básico, Node index.js o que que eu tô fazendo? Ah eu devo ter uma aplicação com Node rodando já aqui nessa mesma porta, então deve tá acontecendo isso, então vamos lá vamos rodar o Node rodando já aqui nessa mesma porta? Então deve estar acontecendo isso. Então vamos lá. Vamos rodar. Beleza, rodando na porta 3000. Vou dar um curl localhost 2.3000. E vamos ver se ele retorna... Opa. É curl, né?

**[02:38]** Não é curls. Aqui, hello world. Então está funcionando a nossa aplicação com o Node. Agora, vamos imaginar que a gente queira trabalhar com o Node dentro de um container, tá? Então, eu acho que é aí que a coisa começa a mudar um pouco, tá? Por quê? Antes de eu trabalhar com o Node dentro do container, vamos imaginar como que eu consigo fazer a minha aplicação Node.js rodar dentro de um container com uma imagem que eu vou criar. Então, acho que esse aí é o grande ponto. Por conta disso, o que a gente vai fazer? A gente vai criar um camarada chamado de Dockerfile. O Dockerfile é uma receita de bolo que vai nos ajudar a fazer o que no final das contas?

**[03:36]** A trabalhar da forma mais eficiente para customizar ponto a ponto da imagem que a gente quer. E você vai perceber que cada uma dessas linhas, cada um desses comandos, no final das contas vai virando um layer pra aquela imagem e qualquer outra imagem que utilize uma layer parecida, você reaproveita por isso que a gente tem esse overlay file system tá? Então a primeira coisa que a gente precisa entender aqui é o seguinte sempre quando eu vou criar uma imagem eu tenho que me basear numa imagem que já existe, tá? Nesse nosso caso, eu quero trabalhar de uma forma tranquila aqui, então eu vou trabalhar com uma imagem padrão do Node, tá? Então vai ser Node 2. Latest. Eu vou colocar aqui da forma como eu não recomendo, somente pra gente pegar a última versão aqui do Node, etc. Aí, o que vai acontecer? Primeira coisa agora que eu tô dizendo é, eu vou utilizar essa imagem por padrão aqui do Node. Você vai perceber que quando a gente fizer o build, inclusive, dessa imagem, o tamanho desse cara vai ser bem grande, porque não é uma imagem otimizada, inclusive, pra produção. Ela é uma imagem que provavelmente tem Node instalado, tem diversos recursos ali dentro, pra eu conseguir trabalhar ali dentro desse container, caso eu precise, tá?

**[04:47]** Agora, o que acontece? Eu vou fazer o seguinte, eu vou colocar aqui um camarada chamado de workdir barra app. O que significa? Significa que quando eu for criar o build dessa imagem, tá? Dentro ali do container, quando ele for criado, imagem tá dentro ali do container quando ele for criado a pasta principal né onde a gente loga e já entra ali no container vai ser essa pasta barra app tá então basicamente é aqui que a gente vai trabalhar com os nossos arquivos legal segundo ponto que a gente pode fazer aqui tá é o seguinte nós podemos nesse momento a copiar tudo que tem né na nossa no nosso com na nos nossos arquivos dentro do nosso container então pra isso que eu posso fazer eu posso dar um copy, ponto, ponto. O que significa? Copie tudo que tem aqui para dentro dessa pasta app.

**[05:50]** E daí, com isso, eu vou ter o meu container rodando. O meu container rodando, não. Todos os arquivos que eu preciso dentro desse meu container. Você vai perceber que eu estou fazendo de uma forma bem simplificada e a gente vai incrementando esse exemplo para que você entenda aonde eu quero chegar, os comandos que a gente vai utilizar e você vai entender ali a gama de recursos que a gente pode trabalhar no dia a dia dentro de um Dockerfile e que realmente às vezes talvez você até já trabalhe com Docker e acabe achando que nem conheça todas essas opções que a gente vai falar hoje, tá? Agora, tem uma coisa interessante aqui, é, por exemplo, eu posso, depois disso, falar que eu quero rodar minha aplicação.

**[06:38]** Então eu vou dar um cmd, tá? Vou colocar aqui node index.js. Ok? Então, com isso aqui, eu tenho o meu primeiro Dockerfile vou colocar aqui node index.js, ok? Então, com isso aqui, eu tenho o meu primeiro Dockerfile com a minha aplicação e eu estou feliz da vida, ok? Agora, como que eu faço para essa imagem aqui funcionar? Como que eu consigo trabalhar com esse cara? Basicamente, a gente vai fazer o build dessa imagem, ou seja, a gente vai gerar, ok, o build dessa imagem. Como que eu vou fazer? Eu vou dar um comando chamado docker build, ou seja, para buildar a imagem, vou colocar "-t", tá? Para escolher a tag da imagem também, eu posso utilizar dessa forma, né?

**[07:24]** E no "-t", eu vou falar qual o nome da imagem e a tag da imagem também, eu posso utilizar dessa forma, e no "-t", eu vou falar qual o nome da imagem e a tag. Por exemplo, como eu posso querer subir essa imagem lá no Docker Hub, por exemplo, eu vou passar no nome da imagem também o meu namespace, por exemplo, Wesley Williams. E daí eu posso colocar o nome da minha imagem, por exemplo, como docker-node-example. E aí eu posso também botar uma tag, caso eu queira, chamado latest aqui. Fora isso, eu tenho que informar aqui para a minha aplicação o seguinte, aonde está localizado o Dockerfile? Então, acho que essa que é a grande questão. O Dockerfile, ele se encontra na mesma pasta que eu estou aqui.

**[08:13]** Então, ele se encontra em ponto, ok? Se ele estivesse dentro de uma pasta chamada Docker, eu ia colocar essa pasta Docker aqui. Como o Dockerfile está na mesma pasta que eu estou, eu coloco o ponto falando, docker file está na mesma pasta que eu estou, eu coloco o ponto falando docker file está nessa mesma pasta. Então, vou dar um enter agora aqui e a gente vai fazer o build dessa nossa imagem aqui pra gente. Ele não conseguiu encontrar o meu docker file. Deixa eu olhar aqui. Transferring docker file. Deixa eu só dar uma olhada. Ele não achou o meu Dockerfile dentro dessa pasta? E na realidade não está nessa pasta, eu criei o meu Dockerfile fora da minha pasta aqui. Só para ver se vocês estavam espertos, galera.

**[08:59]** Vamos lá rodar de novo a nossa aplicação. Agora tem que ir. Vamos lá. Perfeito, está fazendo o build aqui da nossa imagem. Perceba que cada pedaço aqui é um layer que ele está baixando da imagem pie. Qual que é a nossa imagem pie? A nossa imagem node latest, aqui nesse nosso caso. Então ele está baixando essa imagem e depois que ele baixa, ele vai fazer o build dessa imagem baseado em cada layer que a gente passou aqui tá então é basicamente isso que vai acontecer a primeira vez de fazer esse build ele demora um pouco porque a gente não tinha a imagem Node latest na minha máquina tá agora que ele baixou todo, ele vai começar, olha só.

**[09:46]** Vamos passar passo a passo aqui, ó. Vamos lá. Extraiu a imagem principal, que era esse cara aqui. Depois, parte 2, o Workgear é app, então foi pra esse cara. Parte 3, copiar tudo que tem aqui dentro, tá? E agora agora ele vai exportar esses layers, né? Pra gerar a minha imagem aqui pra mim. Não é porque eu gerei essa imagem no meu computador que necessariamente essa imagem tá no Docker Hub. Não tem absolutamente nada a ver, tá? Essa imagem, ela está no meu computador. Então eu vou colocar Docker Images, por exemplo, e você vai ver agora aqui que eu tenho essa imagem que a gente acabou de criar, com a tag latest, o image ID aqui, 46 segundos, e olha só o tamanho dessa imagem. Ela tem 1.61 giga, por isso na primeira vez ela demorou pra gente baixar.

**[10:46]** E agora, eu posso fazer um teste bem básico, né? Eu posso querer rodar essa imagem aqui no meu computador. Deixa eu fechar aqui o meu programa que estava na porta 3000 e agora eu sei o nome da minha imagem, tá? É essa imagem aqui. Então eu vou dar um docker run, vou colocar "-p", pra eu ter a minha imagem, tá? É essa imagem aqui. Então, eu vou dar um docker run, vou colocar "-p", para eu ter a minha porta, eu vou falar porta 3000, na porta 3000, ou seja, a porta 3000 da minha máquina vai fazer o bind na porta 3000 do meu container. Vou passar o nome da imagem, tá? E também vou passar a tag que eu vou trabalhar. Vou dar um enter agora aqui, e pronto, o servidor está rodando na porta 3000. Vamos rodar um curl aqui. Curl, localhost, 3000, hello world.

**[11:35]** Então, galera, perceba, nós já temos agora a nossa primeira imagem funcionando dentro da nossa máquina de forma totalmente personalizada. Porque nós temos um Node, colocamos a nossa aplicação aqui dentro, né? Colocamos um comando inicial pra inicialização. Foi bonito essa, né? Comando inicial pra inicialização. E agora, a nossa aplicação funciona trabalhando ali como qualquer outra imagem que a gente utilizou agora há pouco. Legal? Próximo vídeo a gente vai começar a entender mais nuances e coisas que a gente pode fazer aqui. Fechou? Então vamos nessa.

---

← [Imagens customizadas](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a01-imagens-customizadas.md) · [ARG vs ENV](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a03-arg-vs-env.md) →
