---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Aplicação 100% no Docker"
aula: 4
titulo: "Container do PostgreSQL"
duracao: "09:35"
status: transcrita
conteudo_id: 548
video_id: "3b7420d2-3102-4d9a-b752-169927b876f1"
temas: []
---

# Container do PostgreSQL

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Aplicação 100% no Docker](dp05-m21-aplicacao-100-no-docker.md)

← [Criação do Docker Network](../m21-aplicacao-100-no-docker/dp05-m21-a03-criacao-do-docker-network.md) · [Container da Aplicação Web](../m21-aplicacao-100-no-docker/dp05-m21-a05-container-da-aplicacao-web.md) →

## Transcrição

**[00:00]** Bom, então agora vamos criar aqui os containers. Começar a criar os containers. Como eu disse, primeiro eu vou criar aqui o container do PostgreSQL. Mas esse cara, o container do PostgreSQL, ele vai trabalhar com volume. Eu vou mapear aqui um storage no diretório lá do meu container do Postgre para não perder as informações. Então, antes de criar aqui o container, eu vou criar o volume. Eu posso trabalhar com o volume do tipo bind mount, onde eu pego aqui o diretório da minha máquina e vinculo no container, ou eu posso trabalhar criando um volume gerenciado no docker como eu estou trabalhando aqui no ambiente 100% linux apesar de estar utilizando aqui o windows com o wsr eu instalei aqui o docker direto no wsr eu não teria problema não teria dificuldade aqui em utilizar o bind mount porque eu não vou ter aquela comunicação de rede caso estivesse utilizando ali um diretório Windows e tal mas eu não vou fazer isso aqui tá eu não vou fazer isso eu vou trabalhar com gerenciado de qualquer forma porque eu não quero mapear um diretório aqui e tem que me preocupar com gerenciamento de repente deletar sem querer eu não quero isso vou trabalhar com gerenciado pelo Docker então para isso eu vou vir aqui, docker-volume-ls, listar aqui os volumes Aqui eu não tenho nenhum que eu deixei aqui criado Eu vou criar aqui com o docker-volume-create o volume kubenews-underscore-vol

**[01:42]** Executo aqui, beleza, vou vou listar tá lá criado né ele tá criado aqui no meus diretórios aqui no diretório gerenciado pelo doc então agora eu vou utilizar esse volume no meu container e para isso eu vou criar o meu container aqui no caso como eu tô rodando uma aplicação no ambiente local, eu vou desenvolver, no caso aqui a gente vai trabalhar com, a gente está estudando a criação de containers, eu vou criar esse container do Postgre aqui, esse carinha, com um port bind, fazendo com que eu consiga acessar diretamente aqui o postgree também da minha máquina, utilizando ali o debiver ou outro client de postgree.

**[02:32]** Mas você pode, no caso aí também, não fazer aqui o publish, não fazer o port bind, porque quem vai acessar é a aplicação. Mas, se você está desenvolvendo, se você está testando a aplicação, recomendo que você faça para você fazer ali as consultas SQL e tal, utilizar a ferramenta que você gosta para isso. Então, no caso aqui, eu vou fazer. Então, vamos lá. Comando aqui para criação, docker container run, menos d para ele executar em background esse container, menos p para fazer aqui o publish, o bind de porta. A porta do Postgre é a 5, 4, 3, 2. Então, eu vou utilizar aqui na minha máquina 5, 4, 3, 2 também, para ele funcionar como se tivesse localhost.

**[03:20]** Vou colocar aqui a 5, 4, 3, 2 2 que é a porta do container e agora como eu vou trabalhar com outros containers se conectando a esse container eu preciso especificar o nome eu preciso especificar aqui o name desse container para poder fazer a resolução na rede baseado no nome e não por IP, porque já falei ali no capítulo de Docker Network que não é uma boa prática. Então, aqui eu vou botar kubenews underscore db. Certo? Beleza. Especifiquei aqui. Vou colocar agora as variáveis de ambiente de configuração desse container. Onde é que eu sei disso? Quais são essas configurações?

