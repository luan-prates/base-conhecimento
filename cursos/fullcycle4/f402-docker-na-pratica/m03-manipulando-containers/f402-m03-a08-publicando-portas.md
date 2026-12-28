---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Manipulando containers"
aula: 8
titulo: "Publicando portas"
duracao: "14:02"
status: transcrita
conteudo_id: 14603
video_id: "b51b8e9b-49aa-438b-8840-b5764793708e"
temas: []
---

# Publicando portas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Manipulando containers](f402-m03-manipulando-containers.md)

← [Removendo todos os containers com subcomandos](../m03-manipulando-containers/f402-m03-a07-removendo-todos-os-containers-com-subcomandos.md) · [Resumo do capítulo](../m03-manipulando-containers/f402-m03-a09-resumo-do-capitulo.md) →

## Transcrição revisada pela plataforma

Estamos aqui nessa batalha para conseguirmos fazer manipulação de containers, trabalhar e mexer com os containers no dia a dia. E, para a gente terminar essa parte específica, eu quero mostrar algo – e é importante, é muito importante você entender do que eu vou falar agora. Vamos para o nosso exemplo do Nginx. Ele é um ótimo exemplo para esses tipos de coisa (Estou com duas tabs, dois terminais aqui).

Então, eu vou dar um **docker run Nginx. **E meu container está rodando. Lembra que eu falei para vocês que, quando eu mostro esse cara – deixa eu diminuir o zoom – você, olhando aqui, e vê a porta 80. Então, significa que esse meu container está expondo a minha porta, expondo a porta 80 dele.

A primeira coisa que vem em mente é: “ se eu der um curl, que é para fazer uma requisição em http://localhost da minha máquina. E o localhost, por padrão, é a porta 80, ele está falando aqui, que ele não conseguiu se conectar com o servidor. E eu falo: mas o Nginx está rodando, a porta está aqui, a porta 80, mas eu não consigo acessar o Nginx. Esse é o primeiro pensamento que vem na cabeça de todo mundo – e é o que veio na minha cabeça, pelo menos quando eu estava aprendendo. Por que isso não funciona?

Porque, primeiramente, esse container, na configuração dele, está falando: olha, eu vou expor a porta 80. Mas o grande ponto é que essa porta 80, ela realmente está exposta, mas ela está exposta **dentro** do container. Isso significa que se eu entrar nesse container e tentar rodar o meu local host – vamos fazer isso. Vou pegar esse container, vou dar um **docker exec -it** e vou entrar nesse cara, **bash**, deixa eu ver se ele tem o curl aqui. Ele tem o **curl localhost 2.80 80.** Você vai ver que o Nginx está rodando; olha, eu recebi 80. Você vai ver que o Nginx está rodando – olha, eu recebi aqui o código HTML da página do Nginx.

Agora, por que no meu computador não funciona? Porque ele expôs essa porta para o container. Então, dentro do container, eu realmente tenho acesso à porta 80. Mas, na minha máquina, eu estou fora do container. Assim, eu não consigo, por padrão, acessar a porta do meu container. É basicamente isso que acontece. Só para você entender esse conceito: ele está expondo a porta **dentro dele**, mas como eu estou fora dele, eu não consigo acessar a porta desse container. Esse é um conceito importante para você entender.

Eu vou fazer uma outra coisa interessante, que vai ser o seguinte: **docker run**, mas agora eu vou colocar um parâmetro chamado de **-p** – o **-p** na realidade, publica uma porta, é um publish. Isso significa que, nesse caso, eu vou falar para o Docker o seguinte: quando você executar esse container, você vai fazer o seguinte, você vai pegar a porta 80 dele e vai mapear para a minha porta 8080. 

Isso significa que todas as vezes que eu acessar, no meu computador, a minha porta 8080, o meu computador vai redirecionar essa minha chamada para a porta 80 do meu container. E isso vai possibilitar que o meu computador, no meu browser, no meu curl, permita eu conseguir acessar o meu container.

Então, olha só que interessante. Eu vou dar um **docker run -p 8080:80 nginx**, e quando eu fizer isso, o container vai executar normalmente. Mas agora, se eu der um curl em localhost:8080 – opa, espera um pouquinho, me desculpa – É 8080, 2.80. A lógica é sempre a seguinte: pega a minha porta e joga para aquela porta – então pega a porta 8080 do meu computador e joga para aquela porta 80 do container.

