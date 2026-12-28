---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Imagens personalizadas com Dockerfile"
aula: 4
titulo: "Segurança e usuários não root"
duracao: "10:08"
status: transcrita
conteudo_id: 14621
video_id: "62830d06-cb2e-4042-8795-20e2def2435d"
temas: []
---

# Segurança e usuários não root

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Imagens personalizadas com Dockerfile](f402-m06-imagens-personalizadas-com-dockerfile.md)

← [ARG vs ENV](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a03-arg-vs-env.md) · [Healthcheck dentro da propria imagem](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a05-healthcheck-dentro-da-propria-imagem.md) →

## Transcrição revisada pela plataforma

Agora a gente vai falar sobre um assunto que realmente é bem crítico, principalmente quando se fala em produção. O lance é o seguinte: consegue perceber que essa minha aplicação está funcionando? Estou feliz e contente aqui. Vou pegar esse container, dar um docker ps. Esse é o ID do container; copiei o ID desse container, e agora vou dar um docker exec -it, colocar o nome do container e dar um bash.

O que está acontecendo nesse momento é que estou dentro do container.E eu sou rei. Isso significa que eu verifico se ele tem APT. APT é update. Consegui rodar. Consigo fazer o que quiser nesse ambiente, e só consigo isso por um único motivo: estou como root, ou seja, sou dono dessa máquina e do container. Se tenho acesso dentro do container, consigo fazer o que quiser, inclusive explorar vulnerabilidades de segurança ou qualquer coisa desse tipo.

Na maioria das vezes, em ambiente de desenvolvimento, na minha opinião, não há problema em trabalhar como root. Existem algumas ressalvas em relação ao dono dos arquivos se você trabalha com Windows ou WSL, para garantir que o computador no WSL tenha o mesmo dono do ID do usuário que está dentro do container e, assim, ter permissão de alteração. Quando, em algum momento, você trabalha com Docker para desenvolvimento, esses tipos de situação ficam muito mais claros. Mas o fato é que, na maioria das vezes, quando se roda em produção, jamais se deseja que alguém tenha acesso a root no container. Se o usuário entra como root, ele passa a ter controle total.

A primeira coisa que normalmente se faz nessa situação é a seguinte: dentro do container, rodar um comando como user add -m e, por exemplo, definir "my_node". Nesse momento, acabo de criar um usuário. E agora, ao definir o usuário padrão do container como "my node", esse usuário não é mais root no sistema. Essa é uma opção.

Vamos fazer o build novamente dessa imagem, sair do container e rodar o build. Ao dar enter, o build roda rapidamente, copiando tudo certinho, pois parte dele já está cacheada, uma vez que as imagens e arquivos já foram copiados anteriormente. Mas agora a questão é a seguinte: se eu der um docker run para rodar a aplicação – provavelmente utilizando aquele container, que não matei – e rodá-lo novamente, a aplicação está funcionando.

Agora, vou dar um docker ps, entrar novamente no container com docker exec -it, o nome do container, bash, e verificar que não estou mais como usuário root. Consigo ver os arquivos do projeto, mas apt update não funciona, pois não tenho permissão, não sou usuário root. Teria que usar sudo, apt update ou algo similar, mas não há sudo aqui. Assim, percebe-se que o acesso vai sendo limitado, deixando, no final das contas, o container cada vez mais seguro. Então, isso é uma prática mais recomendada, principalmente se você for trabalhar em ambiente de produção.

Agora, aqui a gente está criando um usuário. O que, dependendo da situação, a gente pode fazer e muita gente faz é o seguinte: o root, por padrão, é um usuário com ID 0. Ou seja, o ID 0 é quem pode fazer tudo. Dependendo da situação, o que você pode fazer? Você pode chegar e falar que o seu user é um cara com ID, sei lá, 1001. É um ID de porta alta, é um ID alto, não é alguem que é o root e eu também, de forma geral, consigo trabalhar.

