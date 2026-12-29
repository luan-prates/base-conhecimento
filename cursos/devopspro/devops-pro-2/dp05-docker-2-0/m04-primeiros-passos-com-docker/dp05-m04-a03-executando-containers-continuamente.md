---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker"
aula: 3
titulo: "Executando containers continuamente"
duracao: "07:23"
status: transcrita
conteudo_id: 468
video_id: "31b0aef3-036e-478a-8858-13adda845e14"
temas: []
---

# Executando containers continuamente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker](dp05-m04-primeiros-passos-com-docker.md)

← [Interagindo com o container](../m04-primeiros-passos-com-docker/dp05-m04-a02-interagindo-com-o-container.md) · [Como usar publish de porta](../m04-primeiros-passos-com-docker/dp05-m04-a04-como-usar-publish-de-porta.md) →

## Transcrição

**[00:00]** Bom, até agora a gente começou a executar containers aqui no nosso ambiente, utilizando o Docker, mas nós só criamos aqui containers muito simples. Entramos ali em modo interativo, utilizando uma distribuição Ubuntu. Nós executamos ali um container simples, gerando ali um output, uma mensagem ali do Docker. Mas agora nós vamos realmente executar uma aplicação para executar continuamente e a gente acessar o que essa aplicação está fornecendo. E aqui como exemplo eu vou utilizar aqui primeiro o Nginx. Se você não conhece o Nginx, ele é um servidor web que também é utilizado como proxy reverso, não é só um servidor web, eu inclusive utilizei mais como proxy reverso, não é só um servidor web.

**[00:45]** Eu, inclusive, utilizei mais como proxy reverso. Mas se você não conhece, vale a pena aprender, porque ele é muito utilizado no mercado e a gente vai utilizar ele aqui como exemplo. E para executar um container de forma contínua, o que a gente muda? Praticamente nada. Eu vou vir aqui, docker container container run e vou escolher a imagem do nginx executo ele vai novamente lá no docker hash verificar se a imagem existe ou melhor vai aqui no docker engine ele vai ver que não existe vai lá no docker hash vai pegar a imagem e vai executar aqui tá executando agora mas putz você vê agora que ele executou aqui executando na onde nex a gente vê que o output quem está executando aqui mas tem um detalhe aqui né muito importante putz no terminal ficou preso que acontece quando eu executo um container que tem uma execução contínua, ele vai exibir as informações, os logs, as informações dele no output.

**[01:50]** E aí, eu prendo o meu terminal. O meu terminal fica preso. Então, eu vou fazer o seguinte. Eu vou sair aqui com o Ctrl C. Ele vai matar o meu container também. Se eu executar aqui docker container ls, ele não está aqui em execução, menos i está em exit, e a gente vai executar esse container, só que ele vai ser executado em background, em modo detached, ou em modo daemon também. Você pode chamar dessas formas. E para isso eu vou utilizar o docker container run, passando aqui um parâmetro que é o "-d". Dessa forma, eu digo, olha, executa em modo dispatch. Então, eu vou botar aqui, ó, "-d", e aí eu coloco o nginx.

**[02:37]** Executo, aí já mudou. Ele gerou aqui o container id, mostrou aqui o container id, o id completo, e se eu executar aqui, docker container ls, ele vai listar aqui o container para mim. Se eu executo ls menos a, está lá, os dois containers em execução, um está aqui em exit, o outro está em up. E se a gente diminuir aqui um pouquinho, vamos dar uma olhada aqui na resposta. Aqui no caso ele está em exit, então ele mostra praticamente a mesma coisa, só que aqui, olha lá, ele está mostrando o uso da porta 80. E faz todo sentido, eu estou trabalhando com uma aplicação que é um servidor web, um processo que vai executar continuamente um servidor web, faz todo sentido expor ali a porta 80 para mim.

**[03:30]** Então, se eu vir aqui, vamos ver aqui, abrir aqui o navegador, se eu vir aqui e colocar localhost, será que funciona? Não, não funciona. Por que que não funciona? Deixa eu te mostrar aqui. Acontece que, como eu disse antes, o container, ele é executado de maneira isolada, né? Então, aqui eu tenho a execução do meu container. Eu tenho aqui a minha máquina, minha máquina local, certo? Aqui, minha máquina local. E dentro dela, eu estou executando o container.

**[04:15]** O container com o Nginx. Container, certo? Ele aqui, no caso, está rodando o Nginx. Vou até colocar aqui o Nginx. E a porta que está sendo utilizada é a porta 80. Só que o que acontece? Essa porta que está sendo utilizada é a porta do container. Não é a porta da minha máquina. Então para eu acessar a aplicação, para eu rodar a página web, acessar a página web, eu teria que acessar direto do container. Eu posso fazer isso, eu posso vir aqui, deixa eu dar um clear, dar um docker container rs, aqui, certo? Colocar aqui o container id, e utilizar aqui o docker exec, que é justamente o comando que eu utilizo para executar um comando dentro de um container.

**[05:12]** Então, eu coloco o docker exec, passando aqui o "-it", com o mesmo princípio do docker container run, onde eu entro em modo interativo e habilitando o tty, habilitando o terminal. Só que ao invés de utilizar igual o docker run, o docker container run, utilizando o docker exec, eu executo uma instrução dentro de um container. Então, muda um pouco. Eu vou botar aqui o id do container e eu vou colocar o barra bin barra bash. Então, você tem que se atentar nisso. A diferença entre o docker container run menos it e o docker exec menos it é que o docker container run vai criar ali uma imagem, ou melhor, ele vai criar ali um container em modo interativo, abrindo o tty, utilizando o terminal.

**[06:06]** Quando eu utilizo o docker exec menos it, eu estou entrando em modo interativo, executando uma instrução num container já existente. Certo? Então, aqui, eu utilizo a mesma estrutura, praticamente, mas mudo um pouquinho aqui no exec. Executo, está lá. Consigo acessar aqui é o meu container da mesma forma tá lá ó inclusive ele muda tem aqui alguns arquivos a mais certo e eu posso vir aqui e executar opa que dó aquilo que o cão na http dois pontos barra barra local host http://localhost E olha lá, está aqui a página Welcome to Nginx. Então, eu consigo acessar a página do Nginx local aqui dentro do container, com o acesso direto feito daqui ó de dentro do meu container mas pô Fabrício não dá para fazer o acesso daqui ó de fora né de fora sim da máquina né direto da minha máquina local na utilizando aqui é uma porta da minha máquina local dá para fazer isso e eu vou te mostrar na

---

← [Interagindo com o container](../m04-primeiros-passos-com-docker/dp05-m04-a02-interagindo-com-o-container.md) · [Como usar publish de porta](../m04-primeiros-passos-com-docker/dp05-m04-a04-como-usar-publish-de-porta.md) →
