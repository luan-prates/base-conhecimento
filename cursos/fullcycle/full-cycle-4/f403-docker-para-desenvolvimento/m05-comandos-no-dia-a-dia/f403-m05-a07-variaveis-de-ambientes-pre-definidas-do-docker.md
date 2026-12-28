---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 7
titulo: "Variáveis de ambientes pre-definidas do Docker Compose"
duracao: "10:54"
status: transcrita
conteudo_id: 14708
video_id: "90c92fd5-0e36-466d-b907-df64c235f867"
temas: []
---

# Variáveis de ambientes pre-definidas do Docker Compose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Docker compose config](../m05-comandos-no-dia-a-dia/f403-m05-a06-docker-compose-config.md) · [Copiando arquivos de e para os containers](../m05-comandos-no-dia-a-dia/f403-m05-a08-copiando-arquivos-de-e-para-os-containers.md) →

## Transcrição revisada pela plataforma

Continuando essa saga aqui do nosso Docker para desenvolvimento, agora nós vamos resolver muitas vezes a dificuldade que a gente tem para poder rodar os comandos ali com o Docker Compose, mandando passar aquelas várias opções ali. Mas, às vezes, até no dia a dia de trabalho pode ficar um pouco chato para você poder lembrar e ficar mexendo com vários projetos.

Nessa aula aqui, nós vamos simplificar essas várias opções que a gente foi usando durante as aulas. Então, eu estou pegando aqui o link da documentação do Docker, que existem algumas variáveis pré-definidas aqui com o docker-compose. São essas variáveis, é muita coisa. Nós temos...

Vou pegar aqui o que a gente está utilizando para focar exatamente no que seria mais importante. Eu posso definir a variável COMPOSE_FILE, que nós já vimos, os profiles, o project name também. Só essas três aqui já são importantes para poder tornar a execução dos nossos comandos mais simples.

Nós já vimos que, se eu chegar e fizer um export do COMPOSE_FILE para o meu arquivo, eu posso fazer agora docker compose up, fazer up -d para liberar o meu terminal. Então, agora eu não preciso fazer mais aquele comando grande da forma que era. Eu posso fazer qualquer coisa agora, sempre utilizando o comando mais simples. Isso aqui adianta muito a vida.

E eu posso fazer o export, por exemplo, também do project name, dos profiles. E claro que vem uma outra questão, porque toda vez que eu abrir a minha IDE ou abrir uma nova instância de terminal, eu tenho que ficar setando essas variáveis para que eu tenha essa facilidade.

Então, nós temos duas formas para poder organizar isso muito bem. A primeira delas que eu vou mostrar, essa é um recurso exatamente do VS Code, mas outras IDEs também têm. A gente pode criar aqui, deixa eu minimizar tudo para poder ficar mais fácil, eu vou criar o .vscode, que é a pastinha de configuração aqui do projeto, e o settings.json.

Aqui eu posso criar configurações de terminais. Como eu estou no Linux, eu vou colocar assim terminal.integrated.profiles.linux. Se você estiver no caso do Windows, você vai usar Linux também porque você está usando o WSL. No caso do Mac, vai ser mac ali no final.

E vamos supor que eu queira criar aqui um profile em que eu vou apontar o meu path. Como eu estou usando o Zsh e não o Bash, então eu vou colocar aqui env, e aí vou colocar aquela variável, COMPOSE_FILE, e eu aponto para o arquivo. Eu achei estranho que ele não mostrou o autocomplete que ele acaba mostrando. Eu coloquei aqui errado, settings no plural, na verdade settings no plural de forma minúscula, lowercase.

Agora, na hora que eu abrir aqui, ó, ele vai mostrar o dev para mim. Ele já logou aqui no meu terminal. Se eu fizer um echo no COMPOSE_FILE, está lá. Agora eu já posso... deixa eu ver se eu não estou rodando aqui no outro... não, não estou rodando não. COMPOSE_FILE está lá.

Então agora eu já posso... deixa eu ver se eu não estou rodando aqui no outro... não, não estou rodando não. Esse aqui que eu estou... está certo, é porque a variável está atribuída. Agora é só fazer o docker compose up.

Isso aqui é muito legal. Só que eu fiz errado aqui, que eu fui pegar da... tem que matar o terminal e abrir um novo. Tem o a lá no YAML. Ah, eu loguei com o terminal padrão. Então aqui, docker compose up.

E... espere, deixa eu logar de novo. O que ele... deveria... já dar certinho aqui para mim. Deixa eu fazer um echo no COMPOSE_FILE. Eu vou ter que matar isso aqui, matar esse aqui, vamos abrir do zero, para ver se ele carregou.

