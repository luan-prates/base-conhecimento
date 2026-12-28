---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 3
titulo: "Docker compose run"
duracao: "03:59"
status: transcrita
conteudo_id: 14704
video_id: "8dbfdc0b-fd06-4365-ae96-c564cb304862"
temas: []
---

# Docker compose run

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Docker compose com e sem o -d](../m05-comandos-no-dia-a-dia/f403-m05-a02-docker-compose-com-e-sem-o-d.md) · [Docker compose build](../m05-comandos-no-dia-a-dia/f403-m05-a04-docker-compose-build.md) →

## Transcrição revisada pela plataforma

Continuamos a nossa saga aqui, o nosso curso de Docker para desenvolvimento. Nós nos acostumamos a rodar sempre o Docker Compose com o up, ele vai levantar ali todos os containers, mas tem uma opção que é como o Docker run. Eu consigo fazer um Docker Compose run e executar apenas um container e ainda mudar o comando inicial dele ali. Eu posso substituir, no caso, a gente está usando o command ali, eu poderia passar outro comando.

Então, vamos ver como funciona isso, porque isso é muito útil em determinadas situações. Você tem ali o seu container, no caso que a gente está rodando com o web1. Você poderia ter o command ou o entrypoint aqui ou diretamente na imagem, nós já conversamos sobre isso, mas às vezes você não quer executar esse start.sh ali. Mas, ah, eu não vou chegar aqui, eu só quero fazer um teste, não vou mudar o arquivo.

E você já tem aqui o caso do controle de versão, você quer fazer um teste bem simples. Então, eu posso fazer um docker compose, e eu vou passar o “-f” para o meu arquivo de dev, e aí eu coloco run. E aí eu posso passar qualquer nome desses containers aqui para poder executar. Então, eu vou executar o web1.

Se eu passar aqui dessa forma, o que vai acontecer? Ele executou o web1 rodando lá o start.sh. O start.sh vai acabar fazendo... a gente colocou aqui, né? Inclusive, se a gente quiser se organizar mais, poderia colocar na pasta cmd.docker. Ele vai fazer o npm install e depois o tail -f.

Às vezes eu quero rodar somente ele, mas tudo bem que eu posso fazer um up somente do web1 também. É possível você rodar apenas um container, mas a diferença é que com o run eu posso chegar aqui e colocar um node -v, por exemplo. Ele vai acabar mostrando aqui esse resultado. Ou eu já poderia, logo de cara, entrar nesse container.

Então, eu consigo fazer alguma coisa aqui, eu consigo forçar ele a fazer outra coisa. Isso aqui é bem interessante. Isso aqui é a mesma coisa de fazer um docker run, mas com docker compose também. Então, é um comando útil.

E nós temos outras opções, que eu nem vou ficar brincando muito com essas opções aqui, mas dê uma olhada que eu posso passar outras opções. Por exemplo, forçando o build. Dá para também poder mudar o usuário corrente. Posso passar ali, por exemplo, o root. Depois a gente vai falar disso aqui também nesse capítulo. Às vezes eu estou querendo entrar com o usuário root ali para poder fazer alguma coisa. Enfim, eu consigo passar outras opções para poder agregar e já executar logo de cara.

Nesse caso, quando eu rodo o meu container com run, ele tem uma dependência. Essa dependência é levantada também. No caso, o banco de dados vai ser levantado primeiro. A gente consegue atestar isso com docker-compose ps. A gente vê aqui justamente que quem está aqui é o banco de dados.

As regras de dependência continuam valendo. Se ele tivesse outras dependências, essas dependências seriam levantadas também. Mas quando a gente faz o run, ele acaba não mostrando o log. Não tem o log do banco de dados. E eu teria justamente que fazer o docker-compose logs, que a gente vai ver daqui a pouco. Posso ver aqui os logs do meu MySQL.

Então, isso aqui serve para poder fazer essa execução direta, para poder forçar o build somente desse container. É uma opção bem rápida para poder fazer essa execução. Já coloca ela também na sua cartilha de comandos.

Eu, inclusive, quando eu estou corrigindo muitas coisas dos alunos, às vezes tem containers ali que eu não quero rodar. Eu já faço aqui com o run, que acaba sendo mais leve e mais rápido também.

