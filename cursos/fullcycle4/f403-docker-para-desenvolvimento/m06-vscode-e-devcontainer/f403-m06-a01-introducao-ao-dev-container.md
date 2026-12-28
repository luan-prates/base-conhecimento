---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 1
titulo: "Introdução ao Dev Container"
duracao: "06:56"
status: transcrita
conteudo_id: 14710
video_id: "b6266be4-5144-450f-af96-503702e8d95a"
temas: []
---

# Introdução ao Dev Container

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Copiando arquivos de e para os containers](../m05-comandos-no-dia-a-dia/f403-m05-a08-copiando-arquivos-de-e-para-os-containers.md) · [Exemplos com imagem pré-definidas](../m06-vscode-e-devcontainer/f403-m06-a02-exemplos-com-imagem-pre-definidas.md) →

## Transcrição revisada pela plataforma

Continuamos essa saga aqui no nosso curso de Docker para desenvolvimento. Agora nós vamos para o capítulo de DevContainer, e esse capítulo vai ser muito importante, porque essa extensão, na verdade, não é só uma extensão, ela acaba sendo uma especificação criada pela Microsoft. Vai ser a melhor integração para desenvolvimento com container que nós temos hoje no mercado. Isso é muito importante.

Então, você vai entender essa extensão de cabo a rabo. A gente vai usar ela bastante. Aqui eu vou passar os principais pontos para que você consiga usá-la independente do ambiente que você esteja. Se a gente for pensar nos últimos anos, essa ideia de desenvolver com container vem cada vez ficando mais incentivada. As pessoas vêm usando, as empresas vêm utilizando, mas, mesmo assim, a gente tem a máquina, tem a IDE integradinha ali com a máquina, mas tem esse descolamento com o container.

O que o mercado vem cada vez mais fazendo é gerando integrações em todos os sentidos. A gente tem ferramentas como o Docker Desktop, o próprio DevContainer e várias outras ferramentas também, que é justamente para tornar esse ambiente com container confortável para poder desenvolver as nossas aplicações.

Vamos pegar o caso ali do nosso projeto Node, que a gente configurou um bom ambiente com Docker Compose e Dockerfile. Está bacana aquilo ali, mas agora tem o caso da IDE. Aqui é o principal ponto. A IDE não está integrada com o container. Apesar de a gente estar utilizando ali, ela está em um mundo diferente.

Então, por isso que existe essa barreira aqui. Eu tenho um container de um lado e a IDE não sabendo em que mundo ela está, qual é a linguagem de programação. As extensões da sua IDE não vão conhecer nada desse container seu. E isso é muito ruim, até mesmo porque o próprio container, apesar de ele estar com ambiente para desenvolvimento, a gente não tem nenhum terminal bacana lá dentro dele.

Poderia ter um shell, features, etc. A gente poderia ter outras ferramentas também, que não são só aquelas ferramentas que a gente instala no início da imagem. Eu poderia ter ferramentas para poder melhorar respostas do terminal, cores, e enfim, várias outras ferramentas que a gente tem de forma intrínseca na nossa máquina, mas que no container não tem.

Esse DevContainer vai resolver justamente essa situação. Ele vai trazer aqui o container para cá. Ele não vai apenas estar do lado da IDE. Ele vai ser o protagonista do nosso desenvolvimento. Então, ele vai fazer com que a gente tenha desde ferramentas até o próprio VS Code instalado dentro do container. Isso vai fazer total diferença na hora da gente desenvolver.

Você vai chegar ao ponto de não perceber até que você está usando um container para desenvolvimento. Aqueles comandos de ficar docker compose -f up não vão precisar mais. Não vai precisar entrar em um terminal. Tudo que você vai fazer ali, você até esquece, porque muitas vezes você nem está mexendo com o container em si. Você só está se preocupando em desenvolver.

Mas o DevContainer é muito aclamado hoje no mercado, e não é somente porque ele é uma extensão do VS Code. Na verdade, ele foi uma especificação criada pela Microsoft. Tem o site Development Containers, que é esse site aqui, que explana toda a especificação desse DevContainer.

