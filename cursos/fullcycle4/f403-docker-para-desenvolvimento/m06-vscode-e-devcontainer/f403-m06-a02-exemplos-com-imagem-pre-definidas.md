---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 2
titulo: "Exemplos com imagem pré-definidas"
duracao: "14:57"
status: transcrita
conteudo_id: 14712
video_id: "77b32b5a-10e4-4afa-863d-6b0ee730c4e4"
temas: []
---

# Exemplos com imagem pré-definidas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Introdução ao Dev Container](../m06-vscode-e-devcontainer/f403-m06-a01-introducao-ao-dev-container.md) · [Exemplo com Dockerfile proprio](../m06-vscode-e-devcontainer/f403-m06-a03-exemplo-com-dockerfile-proprio.md) →

## Transcrição revisada pela plataforma

Continuamos a saga aqui no nosso curso de Docker para desenvolvimento. Vamos ver agora o primeiro exemplo com o DevContainer. Então, bora para o VS Code.

A primeira coisa que a gente deve fazer, obviamente, é instalar a extensão DevContainer. Então, você digita aí nas suas extensions a extensão provida pela Microsoft, né, que a gente vai usar. São duas coisas diferentes: a extensão é uma coisa e a especificação é outra. Então, a extensão DevContainer utiliza a especificação do DevContainer.

A gente já está aqui, no momento em que estou gravando, na versão 0.388.0. É assim que eles estão fazendo o versionamento.

Aqui eu quero começar mostrando um exemplo que vai te ajudar até em um cenário em que você não sabe criar o seu ambiente para desenvolvimento, independente da linguagem que você está, e você quer transferir essa responsabilidade para ele. Isso é possível também.

Eu vou criar um exemplo. Aqui em mais exemplos, vou colocar assim: dev container, e depois vou colocar imagem pré-definida, dessa forma. Mas imagine que essa pasta que está aqui dentro, que eu estou colocando para fins didáticos, para poder ficar tudo dentro do mesmo lugar, seria a pasta que você abriu aí como root no VS Code.

Mas vamos supor que eu queira criar uma aplicação Java. Vamos usar uma linguagem diferente aqui. Então, nós vamos fazer aqui o comando do VS Code e vai ter várias opções. Se você digitar devcontainer, tem um monte de coisas. E você vai escolher essa opção Open Folder in Container.

E ele já aponta para a raiz do meu projeto. No seu caso, você apontaria para a raiz do seu projeto. Mas não necessariamente tem que ser a raiz do projeto, é qualquer pasta que você quer desenvolver somente naquele lugar ali.

Então, eu vou escolher mais exemplos, Dev Container, imagem pré-definida. Vou dar um OK. E agora ele vai começar a fazer uma série de perguntas.

A primeira coisa é qual é a imagem que você quer usar para poder desenvolver. A gente depois vai ver a integração com um ambiente que já existe, mas como ele não encontrou nada ali, não encontrou Dockerfile, Docker Compose, então ele dá a sugestão. 

Nós vamos ter uma infinidade de imagens criadas pela Microsoft para poder prover um ambiente de desenvolvimento para várias linguagens de programação, e não somente linguagens, mas outras ferramentas juntas também.

Então, você vai encontrar Java, Python, Node, PHP, um monte de coisas. Se você pegar aqui a lista, e dentro de cada lista vão ter as versões das imagens. É muita coisa.

Vou digitar aqui Java. E Java tem Java sozinho, Java com Postgres. Quando ele mostra Java com alguma coisa, não significa que é na mesma imagem. Linguagem de programação e o Postgres. Aqui ele acaba criando um Docker Compose que vai ter um container com Java para você poder desenvolver e, no outro, o banco de dados.

Tem Java com TypeScript, tem coisas da Azure, enfim. Então, selecionando Java, ele vai perguntar qual é a versão da imagem. Eu vou usar essa última que está disponível aqui.

E ele pode fazer uma série de perguntas dependendo da sua linguagem de programação. Aqui ele está perguntando se eu quero usar algum dos gerenciadores de pacotes, o Gradle ou o Maven. Eu vou marcar aqui o Maven como OK.

E vem a parte de Features, que são ferramentas adicionais que você instala ali. Tem, por exemplo, o 1Password para poder gerenciar passwords, tem Git, tem Zsh. Eu não vou instalar nada disso aqui por enquanto, então eu vou dar apenas um OK.

