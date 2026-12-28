---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Containers Runtime"
aula: 6
titulo: "Docker"
duracao: "08:58"
status: transcrita
conteudo_id: 14571
video_id: "03729d70-e8f0-421f-9364-bdb87ea95522"
temas: []
---

# Docker

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Containers Runtime](f404-m02-containers-runtime.md)

← [Tutorial de utilização do LXD e LXC](../m02-containers-runtime/f404-m02-a05-tutorial-de-utilizacao-do-lxd-e-lxc.md) · [Docker vs Docker Inc](../m02-containers-runtime/f404-m02-a07-docker-vs-docker-inc.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente falou sobre o LXC, eu quero trazer alguns outros container runtimes, inclusive agora é hora de a gente falar no Docker. Eu estou meio que fazendo uma linha do tempo, tá? Só para você se ligar. O LXC, a gente falou que ele foi criado em 2008, aproximadamente lá o projeto, e o Docker, que é um dos caras mais famosos agora, ele foi criado em 2013. Olha só que interessante quanto tempo já faz que o Docker existe, tá? A ideia do Docker, ele foi criado por uma empresa chamada DotCloud, que era uma empresa tipo um Heroku da vida, um Platform as a Service, para uso interno, para que eles conseguissem rodar as aplicações, tá? Agora, o lance é o seguinte, tá?

**[00:47]** Quando eles lançaram e falaram do Docker, assim, foi um boom gigantesco no mercado, tá? Em pouquíssimo tempo, já tinha um sei quanto de downloads, um monte de gente fazendo, um monte de empresas entrando em contato, inclusive lá com a DotCloud, para falar do Docker, para fazer parcerias e tudo mais. E daí eles fizeram com que o Docker Engine, que é conhecido, que é o motor, o container runtime do Docker, ele passou a ser open source. Então esse aí está um dos principais pontos que ainda fez com que tivesse mais popularização. Com a popularização da ferramenta, a DotCloud começou a fazer um shift, porque o Docker estava tão em alta que eles começaram aos poucos a largar o pass deles e focar especificamente no Docker.

**[01:46]** E daí, o que eles fizeram? Eles renomearam, em algum momento, a empresa .cloud para Docker Inc., que é a empresa que a gente conhece até hoje, que é bem famosa em relação ao Docker. Depois a gente vai falar um pouco dela, eu vou fazer um overview, porque tem muita gente que confunde o Docker com a Docker Inc, tá? Depois disso, o que que acontece? A Docker CE, ou Docker Engine, é diferente de uma ferramenta chamada Docker Desktop, que é um produto da Docker Inc, tá? Então essa é uma observação importante aqui nesse momento. Hoje o Docker CE, que é o Community Edition, ou também conhecido como Docker Engine, é diferente das soluções da empresa Docker Inc.

**[02:38]** É importante a gente falar, a gente vai falar um pouco sobre a Docker Inc. O que acontece? O Docker utiliza os recursos do Linux e outros componentes, tá? Que foram sendo adicionados ao longo do tempo, além de outros componentes criados ali especificamente para eles, tá? Então, isso aí é importante a gente colocar. E novamente, pessoal, quando a gente está falando em containers, nós estamos falando de Linux, tá? Uma outra coisa importante sobre o Docker, tá? Quando a gente fala inclusive em componentes é importante que você consiga entender que eu acho que a grande popularização que o Docker teve é que ele conseguiu gerar um toolkit 360 graus o que que significa?

**[03:26]** Um pouco diferente, por exemplo, do LXC, que você tinha que fazer as coisas muito baixo nível e tudo mais, o Docker é um gerenciamento de containers, ele faz gerenciamento de rede disco de uma forma muito mais simples, ele faz a criação, o build de imagens, a publicação dessas imagens num container registry e uma pancada de coisa. Então, imagina assim, uma interface amigável, e quando eu falo interface, eu não estou falando interface visual do Docker Desktop, por exemplo. Eu estou falando de interface mesmo, de command line interface. Como você cria um container, como você gerencia, como você vê, como você atacha, detacha, cria volumes, monta volumes, ajusta a rede. Então, assim, ele tem muito recurso e para trabalhar com ele é muito mais simples como um LXC da vida.

**[04:17]** Então, é importante você entender que o Docker, ele trabalha de uma forma bem componentizada. No início, ele era um monolito bem forte, mas conforme foi tendo um crescimento bem grande, ele foi picado em alguns pacotes. O Docker tem uma característica importantíssima, inclusive isso gera pontos de comparação com outros container runtimes. O Docker trabalha no formato client-server, tá? Cliente-servidor. Ou seja, você tem uma aplicação que é um cliente onde a gente executa os comandos, tá? E esse cliente chama um servidor, tá? Que é um daemon, basicamente, ou seja, é um cara que faz a gestão de tudo que tem por baixo do Docker, inclusive os containers, tá?

**[05:07]** Então, apesar dos containers rodarem como processos independentes, o Docker tem uma parada que é o DockerD, né? Que gerencia e faz tudo essa parada pra você. Então, principalmente quando você vê o Docker rodando, você vai ver o componente ali do DockerD, tá? Então, basicamente, ele tem um daemon que faz o gerenciamento de todos os containers, ele tem um client que faz as chamadas pro daemon ali pra gente, e esse é um ponto, assim, polêmico em relação à arquitetura do Docker, que o daemon dele ele acaba se tornando um ponto único de falha, um single point of failure. Por quê? Porque diferente de eu subir um container ali por processo, e esses processos realmente são independentes, o Docker de gerencia todos esses processos que são criados ali para os isolamentos e tudo mais.

**[06:03]** O que eu estou querendo dizer é que se o Docker D cair, todos os containers caem. É um pouco diferente de se você pegar o Podman, por exemplo, onde ele não tem isso em relação a Dimon. Se um container, se um processo cair, os outros não caem. Então, o Docker D gera essa dependência. Todos os containers são gerenciados por ele. Uma coisa importante em relação também a isso é que o Docker, para você rodar o daemon dele, por padrão, você precisa de privilégios de root. Então, o que isso significa? Vamos imaginar que para eu rodar o docker d, né, ali, eu preciso rodar ali com sudo, tá? E o que que isso acontece? Como o docker d, ele tá rodando com privilégios de super usuário, significa que qualquer falha, né, que aconteça nesse cara, principalmente de segurança, abre brechas para que você consiga explorar diversas vulnerabilidades, etc., em nível de superusuário, podendo afetar a máquina host.

**[07:22]** Então, isso aí é um ponto, assim, bem crítico em relação a isso. Por quê? Porque a ideia dos containers é rodar de formas isoladas e você não pode, em tese, explorar a máquina host, tá? Agora, o Docker G, como ele roda como superusuário, se ele for explorado, tá? Com falhas de segurança, você tem, através dele, acesso a privilégios deado, tá? Com falhas de segurança, você tem, através dele, acesso a privilégios de root, tá? Isso é por padrão e isso, de forma geral, sempre foi uma crítica e um ponto que muitas pessoas podiam bater o pé. Mas só para você saber, você pode, nas configurações do Docker Engine, você faz uma configuração, ou seja, isso tem que ser feito de forma intencional, que você consegue fazer o Docker rodar de forma rootless.

**[08:12]** O que isso significa? Ele consegue rodar sem precisar de recursos de super usuário. Então, é importante a gente falar disso, porque é algo que muitas pessoas sempre colocaram que é uma vantagem muito superior do Podman em relação ao Docker mas poucas pessoas sabem que o Docker tem esse recurso também, tá? Agora, ainda falando sobre Docker especificamente, pessoal como eu falei pra vocês o Docker ele tem algo que é a ferramenta e a gente tem algo que a gente chama de Docker Inc que é a empresa do Docker, no próximo vídeo a gente vai falar bastante dela aqui, tá

---

← [Tutorial de utilização do LXD e LXC](../m02-containers-runtime/f404-m02-a05-tutorial-de-utilizacao-do-lxd-e-lxc.md) · [Docker vs Docker Inc](../m02-containers-runtime/f404-m02-a07-docker-vs-docker-inc.md) →