Ele ainda está, porque esse profile aqui está definido. Vamos fazer o seguinte, eu vou colocar aqui dev1. E ele volta, ele na verdade atualiza. Então agora deve até ser bom ter acontecido erro para você saber como resolver.

E pronto, agora ele vai subir. Inclusive, tem outros containers ali que ele está falando que são renomeados, enfim, isso aqui é outra coisa que seria para poder fazer a remoção. Mas eu acho que eu estou rodando coisa... ah, não, não estou rodando não. Achei que eu estava rodando porque ele estava demorando para poder responder. Ou tinha já matado.

Pronto. Então eu consigo criar vários profiles. Já que eu tenho um de teste também, e eu faço a mesma coisa e coloco aqui teste. Eu posso definir outras variáveis aqui. Eu posso pegar lá do profile, às vezes tem um profile que eu já quero colocar aqui por padrão.

Mas aqui, para desenvolvimento, eu não tenho nenhum profile padrão, já é o global sem nada. E o de teste também é a mesma coisa. Então, por exemplo, se eu quisesse fazer aqui um debug, ficaria mais fácil. Eu colocaria aqui o profile só debug up. O comando fica bem mais simples.

Essa aqui é uma forma com a sua IDE. Cada IDE vai ter a sua configuração. Você inicia ali o terminal já com a variável de ambiente. Aquele docker-compose que eu estava rodando com outro terminal. Deixa eu parar esse aqui. Vamos abrir um novo.

Deixa eu só garantir que não tem nada rodando. Ah, tem coisa rodando aqui. Então eu não tinha parado. Vamos parar tudo aqui, só para poder evitar problemas. E é boa vontade dele matar ali o log em web1.

Então, posso fazer aqui um up normalmente, enfim. E eu consigo fazer aqui via terminal. Mas eu consigo também, antes de a gente ir para essa outra opção, você poderia colocar uma opção assim terminal.integrated.defaultProfile para o Linux aqui. Vamos supor que fosse o dev. Ele já abriria sempre como dev, com um padrão aqui, porque o meu padrão não teria nenhuma das variáveis.

Mas eu vou deixar isso aqui comentado, até mesmo para que a gente não use essa opção, e eu vou sair daqui. Mas eu posso pegar a própria variável de ambiente que eu tenho aqui e fazer essa definição. Então eu posso colocar COMPOSE_FILE, e eu posso apontar aqui mais de um.

Eu tenho várias opções para lidar com essas variáveis aqui. Então, vamos colocar assim. E aqui eu vou colocar o override, só para poder lembrar que eu posso trabalhar com mais de uma. E quando você está rodando ali na pasta o Docker Compose, ele vai tentar achar o .env.

Se eu rodar isso aqui... env. Então, se eu rodar isso aqui, ele tentou pegar ali o .env sem o .yml com a. Essa opção aqui é mais flexível, porque você pode abrir o terminal, porque aqui você acaba atribuindo algumas opções, tem que ficar passando outras.

E aqui você pode mudar, no caso do docker, profiles é profiles, sempre me esquecendo se é singular, acho que é no plural, profiles exatamente. Então aqui eu posso colocar o profile de debug. Como poderia colocar o profile de nginx também, entre vírgula ali.

Então, vamos ver. Olha só, ele está subindo o nginx, o web2, subiu aqui o phpMyAdmin também. Vamos só fazer aqui um docker compose ps. Agora fica muito mais simples. MySQL, nginx, phpMyAdmin, está tudo aqui.

Você pode controlar com as suas próprias variáveis de ambiente. Enfim, variável de ambiente tem como a gente atribuir de várias maneiras. Da mesma forma que você consegue também com o project name. Você pode chegar ali e colocar PROJECT_NAME, vai ser igual a xto da vida.

Eu vou deixar isso aqui comentado também, para que vocês possam brincar à vontade. Mas nós temos outras opções. Elas acabam alterando sempre alguma coisa ali no Docker Compose, mas é importante conhecer isso aqui. Isso aqui dá uma outra dinâmica de trabalho.

A gente sofreu até o momento para poder ficar rodando aqueles comandos ali, mas é importante que a gente saiba como as coisas funcionam. E depois a gente acaba fazendo a organização. É assim essa questão aqui.

Principalmente, se você às vezes tiver pessoas usando IDEs diferentes, prover com variáveis de ambiente aqui já deixa pelo menos um exemplo. Poderia deixar isso aqui como exemplo. Cada um poderia usar a sua IDE preferida lá.

E faz a combinação das variáveis como for e torna o trabalho melhor. Porque ficar executando sempre com "-f", "-profile", "-p", lá do project, é complicado sempre. Você abre um novo terminal, tem que digitar uma dissertação.