E ele pergunta se você quer usar aquele Dependabot lá do GitHub. Não quero utilizar. Inclusive, antes isso aqui era padrão. Eles tinham colocado isso como padrão, aí sempre você tinha que ficar removendo essa pasta aqui.

Pronto. Então agora ele vai criar essa pastinha devcontainer. E aqui embaixo ele está mostrando que ele está iniciando. Aqui eu consigo ver os logs. Ele vai processar um monte de coisa para poder prover o seu ambiente.

Então, observe o que ele está fazendo. Está usando aqui um Dockerfile dele lá, baseado na imagem Java. A gente vai olhar tudo isso com calma. Está baixando aqui a imagem. Vamos aguardar.

Ele terminou de fazer o download da imagem. Agora eu quero que vocês vejam os próximos logs aqui. Até que ele não demorou bastante, mas é um monte de coisas que estão acontecendo aqui. Depois você vai se acostumando com isso aqui, até mesmo para poder fazer debug em determinados momentos em que algo não acontece.

Observe onde a gente está aqui em cima. Imagem pré-definida. Ele pegou aquela pasta, recarregou o VS Code e está aberto somente nela. E ele ativa esse modo aqui, Dev Container, aqui embaixo.

A princípio, inclusive, até o Copilot está com a extensão aqui, padrão minha. Deixa eu fechar.

E a principal diferença, logo de cara, é que, se eu abrir um terminal, olha só o que vai acontecer. Ele abriu um terminal exatamente no caminho. Se eu pegar aqui o pwd, vou ver que ele está pegando a minha pasta lá do Docker para desenvolvimento e fazendo aqui um apontamento.

Eu já estou dentro do container. Não preciso fazer mais Docker Compose, exec, up ou qualquer coisa desse tipo. Se eu quiser parar esse ambiente aqui, é só fazer um Close Remote Connection. Ou eu posso justamente voltar lá para o meu curso aqui.

Pronto. Ah, eu quero abrir de novo o DevContainer. Então, aqui no meu caso vai ser um pouquinho mais burocrático, porque eu tenho que passar lá a pastinha devcontainer e tal. E eu dou um OK de novo e ele levanta.

Quando eu faço um Close Remote Connection, o container ainda fica de pé, mas depois de um tempinho ele é removido. Ele demora esse delay porque, às vezes, você pode querer iniciar de novo. Então ele não precisa fazer o reboot do container.

Mas eu já tenho aqui um Java. Eu já tenho aqui um Java para poder trabalhar. Inclusive, ele usou aqui um OpenJDK. Tudo está dentro desse DevContainer.

Aqui eu tenho um manifesto de como essa aqui é a especificação que a extensão com o mesmo nome está usando. Esse name aqui equivale a esse name que está aqui embaixo. A imagem que a Microsoft está usando é essa. E essa imagem, você pode pegar o seu Dockerfile e usá-la, se você quiser.

E aqui a feature de habilitar o Java. Vamos dar uma olhada aqui em Extensions, na parte de Java. Isso aqui eu acho bacana, porque quando você pega uma extensão padrão, ou melhor, uma imagem padrão dessa, ela já vai instalar para você extensões para que você comece a desenvolver com aquela tecnologia ali.

Então, nós já temos esse Extension Pack Java devidamente instalado. Exatamente isso é por conta dessa parte aqui. E você já pode sair criando o seu arquivo main.java e etc., fazer o que você quiser.

Aqui abaixo nós temos outras opções que é possível mexer. Nós vamos mexer com elas durante as aulas. Mas imagine o seguinte: você tem essa especificação aqui com o seu VS Code, ela fica no controle de versão. O seu colega vai pegar esse projeto e ele vai ter a mesma experiência.

Vai instalar já direto, olha só, instalar já as extensões padrões. E é possível até adicionar outras aqui. Já está com cores, já está mais...

Esse aqui, se eu não me engano, acho que é o Zsh que ele está habilitado. Não é o Bash. Pelo menos não me parece o Bash. Mas, enfim, é um terminal já... é, o Zsh está aqui em cima. Então ele já habilitou um Zsh.

A gente já tem um terminal que vai melhorar os comandos. A gente consegue habilitar syntax highlight, enfim. É um ambiente que nem parece que a gente está dentro do container. Quando você olha para isso aqui, você acha que está na sua máquina.

Mas se a gente pega aqui o Docker Desktop, está aqui o meu container rodando. Na verdade, não. Esse aqui... espere. Eu acredito que o meu Docker Desktop bugou de alguma forma. Estava rodando aqui uma outra coisa.