Só essa correção para vocês. Eu sabia, na hora que eu olhei aquela linha, que ela estava um pouco diferente da forma como ela fica. Eu só não conseguia entender o porquê no meio da explicação, depois que caiu a ficha.

Isso significa: pegue a minha porta 80, sempre você vem na frente. Pegue a minha porta 8080 e aponte para porta 80 do meu container.

Então agora sim. Vamos lá: Curl, localhost 2.8080. Agora eu estou tendo acesso à porta 80 do meu container. Isso significa que a porta 8080 do meu computador está apontando para a porta 80 do container. Isso significa que se eu chegar no meu navegador e dar um localhost 8080, olha só o que eu acabo tendo aqui, simplesmente "welcome to Nginx".

Isso quer dizer que eu estou executando um container docker e, dentro do meu computador, no meu browser, eu consigo acessar esse meu container através da porta 8080. Eu não sei se você sabe, mas, toda vez que a gente coloca a porta 8080, 8081, 8888, 3000, por que você deve estar pensando: "Na hora que eu usei esse container, eu não fiz o seguinte, por que eu não executei a porta, 8080 do Nginx?" Porque, se o Nginx roda na porta 80, por que eu tenho que colocar 8080 do meu computador?

Na realidade, a porta que você coloca aqui é indiferente, pode ser 8081, pode ser 3000, pode ser a porta que você quiser. Por que, normalmente, a gente não faz isso? Porque são portas baixas, ou seja, são essas portas normalmente de dois números; para elas serem executadas no nosso computador, você tem que fazer isso com o superusuário. Então, se eu rodar isso aqui, ele vai funcionar se eu der um localhost sem nada – ele está trazendo… ele está trazendo o meu Nginx.

Então, isso significa que esse cara está dando na mesma, mas normalmente. Normalmente, o que acontece é que, se você for fazer isso com sistemas operacionais que exijam superusuário, você não vai conseguir fazer essa execução, porque são portas baixas. Portas baixas, para serem disponibilizadas, elas precisam de superusuário. Então, por isso que não é recomendado você utilizar a porta baixa para fazer essas exposições, a não ser, claro, se você está configurando o seu ambiente para produção – e esse ambiente para produção, realmente, você vai servir um servidor web, vai ser na porta 80, não tem o que fazer. Mas, normalmente, quando a gente desenvolve, faz qualquer coisa, são portas altas. E, nesse caso, portas de quatro dígitos.

Agora, tem uma coisa interessante: quando a gente está rodando os containers, com essas portas publicadas, que é o seguinte: se eu der um “docker ps” agora, você vai ver uma coisa interessante. Nessa parte de portas agora, você vai ver que não está mais apenas "porta 80/tcp". Você vai ver que está "0.0.0.0" – isso aqui significa localhost, no final das contas, ou qualquer host que esteja ali, "2.80", setinha para a porta 80. Isso significa que ele está falando: "Estou redirecionando as chamadas que forem feitas do seu local host, porta 80, para a porta 80 do meu container." É isso que ele está falando.

E isso vai dar na mesma. Isso vai dar na mesma se eu der um docker run --rm -p 8080, pode ser 9999, 2.80 nginx. Se eu fizer isso aqui e der um docker ps, você vai ver agora que ele trouxe a mesma coisa, mas falando a porta 9999 – ela está sendo apontada para a nossa porta 80.

Então, significa que, se eu der um curl localhost 2.9999, eu consigo acessar o meu nginx. Assim, publicações de porta, - publish, -p, ele vai fazer com que a gente tenha acesso ao redirecionamento da porta do meu computador, nesse caso, para a porta do meu container, que, nesse caso, está exposta. 

Isso também é um dos pontos principais que não dá para a gente não usar no dia a dia, porque se você for trabalhar com o Docker, principalmente nesse caso para desenvolvimento, como eu consigo ver se as minhas alterações estão funcionando?

E é para isso que eu preciso da minha porta exposta. E para isso eu uso mesmo menos publish. É isso o que a gente está trabalhando nesses containers.

