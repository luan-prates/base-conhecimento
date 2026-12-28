---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 3
titulo: "Exemplo com Dockerfile proprio"
duracao: "13:29"
status: transcrita
conteudo_id: 14711
video_id: "537dfd1d-148d-4fd6-b230-42613f441873"
temas: []
---

# Exemplo com Dockerfile proprio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Exemplos com imagem pré-definidas](../m06-vscode-e-devcontainer/f403-m06-a02-exemplos-com-imagem-pre-definidas.md) · [Exemplo com Docker Compose proprio](../m06-vscode-e-devcontainer/f403-m06-a04-exemplo-com-docker-compose-proprio.md) →

## Transcrição revisada pela plataforma

Continuamos a nossa saga aqui do nosso Docker para desenvolvimento. Agora vamos fazer um exemplo manual usando um Dockerfile que a gente já tem. Porque vimos ali que trabalhar com uma imagem pré-definida, você apenas define o que você precisa. Ele pode criar um Dockerfile, um Docker Compose, se necessário, e aí você configura outras coisas, mas já está pronto.

Agora a gente vai trabalhar pegando a nossa aplicação. Se necessário, e aí você configura outras coisas, mas já está pronto. Agora a gente vai trabalhar pegando a nossa aplicação.

Eu vou trabalhar sempre nessa pastinha aqui, dev container. Vamos criar aqui, com um Dockerfile. E a gente não vai usar o Docker Compose nesse caso. Nós só vamos usar um Dockerfile.

Vamos supor que a gente estivesse criando aqui o nosso projeto. E aqui eu vou ter que pegar... vamos copiar esses arquivos: .gitignore, o Dockerfile e esses arquivos aqui também. Então, eu vou copiar eles para cá, porque eu acho que esses arquivos aqui seriam os mais importantes. O docker-compose a gente não vai utilizar, beleza.

E agora vamos fazer um Open Folder in Container. E eu vou apontar que a pastinha vai ser mais exemplos, Dev Container com Dockerfile, e pronto. E, agora vai ser diferente.

Se eu quiser aplicar, por exemplo, uma pré-definição com uma imagem Node ali, tem até um Node Compose ali e tal, enfim, eu consigo já pegar uma imagem padrão, e ele criaria ali o devcontainer e jogaria todos aqueles arquivos lá para dentro do container e eu consigo fazer a edição. Mas a gente está fazendo com o nosso Dockerfile.

Mais exemplos. Dev Container com Dockerfile. E eu coloco aqui. Ele já identificou que eu tenho um Dockerfile dev. Ele varre a pasta e vê o que é possível. E eu posso colocar ferramentas adicionais ou não. Não vou colocar nada agora. E nem o Dependabot. Então deixa ele fazer aqui o reboot dele.

Ele vai colocar a raiz ali da minha pasta como root aqui do meu container e vamos ver o que ele vai enxergar aqui, porque isso aqui é muito importante. Na hora que você sobe o DevContainer pela primeira vez, principalmente, acontecem alguns problemas ali e você não deve se desesperar pelo tanto de logs.

Eu coloquei ali para editar o arquivo de logs. Ele vai mostrar aqui para a gente qual foi o erro que aconteceu. Eu já meio que já sei o que aconteceu. Deve ter sido por causa do start.sh, que é aqui. O start.sh que eu esqueci de copiar esse camaradinha também.

Eu vou ter que voltar. Ele abriu a pasta somente com o Dockerfile. Está no Ubuntu de volta ali. Então eu vou abrir de novo o meu projeto. E aqui eu vou copiar o start.sh aqui para a raiz, porque eu acabo copiando. Ele faz o que tem que fazer.

Então, Open Folder in Container. Ele já criou a pastinha do devcontainer. Agora vai ser mais simples. Inclusive, vamos até ver aqui. E, de um Dockerfile existente, já apontou para o Dockerfile.

Dockerfile. Inclusive, eu não gostei disso aqui que ele está pegando... depois a gente corrige isso aqui. Open Folder in Container. E eu vou selecionar a minha pastinha. Agora ele vai reabrir. A gente sempre consegue acompanhar os logs.

Eu não tinha clicado aqui também, porque também foi muito rápido o erro. 

Mas aqui eu só tenho essa complicação porque eu estou querendo colocar tudo dentro do mesmo projeto. Então eu já tenho aqui o meu terminal, que vai ser um “bashzão”. Aqui é o Bash mesmo, porque eu não coloquei, mas já é um Bash que ele habilita cores, já é um Bash mais melhorado.

