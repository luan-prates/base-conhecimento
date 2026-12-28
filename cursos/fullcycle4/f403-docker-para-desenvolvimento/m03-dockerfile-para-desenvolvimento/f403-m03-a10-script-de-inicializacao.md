---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 10
titulo: "Script de inicialização"
duracao: "09:51"
status: transcrita
conteudo_id: 14681
video_id: "fe23ed72-ce95-4065-b45b-6654aad27793"
temas: []
---

# Script de inicialização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [CMD vs ENTRYPOINT](../m03-dockerfile-para-desenvolvimento/f403-m03-a09-cmd-vs-entrypoint.md) · [Escolha do nome de arquivo Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a01-escolha-do-nome-de-arquivo-docker-compose.md) →

## Transcrição revisada pela plataforma

Agora que temos a nossa imagem completa e um comando para manter o container de pé, precisamos resolver o problema da NodeModules, que é sobrescrita pelo volume que vimos na aula da duplinha Copy e Run. Lembre-se de que a ideia é ter o container já pronto para desenvolver. Portanto, precisamos fazer com que a NodeModules esteja disponível no momento em que o container ficar de pé.

Para isso, podemos alterar o comando de inicialização, que atualmente é "tail -f /dev/null", incorporando o "npm install". Vamos ver um exemplo. Como vamos precisar de um "i", isso alterará um pouco o comando. Na verdade, utilizarei um "sh -c" para que seja possível acrescentar o "npm install" seguido de "tail -f /dev/null". Dessa forma, o shell script executará dois comandos: primeiro, instalará as dependências e, em seguida, deixará o container disponível.

Em seguida, realizaremos um build novamente da imagem e depois um docker run. Veremos que o "npm install" executou e, em seguida, o container ficou parado. Pode parecer que ocorreu algum erro, mas, na verdade, o "-t" e o "-f" estão operando corretamente. Com o comando "docker ps", inclusive, tenho até um container antigo que posso parar usando o alias "docker stop", e assim testar novamente; este container foi criado há 13 segundos. Após usar o "docker stop", posso executar novamente. O container permanece ativo.

No entanto, se for necessário adicionar outros comandos ou fazer outras configurações, isso pode se tornar difícil. Inclusive, agora não faz sentido ter essas duas linhas no container, portanto, comentarei essas linhas, mas as deixarei no arquivo para o propósito do curso. Se for preciso fazer qualquer modificação, manter esse trecho poderá dificultar a manutenção.

A ideia, então, é criar um script de inicialização. Criaremos esse script, que chamarei de "start.sh" ou outro nome de sua preferência. No cabeçalho do script, incluirei um comentário informando que ele será executado com o bash, já que o bash está disponível no Node. Nele, executarei o "npm install" seguido do comando que manterá o container de pé. Esse script de inicialização pode executar qualquer ação necessária para preparar o projeto, como rodar migrações, copiar arquivos ou qualquer outra tarefa que deixe o container pronto para uso.

É importante observar que, no final das contas, teremos um volume. Quando configurarmos o docker-compose, teremos um volume que mapeia a pasta corrente para o diretório de trabalho. Poderia-se chamar diretamente o script em "/home/node/app/start.sh", pois, ao compartilhar toda a pasta, ele estará disponível. Contudo, essa abordagem não é considerada uma boa prática, pois o arquivo pode ser copiado para outro local e será necessário aplicar a permissão de execução nele; isso é muito importante para que o shell script seja efetivamente executado, caso contrário, vários problemas podem ocorrer.

Portanto, vamos deixar o comando como está por enquanto, apenas para observar o comportamento. Ao fazermos um docker build e, em seguida, um docker run, observamos que ocorre um erro, pois o container tenta chamar o arquivo com o "node". Esse erro ocorre devido à permissão, mas na imagem node esse problema se manifesta.

Para que eu execute qualquer script ou qualquer arquivo diretamente no Linux, seja até um index.php dessa forma, eu preciso ter um cabeçalho como esse para indicar ao Linux com qual programa ele irá executar o arquivo. No momento da execução, esse arquivo precisa ter permissão de execução. Portanto, temos que aplicar um chmod +x para conceder essa permissão ao arquivo desejado. Essa permissão precisa estar presente dentro da imagem.

O que vamos fazer aqui é copiar o start.sh para a raiz da estrutura do Linux, não para o diretório de trabalho. Logo em seguida, aplico o chmod +x nesse arquivo para permitir a sua execução. Assim, o arquivo ficará disponível como /start.sh.

Vamos fazer o docker build e observar o que acontece. Só posso aplicar o chmod +x nesse arquivo se eu for o seu dono. Eu não sou o dono dele, porque esse copy, apesar de posteriormente ter estabelecido o usuário node, o dono do arquivo é o root, inclusive na raiz o meu usuário não tem permissão. Portanto, vou mover essa etapa para antes da definição do usuário node, ou seja, enquanto ainda estou com o usuário root.

