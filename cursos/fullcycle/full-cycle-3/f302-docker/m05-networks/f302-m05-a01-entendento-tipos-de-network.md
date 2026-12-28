---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Networks"
aula: 1
titulo: "Entendento tipos de Network"
duracao: "07:42"
status: transcrita
conteudo_id: 6721
video_id: "4726bf73-f38b-4cd3-b861-53e20befba10"
temas: []
---

# Entendento tipos de Network

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Networks](f302-m05-networks.md)

← [Publicando imagem no DockerHub](../m04-trabalhando-com-imagens/f302-m04-a06-publicando-imagem-no-dockerhub.md) · [Trabalhando com bridge](../m05-networks/f302-m05-a02-trabalhando-com-bridge.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar esse capítulo aqui, que ele é específico na realidade sobre Network. Eu acho que é um assunto bem importante para você entender no Docker. Eu acredito que poucas pessoas, inclusive, conhecem, mas eu acho importante você entender, então vamos lá. Não vai ser um capítulo muito longo, eu te prometo, mas vai valer a pena para abrir um pouco a mente de como você vai estar trabalhando com o Docker. Beleza? Então vamos lá. Primeira coisa que você tem que entender é que quando a gente está falando do Docker, o Docker possui um mecanismo de Network, ou seja, uma rede interna que está rodando ali dentro dele. E essa Network pode servir para diversas coisas. Uma coisa principal é fazer um container se comunicar com o outro. É mais do que comum isso acontecer. Vamos imaginar que eu tenho uma aplicação, sei lá, rodando Laravel, PHP, e um banco de dados MySQL.

**[01:02]** Eu não vou colocar tudo isso no mesmo container, não é nem recomendável. Então o que eu vou fazer? Eu vou criar um container para o MySQL e outro container para a minha aplicação Laravel. E daí, para a minha aplicação Laravel se conectar com o meu MySQL, a gente precisa fazer com que esses caras estejam na mesma rede. E é por isso que você tem recursos de Network. Mas o grande ponto é que quando a gente está falando de Network, nós temos alguns tipos de Network que eu recomendo que você saiba, pelo menos, que eles existem. Principalmente quando a gente vai fazer algumas paradas de o próprio Docker conseguir conectar na mesma rede do meu computador.

**[01:51]** Mas isso a gente vai mostrar daqui a pouco. Primeiramente, você tem que entender que nós temos alguns tipos de Network para você se ligar. Qual é o primeiro tipo de Network? Eu vou até escrever aqui para ficar um pouco mais fácil. O primeiro tipo de Network que tem aqui no Docker, que é o mais comum que você vai utilizar, é chamado de Bridge, que significa ponte em inglês. Basicamente, quando você cria uma Network no Docker e você não informa nada, no final das contas, você está criando uma Network do tipo Bridge. Normalmente, você utiliza essa Rede Bridge quando você vai fazer com que um container consiga se comunicar facilmente com o outro. A gente tem um outro formato de Network, aqui também no Docker, que é chamado de Host. Esse formato de Network é bem importante você entender, porque o que acontece?

**[02:54]** Vamos dizer que ele mescla a Network do Docker com a Network do Host do Docker. Ou seja, vamos imaginar que a minha máquina é o Host do Docker, onde eu estou rodando o Docker, e vamos imaginar que eu esteja rodando uma aplicação PHP na minha porta 80. Então, o que acontece? Quando eu crio uma Network do tipo Host e subo meu container nessa minha mesma Network, o que vai acontecer? O container que está nessa Network vai poder acessar a minha própria máquina, a minha própria Docker Host. Ou seja, o meu container e a minha máquina acabam entrando na mesma rede.

**[03:41]** Ou seja, quer dizer que a minha máquina pode acessar uma porta direta no container, sem eu fazer aquela exposição de porta. Então, vamos imaginar, eu tenho a minha máquina, a máquina do Wesley, e a máquina do Wesley está rodando um XAMPP, por exemplo, rodando um PHP na porta 8000. Então, se eu tiver um container rodando e eu quiser me comunicar com a porta 8000, eu consigo. E, se eu tiver um container rodando na porta 3000, a minha máquina Host vai poder acessar diretamente essa porta 3000, porque ela está na mesma rede do meu Host. Então, os meus containers ficam participando da mesma rede do meu computador.

**[04:27]** Legal? Uma outra, um outro formato de Network que a gente tem, quando a gente está trabalhando com Docker, é um formato chamado de Overlay. Ele não é um formato muito comum, na realidade. A grande sacada desse cara aqui é o seguinte, às vezes você tem vários Dockers em computadores, em máquinas diferentes, e você precisa fazer com que esses caras se comuniquem, parecendo que eles estão na mesma rede. Então, nesse caso, você vai criar, por exemplo, uma rede Overlay, onde vai conseguir comunicar. Um caso de uso bem comum para isso é o seguinte, existe um serviço do Docker chamado de Docker Swarm. O Docker Swarm, o que ele faz no final das contas?

**[05:17]** Ele cria como se fosse um cluster de vários Dockers rodando, para você conseguir escalar mais a sua aplicação rodando o Docker. Então, às vezes você precisa de um container que consiga aguentar um monte de acesso, então você bota várias máquinas rodando o Docker, coloca eles em Swarm Mode e você consegue escalar. E para que um container consiga falar com outro em máquinas diferentes, eles precisam estar numa Overlay Network. Existe também um outro tipo de network, em relação ao Docker, que chama MAC VLAN. Eu não sei se você sabe, eu acredito que sim, mas toda máquina tem um MAC Address. Então, você consegue, por exemplo, setar um MAC Address numa máquina, por exemplo, num container, e esse cara pode parecer que é uma network que simplesmente está plugado na sua rede. Não é muito comum a gente utilizar. E tem outro tipo de rede, que é nenhum. Esse tipo de rede, no final das contas, é quando você simplesmente falar, não vai ter nenhuma rede, o meu container vai rodar totalmente de forma isolada. Então, isso é muito comum também você pode utilizar. Ou seja, o meu container está isolado, ele não faz parte de nenhuma rede. De qualquer forma, eu até hoje só utilizei esse formato Bridge, que é o mais comum, que você vai ver, e o formato Host, em alguns casos. O Overlay, somente quando eu trabalhei com Swarm.

**[06:55]** Esses dois aqui, eu nunca trabalhei, eu nunca inclusive isolei um container Docker. A gente pode ter casos que a gente não quer botar em nenhuma máquina, nenhuma exposição e etc. Mas, uma forma ou de outra, esses dois vão ser os caras que a gente mais vai falar, principalmente esse cara aqui. E é por conta disso que a gente vai fazer o que? Eu vou gravar uns vídeos mostrando na prática, aqui pra você, como que elas funcionam e porque elas são tão interessantes de você entender e necessárias quando você está trabalhando com Docker. Legal? Então, vamos lá!

---

← [Publicando imagem no DockerHub](../m04-trabalhando-com-imagens/f302-m04-a06-publicando-imagem-no-dockerhub.md) · [Trabalhando com bridge](../m05-networks/f302-m05-a02-trabalhando-com-bridge.md) →