Obviamente, são muitos comandos para poder satisfazer as necessidades, mas a gente pode simplificar isso daí.

Vamos seguir a nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando essa saga aqui do nosso Docker para desenvolvimento, agora nós vamos resolver muitas vezes da dificuldade que a gente tem para poder rodar os comandos ali com o Docker Compose, manda passar aquelas várias opções ali. Mas às vezes até no dia a dia de trabalho pode ficar um pouco chatinho para você poder lembrar e ficar mexendo com vários projetos. Então, nessa aula aqui nós vamos simplificar essas várias opções que a gente foi usando durante as aulas. Então, eu estou pegando aqui o link da documentação do doc, que existem algumas variáveis pré-definidas aqui com o docker-compose, são essas variáveis, é muita coisa.

**[00:48]** Nós temos... Vou pegar aqui o que a gente está utilizando para focar exatamente no que seria mais importante. Eu posso definir a variável compose-file que nós já vimos, os perfis, o project name também, só essas três aqui já são importantes para poder tornar a execução dos nossos comandos mais simples. Então, nós já vimos que se eu chegar e fizer um export compose file para o meu arquivo, eu posso fazer agora docker compose up, fazer up menos d para liberar o meu arquivo, eu posso fazer agora docker compose up, fazer up menos d para liberar o meu terminal então agora eu não preciso fazer mais aquele comando grande da forma que é eu posso fazer qualquer coisa agora, sempre utilizando o comando mais simples, então isso aqui adianta muito a vida, e aí eu posso fazer o export, por exemplo, também do project name, dos profiles.

**[01:49]** E claro que aí vem uma outra questão, porque toda vez que eu abrir a minha IDE ou abrir uma nova instância de terminal, eu tenho que ficar setando essas variáveis para que eu tivesse essa facilidade. Então, nós temos duas formas para poder organizar isso muito bem. A primeira delas que eu vou mostrar, essa é um recurso exatamente do VS Code, mas que outras ideias também tem. A gente pode criar aqui, deixa eu minimizar tudo para poder ficar mais fácil, eu vou criar o .vscode, que é a pastinha de configuração aqui do projeto e o settings.json show de bola, então aqui eu posso criar configurações de terminais como eu estou no Linux, eu vou colocar assim terminal integrated, ele está colocando ali como Linux, na verdade não vou colocar profiles.linux se você tiver, no caso do windows, você vai usar linux também porque você está usando o wsl, no caso do mac vai ser mac ali no final aí vamos supor que eu queira criar aqui um perfil em que eu vou apontar o meu path, como eu estou usando o zshell e não o bash, então eu vou colocar aqui env e aí

**[03:30]** vou colocar aquela variável, docker compose file e aí eu aponto para o arquivo eu achei estranho que ele não mostrou o autocomplete que ele acaba mostrando, eu coloquei aqui errado, settings no plural, na verdade settings no plural de forma minúscula, né, lowercase. Então agora na hora que eu abrir aqui, ó, ele vai mostrar o dev pra mim. Então ele já logou aqui no meu terminal, se eu fizer um echo no compose file, tá lá. Então agora eu já posso, deixa eu ver se eu não tô rodando aqui no outro, não, não tô rodando não, né. ComposeFile tá lá. Então agora eu já posso... deixa eu ver se eu não tô rodando aqui no outro... não, não tô rodando não. Esse aqui que eu tô... tá certo, é porque a variável tá atribuída. Então agora é só fazer o docker-compose-up. Isso aqui é muito legal. Só que eu fiz errado aqui, que eu fui pegar da... Tem que matar o terminal e abrir um novo. Tem o A lá no YAML, né?

**[04:30]** Peraí. Ah, eu loguei com o terminal padrão. Então aqui, docker compose up. E... Peraí, deixa eu logar de novo. O que ele... deveria... Já dá certinho aqui pra mim, deixa eu fazer um docker-compose-file. Eu vou ter que matar isso aqui, matar esse aqui, vamos abrir do zero. Pra ver se ele carregou. Ele ainda está, porque esse perfil aqui está definido, vamos fazer o seguinte, eu vou colocar aqui dev1, aí ele volta, ele na verdade atualiza. então agora deve até bom ter acontecido erro você saiba como resolver então pronto agora ele vai subir então inclusive tem outros containers ali que ele tá falando que são renomeados enfim isso aqui é outra coisa que seria para poder fazer a remoção. Mas eu acho que eu estou rodando coisa...

