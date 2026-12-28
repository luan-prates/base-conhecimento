---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 6
titulo: "Trabalhando com volumes"
duracao: "08:07"
status: transcrita
conteudo_id: 14649
video_id: "cd6f7de4-8b5c-40e1-82e3-bef4327efe76"
temas: []
---

# Trabalhando com volumes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Trabalhando com healthcheck](../m09-compose/f402-m09-a05-trabalhando-com-healthcheck.md) · [Variavies de ambiente e env_file](../m09-compose/f402-m09-a07-variavies-de-ambiente-e-env-file.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, a gente conseguiu trabalhar com esse HealthCheck utilizando essa dependência do Mongo. Eu espero que o serviço esteja saudável para que a aplicação com Node comece a ficar disponível. Agora, o lance é o seguinte: quando a gente trabalha com MongoDB – ou MySQL, ou qualquer aplicação – o que a gente quer no final das contas é armazenar os dados de forma que eles não se percam. Nesse caso, temos algumas alternativas. Uma delas é fazer um bind mount, como a gente viu na parte de volumes. No caso do Mongo, cada banco de dados utiliza uma pasta diferente, mas normalmente o Mongo usa /data/db, se eu não me engano.

Então, vou configurar assim: coloco volumes, e dentro dele defino .mongo/data/db. Isso significa que, dentro da pasta onde está o meu docker-compose, ele vai criar uma pasta chamada mongo. Vou chamar de MongoData, só para gente ver como fica. Nesse momento, eu dou um docker-compose down, só pra garantir que nada esteja rodando, e depois executo o docker-compose up -d. Vamos ver os containers subindo. Dá para perceber que o Mongo demora um pouquinho mais pra subir, e logo depois a nossa Node App também estarta. Em tese, os serviços estão rodando. Quando eu der um docker-compose ps, vejo que tudo está ok.

O mais importante é que, quando o Mongo sobe, ele gera a pasta MongoData com todos os arquivos do banco de dados. Isso significa que, mesmo se eu matar os containers e subir novamente, o MongoDB não vai perder os dados. Mas o que você precisa ter em mente é que estamos fazendo isso com bind mount, ou seja, essa pasta fica no meu computador. Normalmente, quando programo, eu crio uma pastinha chamada .docker/mongodata – ela fica oculta e mantém os dados. Deixa eu mostrar: eu apago a pasta mongodata, dou um docker-compose down e depois executo docker-compose up -d. E, ele recria a pasta .docker/mongodata. Eu costumo trabalhar assim, sempre usando bind mount em ambiente de desenvolvimento.

Por outro lado, essa pasta fica “dentro da minha aplicação”, e preciso colocar um .gitignore e um .dockerignore para não copiar esses arquivos na hora do build, etc. Eu tenho esse costume, mas cada um pode fazer do jeito que achar melhor. Muita gente recomenda essa abordagem, porque a pasta fica bem clara no seu computador e você sabe que não pode apagá-la. De forma geral, o que você pode fazer é trabalhar com volumes. Aqui, na mesma linha dos services, eu coloco volumes e, dentro dele, defino o MongoData.

Mas uma coisa que você precisa entender é que, nesse caso, não posso colocar um "./" porque, se eu colocar, ele vai indicar que está no meu computador. Se estou falando de volume, devo colocar simplesmente o nome do volume – entende a diferença? Esse é um dos pontos importantes que, às vezes, as pessoas esquecem. Toda vez que você declara um volume, na hora de subir a sua aplicação, tem que estar o nome do volume, sem nenhum ponto na frente, para que o Docker consiga identificar corretamente.

Vou dar um docker-compose down novamente. Vamos aguardar. Ele precisa parar o node-app; para parar o node-app, o mongo também deve ser parado. Agora, vou subir de novo com o comando docker compose up -d, que vai subir o mongo. Vou até apagar a minha pasta .docker que criei e, assim, o mongo fica funcionando normalmente.

O ponto principal é que todos os arquivos do Mongo estão armazenados nesse volume, chamado MongoData. Se eu digitar docker volume ls, provavelmente encontrarei o nosso mongodata – onde está o nosso mongodata? Deixe-me executar docker volume prune e depois docker volume ls, e agora, observe: docker compose _MongoData. Isso mostra que, neste momento, tenho um volume chamado MongoData, específico deste Docker Compose. Isso ocorre porque posso ter diversos Docker Composes em pastas diferentes, e ele não criará um volume chamado MongoData de forma geral, evitando conflito de nomes.