Então, vamos seguir a nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve Deus, beleza? Continuamos a nossa saga aqui, o nosso curso de Docker para desenvolvimento. Nós nos acostumamos a rodar sempre o Docker Compose com o up, ele vai levantar ali todos os containers, mas tem uma opção que é como o Docker Run, eu consigo fazer um Docker Compose Run e executar apenas um container e ainda mudar o comando inicial dele ali, eu posso substituir no caso a gente está usando o command ali, eu poderia passar o outro comando, então vamos ver como que funciona isso, porque isso é muito útil em determinadas situações, porque você tem ali o seu container, no caso que a gente está rodando com o web1, você poderia ter o command ou o entry point aqui ou diretamente na imagem, nós já conversamos sobre isso, mas às vezes você não quer executar esse startsh ali, mas, ah, eu não vou chegar aqui, eu só quero fazer um teste, não vou mudar o arquivo, né?

**[00:51]** Aí você já tem aqui o caso do controle de versão, você quer fazer um teste bem simples, então eu posso fazer um docker compose, aí eu vou passar o "-f", pro meu arquivo de dev, e aí eu coloco run. E aí eu posso passar qualquer nome desses containers aqui para poder executar. Então eu vou executar o web1. Se eu passar aqui dessa forma, o que vai acontecer? Ele executou o web1 rodando lá o startsh. O startsh vai acabar fazendo... A gente colocou aqui, né? Inclusive, se a gente quiser se organizar mais, poderia colocar na pasta cham.doc. Ele vai fazer o npm install e depois o tail-f.

**[01:38]** Às vezes eu quero rodar somente ele, mas tudo bem que eu posso fazer um up somente do web1 também tá, é possível você rodar apenas um container, mas a diferença é que o run eu posso chegar aqui e colocar um node-v por exemplo ele vai acabar mostrando aqui esse resultado, ou eu já poderia logo de cara, já entrar nesse container, olha que legal, né, então eu consigo fazer alguma coisa aqui já eu consigo forçar ele a fazer outra coisa, isso aqui é bem interessante então, isso aqui é a mesma coisa de fazer um docker run mas com docker compose também então é um comando útil, e aí nós temos outras opções, que eu nem vou ficar brincando muito com essas opções aqui, mas dê uma olhada que eu posso passar outras opções, por exemplo, forçando o build, dá pra poder também mudar o usuário corrente, posso passar ali, por exemplo, o root, depois a gente vai falar disso aqui também nesse capítulo, às vezes eu tô querendo entrar com o usuário root ali pra poder fazer alguma coisa, enfim, eu estou querendo entrar com o usuário root para poder fazer alguma coisa, enfim, eu consigo passar outras opções para poder agregar e já executar logo de cara.

**[02:54]** Então, nesse caso, quando eu rodo o meu container com run, ele tem uma dependência, então essa dependência é levantada também, no caso o banco de dados vai ser levantado primeiro, a gente consegue atestar isso com docker-compose-ps, a gente vê aqui justamente que quem está aqui é o banco de dados, então as regras de dependência continuam valendo, se ele tivesse outras dependências essas dependências seriam levantadas também, mas quando a gente faz o run, ele acaba não mostrando o log, né não tem o log do banco de dados e aí eu teria justamente que fazer o composer docker-compose-logs, que a gente vai ver daqui a pouco. Posso ver aqui os logs do meu MySQL. Então isso aqui serve para poder fazer essa execução direto, para poder forçar o build somente desse container. É uma opção bem rápida para poder fazer essa execução. Já coloque ela também na sua cartilha de comandos.

**[03:47]** Eu, inclusive, quando eu estou corrigindo muitas coisas de alunos as vezes tem containers ali que eu não quero rodar, eu já faço aqui com o run que acaba sendo mais leve e mais rápido também maravilha pessoal, então vamos seguir a nossa saga é isso aí e até a próxima

---

← [Docker compose com e sem o -d](../m05-comandos-no-dia-a-dia/f403-m05-a02-docker-compose-com-e-sem-o-d.md) · [Docker compose build](../m05-comandos-no-dia-a-dia/f403-m05-a04-docker-compose-build.md) →