Outra estratégia possível é determinar o usuário root novamente, executar essa chamada e, em seguida, restabelecer o usuário node. Isso é viável, mas adicionaria mais instruções à minha imagem. Optarei por mover a etapa para antes da mudança de usuário.

Após isso, realizo o docker build. Em seguida, ao executar a imagem com docker run, o sistema indica que não há arquivo presente no diretório de trabalho, exatamente porque não há um volume. Agora, precisamos configurar o volume mapeando a pasta /home/node/app, para que o package.json esteja presente.

Temos, então, um problema de permissão, e anteriormente havia sido criado um volume anônimo para a pasta NodeModules. Removo esse volume e executo o docker run novamente. Agora, o npm install é executado, instalando todas as dependências. Isso ocorre rapidamente, pois instalei apenas o express, e o tail -f /dev/null está sendo executado, mantendo o container ativo.

Assim, resolvemos o problema da NodeModules. Lembrando que a execução do npm install em situações específicas, em determinadas máquinas, pode ser lenta, pois a instalação é realizada dentro do container e os arquivos precisam ser enviados para o host. Caso isso ocorra, consulte a aula do YouTube, onde mencionei opções como o Synchronized File Share, disponível para versões pagas do Docker Desktop, ou a utilização de um cache externo à workdir, com o uso do rsync do Linux para agilizar o processo.

Excelente. Criamos aqui o nosso Dockerfile para desenvolvimento e aprendemos muitos conceitos fundamentais de Docker. Agora, vamos para o Docker Compose.

## Transcrição

**[00:00]** Salve, Des, beleza? Agora que temos a nossa imagem completa e um comando para manter o container de pé, precisamos resolver o problema da NodeModules, que é sobrescrita pelo volume que nós vimos lá na aula da duplinha Copy e Run. Lembre-se que a ideia é ter o container já pronto para desenvolver. Então, precisamos fazer a NodeModules estar disponível no momento que o container ficar de pé. Para isso, podemos mudar o comando de inicialização, que no momento está o tail-f barra dev barra null, incorporando o npm install. Então, vamos ver um exemplo. Como nós vamos precisar fazer um i, então ele vai mudar um pouquinho. Então, na verdade, eu vou fazer um sh-c para que eu possa acrescentar o npm install e tail-f barra dev barra null.

**[01:00]** Portanto, o shell script vai executar esses dois comandos Primeiro vai instalar as dependências e depois deixar o container disponível Então vamos fazer um build novamente da imagem E depois um docker run Nós vamos ver que o npm install executou e depois vai ficar ali parado Parece que aconteceu algum erro, mas na verdade o t e o "-f", está ali pronto. Então com docker ps, inclusive eu tenho até um container antigo que eu posso fazer o meu alias preferido que é o docker stop, para poder parar todos, eu vou rodar só para a gente poder testar novamente, mas é esse primeiro aqui que foi criado a 13 segundos atrás. Agora com esse docker stop que eu fiz, que é um alias que eu tenho, eu posso executar novamente aqui. Ele está ali preso, então tem um container de pé.

**[01:59]** Mas se eu precisar adicionar outros comandos aqui, fazer outras configurações, isso vai se tornando difícil. Inclusive agora não faz sentido, se eu for fazer ali no container, não faz sentido eu ter essas duas linhas. Então, eu vou comentá-las, mas vou deixar aqui no arquivo para o nosso propósito do curso. Se eu precisar fazer qualquer coisa, vai ficando difícil de manter isso aqui. Então, a ideia é que a gente crie um script de inicialização. Então, nós vamos criar esse script aqui, vou chamar ele de start, sh, ou qualquer coisa que você queira. E aqui em cima no cabeçalho, eu vou incluir um comentário do shell script para falar que ele vai ser executado com o bash, uma vez que eu consigo acessar o bash no Node. Então eu faço o npm install e depois o comando que vai manter o meu container de pé. Então, é isso que eu preciso.

**[02:52]** Esse script de inicialização pode executar qualquer coisa que eu quiser para poder preparar o meu projeto. Eu poderia ter comando de rodar migrações, copiar arquivos ou fazer qualquer coisa que deixe o meu container pronto para uso. Agora, cuidado que muitas coisas, dependendo do que você imagem para que ele seja executado aqui nesse command. É importante sabermos que como no final das contas a gente vai ter um volume, depois que nós vamos configurar com docker-compose, nós vamos ter um volume da pasta corrente para o diretório de trabalho, eu poderia diretamente chamar aqui o //home//node//app.startsh, porque uma vez que eu estou compartilhando essa pasta inteira, então ele estaria disponível. Mas isso aqui não é uma boa prática, porque nós podemos fazer com que esse arquivo seja copiado para outro lugar e nós vamos ter que aplicar uma permissão de execução nele, a gente vai ver isso aqui, isso é muito importante também, para que de fato a gente possa executar esse shell script, se não várias coisas poderão acontecer. Então vamos fazer aqui dessa forma que está, só para ver o que vai acontecer então ao fazermos um docker build

