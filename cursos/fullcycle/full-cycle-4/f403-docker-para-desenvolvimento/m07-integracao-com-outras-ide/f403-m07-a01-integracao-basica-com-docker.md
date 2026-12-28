---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Integração com outras IDE"
aula: 1
titulo: "Integracao básica com Docker"
duracao: "07:06"
status: transcrita
conteudo_id: 14724
video_id: "c5f57ed0-e25c-401f-9b6a-e772038c1ef3"
temas: []
---

# Integracao básica com Docker

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Integração com outras IDE](f403-m07-integracao-com-outras-ide.md)

← [Github Codespaces](../m06-vscode-e-devcontainer/f403-m06-a14-github-codespaces.md) · [Dev container em IDE da JetBrains](../m07-integracao-com-outras-ide/f403-m07-a02-dev-container-em-ide-da-jetbrains.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos a passar aqui o nosso Docker para desenvolvimento. Agora nós vamos falar sobre o Docker em outras IDEs, porque com certeza você vai acabar usando, você às vezes usa outras IDEs para poder desenvolver. Então, o meu intuito aqui não é mostrar todas as IDEs, porque isso não é possível, mas é dar uma ideia, um caminho de como que você tem que fazer para a sua ideia ficar adaptada ou tentar fazer ela ficar mais integrada possível com o container. Então, bora lá. Eu estou utilizando aqui uma ideia e vou utilizar o WebStorm como referência, mas muitas coisas que eu falar aqui servem para todas as outras ideias também.

**[00:47]** Começando pelo ponto para quem está aí no Windows, independente do Docker, abra as novas versões das ideias da JetBrains, permite que você tenha o modo remote WSL. Então faça isso do mesmo jeito. Você faz aqui um open na verdade não é aqui é remote tem uma parte de remote você abre o a IDE, vai ter aqui remote development, conecta lá no WSL abre o projeto, ele fica com esse Ubuntu aqui, né? Pra quem tá no Windows tem que ser dessa forma mas a integração que normalmente ele fica com esse Ubuntu aqui, né, pra quem tá no Windows tem que ser dessa forma. Mas a integração que normalmente cada IDE que se dispõe a trabalhar com Docker vai ter é algo do tipo aqui, ó, vou na parte de Settings, digitando Docker aqui em cima, aí tem a parte aqui, ó, Docker, né.

**[01:42]** Então eu estou aqui selecionado, aqui, ó, Docker, né? Então eu estou aqui selecionado eu já tinha criado antes aqui da aula, essa parte de Docker, através de um Unix socket, né? Porque eu estou com essa integração dentro do próprio WSL, mas se você estiver até fora vai aparecer aqui o Docker Desktop, utilizando o npipe, que é uma outra forma que você acessa o processo do daemon. Mas faça essa integração aqui porque isso aqui vai ter na maioria das IDEs que se integram com o Docker. Uma vez que você tem isso, aqui na hora que você abre questão aqui de services você consegue ver os seus containers, fazer a execução deles, por exemplo, aquele com docker-compose, eu consigo chegar aqui fazer o start dele entrar no terminal e coisas assim o que a gente já viu aqui durante o curso mas além disso o que é gente já viu aqui durante o curso.

**[02:50]** Mas, além disso, o que é mais importante, porque a IDE, ela, de certa forma, precisa conhecer o runtime, a linguagem de programação que você está rodando. Então, aqui no caso do WebStorm, eu vou digitar aqui Node, que ele vai mostrar aqui a parte de languages e frameworks. Então, eu tenho aqui Node.js. É interessante que ele tem acesso ao path do Node, ele não conhece aqui para esse projeto que eu estou aberto, que é justamente o projeto do curso, então ele até viu que eu estou usando o nvm que é o Node local meu versionado, mas aí eu posso adicionar um novo remoto, porque o container está rodando totalmente isolado. Aí aqui eu posso pegar o Docker Compose, que eu coloquei ali, e eu tenho que selecionar aqui o arquivo de dev aqui.

**[03:42]** de dev aqui. Pronto. E aí, o meu serviço aqui vai ser web1, né? Posso definir as variáveis de ambiente e tudo mais. E aí, pronto. Aí, quando eu fizer isso aqui, eu já tenho a minha configuração do node, inclusive ele até me permite selecionar aqui esses gerenciadores de pacotes. Dessa forma, para o Node aqui até que a gente não tem muitas opções quando seleciona essa parte aqui, mas por exemplo, um Python da vida, quando você seleciona o Python lá dentro do seu container, por exemplo, um Python da vida, quando você seleciona o Python lá dentro do seu container, o lugar do Python certinho, ele vai mostrar aqui abaixo todas as bibliotecas que estão ligadas ali com o próprio Python e etc.

**[04:34]** Uma vez que ele já faz isso, aí você já tem um autocomplete. A IDE, de certa forma, consegue enxergar lá dentro do container. Então, essa aqui seria uma integração básica, né? E obviamente seria interessante de chegar aqui no Docker para desenvolvimento, né? Na verdade ele já rodou, né? Quando eu coloquei ali e tal. Deixa eu até ver se ele rodou ou não. Se ele não rodou. Então eu teria que chegar aqui e fazer aqui um start out ele iniciou o web web1 o engine next, é porque eu coloquei um start out, deixa eu ver como ele inicia isso aqui ele está iniciando...

**[05:32]** Esses containers aqui tem como fazer o stop, né? Fiz o stop de todo mundo. Ele não quer parar. Ou ele parou e a ideia não viu. Aí depende aqui da integração, né? Mas a gente iniciaria ali os containers, você começa a desenvolver, ele vai conseguir enxergar lá dentro do container para poder te dar um autocomplete. Isso aí já é suficiente. Então, você vai encontrar isso em outras ideias, seja um eclipse da vida, as outras ideias da JetBrains é sempre a mesma coisa. Você vai ali em linguagens e frameworks e vai ter o suporte da sua linguagem aqui, no caso do Node aqui, né?

**[06:25]** Então, essa é a integração mínima para que você tenha um bom suporte. Se você não fizer isso, eu vou chegar aqui no arquivo index.js, na hora que eu for editar, fazer um require, alguma coisa aqui, ele não vai conseguir me dar o autocomplete, né? Vou colocar epic, ele não vai conseguir me dar Isso que ele está me dando aqui E por conta dessa integração E obviamente por conta de ver a NodeModules também Tá Mas show de bola pessoal Na próxima aula nós vamos ter aqui A integração também com o DevContainer Aqui na IDEA de JetBrains E isso é possível Mas vamos fazer isso na próxima aula É isso aí e até a próxima

---

← [Github Codespaces](../m06-vscode-e-devcontainer/f403-m06-a14-github-codespaces.md) · [Dev container em IDE da JetBrains](../m07-integracao-com-outras-ide/f403-m07-a02-dev-container-em-ide-da-jetbrains.md) →