No final das contas, o DevContainer vai ser um manifesto JSON. O container também tem um manifesto JSON, com informações como qual é a imagem dele, questão de network, IP, etc., que são os metadados. Então, eu vou ter os metadados desse DevContainer, que é como esse container tem que ser levantado, o que tem que ser instalado nele e outras configurações que sejam necessárias.

Mas a questão é que, como o DevContainer é uma especificação, ele não está preso somente ao VS Code. Várias outras IDEs do mercado utilizam essa especificação. Então, isso é interessante, porque você pode utilizar o VS Code para desenvolvimento, mas não impede que outras pessoas utilizem outras IDEs e vocês tenham experiências parecidas.

Eu não vou falar idênticas, porque você está usando outra IDE, são outras coisas que acontecem ali, mas o ambiente em si que você vai rodar no container vai ser o mais próximo possível ou, dependendo, até idêntico. 

Essa iniciativa de criar essa especificação para desenvolvimento é muito interessante. O DevContainer é um assunto que, se eu não me engano, tem uns três anos e pouco de existência, talvez até quatro. É muito pouco tempo. Ele mudou radicalmente nos últimos dois anos. A Microsoft deu um up nele. Ele melhorou em questão de performance. Até o próprio nome mudou. Antes se chamava Remote Containers. Acho que esse nome ficou bem melhor agora, Dev Containers.

Mas, se você quer hoje um ambiente, o melhor ambiente para você poder desenvolver com a sua IDE, não estou falando que todas vão ter, mas tente ver se tem DevContainer. Você vai ver que, durante as aulas, você vai perceber o quanto é confortável mexer com ele.

Com o tempo, você vai pegando casca com Docker. Você já está bem sólido nos fundamentos. Você não quer ficar mais importando, ficar rodando aqueles comandos, etc. Você roda aqueles comandos de vez em quando. A sua preocupação nem é mais se é o container. Você quer desenvolver a sua aplicação, rodar os seus testes, fazer todo o processo de entrega dela.

A gente pode ficar mais focado nisso, sem ficar rateando para mexer com essas coisas ali. Ele esconde todas essas complexidades e integra com a própria IDE.

Então, a gente vai ver aqui alguns exemplos. Nós vamos integrar ali com a nossa aplicação e tenho certeza que você vai sair daqui com a ideia: poxa, eu vou fazer isso aqui com o projeto que eu tenho, independente de qual projeto que seja, qualquer linguagem de programação ou framework.

Então, vamos seguir na nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** E aí, beleza? Continuamos essa saga aqui no nosso curso de Docker para desenvolvimento. Agora nós vamos para o capítulo de DevContainer e esse capítulo vai ser muito importante, porque essa extensão, na verdade, não é só uma extensão, ela acaba sendo uma especificação criada pela Microsoft. Vai ser a melhor integração para desenvolvimento de container que nós temos hoje no mercado. Isso é muito importante. Então, você vai entender essa extensão de cabarraba, a gente vai usar ela bastante, aqui eu vou passar os principais pontos para que você consiga usá-la independente do ambiente que você esteja. Se a gente for pensar nos últimos anos, que essa ideia de desenvolver com container vem cada vez ficando mais incentivada, as pessoas vêm usando, as empresas vêm utilizando, mas mesmo assim a gente tem a máquina, tem a ideia integradinha ali com a máquina, mas tem esse descolamento com o container.

**[01:00]** Então o que o mercado vem cada vez mais é gerando integrações de todos os sentidos. A gente tem essas ferramentas como o Docker Desktop, o próprio DevContainer e várias outras ferramentas também, que é justamente para tornar esse ambiente com o container confortável para poder desenvolver as nossas aplicações. Vamos pegar o caso ali do nosso projeto Node, que a gente configurou um bom ambiente com o Docker Compose e Docker File. Está bacana aquilo ali, mas agora tem o caso da IDE, né? Aqui é o principal ponto. A IDE não está integrada com o container. Apesar da gente estar utilizando ali, ela está num mundo diferente.