E sempre, depois eu tenho que desabilitar isso aqui, porque toda hora ele fica colocando esse Copilot aqui que eu não quero. Segundo que nós colocamos aqui no Docker dev, era para ele ter executado o start.sh. Então, ele acabaria executando o npm install e depois deixaria o container de pé como command desse container.

Está ali um /bin/sh -c, com echo, container, alguma coisa. A gente pode usar, para quem não está com o Copilot, um inspect aqui. Então, vou fazer um docker ps de novo, docker inspect, bc88. Eu consigo ver aqui.

E, na verdade, esse aqui é o comando que está iniciando o container. Ele está fazendo um echo e depois fica com um while sleep ali infinito, que mantém o container de pé. Ou seja, ele inseriu o comando padrão.

Isso aqui é algo intrínseco do DevContainer. Ele vai sobrescrever o seu command ali para poder manter sempre ele de pé, com aquela mesma lógica que a gente viu lá no começo do curso. Eu quero manter o container de pé para que eu escolha quando eu vou executar as coisas.

Eu consigo ver isso também aqui no Docker Desktop. Se eu vier aqui em inspect, está aqui. É até mais fácil para poder ver, enfim.

A gente vem aqui e faz um overrideCommand igual a false, porque essa opção da especificação do devcontainer é sempre true.

Sempre quando você fizer uma mudança no seu Dockerfile, no seu Docker Compose, ou no seu devcontainer.json, para que você veja essa mudança surtir efeito no container, você vai precisar fazer o rebuild. Inclusive, eu não sei se eu até desabilitei isso na minha IDE, mas quando você, às vezes, salva, ele mostra aqui a mensagenzinha. Acho que eu desabilitei isso. E ele já dá um link aqui para você poder fazer direto, mas a gente faz aqui o rebuild.

O que o rebuild, nesse caso, vai acabar fazendo? Ele monta a imagem de novo e vai montar o container. Mas nesse caso, como não teve nenhuma mudança na imagem, isso vai ser bem rápido.

Agora, vamos fazer a mesma coisa de novo. Docker ps. Estou com Docker Compose na minha cabeça. Inspect 0e62. Na minha cabeça inspect 0e62. E aqui em cima a gente já vai ver que, na verdade, o nosso start.sh... está vendo que, mesmo assim, ele ainda fica aqui fazendo a execução dele, mas o ponto é que agora nós temos o nosso start.sh como o executado ali.

Mesmo com essa configuração, o node_modules ainda não foi criado, mas ele executou aqui o start.sh. Vamos dar uma olhada aqui nos logs.

Vamos pegar aqui o container. Logs do set bb. Olha só, ele continua fazendo aquele echo dele lá. E ele executou o npm install, mas não tem o package.json.

Se eu faço aqui um inspect nesse container, nós vamos ver aqui na parte de mounts que ele está pegando a pasta de Docker para desenvolvimento e está fazendo essa configuração do volume. Ele está mandando para essa docker para desenvolvimento aqui.

Então, quando eu abro o terminal, na verdade ele está pegando o caminho mais exemplos, dev container, Dockerfile. Então, se eu quiser voltar, olha que interessante isso. Se eu quiser voltar aqui e fizer um ls, ele está pegando todos os arquivos, pegando tudo. Eu tenho acesso a todos esses arquivos, mas eu não tenho a minha workdir envolvida mais nesse processo. Por isso que eu não consigo fazer isso.

Eu vou ter que apontar aqui no devcontainer que é para ele usar o nosso diretório de trabalho e fazer o bind correto também.

A gente vai definir aqui a informação. Inclusive meu teclado aqui, bicho, voltei. Teclado aqui, bicho, voltei. A minha workspaceFolder vai ser /home/node/app. É como se a gente estivesse colocando a workdir para ele.

Mas eu quero também definir o workspaceMount. Inclusive até o Copilot me ajuda aqui até para não errar a sintaxe. Aqui é a configuração do volume. Então, eu coloco a source, que é a ${localWorkspaceFolder}, que é a variável ali que ele já tem o valor, que é o que ele está compartilhando, que vai ser justamente o caminho da minha pasta com Dockerfile, apontando para a minha workdir, com o type bind aqui.

Essa consistência cached é até legal, porque faz com que o sincronismo do volume, a máquina host lá, não vai receber em tempo tão hábil assim. Se demorar um pouquinho, não tem problema nenhum. Mas isso aqui nem precisava, a princípio.

E o que a gente vai fazer? Rebuild. Vamos fazer aqui o rebuild. A gente vai ver que isso vai mudar tudo.