**[05:50]** Ah não, não estou rodando não. Achei que eu estava rodando porque ele estava demorando para poder responder. Ou tinha já matado. Pronto, então eu consigo criar vários perfis. Já que eu tenho um de teste também, então eu faço a mesma coisa e coloco aqui teste. Eu posso definir outras variáveis aqui, eu posso pegar lá do profile, às vezes tem um profile que eu já quero colocar aqui por padrão, mas aqui para desenvolvimento eu não tenho nenhum profile padrão, já é o global sem nada, e o de teste também é a mesma coisa. Então, por exemplo, se eu quisesse fazer aqui um debug, ficaria mais fácil, né? Eu colocaria aqui o profile só debug up. O comando fica bem mais simples. Então, essa aqui é uma forma com a sua ideia. Cada ideia vai ter a sua configuração. Você inicia ali o terminal já com a variável de ambiente, aquele Deusica que eu estava rodando com outro terminal, né?

**[06:44]** Deixa eu parar esse aqui. Vamos abrir um novo. Deixa eu só garantir que não tem nada rodando. Ah, tem coisa rodando aqui, né? Então, eu não tinha parado. Vamos parar tudo aqui. Só pra poder evitar problemas. E é boa vontade dele matar ali o-lo em web1 beleza, então posso fazer aqui um up normalmente enfim, então eu consigo fazer aqui via terminal mas eu consigo também antes de a gente ir para essa outra opção você poderia colocar uma opção assim terminal.integrated.defaultprofile para o Linux aqui, vamos supor que fosse o dev, né?

**[07:32]** Então ele já abriria sempre como dev, com um padrão aqui, porque o meu padrão não teria nenhuma das variáveis, tá? Mas eu vou deixar isso aqui comentado até mesmo para que a gente não use essa opção e eu vou sair daqui. Mas eu posso pegar o próprio variável de ambientes que eu tenho aqui e fazer essa definição, então eu posso colocar docker-compose-file, aí eu posso apontar aqui mais de um, eu tenho várias opções para lidar com essas variáveis aqui. Então, vamos colocar assim. E aqui eu vou colocar o override só para poder lembrar que eu posso trabalhar com mais de uma. Então, quando você está rodando ali na pasta o Docker Compose, ele vai tentar achar o Envy.

**[08:21]** Então, se eu rodar isso aqui... env. Então se eu rodar isso aqui, ele tentou pegar ali o env sem o eml com a, então olha só que legal. Essa opção aqui é mais flexível, porque você pode abrir o terminal, porque aqui você acaba atribuindo algumas opções, tem que ficar passando outras e aqui você pode mudar no caso do docker profiles é profile, sempre me esquecendo singular, acho que é no plural, profiles exatamente, então aqui eu posso colocar o perfil de debug, tá como poderia colocar o perfil de Nginx também, entre vírgula ali, ó. Então, vamos ver.

**[09:11]** Olha só, ele tá subindo o Nginx, o Web2, aí subiu aqui o PHP MyAdmin também. Vamos só fazer aqui um docker-compose.ps, agora fica muito mais simples, né? mais-ql, indenex, phpMyAdmin, tá tudo aqui. Então você pode controlar com as suas próprias variáveis de ambiente, enfim, variável de ambiente tem como a gente atribuir de várias maneiras, da mesma forma que você consegue também com o project name, você pode chegar ali e colocar project name, vai ser igual a xTO da vida, eu vou deixar isso aqui comentado também que vocês podem brincar a vontade, mas nós temos outras opções, elas acabam alterando sempre alguma coisa ali no Docker Compose, mas é importante conhecer isso aqui isso aqui dá uma outra dinâmica de trabalho, a gente sofreu até o momento para poder ficar rodando aqueles comandos ali, mas é importante que a gente saiba como que as coisas funcionam e depois a gente acaba fazendo a organização. É assim, essa questão aqui, principalmente, se você às vezes tiver as pessoas usando ideias diferentes, prover com variáveis de ambiente, aqui já deixa pelo menos um exemplo, né? Poderia deixar isso aqui no exemplo, cada um poderia usar a sua ideia preferida lá.

**[10:33]** E aí faz a combinação das variáveis como for e torna o trabalho melhor, né? Porque ficar executando sempre com "-f", "-profile", "-p", lá do project é complicado sempre. Você abre um novo terminal, tem que digitar uma dissertação. Obviamente são muitos comandos para poder satisfazer as necessidades, mas a gente pode simplificar isso daí. Então maravilha, pessoal. Então vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Docker compose config](../m05-comandos-no-dia-a-dia/f403-m05-a06-docker-compose-config.md) · [Copiando arquivos de e para os containers](../m05-comandos-no-dia-a-dia/f403-m05-a08-copiando-arquivos-de-e-para-os-containers.md) →