Quando trabalhamos com Docker Compose, normalmente ele usa o diretório atual – nesse caso, o diretório é o do próprio Docker Compose – e o Docker, juntamente com o Docker Compose, se encarrega de evitar esses conflitos. É importante notar que, internamente, o volume MongoData é gerado aqui, mas, se você for verificar os volumes criados no Docker, ele terá um nome um pouco diferente para indicar de qual Docker Compose ele vem.

Esse é o ponto principal. Já vimos volumes utilizando bind mount; agora estamos falando de volumes utilizando o volume padrão, em vez de bind mount, como demonstrado no exemplo com o MongoDB. Vamos seguir em frente!

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, a gente conseguiu trabalhar com esse Health Check utilizando essa dependência aqui do Mongo. Então, eu espero o serviço Health para que a minha aplicação com Node comece a ficar disponível. Fechou? Agora, o lance é o seguinte. Toda vez que a gente está trabalhando com MongoDB, por exemplo, ou poderia ser MySQL, poderia ser qualquer tipo de aplicação, o que eu queria aqui no final das contas? Eu preciso que, de alguma forma, eu armazene esses dados e não perca. Então, nesse caso, eu posso ter algumas alternativas. Uma alternativa é fazer um bind mount, normal, que nem a gente fez aqui nessa parte de volumes, legal? Então, olha só que interessante, no caso do Mongo, né, cada banco de dados, no caso, utiliza uma pasta diferente, mas no caso do Mongo, é barra data, barra db, se eu não me engano. Então, vamos lá, eu vou colocar assim, ó, volumes, tá? E aqui, ó, volumes, tá?

**[01:06]** E aqui, ó, .mongo barra data barra db. Então, o que que significa? Que dentro dessa minha pasta aqui, ó, onde, opa, onde tá o meu docker compose, né? O que que vai acontecer? Ele vai criar uma pasta aqui chamada mongo. Eu vou chamar de MongoData apenas pra gente ver como é que isso se sai, beleza? Então nesse momento eu vou dar um docker compose down, só pra garantir que não tá nada rodando, e eu vou dar um, opa, perdão, aqui meu docker compose tá aqui, isso mesmo, docker compose app-D. Então, vamos ver esses caras subindo. Perceba que o Mongo está esperando um pouco mais para colocar.

**[01:55]** E agora, a nossa Node App também estartou. Então, em tese, eu tenho os meus caras rodando aqui. Docker Compose PS. Os meus serviços estão aqui rodando. Agora, o mais importante de tudo isso é que na hora que eu subi o Mongo, se você perceber, ele gerou aquela minha pasta MongoData e aqui estão todos os arquivos do meu banco de dados. O que isso significa? Que mesmo quando eu matar os meus containers e eu subir novamente, o meu MongoDB não vai ser perdido, ou seja, os dados do meu banco de dados, eles não vão ser perdidos aqui nesse caso. Legal? Mas, o que você tem que ter em mente nesse momento é que a gente está fazendo isso com o bind mount. Ou seja, essa pasta está no meu computador.

**[02:44]** Maravilha? O que eu normalmente faço quando eu programo? ou seja, essa pasta está no meu computador maravilha? o que eu normalmente faço quando eu programo, tá? eu sim, também uso o bind mount normalmente eu crio uma pastinha assim, ó chamada ponto docker barra mongodata porque isso aqui fica uma pasta vamos dizer, oculta, né, e ainda assim eu tenho os dados por outro lado, deixa eu fazer isso pra você dar uma olhada, tá, eu vou apagar aqui essa minha mongodata vou dar um docker com pause down aqui pra mim vamos aguardar um pouquinho tá rodando só dois, provavelmente o meu Mongo caiu quando não, não, meu Mongo tá certo, é isso mesmo eu vou dar um docker com pose app-d e aí, ó, ele criou essa pasta .docker, dentro da .docker o Mongo data, eu costumo fazer assim maravilha, só pra você. Eu costumo fazer assim. Maravilha?