Agora, lembrando – e é importante você entender – toda vez que eu entrar no container e fizer modificações nesse container, quando esse container for removido e eu criar um novo container, eu vou perder essas alterações. Então, não use nunca o seu container como uma máquina virtual, porque máquinas virtuais, quando você sai delas, e você dá um start novamente, os seus arquivos vão estar lá. E tem outra coisa também: Máquinas virtuais geram arquivos físicos também no seu computador.

O container, na maioria das vezes, esses arquivos, vão ficar em memória. Existe uma parada chamada o TMPFS, que é um file system temporário que ele utiliza, e esse file system, inclusive, ele fica em memória. Então, significa que quando você mata o container, remove ele, tudo o que você fez de alteração, você vai perder. Quando você criar um novo container, as suas alterações não vão estar mais lá, porque elas foram feitas em um container que não existe mais.

É como se você criasse uma máquina virtual, fizesse alterações naquela máquina virtual, removesse completamente aquela máquina virtual do seu computador, criasse uma nova máquina virtual – obviamente, nesse nosso caso, não vai ter mais nenhum arquivo, nenhuma alteração de estado naquela máquina. Então, entenda o seguinte: não use containers para armazenamento de estado, porque, toda vez que esse container for removido, você vai perder tudo. Tome cuidado.

E é sobre isso que a gente vai falar no nosso próximo capítulo. A gente vai falar sobre gerenciamento de estado no nosso container de forma efêmera. O que é efêmera? Quando aqueles dados, eles são persistidos temporariamente no container; quando ele morrer, você perde. Como eu consigo, então, desenvolver no meu container e todo o software que eu desenvolver eu não vou perder os arquivos? Porque, para que eu vou usar o container para desenvolvimento se, quando ele morrer, eu vou perder tudo que eu fiz em desenvolvimento?

Então, vamos entender como resolver esse tipo de problema. Vamos nessa! Próximo capítulo!

## Transcrição

**[00:00]** bom pessoal, a gente tá aqui nessa batalha pra gente conseguir fazer manipulação de containers, né, trabalhar e mexer com os containers aqui no dia a dia, tá e pra gente terminar essa parte específica, eu quero mostrar algo e é importante, é muito importante você entender do que eu vou falar agora, tá vamos pro nosso exemplo do Nginx. Ele é um ótimo exemplo pra esses tipos de coisa, tá? Tô com duas tabs, dois terminais aqui. Então, o que que vai acontecer aqui? Eu vou dar um docker, tá? Run Nginx. Legal? Meu container está rodando. E lembra que eu falei aqui pra vocês que quando eu mostro esse cara, deixa eu diminuir o zoom, você olhando aqui, você vê a porta 80.

**[00:53]** Então, o que que significa? Significa que esse meu container está expondo a minha porta, expondo a porta 80 dele. Então, a primeira coisa que vem em mente é, poxa, se eu der um curl, né, que é pra fazer uma requisição, http://localhost, da minha máquina, né, e o localhost, por padrão, é a porta 80, ele tá falando aqui, ó, que ele não conseguiu se conectar com o servidor. E daí eu falo, poxa, mas o Nginx está rodando, a porta está aqui, a porta 80, mas eu não consigo acessar o Nginx. Esse é o primeiro pensamento que vem na cabeça de todo mundo e é o que veio na minha cabeça, pelo menos quando eu estava aprendendo, tá?

**[01:39]** Por que que isso não funciona? Porque, primeiramente, né, esse container, né, na configuração dele, está falando, olha, eu vou expor a porta 80. Mas o grande ponto é que essa porta 80, ela realmente está exposta. Mas ela está exposta dentro do container. Isso significa o quê? Que se eu entrar nesse container e tentar rodar o meu localhost, vamos fazer isso? Tá? Vou pegar esse container, vou dar um docker exec menos it, vou entrar nesse cara bash, deixa eu ver se ele tem o curl aqui. Ele tem, ó, curl localhost 2.80 80, né? Você vai ver que, ó, o Nginx tá rodando, olha, eu recebi aqui, ó, 80, né? Você vai ver que o Nginx está rodando. Olha, eu recebi aqui o código HTML da página do Nginx.

**[02:29]** Agora, por que no meu computador não funciona? Porque ele expôs essa porta para o container. Então, eu dentro do container, eu realmente tenho acesso à porta 80. Mas, na minha máquina, eu estou fora do container. Então eu não consigo, por padrão, acessar a porta do meu container. É basicamente isso que acontece. Então, somente para você entender esse conceito. Ele está expondo a porta dentro dele. Mas como eu estou fora dele, eu não consigo acessar expondo a porta dentro dele. Mas como eu estou fora dele, eu não consigo acessar a porta desse container. Legal? Fechou? Então esse é um conceito importante aqui de você entender.