Vamos aqui no próprio terminal mesmo. Docker ps. Essa imagem aqui é a do DevContainer, imagem pré-definida, etc. Aqui é o container com esse ID que está executando. E tem outros dois containers que não deveriam estar ali, mas eles estão ali.

Então isso aqui é uma alternativa muito legal. Você já pode ter um ambiente pré-preparado aí. E isso vai acontecer com outras linguagens. Por exemplo, Python. Ele já vai instalar aqui as extensões de Python, Pylance, Python, mais um monte de outras coisas já preparando.

No caso, como a gente colocou o Maven aqui também, ele instalou. Até o Gradle não está, mas ele coloca o Gradle, porque tudo faz parte desse extension pack aqui, o pacote que traz tudo. Inclusive esse IntelliCode aqui, mas como eu tenho licença do Copilot, ele acaba não instalando.

Então você desenvolve o que você quiser aqui, beleza. No momento em que você quiser desconectar, você pode abrir vários DevContainers e isso é muito bacana.

Vamos pegar um outro exemplo. Eu vou fazer aqui o seguinte: posso fazer um Close Remote Connection. Vou voltar lá para o meu Docker para desenvolvimento.

Essa imagem pré-definida aqui, vou colocar... acho que eu vou mudar o nome dela. Java pré-definido. Não tem problema mudar esse nome. Eu vou acrescentar mais um aqui: Java pré-definido com banco de dados. Com banco.

Agora vamos fazer o mesmo processo. Open Folder in Container. Aí seleciona mais exemplos, Dev Container. Aqui Java com banco. A gente vai selecionar aquele Java com Postgres lá. Vai ser um pouquinho diferente do que a gente viu aqui.

A mesma coisa. Vou colocar só o Maven. Não quero colocar nada ali porque já vem a maioria das coisas que a gente precisa. Então agora ele vai reiniciar o VS Code.

E aqui a gente pode acompanhar. Ele vai começar a fazer o download aqui, porque eu não tenho essa imagem. Ou melhor, acho que eu tinha, nem sabia que eu tinha. Quando a gente vê que ele está mostrando esses logs aqui mais verdinhos, é que deu certo.

Agora, no DevContainer, isso é um pouquinho diferente. Na verdade, ele não está apontando diretamente para a imagem. Eu posso apontar para um Dockerfile, para um Docker Compose. Ele criou um Docker Compose, inclusive até com o volume aqui do Postgres para não perder os dados.

Mas tem a aplicação Java que está fazendo o build através de um Dockerfile. Aqui está a imagem que é usada, que foi a mesma da anterior, mas agora ela está no Dockerfile. E ele está usando, lembra dos argumentos que a gente falava? Estão aqui os argumentos. Até uns ifs para poder instalar o Gradle, se é para instalar o Maven.

Mas tem aqui o banco de dados. Está pegando aqui a versão latest, que não seria legal. É bom colocar pelo menos alguma versão aqui. Mas ele já configurou tudo. Não preciso levantar nada. É só sair criando a minha aplicação aqui e ponto final.

Então isso aqui faz total diferença. Deixa eu tirar esse Copilot daqui. Então isso aqui faz total diferença.

Então o DevContainer permanece o mesmo, apenas com outra configuração. Se eu abrir aqui o terminal, ele vai mostrar até um pouquinho mais simples aqui com essa configuração.

Mas aqui está a principal diferença de se trabalhar com o modo normal. Veja que eu tenho aqui um volume que compartilha as coisas ali para o meu diretório. Inclusive o volume está até um pouquinho diferente, por conta também do diretório interno que a gente tem.

Mas quando eu chego aqui, por exemplo, e coloco um main.java, eu não estou editando esse arquivo dentro da minha máquina. Eu estou editando dentro do container. Porque o que interessa para a gente é o container.

E, nesse caso, está sendo sincronizado com a nossa máquina. Tem que ser sincronizado para a gente poder salvar o projeto. Mas, além disso, aqui já tem ferramentas como o Git, outras coisas também que já estão prontas.

Quando você pega essas imagens aqui, você já tem um ambiente básico ali para... inclusive, se eu estou mexendo com essa parte de ter uma IDE totalmente dentro do container, que é o que eu vou colocar entre aspas, por exemplo, a parte do Git, eu teria que fazer aqui, porque senão eu vou ter que abrir outro terminal à parte para poder fazer tudo que eu preciso.