**[04:08]** Eu busco aqui na imagem, no Docker Hub, eu tenho lá documentado post-gri, no caso post-gri-s, que é o SQL, e aqui embaixo, cadê, cadê, cadê, cadê, cadê, aqui, eu tenho as variáveis de ambiente que vão ser utilizadas. Eu vou até copiar aqui para ficar mais fácil, né? Para eu não fazer cagadinha. Então, aqui eu vou colocar postGrid password. Aí eu insiro aqui PG123. Vou passar aqui o próximo que vai ser o user, certo? Vou botar aqui o user. Que aí, no caso, eu vou colocar kubenews, vai ser o nome aqui do meu usuário. Vou passar aqui o próximo, a próxima variável de ambiente, que vai ser aqui o postgdb, que eu também vou colocar, opa, que eu também vou colocar kubenews, dessa forma aqui. Então, passei aqui os parâmetros, passei aqui o usuário, a senha e aqui também o database inicial, o database que vai ser criado assim que eu executar a criação do container.

**[05:25]** eu preciso vincular esse cara na network aqui que eu criei, na network que foi criada lá o kubenews.net, para poder fazer com que eu conecte esses containers, certo? Eu poderia utilizar o comando docker network connect, colocar ali a rede, colocar o id do container, mas, putz, eu já estou executando, eu quero vincular esse cara, eu vou já inserir aqui direto, vem aqui, network, e aí, putz, deixa eu confirmar aqui o nome, que agora já me deu branco, docker network ls, aqui ó, kubenews net, é isso mesmo, coloco aqui, net, é isso mesmo, coloco aqui, beleza. Já conectei ele na rede que foi criada lá do tipo read. E agora, que eu especifiquei a network, eu vou mapear aqui o volume, eu criei, o kubenews vol. Eu posso fazer com o "-v", ou posso botar o mount. Vamos botar aqui o mount, vamos botar aqui o caminho mais completo, complexo, sei lá. Vou colocar aqui então o type como volume, você pode fazer com o "-v", não tem problema nenhum, eu vou colocar aqui com o Mount mesmo, e aí eu vou especificar aqui o SANS, sendo o kubenewsVol, e o Target, que vai ser o diretório lá do container que eu vou mapear, que eu vou mapear, vai ser o barra var barra lib barra

**[07:07]** postgri sql barra data. Vai ser esse carinha aqui. Se você quisesse colocar ali com menos v, você faria como? Menos v, colocando aqui o nome, e colocando aqui o volume que estaria no target Você pode fazer dessa forma aqui Ou dessa forma aqui Eu vou manter aqui com o mount Beleza, especifiquei Agora eu vou colocar aqui o nome da imagem Que vai ser a imagem post-ri sql e aí eu posso escolher uma tag dessas aqui para poder trabalhar no caso eu vou utilizar aqui postgri s e eu vou colocar a 12.17 executo como eu não tenho aqui a imagem local ele vai baixar a imagem e vai executar aqui para mim vai criar e o container para mim assim que ele baixar aqui a imagem foi lá eu viro aqui agora docker container ls opa ls tá lá rodando eu posso agora também fazer um teste no caso aqui, vou utilizar o debiver verifico aqui se tá tudo certo aqui no caso eu fecho aqui eu já tenho aqui a configuração, vou até excluir a gente fazer aqui do zero vou criar a conexão com o post.jsql no caso aqui localhost mesmo porque eu fiz o port bind excluir, a gente fazia aqui do zero. Vou criar a conexão com o post.gsql.

**[08:47]** No caso aqui, localhost mesmo, porque eu fiz o port bind. Vou colocar aqui, no caso, o banco de dados é o kubenews. O usuário vai ser também aqui, ó, kubenews. E aqui, a senha, a senha vai ser, a senha que eu coloquei, que foi PG123, certo? Vamos fazer o teste de conexão. Olha lá, conectou, concluí, está aqui, o banco de dados criado, beleza. Tabela, o resto vai ser criado ali conforme eu for executar a aplicação. Então, próximo passo aqui, que era criar o banco de dados com o diretório aqui mapeado, vinculado à Network Bridge, está feito. Agora, vamos executar a aplicação.

---

← [Criação do Docker Network](../m21-aplicacao-100-no-docker/dp05-m21-a03-criacao-do-docker-network.md) · [Container da Aplicação Web](../m21-aplicacao-100-no-docker/dp05-m21-a05-container-da-aplicacao-web.md) →
