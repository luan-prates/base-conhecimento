---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Máquinas Virtuais e Containers"
aula: 4
titulo: "Comandos Essenciais do Docker"
duracao: "06:38"
status: transcrita
conteudo_id: 66034
video_id: "faca2aa2-a257-4e16-b9fe-04e06e5429db"
temas: []
---

# Comandos Essenciais do Docker

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Máquinas Virtuais e Containers](da18-m01-maquinas-virtuais-e-containers.md)

← [Ambiente de Execução Reproduzido e Isolado](../m01-maquinas-virtuais-e-containers/da18-m01-a03-ambiente-de-execucao-reproduzido-e-isolado.md) · [CGroups – Experimento de Controle de Uso de CPU](../m01-maquinas-virtuais-e-containers/da18-m01-a05-cgroups-experimento-de-controle-de-uso-de-cpu.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, muito bem-vindos à nossa aula. Antes da gente começar aquela parte de entender como é que os containers funcionam por trás das cortinas, eu queria fazer um ciclo de, não um desenvolvimento, mas um ciclo de como rodar, como parar, como ver quais são os containers que estão rodando. Então, a primeira coisa que a gente vai fazer é rodar um container. Então, a gente vai fazer o seguinte, vai fazer docker run, "-d", "-name", test-nginx, nginx. O que esse comando vai fazer? Ele vai rodar um container, esse "-d", significa que vai ser de-attached, quer dizer que ele vai rodar em background, ele não vai ficar preso no nosso teclado, ele vai ficar preso nesse container, ele vai rolar no background mesmo. "--name", significa que test-nginx é o nome do nosso container e a imagem do container é a imagem nginx. De onde vem essa imagem? Vamos olhar aqui no site do docker hub. Então, estamos aqui no site do docker hub, onde ficam hospedadas imagens do docker. Isso aqui é chamado de registro, onde estão as imagens que a gente baixa para poder instalar na nossa máquina.

**[01:11]** Então, se eu botar aqui nginx, nessa busca vai aparecer aqui nginx, que é a imagem que a gente está querendo baixar, que é de um servidor, um servidor web. A gente não está interessado agora em entender como funciona o nginx nem nada, é só para poder fazer funcionar um container na nossa máquina. Então, vamos lá. Novamente no terminal, vamos só apertar enter agora e ele vai primeiro baixar essa imagem, que é um arquivo, e depois criar o container a partir dessa imagem, que é a instância dessa imagem rodando. Então, ele está baixando. Você está vendo que ele está pegando uma parte de cada vez. Isso é uma coisa que eu vou explicar mais para frente, que são os layers, são as camadas da imagem. Isso é interessante, que facilita bastante o reaproveitamento da imagem.

**[01:58]** Então, ela rodou. E aí, como é que eu sei que a imagem está rodando? Como é que eu sei que ela está rodando agora na minha máquina? Eu vou fazer docker ps. É parecido com o comando ps do Linux. E aí, ele mostra que essa imagem está rodando com o nome teste nginx. Ela veio da imagem nginx. O comando que está sendo usado dentro da imagem é esse docker entry point alguma coisa. Ela está com a porta aberta, a porta 80. Esse servidor é um servidor web, então ele está com a porta aberta, a porta 80. E o id, a identidade desse container, que é essa instância da imagem rodando, é essa daqui. Eu posso também ver, com docker ps, containers que não estão rodando no momento. Se eu fizer docker ps-a, então vai listar todos. No caso, eu tenho um teste nginx, que está rodando nesse momento, up about a minute, quer dizer, ele está funcionando há mais ou menos um minuto.

**[02:58]** A partir dessa imagem, eu tenho esse daqui com esse nome estranho, que é escolhido pelo docker run, quando eu não passo o nome para ele, então ele começa a pegar palavras e emendar para criar um nome. A partir da imagem hello world, por quê? Porque eu rodei uma vez essa imagem. Quando eu rodei a segunda vez, quer dizer, criando um segundo container, ele criou um segundo container com outro nome a partir da mesma imagem. Então, a partir da mesma imagem, você já sabe que você pode criar múltiplos containers. Esses dois containers aqui, eles já saíram. Um foi há 22 minutos e outro foi há 24 minutos. Eu fiz isso em algum momento. Então, você já sabe até agora. Rodar um container, quer dizer, ele baixa a imagem a partir do docker hub, que é o registro dessas imagens. Com essa imagem, ele cria um container e ele roda, no caso com o "-d", ele roda em background. Se eu não colocar o "-d", ele vai ficar rodando, vai ficar aparecendo na tela esse container rodando. Então, normalmente não é o que a gente quer. A gente quer que ele rode normalmente em background.

**[04:00]** Então, os outros dois comandos que eu quero mostrar para vocês são o comando para parar. Primeiro, o comando para parar um container. Então, para parar um container, você pode passar o nome dele ou então uma id. Eu vou passar a id. Então, vou copiar aqui a id do container que eu sei que está rodando. Então, vou botar docker stop. E se eu for olhar agora, ele vai dizer que esse container saiu. Então, ele parou o container que está parado, mas ele pode ser reiniciado com docker start. Então, eu posso fazer docker start também e olhar novamente. Ele reiniciou há dois segundos e vou fazer o docker stop. Ele está parado novamente, vou verificar com o comando ps. Ele parou, beleza. E como é que eu removo esse container? É como se fosse uma espécie de desinstalação do container. Ele não vai necessariamente apagar a imagem, mas ele vai apagar a existência do container que você pode rodar novamente. Então, eu faço docker rm e vou colocar o id dessa imagem.

**[05:10]** Agora, se eu colocar docker ps a, você vai observar que o container sumiu. Ele não está nem entre os containers que estão rodando, nem entre os containers que estão parados, porque é como se você tivesse desinstalado o container. Então, você viu até agora como rodar um container, que significa baixar a imagem do registro do docker hub. Ele roda em background se você quiser, com o parâmetro "-d", que é o recomendado. Você sabe parar um container, você sabe verificar se ele está rodando ou não. Você sabe também reiniciá-lo com o comando start ou removê-lo completamente com o comando rm. Todos são subcomandos do comando docker. Eu só queria fazer esse fluxo para você entender como é que o docker funciona a alto nível. Só estou vendo os comandos executando e estou vendo que o docker está funcionando.

**[06:05]** Mas, mais para frente, a gente vai ver essa coisa mais a fundo. Mas, antes disso, eu queria muito desmistificar como é que o docker funciona. Então, nas próximas aulas, a gente vai ver isso daí, como é que é histórico, essa história de containerização, de criação de containers. Não é uma coisa que foi criada do dia para a noite. E também a gente entender bem como funciona a história dos cgroups e namespaces, que são a base, são os pilares do docker. Sem isso, o docker não funcionaria no Linux. Então, a gente vai fazer isso nas próximas aulas. Até lá!

---

← [Ambiente de Execução Reproduzido e Isolado](../m01-maquinas-virtuais-e-containers/da18-m01-a03-ambiente-de-execucao-reproduzido-e-isolado.md) · [CGroups – Experimento de Controle de Uso de CPU](../m01-maquinas-virtuais-e-containers/da18-m01-a05-cgroups-experimento-de-controle-de-uso-de-cpu.md) →