**[04:35]** e depois um docker run inclusive está acontecendo esse erro aqui que ele está tentando passar ali o node, tentando chamar esse arquivo. Mas isso aqui foi por conta do erro da permissão, mas na imagem node ele acaba acontecendo esse erro. Para que eu execute qualquer script ou qualquer arquivo diretamente no Linux, seja até um index.php dessa forma, diretamente no Linux, seja até um index.php dessa forma, eu preciso ter um cabeçalho como esse aqui para dizer ao Linux com qual programa ele vai executar esse arquivo. Mas no momento que eu faço essa execução, esse arquivo precisa de ter permissão de execução. Então a gente tem que fazer um chmod mais x que dá essa permissão ao arquivo que eu quero conceder a permissão.

**[05:32]** Mas essa permissão precisa estar presente dentro da imagem. Então o que a gente vai acabar fazendo aqui? Nós vamos fazer um copy do start sh para barra. Aqui não estou copiando para o diretório de trabalho, ele vai ficar na raiz da estrutura do Linux. Então logo em seguida eu faço o chmod mais x nesse arquivo para permitir que eu faça a execução dele aqui embaixo. Então vai ficar apenas barra, start, sh. Vamos fazer o docker build. E o que vai acontecer? Eu só posso fazer um chmod mais x nesse arquivo, uma vez que eu seja o dono dele.

**[06:24]** E eu não sou o dono dele porque esse copy apesar de depois já ter estabelecido o usuário node quem é o dono desse arquivo vai ser o root inclusive na raiz aqui o meu usuário não tem permissão então Então, eu vou jogar isso para antes do meu usuário Node. Então, eu vou jogar isso para cá. Porque aqui eu estou ainda com o usuário root. Uma outra estratégia, é importante saber que isso é possível, eu poderia determinar o usuário root aqui novamente, fazer essa chamada e criar, ou melhor, estabelecer o usuário node novamente.

**[07:13]** Isso aqui é possível, não teria problema nenhum, mas seriam mais instruções na minha imagem. Então eu vou colocar essa instcker build. Pronto. Então vamos executar a nossa imagem novamente. E aí ele está dizendo que não há arquivo presente ali no meu diretório de trabalho, exatamente porque eu não tenho um volume. Então agora nós precisamos fazer o volume pegando a pasta barra home, barra node, barra app, para que a gente tenha pelo menos o package.json lá. Então pronto. Aqui nós temos um problema de permissão, e eu tinha essa pasta NodeModules com aquele volume anônimo que eu tinha criado lá atrás.

**[08:11]** Vamos removê-la e vamos rodar novamente o DockerRan. Agora sim, ele vai fazer a instalação. Tenho todas as dependências aqui, isso é muito rápido também porque eu instalei apenas o express, e o tail-f barra dev barra null está sendo executado. Então nós conseguimos resolver o problema da NodeMods, lembrando que esse caso de executar esse npm install aqui em situações bem específicas, em máquinas bem específicas, pode ser lento, porque ele vai fazer a instalação, mas ele tem ainda que mandar os arquivos para a sua máquina, para o host, porque ele está fazendo primeiro dentro do container. Então, lembre-se da aula do YouTube se você ver que isso aqui é lento, mas eu já falei de opções também, como o Synchronized File Share, que isso aqui é lento, mas eu já falei de opções também como Synchronized File Share, se você tem uma versão paga do Docker Desktop mas o que eu passei no YouTube funciona com o Docker Engine tranquilamente, funciona também com o Docker Desktop, é a opção de trabalhar aqui com um cache em outro lugar fora da Workgear para poder agilizar, aqui esse npm install, ele vai usar a pasta de cache e o rsync do Linux para poder agilizar todo esse processo.

**[09:34]** Então veja o link da aula que já está compartilhado. Excelente, pessoal. Criamos aqui então o nosso Dockerfile para desenvolvimento e aprendemos muitos conceitos fundamentais de Docker. Agora nós vamos para o Docker Compose.

---

← [CMD vs ENTRYPOINT](../m03-dockerfile-para-desenvolvimento/f403-m03-a09-cmd-vs-entrypoint.md) · [Escolha do nome de arquivo Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a01-escolha-do-nome-de-arquivo-docker-compose.md) →