Agora primeiro, né, ele vai checar..., eu não consegui encontrar a workspace porque ele fica armazenado com o que ele tinha antes. Então agora aqui eu chego, isso aqui só tem que fazer essa primeira vez. Eu coloco aqui /home/node/app. Vou tirar esse terminalzinho daqui. Pronto.

Eu tenho aqui os meus mesmos diretórios. Agora o node_modules foi gerado. Observe que interessante. Ele foi gerado.

E quando eu abro o meu terminal, eu estou dentro do /home/node/app. Então eu já consigo trabalhar aqui. Eu não tenho Git. Essas coisas teriam que ser habilitadas. Eu tenho um Bash, como eu falei, um pouco melhorado, mas faltam algumas ferramentas para que a gente possa tunar isso aqui.

Então, essa configuração aqui teve que ser feita exatamente porque nós temos um Dockerfile. Para o Docker Compose não vai precisar fazer esse workspaceMount, mas a gente já viu que ele existe aqui. Isso aqui é exatamente porque nós estamos usando o diretório de trabalho diferente do que ele determina, senão não vai fazer sentido.

Porque a gente já fez isso aqui. Tem que trabalhar com o /home/node/app. Então o diretório de trabalho tem que ser esse. Ele tem que fazer o mount da pasta local com essa parte.

E aqui a gente já tem a performance, porque eu estou editando sempre os arquivos dentro do container. Se eu fizer aqui, por exemplo, um teste.txt, eu vou ver que...

Vamos abrir aqui um novo terminal. Melhor, um novo terminal, não um novo VS Code. Docker para desenvolvimento. A gente vai ver aqui, está lá o teste.txt.

Então, sincronizou do container para a máquina. O que normalmente acontece é que a gente edita na nossa máquina e sincroniza para o container. O que acontece é que a gente edita na nossa máquina e sincroniza para o container.

Cadê a minha parte aqui? Então, até excluí o arquivo agora, porque é sincronia bidirecional.

E que a gente já teria um ambiente para poder começar com o nosso Dockerfile. Às vezes você tem só o Dockerfile, não quer incluir outras coisas, você pode usar o DevContainer também. Mas esse é mais usual, normalmente você tem ali um Docker Compose para poder melhorar o seu ambiente.

A gente vai ver isso também durante as aulas, mas a gente aprendeu aqui três especificações, que esse aqui para poder permanecer o nosso command e para fazer um bind específico segundo a pasta que a gente está trabalhando.

## Transcrição

**[00:00]** Tá, beleza? Continuamos a nossa saga aqui do nosso Docker para desenvolvimento. Agora vamos fazer um exemplo manual usando um Dockerfile que a gente já tem. Porque vimos ali que trabalhar com uma imagem pré-definida, você apenas define o que você precisa. Ele pode criar um Dockerfile, um Docker Compose, se necessário, e aí você configura outras coisas, mas já está pronto. Agora a gente vai trabalhar pegando a nossa aplicação. se necessário e aí você configura outras coisas, mas já está pronto. Agora a gente vai trabalhar pegando a nossa aplicação. Então, eu vou trabalhar sempre nessa pastinha aqui, dev container. Vamos criar aqui com um docker file. E a gente não vai usar a docker compose nesse caso. Nós só vamos usar um docker file. Então, vamos supor que a gente estivesse criando aqui o nosso projeto, né?

**[00:52]** Aí aqui, eu vou ter que pegar... Vamos copiar esses arquivos, git ignore, o Dockerfile e esses arquivos aqui também. Então, eu vou copiar eles para cá, porque eu acho que esses arquivos aqui seriam os mais importantes. Os docker compositing a gente não vai utilizar, beleza. Então, show de bola. Aí agora vamos fazer um open folder em container. Aí eu vou apontar que a pastinha vai ser mais exemplos, Dev Container com Dockerfile e pronto. Aí, agora vai ser diferente. Se eu quiser aplicar, por exemplo, uma pré-definição com uma imagem Node ali, tem até um Node Compost ali e tal, enfim, eu consigo já pegar uma imagem padrão, aí ele criaria ali o dev container e jogaria todos aqueles arquivos lá para dentro do container e eu consigo fazer a edição.

**[01:51]** Mas a gente está fazendo com o nosso Dockerfile, né? Então, vamos lá. Mais exemplos. Devcontainer com Dockerfile. E aí eu coloco aqui. Ele já identificou que eu tenho um dockerfile dev, ele varre a pasta e vê o que é possível. Aí eu posso colocar ferramentas adicionais ou não, não vou colocar nada agora e nem o dependabot, então deixa ele fazer aqui o reboot dele. Então ele vai colocar a raiz ali da minha pasta como root aqui do meu container e vamos ver o que ele vai enxergar aqui porque isso aqui é muito importante. Na hora que você sobe o dev container pela primeira vez principalmente acontece alguns problemas ali e você não deve se desesperar pelo tanto de logs. Então eu coloquei ali o editar o arquivo de logs, ele vai mostrar aqui pra gente qual o erro que aconteceu. Eu já, meio que já sei o que aconteceu, deve ter sido por causa do start sh, que é aqui, o start sh o start sh que eu esqueci de copiar esse camaradinha também, então eu vou ter que voltar ele abriu a pasta somente com o Dockerfile.