Então a gente já entendeu aqui a ideia de como funciona. Vamos seguir aqui a nossa saga para poder usar esse DevContainer de uma forma melhor e conhecer como ele funciona também.

Então é isso, e até a próxima.

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos a saga aqui no nosso curso de Docker para Desenvolvimento. Vamos ver agora o primeiro exemplo com o DevContainer. Então, bora para o VS Code. A primeira coisa que a gente deve fazer, obviamente, é instalar a extensão DevContainer. Então, você digite aí nos seus extensions e a extensão provida pela Microsoft, né, que vai usar. São duas coisas diferentes. A extensão é uma coisa e a especificação é outra. Então, a extensão DevContainer utiliza a especificação do DevContainer. A gente já está aqui no momento que estou gravando a versão 0.388.0. É assim que eles estão fazendo o versionamento. Beleza. Aqui eu quero começar mostrando um exemplo que ela vai te ajudar até num cenário que você não sabe criar o seu ambiente para desenvolvimento independente da linguagem que você está.

**[00:55]** E você quer transferir essa responsabilidade para ele. Isso é possível também. Eu vou criar um exemplo. Aqui em mais exemplos. vou colocar assim, dev container, e depois vou colocar imagem pré-definida, desta forma. Mas imagine que essa pasta que está aqui dentro, que eu estou colocando para fins didáticos para poder ficar tudo dentro do mesmo lugar, seria a pasta que você abriu aí de modo root no VS Code. Mas vamos supor que eu queira criar uma aplicação Java. Vamos fazer uma... usar uma linguagem diferente aqui. Então nós vamos fazer aqui o comando do VS Code e vai ter várias opções. Se você digitar devcontainer, tem um monte de coisas.

**[01:45]** Aí você vai escolher essa open folder in container. E aí ele já aponta para a raiz do meu projeto, caso você apontaria para a raiz do seu projeto, mas não necessariamente tem que ser para a raiz do projeto, é qualquer pasta que você quer desenvolver somente naquele lugar ali. Então eu vou escolher mais exemplos dev container imagem pré-definida. Vou dar um ok. E agora ele vai começar a fazer uma série de perguntas. A primeira coisa é qual é a imagem que você quer usar para poder desenvolver. A gente depois vai ver a integração com um ambiente que já existe, mas como ele não encontrou nada ali, ele não encontrou dockerfile, docker-compose, então ele dá a sugestão. Isso que é fantástico, tá? Nós vamos ter uma infinidade de imagens criadas pela Microsoft pra poder prover um ambiente de desenvolvimento pra várias linguagens de programação e não somente linguagens com outras ferramentas juntas também. Então você vai encontrar aí Java, Python, Node, PHP, um monte de coisas, tá?

**[02:50]** Se pegar aqui a lista, e dentro de cada lista aqui vão ter as versões das imagens, é muita coisa. Então, vou digitar aqui Java. E Java tem Java sozinho, Java com Postgres. Quando ele mostrar assim Java com alguma coisa, não significa que na mesma imagem, tá? Linguagem de programação e o Postgres. Aqui ele acaba criando um Docker Compose que vai ter num container o Java para você poder desenvolver e no outro banco de dados. Tem Java com TypeScript, tem coisas da Azure, enfim. Então, selecionando Java, ele vai perguntar qual é a versão da imagem. Eu vou usar essa última que está disponível aqui. E aí ele pode fazer uma série de perguntas dependendo da sua linguagem de programação. Aqui ele está perguntando se eu quero usar algum dos gerenciadores de pacotes, o Gradle ou o Maven. Então eu vou marcar aqui o Maven como OK.

**[03:36]** E aí a parte de Features, que são ferramentas adicionais que você instala ali, até aqui o One Password, para poder gerenciar passwords, tem git vai ter zshell eu não vou instalar nada disso aqui por enquanto então eu vou dar apenas um ok e aí ele pergunta se você quer usar aquele dependabot lá do github não quero utilizar, antes inclusive isso aqui era, eles tinham colocado isso como padrão, aí sempre que você tinha que ficar removendo essa pasta aqui, pronto então agora ele vai criar essa pastinha dev container e aqui embaixo ele tá mostrando que ele tá iniciando, aí aqui eu consigo ver os logs, ele vai processar um monte de coisa pra poder prover o seu ambiente, então olha só o que ele tá fazendo tá usando aqui um docker file dele lá, baseado na imagem java, a gente vai olhar tudo isso com calma está baixando aqui a imagem vamos aguardar ele terminou de fazer aqui o download da imagem, agora eu quero que vocês vejam os próximos logs aqui, até que ele não demorou bastante, mas é um monte de coisas que estão acontecendo aqui, depois você vai se acostumando com isso aqui, até mesmo para poder fazer debugs em determinados momentos que não aconteçam, então olha onde que a gente está aqui em cima, imagem pré-definida ele pegou aquela pasta recarregou o VS Code e está aberto somente nela.