**[03:20]** Docker ps-a, que o container saiu. E agora eu vou fazer uma outra coisa interessante, que vai ser o seguinte docker run mas agora eu vou colocar um parâmetro chamado de menos p o menos p na realidade ele publica uma porta é um publish. O que isso significa? Significa que nesse caso eu vou falar para o Docker o seguinte. Quando você executar esse container, você vai fazer o seguinte. Você vai pegar a porta 80 dele e vai mapear para a minha porta 8080. tá? E vai mapear pra minha porta 8080.

**[04:08]** Isso significa o quê? Que todas as vezes que eu acessar no meu computador a minha porta 8080, ele, o meu computador aqui, ele vai redirecionar essa minha chamada pra porta 80 do meu container. Tá? E isso vai possibilitar que o meu computador, eu, no meu computador, no meu browser, no meu curl, ele permita eu conseguir acessar o meu container, tá? Então, olha só que interessante. Eu vou dar um docker run 808080 nginx aqui pra mim e quando eu fizer isso, o container vai executar normalmente, mas agora, se eu der um curl localhost e nesse caso 8080, opa, esperaa um pouquinho gente me desculpa tá é 8080 2.80 tá, a lógica tá, sempre é a seguinte pega a minha porta e joga pra aquela porta, então pega a porta 8080 do meu computador e joga para aquela porta. Então pega a porta 8080 do meu computador e joga para a porta 80 do container, tá?

**[05:30]** Só essa correção aqui para vocês. Eu sabia que na hora que eu olhei aquela linha, ela estava um pouco diferente da forma como ela fica. Eu só não conseguia entender o porquê no meio da explicação, depois que caiu a ficha aqui, tá? Então significa que, pegue a minha porta, caiu a ficha aqui, tá? Então significa que pegue a minha porta 80, sempre você vem na frente, tá? Pegue a minha porta 8080 e aponte pra porta 80 do meu container. Então agora sim, ó. Vamos lá. Opa. Curl, localhost 2.8080, e agora eu estou tendo acesso à porta 80 do meu container. Isso significa que a porta 8080 do meu computador está apontando para a porta 80 do container.

**[06:17]** Significa que se eu chegar no meu navegador aqui e dar um localhost 8080, olha só o que eu acabo tendo aqui pra mim, simplesmente welcome to Nginx. Olha só que legal. Então significa que eu estou executando um container docker e dentro do meu computador, no meu browser, eu consigo acessar esse meu container através da porta 8080. Legal? Eu não sei se você sabe, tá, gente? Mas toda vez que a gente coloca a porta 8080, 8081, 8888, 3000, por que que você deve estar pensando, na hora que eu usei esse container, eu não fiz o seguinte? Por que que eu não executei a porta, ó, 8080 do Nginx?

**[07:09]** Porque se o Nginx roda na porta 80, por que eu tenho que colocar 8080 do meu computador? Na realidade, a porta que você coloca aqui, tanto faz, pode ser 8081, pode ser 3000, pode ser a porta que você quiser. Por que normalmente a gente não faz isso, tá? porque portas baixas ou seja, são essas portas normalmente de dois números para elas serem executadas no nosso computador você tem que fazer isso com super usuário tá? então o que que acontece se eu rodar isso aqui ele vai funcionar se eu der um local host sem nada, ele está trazendo, tá? Ele está trazendo o meu Nginx. Então, isso significa que esse cara está dando na mesma, mas normalmente, tá?

**[08:02]** Normalmente, o que acontece é que, se você for fazer isso com sistemas operacionais que exijam superusuários, você não vai conseguir fazer essa execução, tá? Porque são portas baixas. Portas baixas, para elas serem disponibilizadas, elas precisam superusuário, tá? Então, por isso que não é recomendado você utilizar a porta baixa para fazer essas exposições, a não ser logo, se você está configurando o seu ambiente para produção, e daí esse ambiente para produção, realmente, você vai servir um servidor web, vai ser na porta 80, não tem o que fazer. Mas, normalmente, quando a gente desenvolve, faz qualquer coisa, são portas altas.