**[03:07]** Está no Ubuntu de volta ali. Então eu vou abrir de novo o meu projeto. Aí aqui eu vou copiar o start. O start. SH aqui para a raiz. Porque eu acabo copiando. Ele faz o que tem que fazer, né? Então, Open Folding Container. Ele já criou a pastinha do Dev Container. Então, agora vai ser mais simples. Inclusive, vamos até ver aqui, ó. Aí, de um Dockerfile existente, já apontou ali pro Dockerfile. dockerfile inclusive eu não gostei disso aqui que ele está pegando se ele está pegando da depois a gente corrige isso aqui open folder container aí eu vou selecionar a minha pastinha beleza agora ele vai reabrir a gente sempre consegue acompanhar os logs Eu não tinha clicado aqui também porque também foi muito rápido o erro Show de bola Mas aqui eu só tenho essa complicação Porque eu estou querendo colocar tudo dentro do mesmo projeto Então eu já tenho aqui o meu terminal Que vai ser um bashzão Aqui é o bash mesmo porque eu não coloquei, mas já é um bash que ele habilita cores, já é um bash mais melhorado, e sempre, depois eu tenho que desabilitar isso aqui, porque toda hora ele fica colocando esse copilot aqui que eu não quero.

**[04:39]** Segundo que nós colocamos aqui no docker dev, era pra ele ter executado o start sh, então ele acabaria executando o npm install e depois deixaria o container de pé. como command desse container. Está ali um bin, sh-c, com echo, co, container, alguma coisa. A gente pode usar, para quem não está com o copilot, um inspect aqui. Então, vou fazer um docker ps de novo, docker inspect, bc88 eu consigo ver aqui e na verdade esse aqui é o comando que está iniciando o container, ele está fazendo um echo e depois fica com um while sleep ali infinito que mantém o container de pé, ou seja, ele incidiu no comando padrão.

**[05:46]** Isso aqui é algo intrínseco do DevContainer. Ele vai sobrescrever o seu command ali para poder manter sempre ele de pé, com aquela sempre lógica que a gente viu lá no começo do curso. Eu quero manter o container de pé para que eu escolha quando eu vou executar as coisas. Eu consigo ver isso também aqui no Docker Desktop, se eu vim aqui em inspect, tá aqui. É até mais fácil pra poder ver, enfim. Então, a gente vem aqui e faz um overwrite command igual a false, porque essa opção da especificação do dev container é sempre true. Sempre quando você fizer uma mudança no seu docker file, no seu docker compose, ou no seu dev container json, para que você veja essa mudança surtir efeito no container, você vai precisar fazer o rebuild, tá? Inclusive, eu não sei se eu até desabilitei isso da minha ideia, mas quando você, às vezes, salva, ele mostra aqui a mensagenzinha, acho que eu desabilitei isso.

**[06:56]** Aí ele já, né, dá um link aqui pra você poder fazer direto, mas a gente faz aqui o rebuild. Então, o que o rebuild, nesse caso, vai acabar fazendo? Ele monta a imagem de novo e vai montar o container. Mas nesse caso, como não teve nenhuma mudança na imagem, isso vai ser bem rápido. Agora, vamos fazer a mesma coisa de novo. Docker Compose, ou melhor, Docker PS, estou com Docker Compose na minha cabeça. Inspect 0e62. na minha cabeça inspect 0 e 62 aí aqui em cima a gente já vai ver que o tail melhor, que o tail, não, que na verdade o nosso start sh tá vendo que mesmo assim ele ainda fica aqui fazendo a execução dele mas o ponto é que agora nós temos o nosso start sh como o executado ali.

**[07:50]** Mesmo com essa configuração, a NodeMods ainda não foi criada, mas ele executou aqui o StartSH. Vamos dar uma olhada aqui nos logs. Vamos pegar aqui o container. Logs do set BB. Olha só. Ele continua fazendo aquele echo dele lá. logs do set bb olha só ele continua fazendo aquele echo dele lá e ele executou o npm install mas não tem o package json se eu faço aqui um inspect nesse container nós vamos ver aqui na parte de mounts que ele está pegando a pasta de docker para desenvolvimento e está fazendo, essa aqui fazendo uma configuração do volume, ele está mandando para essa docker para desenvolvimento aqui. Então, quando eu abro terminal na verdade ele está pegando o caminho mais exemplos, dev container, docker file, então se eu quiser voltar, olha que interessante isso, né?