**[05:09]** E aí ele ativa esse modo aqui, Dev Container, aqui embaixo. A princípio, inclusive até o copalho está com extensão aqui, padrão minha. Deixa eu fechar e a principal diferença logo de cara, se eu abrir um terminal, olha só o que vai acontecer ele abriu um terminal exatamente no caminho se eu pegar aqui o pwd, vou ver que ele está pegando a minha pasta lá do Docker para desenvolvimento e fazendo aqui um apontamento. Eu já estou dentro do container, não preciso fazer mais Docker, Compose, Ezequiel, Up ou qualquer coisa desse tipo.

**[05:57]** Se eu quiser parar esse ambiente aqui, é só fazer um close remote connection ou eu posso justamente voltar lá pro meu curso aqui Pronto Ah, eu quero abrir de novo o dev container Beleza, então Aqui no meu caso vai ser um pouquinho mais burocrático Porque eu tenho que passar lá a pastinha Dev container e tal Aí dou um ok de novo, ele levanta. Quando eu faço um close remote connection, o container ainda fica de pé, mas daí um tempinho ele é removido, tá? Ele demora esse delay porque às vezes você pode querer iniciar de novo, então ele não tem que fazer o reboot do container.

**[06:44]** Mas eu já tenho aqui um Java. Eu já tenho aqui um Java para poder trabalhar. Inclusive ele usou aqui um OpenJDK. Tudo está dentro desse DevContainer, olha só. Aqui eu tenho um manifesto de como que, essa aqui é a especificação que a extensão com o mesmo nome está usando. Então, esse name aqui equivale a esse name que está aqui embaixo. A imagem que a Microsoft está usando é essa. E a imagem, você pode pegar o seu Dockerfile e usá-la se você quiser. E aqui a feature de habilitar o Java. Vamos dar uma olhada aqui em Extensions, na parte de Java Isso aqui eu acho bacana, porque quando você pega uma extensão padrão Ou melhor, uma imagem padrão dessa Ela já vai instalar para você extensões para que você comece a desenvolver com aquela tecnologia ali.

**[07:50]** Então, nós já temos esse extension pack Java devidamente instalado, exatamente isso que é por conta dessa parte aqui. E aí você já pode sair criando aí o seu arquivo main.java e etc, fazer o que você quiser. Aqui abaixo nós temos outras opções que é possível de mexer, nós vamos mexer com elas durante as aulas, mas imagine o seguinte, você tem essa especificação aqui com o seu VS Code, ela fica no controle de versão, o seu colega vai pegar esse projeto e ele vai ter a mesma experiência, vai instalar já direto, olha só, instalar já as extensões padrões e é possível até adicionar outras aqui. já está com cores, já está mais... Esse aqui, se eu não me engano, acho que é o ZShell, que ele está habilitado, não é o Bash, hein?

**[08:47]** Pelo menos não me parece o Bash, mas enfim, é um terminal já... é, o ZShell está aqui em cima, né? Então ele já habilitou um ZShell, a gente já tem um terminal que vai melhorar os comandos, a gente consegue habilitar syntax highlight, enfim, é um ambiente que nem parece que a gente está dentro do container. Quando você olha para isso aqui, você acha que você está na sua máquina, mas se a gente pega aqui o Docker Desktop, está aqui o meu container rodando, na verdade não, esse aqui, peraí. Eu acho que o meu Docker Desktop bugou de alguma forma. Estava rodando aqui uma outra coisa, então vamos aqui no próprio terminal mesmo. Do docker ps. Essa imagem aqui é a do dev container. Imagem pré-definida e etc. Aqui é o container com esse id que está executando e tem outros dois containers que não deveriam estar ali mas eles estão ali então isso aqui é uma alternativa muito legal que você já pode ter um ambiente pré-preparado aí e isso vai acontecer com outras linguagens, por exemplo python ele já vai instalar aqui as extensões de Python, PyLens, Python, mais um monte de outras coisas já preparando. No caso, como a gente colocou o Maven aqui também, ele instalou, até o Gradle não está, mas ele coloca o Gradle, porque tudo faz parte desse extension aqui, o pacote que traz tudo, inclusive esse IntelliCode aqui, mas como eu tenho licença do Copilot, ele acaba não instalando, né?