**[01:49]** Então, por isso que existe essa barreira aqui. Eu tenho um container de um lado e a IDE não sabendo em que mundo que ela está, qual é a linguagem de programação, as extensões da sua IDE, não vão conhecer nada desse container seu. E isso é muito ruim, até mesmo porque o próprio container, apesar dele estar com ambiente para desenvolvimento, a gente não tem nenhum terminal bacana lá dentro dele. Poderia ter uns shell, fichas, etc. A gente poderia ter outras ferramentas também, que não é só aquelas ferramentas que a gente instala no início da imagem, eu poderia ter ferramentas para poder melhorar respostas do terminal, cores, e enfim, várias outras ferramentas que a gente tem de forma intrínseca na nossa máquina, mas que no container não tem.

**[02:44]** Então, esse dev container, container vai resolver justamente essa situação. Ele vai trazer aqui o container para cá. Ele não vai apenas estar do lado da IDE. Ele vai ser o protagonista do nosso desenvolvimento. Então, ele vai fazer com que a gente tenha desde ferramentas e o próprio VS Code instalado dentro do container. Isso vai fazer total diferença na hora da gente desenvolver. Você vai chegar ao ponto de não perceber até que você está usando um container para desenvolvimento, aqueles comandos de ficar docker compose-f up, não precisa entrar num terminal, não vai precisar mais. Tudo que você vai fazer ali, você até esquece porque muitas vezes você nem está mexendo com o container em si, você só está se preocupando em desenvolver.

**[03:44]** Mas o dev container ele é muito aclamado hoje no mercado, mas não é somente porque ele é uma extensão do VS Code. Na verdade, ele foi uma especificação criada pela Microsoft. Tem o site Development Containers, que é esse site aqui, que explana toda a especificação com esse dev container. No final das contas, o dev container vai ser um manifesto JSON, o container também tem um manifesto JSON, como que o container, qual é a imagem dele, questão de network, IP, etc., que são os metadados. Então, vou ter os metadados desse DevContainer, que é como esse container tem que ser levantado, o que tem que ser instalado nele e outras configurações que sejam.

**[04:35]** Mas a questão é que como o DevContainer é uma especificação, então ele não está preso somente ao VS Code. Várias outras IDEs do mercado utilizam essa especificação. Então, isso é interessante porque você pode utilizar o VS Code para desenvolvimento, mas não impede que outras pessoas utilizem outras IDEs e vocês tenham experiências parecidas. Eu não vou falar idêntica porque você está usando outra IDE, são outras coisas que acontecem ali, mas o ambiente em si que você vai rodar do container vai ser o mais próximo possível ou dependendo até idêntico. Então, isso aqui é muito legal. Essa iniciativa de criar essa especificação aqui para desenvolvimento e assim, DevContainer é um assunto, se eu não me engano acho que ele tem uns 3 anos e pouco de existência talvez até 4 é muito pouco ele mudou radicalmente nos últimos 2 anos, a Microsoft deu um up nele, ele melhorou em questão de performance, até o próprio nome, antes se chamava RemoteContainers acho que esse nome ficou bem se chamava Remote Containers, acho que esse nome ficou bem melhor, de Dev Containers, mas se você quer hoje um ambiente, o melhor ambiente para você poder desenvolver com a sua ideia, não estou falando que todas vão ter, mas tente ver se tem o Dev Container, você vai ver que durante as aulas você...

**[06:02]** é tão confortável mexer com ele de você não, porque com o tempo você vai pegando casca com o dock, você já tá bem sólido nos fundamentos, você não quer ficar mais importando, ficar rodando aqueles comandos, etc você roda aqueles comandos de vez em quando a sua preocupação nem se é o container você quer desenvolver a sua aplicação rodar os seus testes, fazer todo o processo de entrega dela. A gente pode ficar mais rateando para poder ficar mexendo com as coisas ali. Então, ele esconde todas essas complexidades e integra com a própria IDEF. Maravilha, pessoal. Então, a gente vai ver aqui alguns exemplos, nós vamos integrar ali com a nossa aplicação e tenho certeza que você vai sair daqui com a ideia, poxa, eu vou fazer isso aqui com o projeto que eu tenho, independente de qual projeto que seja, qualquer linguagem de programação ou framework.

**[06:52]** Então, vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Copiando arquivos de e para os containers](../m05-comandos-no-dia-a-dia/f403-m05-a08-copiando-arquivos-de-e-para-os-containers.md) · [Exemplos com imagem pré-definidas](../m06-vscode-e-devcontainer/f403-m06-a02-exemplos-com-imagem-pre-definidas.md) →