Uma coisa interessante também é que, dependendo desse ID do usuário da sua máquina, host, se você conseguir pegar e usar ele com o mesmo ID que vai rodar no seu container, você raramente vai ter problemas de salvar um arquivo e ter compatibilidade de permissões. Às vezes acontece quem está usando, principalmente, o Windows, porque você tem o ID da sua máquina, de usuário, e tem o ID do container; se eles forem diferentes, eu não tenho permissão de gravar dentro do container.

Agora vou rodar o processo da mesma forma. Primeiro, saio, paro meu programa e removo os containers (docker rm). Removi o container e agora vou executar novamente o processo. Com o servidor rodando, preciso executar um docker ps para obter o ID do container. Poderia dar um nome ao container para evitar esse trabalho toda hora (docker exec -it nome do container bash).

Desta vez, serei um pouco mais organizado; usei o comando rm que, na verdade, deveria ter sido aplicado anteriormente. Entrei aqui e, por padrão, o container está configurado com o usuário mynode. Não realizei o build, por isso tudo está aparecendo igual. O comando docker rm -f não deveria mostrar o usuário mynode; preciso executar o docker build novamente para que ele capte minhas alterações.

Agora, verifico se há algum container rodando para garantir – não há. Em seguida, vou dar um docker run, utilizando a opção --rm para que o container seja removido automaticamente quando parar, e a opção --name para chamá-lo de "app node", facilitando a identificação. Repito: é --name, embora eu confunda esse comando com frequência. Rodando na porta 3001, acesso o container com:

* docker exec -it "app node" bash*

Ao entrar, percebo que o container aparece como "I have no name", ou seja, sem um usuário definido. Mesmo assim, tenho acesso aos recursos. Sempre recomendo criar um usuário para garantir que o container não opere como root. Isso não significa que você não possa substituir o usuário no momento de executar o docker run – dependendo da situação, pode ser necessário usar a opção -u.

Vou verificar se é -u root, "app node". Os comandos ficaram com muitos parâmetros, o que evidencia a vantagem de usar o docker compose. Configurei -u root para o container, verifiquei se havia um container criado, tentei acessar novamente e, de fato, voltei como root. Isso ocorreu porque especifiquei a opção no momento do docker run. Obviamente, em produção, ao executar sua aplicação, você não deve passar root. O container adotará o padrão da imagem, a menos que você opte por deixá-lo desprotegido, focando no usuário.

É fundamental compreender essas nuances.

## Transcrição

**[00:00]** Bom pessoal, e agora a gente vai falar sobre um assunto que ele realmente, ele é bem crítico, tá? Principalmente quando a gente está falando em produção O que que acontece, pessoal? O lance é o seguinte Consegue perceber que essa minha aplicação está funcionando? Tô feliz e contente aqui, tá? O que que eu vou fazer agora? Eu vou pegar esse meu container, vou dar um docker ps Esse é o ID do meu container, né? Aqui ó, cop? Eu vou pegar esse meu container, vou dar um docker ps, esse é o id do meu container, né? Aqui, copiei o id desse meu container, e agora eu vou dar um docker exec-it, vou colocar o nome do meu container e vou dar um bash aqui. Então, o que está acontecendo nesse momento aqui, se você perceber? Deixa eu aumentar até o zoom aqui pra você.

**[00:45]** O que tá acontecendo aqui é que eu estou dentro do meu container. Nesse momento aqui, eu sou rei. O que que significa? Deixa eu ver se ele tem APT. APT é update. Ó, consegui rodar. Eu consigo fazer o que eu quiser nesse cara. E eu só consigo fazer isso por um único motivo, tá? E esse meu único motivo é esse cara aqui. Se você perceber, eu estou como root, ou seja, eu sou dono dessa máquina. Eu sou o dono desse container. Se eu tiver acesso adentro desse container, eu consigo fazer o que eu quiser e eu começo a querer, por exemplo, explorar a vulnerabilidade de segurança ou qualquer coisa desse tipo.