**[10:28]** Então você desenvolve o que você quiser aqui, beleza. No momento que você quiser desconectar, você pode abrir vários DevContainers e isso é muito bacana. Vamos pegar um outro exemplo. Eu vou fazer aqui o seguinte, posso fazer aqui um Close Remote Connection, vou voltar lá para o meu Docker para desenvolvimento. Essa imagem pré-definida aqui, vou colocar, acho que eu vou mudar o nome dela, Java pré-definido. Não tem problema mudar esse nome, eu vou acrescentar mais um aqui, Java pré-definido com banco de dados.

**[11:15]** Com banco. Então agora vamos fazer o mesmo processo. Open Folding Container, aí seleciona mais exemplos, Dev Container, aqui Java com banco, a gente vai selecionar aquele java com pós-press lá vai ser um pouquinho diferente do que a gente viu aqui então a mesma coisa, vou colocar só o maven, aí não quero colocar nada ali porque já vem a maioria das coisas que a gente precisa, né? Então agora ele vai reiniciar o VS Code. E aqui a gente pode acompanhar, ele vai começar a fazer o download aqui, porque eu não tenho essa imagem. Vamos, ou melhor, acho que eu tinha, nem sabia que eu tinha. Quando a gente vê que ele está mostrando esses logs aqui mais verdinhos É que deu certo Agora, no DevContainer, isso é um pouquinho diferente Na verdade, ele não está apontando diretamente para a imagem Eu posso apontar para um Dockerfile, para um Docker Compose Ele criou um Docker Compose Inclusive até com o volume aqui do Postgres para não perder os dados Mas tem a aplicação Java Que está fazendo o build através de um Dockerfile aqui está a imagem que é usada, que foi a mesma da anterior, mas agora ela está no Dockerfile, e ele está usando, lembra dos argumentos que a gente falava?

**[12:36]** Está aqui os argumentos, até uns ifs para poder instalar o Gradle, se é para instalar o Maven, mas tem aqui o banco de dados. Está pegando aqui a versão latest, que não seria legal, é bom colocar pelo menos alguma versão aqui. Mas ele já configurou tudo, não preciso levantar nada, só sair criando a minha aplicação aqui e ponto final. Então, isso aqui faz total diferença. Deixa eu tirar esse... ...pilot daqui. Então isso aqui faz total diferença. Deixa eu tirar esse... ...PoPilot daqui. Então o DevContainer permanece o mesmo, apenas com outra configuração. Se eu abrir aqui o terminal, ele vai mostrar até um pouquinho mais simples aqui com essa configuração, tá?

**[13:32]** Mas aqui tá a principal diferença de se trabalhar com o modo normal, mas veja que eu tenho aqui um volume que compartilha as coisas ali pro meu diretório, tá? Inclusive o volume tá até um pouquinho diferente por conta também do diretório interno que a gente tem. Mas quando eu chego aqui, por exemplo, e coloco um main.java, eu não estou editando esse arquivo dentro da minha máquina. Eu estou editando dentro do container. Porque o que interessa pra gente é o container. E aí nesse caso tá sendo sincronizado com a nossa máquina tem que ser sincronizado pra gente poder salvar o projeto, mas além disso aqui já tem ferramentas como o git, outras coisas também prontas, eu já tenho quando você pega essas imagens aqui você já tem um ambiente básico ali pra, inclusive se eu tô mexendo com essa parte de ter uma ideia totalmente dentro do container, que é o, que eu vou colocar entre aspas, né, por exemplo, a parte do Git, eu teria que fazer aqui, porque senão eu vou ter que abrir outro terminal à parte pra poder fazer tudo que eu preciso. Show de bola, pessoal. Então a gente já entendeu aqui a ideia de como que funciona. Vamos seguindo aqui a nossa saga pra poder usar esse dev container de uma forma melhor e conhecer como que ele funciona também. Então é isso aí e até a próxima.

---

← [Introdução ao Dev Container](../m06-vscode-e-devcontainer/f403-m06-a01-introducao-ao-dev-container.md) · [Exemplo com Dockerfile proprio](../m06-vscode-e-devcontainer/f403-m06-a03-exemplo-com-dockerfile-proprio.md) →