**[08:47]** E, nesse caso, portas aí de quatro dígitos, tá? Então, somente isso aqui para ficar claro para vocês. Agora, tem uma coisa interessante e quando a gente está rodando os containers, com essas portas publicadas, que é o seguinte, se eu der um docker ps agora, você vai ver uma coisa interessante. Olha só que interessante. Nessa parte de portas agora, você vai ver que não está mais apenas porta 80 barra tcp. Você vai ver que está 0.0.0.0 Isso aqui significa localhost, tá? No final das contas, ou qualquer host que esteja ali, 2.80, setinha para a porta 80.

**[09:35]** Isso significa que ele está falando, estou redirecionando as chamadas que forem feitas do seu localhost, porta 80, para a porta 80 do meu container. É isso que ele está falando. E isso vai dar na mesma, tá? Isso vai dar na mesma se eu der um docker run menos menos rm, menos p 8080, pode ser 9999, 2.80 enginex. Se eu fizer isso aqui e dar um docker ps, você vai ver agora que ele trouxe a mesma coisa, mas falando a porta 9999, ela está sendo apontada para a nossa porta 80.

**[10:23]** Então significa que se eu der um curl localhost 2.9999, eu consigo acessar o meu Indie Next. Legal? Então, publicações de porta, menos publish, menos p, ele vai fazer com que a gente tenha acesso ao redirecionamento da porta do meu computador, nesse caso, para a porta do meu container, que nesse caso está exposta. Bacana? Isso também é um dos pontos principais que não dá para a gente não usar no dia a dia, porque se você for trabalhar com o Docker, principalmente nesse caso para desenvolvimento, como é que eu consigo ver se as minhas alterações estão funcionando, tá? E é pra isso que eu preciso do quê no final das contas?

**[11:14]** Eu preciso da minha porta exposta. E pra isso eu uso mesmo menos publish, fechou? Galera, é isso aí, tá? O que a gente tá trabalhando nesses containers, tá? Agora, lembrando, tá? E é importante você entender. Toda vez que eu entrar no container e fizer modificações nesse container, o que vai acontecer? Quando esse container for removido e eu criar um novo container, eu vou perder essas alterações. Tá? Então, não use nunca o seu container como uma máquina virtual. Porque máquinas virtuais, quando você sai delas, né?

**[12:00]** O que acontece? E você dá um start novamente, os seus arquivos vão estar lá, tá? E tem uma coisa também, né? Máquinas virtuais geram arquivos físicos também ali no seu computador. O container, na maioria das vezes, tá? Esses arquivos eles vão ficar em memória, existe uma parada chamada o TMPFS, né? Que é um file system temporário que ele utiliza, e esse file system, inclusive, ele fica em memória. Então, significa que quando você mata o container, remove esse cara, tudo o que você fez de alteração, você vai perder. Quando você criar um novo container, as suas alterações não vão estar mais lá, porque elas foram feitas em um container que não existe mais.

**[12:49]** É como se você criasse uma máquina virtual, fizesse alterações naquela máquina virtual, removesse completamente aquela máquina virtual do seu computador, criasse uma nova máquina virtual, obviamente, nesse nosso caso, não vai ter mais nenhum arquivo, nenhuma alteração de estado naquela máquina. Então, entenda o seguinte, não use containers para armazenamento de estado, porque toda vez que esse container for removido você vai perder tudo, tome cuidado, tá? E é sobre isso que a gente vai falar no nosso próximo capítulo, tá? Que a gente vai falar sobre gerenciamento de estado no nosso container de forma efêmera. O que é efêmera? Quando aqueles dados, eles são persistidos temporariamente no container, quando ele morrer, você perde. Como que eu consigo, então, desenvolver no meu container e todo o software que eu desenvolver eu não vou perder os arquivos porque, poxa pra que eu vou usar o container pra desenvolvimento se quando ele morrer eu vou perder tudo que eu fiz em desenvolvimento então a gente vai entender como é que a gente resolve esse tipo de problema vamos nessa galera, próximo capítulo

---

← [Removendo todos os containers com subcomandos](../m03-manipulando-containers/f402-m03-a07-removendo-todos-os-containers-com-subcomandos.md) · [Resumo do capítulo](../m03-manipulando-containers/f402-m03-a09-resumo-do-capitulo.md) →