**[03:46]** Só pra você saber. Eu costumo trabalhar dessa forma, sempre com o bind mount em ambiente de desenvolvimento. Por outro lado, ok? Essa pasta, ela tá entre as... Óbvio que tá no meu computador, tá dentro da minha aplicação. E daí eu tenho que colocar um git ignore, eu também tenho que colocar ela num docker ignore, pra ela não copiar meus arquivos quando eu vou fazer build, etc. Eu tenho esse costume. Mas, você não é eu, né? Então, você pode fazer de outra forma aqui, e que provavelmente vai funcionar. E eu acho que muitas pessoas vão falar que é o mais recomendado, se você olhar bem é mais recomendado, é que a pasta estando no seu computador ela tá bem clara ali, pô, não posso apagar essa pasta, mas de forma geral, o que você pode fazer nesse caso é sempre trabalhar com, nesse caso volumes, então aqui embaixo ó, né, na mesma linha dos services, se você olhar, eu vou colocar aqui volumes, e dentro de volumes eu vou colocar assim, MongoData.

**[04:58]** Mas, uma coisa que você tem que entender nesse caso, é que agora aqui eu não posso colocar um ponto barra mais porque se eu coloco um ponto barra ele vai indicar que está no meu computador se eu estou falando de volume eu vou colocar simplesmente aqui o nome do meu volume consegue entender a diferença? então isso aí eu acho que é um dos pontos importantes que as vezes as pessoas acabam esquecendo então toda vez que você declara um volume, aqui, na hora que você for subir a sua aplicação, aqui tem que estar o nome do volume, sem nenhum ponto na frente, etc., porque daí o Docker consegue identificar isso. Eu vou dar um docker-compose down novamente. Vamos aguardar.

**[05:46]** Ele tem que parar o node-app. Para pra parar o node app aqui, o que vai acontecer o mongo também tem que parar então vamos lá agora vou subir de novo, docker compose app-d vai subir o meu mongo eu vou até apagar aqui essa minha pasta .docker que eu coloquei e beleza, o meu mongo está aqui funcionando de forma eu vou até apagar aqui essa minha pasta .docker que eu coloquei, e beleza, o meu Mongo está aqui funcionando de forma geral. A grande sacada agora é que todos esses arquivos do Mongo, eles estão dentro desse volume MongoData. Se eu digitar aqui, docker volume ls, provavelmente a gente vai achar aqui o nosso mongodata, cadê o nosso mongodata aqui, deixa eu dar um docker volume prune docker volume ls e agora aqui olha só docker compose underline a mongodata, então olha só, Docker Compose, underline a MongoData.

**[06:47]** Então, olha só que interessante, pessoal. Eu, nesse momento agora, eu tenho um volume chamado MongoData e ele está específico aqui desse Docker Compose. Por quê? Porque eu posso ter diversos Docker Composes, esses caras vão estar em pastas diferentes, logo, ele não vai criar um volume chamado MongoData de forma geral. Por quê? Porque pode dar conflito de nome. Por isso que quando a gente trabalha com o Docker Compose, normalmente, ele vai pegar o diretório atual, nesse caso, e o nosso diretório aqui é o Docker Compose. E, obviamente, o próprio Docker com o Docker Compose, ele consegue se virar para evitar esses tipos de conflito. Mas é importante você ver que, internamente, olhando aqui para a gente, é muito claro.

**[07:36]** Meu volume MongoData, ele vai gerar o meu volume aqui. Mas se você for olhar lá no Docker os volumes criados, ele vai ter um nome um pouco diferente pra indicar de qual Docker Compose esse negócio tá vindo, beleza? Então, eu acho que esse aqui é o grande ponto então, novamente, a gente já tinha visto volumes utilizando o bind mount agora a gente tá falando de volumes utilizando o volume normal, né? Ao invés de bind mount, a gente deu esse exemplo com o MongoDB. Então, vamos nessa galera!

---

← [Trabalhando com healthcheck](../m09-compose/f402-m09-a05-trabalhando-com-healthcheck.md) · [Variavies de ambiente e env_file](../m09-compose/f402-m09-a07-variavies-de-ambiente-e-env-file.md) →
