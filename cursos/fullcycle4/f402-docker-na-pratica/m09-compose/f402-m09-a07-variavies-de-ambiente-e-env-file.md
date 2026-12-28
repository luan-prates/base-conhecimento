---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 7
titulo: "Variavies de ambiente e env_file"
duracao: "06:48"
status: transcrita
conteudo_id: 14650
video_id: "0fb0b7d7-55cc-4a04-802f-e1c2b07a0048"
temas: []
---

# Variavies de ambiente e env_file

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Trabalhando com volumes](../m09-compose/f402-m09-a06-trabalhando-com-volumes.md) · [Networks](../m09-compose/f402-m09-a08-networks.md) →

## Transcrição revisada pela plataforma

Agora que a gente entendeu como trabalhar com volumes, bind mounts, criação de serviços, liberação de portas e tudo mais, quero falar sobre dois assuntos que usamos muito no dia a dia: variáveis de ambiente. Funciona assim: da mesma forma que você passa variáveis de ambiente no docker run – seja usando o "-z" ou o envfile – mas primeiro vamos começar com variáveis de ambiente no MongoDB.

Normalmente, quando temos uma aplicação, podemos configurar variáveis de ambiente para ela. Assim, posso criar a minha aplicação no Node.js e definir algumas variáveis que serão utilizadas durante sua execução. Muitos serviços – como MySQL, Mongo, Elasticsearch, Redis, RabbitMQ, Grafana, Prometheus, entre outros – já são configurados para usar variáveis de ambiente na inicialização. Por exemplo, na primeira vez que você sobe o Mongo, pode passar algumas variáveis e a imagem do Mongo as utiliza para fazer o boot, definindo o usuário e a senha.

No caso do Mongo. Para trabalhar com variáveis de ambiente, coloca-se aqui "environment", que são variáveis de ambiente, e normalmente se tem o nome da variável e o value dessa variável. Por exemplo, quando se trata de uma imagem de MySQL, normalmente ela possui "MySQL root password" ou algo do tipo. No caso do Mongo, temos "mongo init db root username" e também o password que pode ser definido. Dessa forma, quando se acessa o MongoDB pela primeira vez, o setup que será realizado para criar os usuários, etc., utilizará essa variável de ambiente. Mas isso é independente de Mongo ou qualquer outra tecnologia. O importante é perceber que as variáveis de ambiente da aplicação podem ficar explícitas no Docker Compose.

No caso da nossa aplicação Node App, também posso configurar variáveis de ambiente, mesmo que não estejam sendo utilizadas diretamente. Por exemplo, posso definir no "environment" uma variável "myvar" com o valor "1, 2, 3, 4, 5, 6". Assim, quando o container subir, essa variável estará disponível.

A vantagem é que, se você não quiser encher seu arquivo com muitas variáveis, pode criar um arquivo que contenha todas elas. Basta criar, por exemplo, um arquivo ".env" dentro do diretório da sua aplicação Node, onde você define variáveis como "myvar=1, 2, 3, 4, 5, 6" ou "myvar2=1, 2, 3, 4, 5, 6, 7". Dessa forma, o Docker Compose carrega automaticamente essas configurações.

E agora que eu tenho essa opção, o que posso fazer é passar isso como arquivo. No meu environment, posso definir o env file – vamos colocar "env file" – e indicar o caminho do arquivo; nesse caso, o caminho é "/node/.env" aqui, no meu exemplo. Quando a aplicação subir, ela usará esse arquivo para rodar os containers.

Vou dar um "docker compose up -d". Nesse caso, ele recriará a aplicação passando essas variáveis de ambiente. Note que há variável de ambiente repetida: o "myvar" está definido tanto no Docker Compose quanto no env file, mas o importante é que as variáveis estão registradas.

Deixa eu entrar no container: "docker compose exec -it node app sh". Aqui, se eu der um "echo $myvar", ele trará "123456"; se eu der "echo $var2", ele trará "1234567". Assim, vemos que as variáveis estão sendo refletidas diretamente na aplicação.

Essa é uma forma de trabalhar com variáveis de ambiente. Na prática, normalmente todo mundo utiliza o "environment" dessa forma. É raro ver alguém passando um env file dessa forma, exceto em produção, quando alguns frameworks carregam muitas variáveis de ambiente, e fica inviável listar todas. Nesse caso, um env file é justificado. Mas, na maioria das vezes, você provavelmente vai querer usar a primeira opção.

Então, falamos sobre variáveis de ambiente e como passar um arquivo como variável de ambiente. Vamos seguir!

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente entendeu como que trabalha com volumes, bind mounts, criação de serviços, liberação de portas e tudo mais, eu quero falar mais sobre dois assuntos aqui que, de forma geral, eles não são complexos e a gente usa bastante no dia a dia, tá? Esse assunto é referente a variáveis de ambiente, tá? O que que acontece? Da mesma forma que a gente pode passar no nosso docker run, variáveis de ambiente, normalmente a gente usa o "-z", também a gente pode usar o envfile, tá? Mas primeiro vamos começar com variáveis de ambiente aqui no MongoDB. O que acontece é o seguinte, pessoal.