**[01:34]** Seguinte, na maioria das vezes, em ambiente de desenvolvimento, na minha opinião, não tem nenhum problema de você trabalhar como root, tá? Existem algumas ressalvas em relação a dono dos arquivos se você trabalha com Windows, WSL, para garantir que o seu computador no WSL tenha o mesmo dono do ID do usuário que está dentro do seu container para ter permissão de alteração, tá? Quando em algum momento você trabalhar para Docker que está dentro do seu container para ter permissão de alteração. Quando em algum momento você trabalhar para Docker, para desenvolvimento, esses tipos de coisa ficam muito mais claros. Mas o fato é que na maioria das vezes, quando você vai rodar em produção, você jamais vai querer que isso aconteça, que alguém tenha acesso a root no seu container. O cara entrou, ele vira dono, ele vira rei para qualquer coisa.

**[02:27]** Então, a primeira coisa que normalmente você faz nesse tipo de situação é o seguinte. Você pode, aqui dentro, fazer o seguinte. Eu posso simplesmente rodar um user add, menos m M aqui, e eu vou colocar assim meu... My node, ele sugeriu aqui, né? My node, por exemplo. Então, nesse momento, eu acabei de criar um usuário. E agora, quando eu coloco user aqui, eu coloco my node. O que significa? Significa o seguinte, estou criando um usuário, e agora estou falando que o usuário padrão do meu container é mynode. E esse cara agora aqui, ele não é mais um usuário root aqui do meu sistema, tá? Então essa aqui é uma opção, vamos fazer o build novamente dessa imagem, vamos sair desse cara aqui.

**[03:28]** Beleza? E vamos rodar o build aqui para a gente. Então, vamos dar um enter. Ele vai rodar o build, foi tudo muito rápido, copiou tudo certinho, mas esse cara aqui, ele fez, pode ver essa parte aqui já está cacheada, então tudo vai ficando mais rápido, uma vez que você já tem as imagens, já copiou arquivos e coisas do tipo, tá? Mas agora a questão aqui é o seguinte, né? Se eu der o meu docker run, né? Docker run, vou rodar a minha aplicação, provavelmente aquele meu container eu não matei ele, né? Vou rodar de novo, está funcionando a minha aplicação. E agora, o que eu vou fazer? Vou dar um docker ps. Vou entrar aqui no meu container de novo, docker exec-it, o nome do meu container bash.

**[04:17]** E olha só o que aconteceu agora aqui. Eu não estou mais como usuário root. Tá? Então, obviamente, eu consigo ver os arquivos do meu projeto, mas apt update eu já não consigo mais. Por quê? Porque eu não tenho permissão, não sou usuário root. Teria que começar a usar sudo, apt update ou qualquer coisa desse tipo. Não tenho sudo aqui. Então, você começa a perceber que você vai limitando, né? Limitando o acesso para que os... que você vá deixando, no final das contas, o seu container cada vez mais seguro. Então, isso é uma prática mais recomendada, principalmente se você for trabalhar em ambiente de produção.

**[05:06]** Agora, aqui o que a gente está fazendo? A gente está criando um usuário. O que, dependendo da situação, a gente pode fazer e muita gente faz é o seguinte. O root, por padrão, ele é um usuário com ID 0. Ou seja, o ID 0 é o cara que pode fazer tudo. Dependendo da situação, o que você pode fazer? Você pode chegar e falar que o seu user é um cara com ID, sei lá, 1001. É um ID de porta alta, é um ID alto, não é um cara que é o root e eu também, de forma geral, consigo trabalhar. Uma coisa interessante também é que dependendo desse ID do usuário da sua máquina, host, se você conseguir pegar e usar ele com o mesmo ID que vai rodar no seu container, você raramente vai ter problemas de salvar um arquivo e ter compatibilidade de permissões.