**[08:50]** Se eu quiser voltar aqui e fizer um ls, ele está pegando todos os arquivos, pegando tudo. Eu tenho acesso a todos esses arquivos, mas eu não tenho a minha workdir envolvida mais nesse processo. Por isso que eu não consigo fazer isso. Então eu vou ter que apontar aqui no DevContainer, que é para ele usar o nosso diretório de trabalho e fazer o bind correto também. Então a gente vai definir aqui a informação, inclusive meu teclado aqui, bicho, voltei. teclado aqui, bicho, voltei a minha workspace folder vai ser barra home, barra node, barra app é como se a gente estivesse colocando a workdir pra ele, mas aí eu quero também definir o workmount, inclusive até o copilot me ajuda aqui até pra não errar a sintaxe aqui é a configuração do volume.

**[09:46]** Então, eu coloco a source, que é a workspace folder local, local space folder, que é a variável ali que ele já tem o valor, que é o que ele está compartilhando, que vai ser justamente o caminho da minha pasta com dockerfile, apontando para a minha odir com o type bound aqui, essa consistência cache é até legal porque faz com que o sincronismo do volume, a máquina host lá não vai receber em tempo tão hábil assim, se demorar um pouquinho não tem problema nenhum, mas isso aqui nem precisava a princípio aí o que a gente vai fazer? Rebuild vamos fazer aqui o rebuild a gente vai ver que isso vai mudar tudo agora primeiro, né, ele vai chear, ô, eu não consegui encontrar a workspace porque ele fica armazenado com o que ele tinha antes, então agora aqui eu chego, isso aqui só tem que fazer essa primeira vez então eu coloco aqui barra home, barra node, barra app.

**[10:57]** Vou tirar esse terminalzinho daqui, pronto. Então eu tenho aqui os meus mesmos diretórios. Agora a NodeMods foi gerada, olha que interessante, né? Ela foi gerada. E quando eu abro o meu terminal, eu estou dentro do home barra node barra app, né? Então eu já consigo trabalhar aqui. Eu não tenho Git, tá? Essas coisas teriam que ser habilitadas, eu tenho um Bash, como eu falei, um pouco melhorado, mas faltam algumas ferramentas para que a gente possa tunar isso aqui. Então, essa configuração aqui teve que ser feita exatamente porque nós temos um Dockerfile, para o Docker Compose não vai precisar fazer esse workspace mount, mas a gente já viu que ele existe aqui.

**[11:50]** Isso aqui é exatamente porque nós estamos usando o diretório de trabalho diferente do que ele determina, senão não vai fazer sentido. Porque a gente já fez isso aqui, tem que trabalhar com o //home, //node, //app. Então o diretório de trabalho tem que ser esse, ele tem que fazer o mount da pasta local com essa parte. E aqui a gente já tem a performance, porque eu estou editando sempre os arquivos dentro do container. Se eu fizer aqui, por exemplo, um teste txt, eu vou ver que... vamos abrir aqui um novo terminal. Melhor, um novo terminal, não um novo VS Code, docker para desenvolvimento, a gente vai ver aqui, está lá o teste TXT. Então sincronizou do container para a máquina, o que normalmente acontece é que a gente edita na nossa máquina e sincroniza para o container.

**[12:44]** O que acontece é que a gente edita na nossa máquina e sincroniza para o container. Cadê a minha parte aqui? Então, até excluí o arquivo agora, porque é sincronia bidirecional. E que a gente já teria um ambiente para poder começar com o nosso Dockerfile. Às vezes você tem só o Dockerfile, não quer incluir outras coisas, você pode usar o DevContainer também, mas esse é mais mais usual, normalmente você tem ali um docker compose pra poder melhorar o seu ambiente, a gente vai ver isso também durante as aulas, mas a gente aprendeu aqui, ó, três especificações que, né, esse aqui pra poder permanecer o nosso comando e pra fazer um bind específico segundo a pasta que a gente tá trabalhando. Maravil

---

← [Exemplos com imagem pré-definidas](../m06-vscode-e-devcontainer/f403-m06-a02-exemplos-com-imagem-pre-definidas.md) · [Exemplo com Docker Compose proprio](../m06-vscode-e-devcontainer/f403-m06-a04-exemplo-com-docker-compose-proprio.md) →