**[00:47]** Normalmente, quando nós temos aplicações, a gente pode setar variáveis de ambiente para elas. Beleza? Então eu posso criar minha aplicação ali no meu Node.js e setar algumas variáveis de ambiente que a minha aplicação vai rodar. Agora, uma coisa bacana é que muitos serviços, como MySQL, Mongo, uma coisa bacana é que muitos serviços, né, como MySQL, Mongo, configurações de Elasticsearch, Redis, diversos tipos de sistema, RabbitMQ, Grafana, Prometheus e etc. Esses containers, eles já são feitos pensando em variáveis de ambiente pra inicialização inicial, né? Inicialização inicial é boa, mas é basicamente o seguinte. A primeira vez que você está subindo o som Mongo, por exemplo, no caso do Mongo, você pode passar algumas variáveis de ambiente e essa imagem, que é essa configuração, dessa imagem do Mongo, utiliza para fazer o boot do Mongo.

**[01:44]** E nesse caso, por exemplo, você pode escolher o usuário e senha. Então, eu vou dar um exemplo aqui no caso do Mongo. Para a gente trabalhar com variáveis de ambiente, a gente coloca aqui, environment, que são variáveis de ambiente, e normalmente aqui a gente tem o nome da variável, né? E o value dessa variável aqui, beleza? Então, por exemplo, quando é uma imagem de MySQL, normalmente ele tem MySQL root password, ou coisas desse tipo. No caso do Mongo, a gente tem o mongo init db root username, e ele tem o password também que a gente pode colocar. Dessa forma, quando nós, né, fizemos a... entrarmos, né, com o MongoDB pela primeira vez, o setup que ele vai fazer para criar os nossos usuários, etc., vai ser utilizando essa variável de ambiente.

**[02:34]** Mas isso é independente de Mongo ou qualquer coisa. O importante é você se ligar que as variáveis de ambiente da sua aplicação, elas podem ser, ficarem explícitas aqui no seu Docker Compose, tá? No caso da aplicação nossa aqui do nosso Node App eu também posso trabalhar com variáveis de ambiente apesar de a gente não tá utilizando, né? A gente não tá pegando e utilizando uma variável de ambiente. Mas aqui nesse caso por exemplo, eu poderia passar aqui environment, variáveis aqui, e eu poderia colocar, sei lá, uma variável qualquer, x, ou poderia colocar my var, é igual a 1, 2, 3, 4, 5, 6.

**[03:21]** Então isso aqui, vai ser uma variável de ambiente que vai rodar na hora que o meu container subir e já vai ficar lá. Então, se eu der um echo ali, provavelmente eu vou ter acesso a essa variável de ambiente. Agora, a grande sacada é que, às vezes, você não quer encher esse cara aqui de um monte de variável de ambiente. Então, você pode criar um arquivo tendo todas as suas variáveis de ambiente. Então você pode criar um arquivo tendo todas as suas variáveis de ambiente e aí esse arquivo carrega, o Docker Compose vai carregar esse arquivo. Como que eu faço isso? Basicamente, no diretório que você quiser especificar, eu vou colocar aqui dentro do diretório do Node, eu vou criar um arquivo chamado .env. Eu poderia chamar esse arquivo de qualquer coisa, né?

**[04:08]** E daí eu posso colocar aqui a minha myvar é igual a 1, 2, 3, 4, 5, 6, e eu posso colocar por exemplo, myvar 2 1, 2, 3, 4, 5, 6, 7. Legal? E agora que eu tenho essa opção, o que que eu posso fazer eu posso passar isso como arquivo então aqui no meu environment né eu posso passar aqui o env file vamos colocar aqui env file e aqui no meu env file eu vou passar o caminho do arquivo e nesse caso o caminho do arquivo é barra node barra. env aqui no meu caso então quando a minha aplicação subir, o que vai acontecer? Eu vou ter essa opção para rodar meus containers. Então, eu vou dar um docker compose app menos d. Nesse meu caso aqui, ele vai recriar essa minha aplicação passando essas variáveis de ambiente.

**[04:58]** Tem variável de ambiente repetida, né? O meu myvar está passando aqui e o meu env file tá passando, mas a grande sacada agora é que eu tenho essas variáveis registradas. Deixa eu entrar no meu container. Docker compose exec-it node app bash aqui pra mim. Opa. Digitei errado, né? Docker compose exec-t bash, ele não tem bash, vou colocar sh prontinho, e aqui provavelmente se eu colocar assim, ó my var nesse meu caso, ele tá trazendo aqui o meu 123456 se eu colocar meu var2 ele tá trazendo aqui 1234567, então a gente consegue ver isso sendo refletido 4, 5, 6. Se eu colocar meu var 2, ele está trazendo aqui 1, 2, 3, 4, 5, 6, 7.

**[05:45]** Então a gente consegue ver isso sendo refletido diretamente na nossa aplicação. Então essa é uma forma de você trabalhar com variáveis de ambiente. Na prática, dia a dia, normalmente eu vejo todo mundo utilizar o environment. Eu uso assim, inclusive, dessa forma. É muito raro você ver alguém passando um env file dessa forma. Normalmente, quando você ver um env file dessa forma, é porque em produção, às vezes a gente injeta esse env file porque existem, sei lá, alguns frameworks que carregam um monte de variável de ambiente. E aí, fica realmente meio que inviável você fazer com que você tenha uma lista gigante. Então, nesse caso, eu acredito que justifica um env file.

**[06:33]** Mas na maioria das vezes, eu acredito que você vai querer utilizar essa primeira opção aqui. Fechou? Então falamos sobre variáveis de ambiente e falamos também como passar um arquivo como variável de ambiente aqui nesse caso. Vamos nessa.

---

← [Trabalhando com volumes](../m09-compose/f402-m09-a06-trabalhando-com-volumes.md) · [Networks](../m09-compose/f402-m09-a08-networks.md) →