**[05:57]** Às vezes acontece quem está usando principalmente o Windows, né? Porque você tem o ID da sua máquina, né? De usuário e tem o ID do container, se esses caras forem diferentes, eu não tenho permissão de gravar dentro do container, tá? Agora eu vou rodar esse cara da mesma forma, então deixa eu sair daqui, né? Deixa eu parar o meu programa aqui, né? Deixa eu remover containers docker rm removi o container e agora eu vou novamente executar essa parada servidor rodando, bonitão né, vou preciso, né, de dar um docker ps pra pegar o id do container, poderia dar um nome pro container pra não ficar fazendo isso o tempo inteiro, né?

**[06:47]** docker exec menos it o nome do container bash, e dessa vez eu vou ser um pouquinho mais esperto, né? menos menos rm, ah não, não o rm era pra ter feito lá na frente vamos lá, entrei aqui ele tá aqui por padrão ali com aquele meu usuário mynode, ah eu não dei o build né, por isso tá aparecendo tudo igual, pá docker rm-f não era pra tá aparecendo o meu mynode não, eu tenho que dar o build no cara docker build, novamente pra ele pegar essas minhas alterações vamos lá agora então deixa eu ver se eu tenho algum container rodando só pra garantir, não tenho então agora eu vou dar um um docker run aqui pra mim e agora antes daqui eu vou dar um menos menos rm, então quando esse meu container parar o que vai acontecer? ele vai ser removido automaticamente, tá?

**[07:40]** e eu vou dar um menos name, eu vou chamar ele de app node pra ficar um pouco mais fácil, e eu vou dar um menos name eu vou chamar ele de app node pra ficar um pouco mais fácil e eu acho que é menos menos name toda hora eu confundo com esse cara, menos menos name então vamos lá rodando na porta 3001 e agora fica mais fácil eu dou um docker exec menos it node app, é o nome do meu container app node vamos lá app node t, né? Node app, é o nome do meu container. App node. Vamos lá. App node. Bash. E agora, eu tenho aqui, ó, I have no name. Eu não tenho nenhum meu usuário, mas se eu entrar aqui, ó, eu tenho acesso aos meus caras. O que que eu sempre recomendo, galera? No final do dia, tá? Crie um usuário, define esse cara só pra garantir que esse cara ele não fique como root, tá?

**[08:31]** Agora, isso não significa que você não pode substituir o usuário na hora que você tá dando um docker run, tá? Isso é importante porque dependendo da situação você pode, eu acho que é menos u que você passa, e você pode trabalhar, eu acho que é menos u, galera. Deixa eu ver se é menos u root, app node, não, pera um pouquinho, menos, perdão, pera um pouquinho, perdão, pera aí. Menos ou menos rm, menos nem, aqui, vamos lá, começa a ficar cheio de parâ pera aí menos menos rm menos nem aqui vamos lá começa a ficar cheio de parâmetro e por isso que eu amo o docker compose então menos u root aqui pra mim vamos ver se vai rolar já tem container criado né vamos ver se vai rodou vou tentar entrar novamente no container e olha só voltei como root aqui isso só funcionou por quê?

**[09:34]** porque eu especifiquei na hora de dar o docker run mas obviamente quando você rodar sua aplicação em produção estiver rodando em qualquer lugar óbvio né, na hora que você for dar o docker run você não vai passar o root. Ele vai pegar o padrão da sua imagem. A não ser que você queira realmente falar pro seu container, ó, deixa eu deixar essa parada o mais desprotegida possível, aí você foca no usuário, tá? Mas fora isso, é mais do que importante que você entenda essas nuances aqui. Fechou? É isso

---

← [ARG vs ENV](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a03-arg-vs-env.md) · [Healthcheck dentro da propria imagem](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a05-healthcheck-dentro-da-propria-imagem.md) →
