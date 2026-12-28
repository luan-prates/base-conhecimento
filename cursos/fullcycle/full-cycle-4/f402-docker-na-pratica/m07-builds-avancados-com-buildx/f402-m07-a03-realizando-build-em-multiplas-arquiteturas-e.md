---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Builds avançados com Buildx"
aula: 3
titulo: "Realizando build em múltiplas arquiteturas e publicando imagem"
duracao: "11:41"
status: transcrita
conteudo_id: 14633
video_id: "9e6adbac-ed61-4e94-b8cc-15e381dc9419"
temas: []
---

# Realizando build em múltiplas arquiteturas e publicando imagem

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Builds avançados com Buildx](f402-m07-builds-avancados-com-buildx.md)

← [Criando e inicializando novo Builder](../m07-builds-avancados-com-buildx/f402-m07-a02-criando-e-inicializando-novo-builder.md) · [Trabalhando com cache de forma explicita](../m07-builds-avancados-com-buildx/f402-m07-a04-trabalhando-com-cache-de-forma-explicita.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, discutimos a criação do novo builder; executamos um docker ps e pudemos verificar que o container está presente.

Para facilitar a compreensão do que está acontecendo, farei o seguinte: executarei um docker exec -it, informarei o ID do container do meu build X (do build kit) e, em seguida, abrirei um shell para acessar o container. Ao entrar, você perceberá que estou em um ambiente totalmente isolado; ao executar um PS AUX, notará algo interessante: estão ativos os processos principais que permitem o funcionamento do Docker. Observe que o client não está presente, mas o processo pelo qual o Docker opera está em execução. Dessa forma, podemos visualizar esses processos que auxiliam em todo o processo de build. Esse é um ponto que gostaria de destacar.

Agora, como executar essa operação no dia a dia? É bem simples, principalmente quando usamos docker buildx ls e verificamos que o MyBuilder está em funcionamento. A partir deste momento, os comandos são muito semelhantes aos do docker build tradicional.

Como funciona aqui? Por exemplo, executarei um docker build x com a opção --platform e indicarei: linux/amd64, linux/arm64, seguido de --t para designar o linux/arm64 e a imagem que desejo utilizar. Em seguida, inserirei o nome do repositório utilizado para as imagens, como docker golang. No diretório do node, utilizarei docker node example:latest e, acredito, seja necessário incluir também o ponto que indica o diretório atual, o que auxiliará na construção da imagem.

Vamos verificar se houve algum erro de digitação. Esqueci apenas de um comando básico: é necessário utilizar docker build x build; esse é um ponto importante: você deve indicar que deseja realizar o build. Ao pressionar Enter, o processo de build da imagem será iniciado.

Observe que, enquanto o build é realizado, estão sendo construídas as versões ARM64 e AMD64. Esse processo foi, provavelmente, mais rápido para o Node 21.1, que estávamos testando, pois a versão ARM já estava presente no cache local da minha máquina; entretanto, a versão AMD64 não estava, uma vez que minha máquina não utiliza AMD64. Nesse caso, é necessário o AMD64 para realizar o build dessa imagem, razão pela qual aguardo o download do pacote completo do Node. Poderia ter sido utilizado o Alpine ou o Slim, mas, como já iniciamos o processo, aguardaremos o download de todos os layers e, posteriormente, a execução do npm.

Aguarde um pouco até que o processo seja concluído. O "Building context, etc." está no passo 1. Creio que falta apenas esse layer para ser baixado, e há outros componentes que estão sendo baixados para o RM64 também.

Um ponto interessante é que, ao utilizar esse recurso, torna-se possível trabalhar com cache. Ao armazenar em cache todos esses builds, você terá o histórico de todas as compilações, aproveitando o cache desses processos para realizar builds futuros, o que é extremamente importante.

Na primeira execução, obviamente, será necessário baixar todos os arquivos, o que pode demorar, pois os dados estão sendo transferidos do meu computador para o ambiente. Entretanto, uma vez que o cache esteja estabelecido, esses processos se tornam muito mais rápidos.

Além disso, se você já trabalhou com GitHub Actions, por exemplo, ou Azure DevOps, existem ações que permitem executar um docker build normal; contudo, há uma ação chamada BuildX que é bastante útil, pois possibilita o uso desses caches para builds futuros. Isso faz uma grande diferença.

Contudo, na primeira vez, ele precisa baixar tudo e extrair todos os arquivos para armazená-los no cache no momento da execução. Prefiro apresentar essa situação de forma direta, sem pausar o vídeo para instalar tudo, para que vocês possam entender e alinhar as expectativas em relação aos primeiros downloads. Outra questão é que cada imagem do Node tem 1.7 GB, portanto, estou baixando uma quantidade considerável de arquivos do meu computador, e agora o processo de execução começou.

Perceba que ele está executando o apt-get update referente ao build da versão AMD64, e, em seguida, já inicia o npm install, desta vez para a ARM64. Assim, você perceberá que, na maioria das vezes, enquanto ele estava processando a versão AMD64, já inicia as operações para a ARM64; isso evidencia que, a cada execução, você gera imagens para diversas plataformas.

Isso faz uma diferença significativa, pois, ao publicar uma imagem no Docker Hub ou em outro repositório, você observará que as imagens possuem plataformas e arquiteturas diferentes. Quando você efetua um pull, ele identifica que sua máquina é AMD64 e baixa essa versão; o mesmo ocorre para ARM, que é tratada de maneira equivalente. Esse é o primeiro passo para gerar o build dessas imagens.

Se você executar o comando docker images, verá a imagem node example, que acabamos de construir, e também a imagem do build kit, que é o container que está sendo executado em nosso ambiente isolado. E, obviamente, se desejar, como em qualquer outra imagem, é possível utilizar o comando docker inspect para verificar os detalhes das imagens; provavelmente, ele trará a arquitetura ARM64.

Agora, há algo importante a se notar: todas as vezes que você executar o BuildX dessa forma, antes de informar o ponto que indica o Dockerfile, você pode adicionar a opção "--push". Essa opção fará com que a imagem seja enviada para o seu container registry. Ela utiliza todo o cache já obtido, conforme configurado, e realiza o push para o seu registry principal.

Eu tenho, no meu caso, o Docker Hub como registry principal. Quando realizo um push, ele sobe a imagem criada para o Docker Hub. Esse é um ponto importante, e no próximo vídeo abordaremos o push de imagens no Docker Hub.

Ao fazer o push de imagens, o processo pode demorar um pouco mais, pois o upload é necessário. Embora muitos arquivos já estejam em cache, a operação foi executada rapidamente devido ao cache pré-existente na máquina. Nunca se esqueça: se você deseja publicar sua imagem, pode sempre adicionar a opção "--push" antes de especificar o Dockerfile, o que fará com que a imagem seja gerada e enviada para o registry desejado.

Dessa forma, temos a operação de push de imagem, por exemplo, "Docker example, latest". Posteriormente, ao discutirmos o Docker Hub para o upload de imagens, examinaremos essa imagem com mais detalhes. Uma característica interessante é que o processo gera o histórico de todos os builds realizados. No próprio Docker Desktop, há uma forma muito simples de visualizar, inclusive, builders externos.

Isso é relevante, pois, embora o builder que estamos utilizando (conforme o comando "docker buildx ls") seja local por padrão, isso não impede que você realize builds em outra máquina, na nuvem, por exemplo. Até o momento, a Docker Inc oferece um serviço chamado Build Cloud, que permite executar builds de forma muito mais rápida em sua infraestrutura, que é projetada especificamente para que os builds sejam executados sem emulação.

Portanto, você não precisa necessariamente construir as imagens utilizando a infraestrutura local do seu computador; é possível fazer isso na nuvem. No próximo vídeo, continuaremos a discussão e abordaremos também o uso do cache.

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre a criação do novo builder, nós demos aqui um docker ps e a gente consegue ver que a gente tem esse cara aqui. O que eu posso fazer agora, somente para a gente entender o que está rolando, é o seguinte, eu vou dar um docker exec-it, vou passar o id do container desse meu build X, do meu build kit, e aqui eu vou dar um SH para eu poder entrar nesse meu container. Quando eu entrar nesse container, você vai perceber aqui que eu estou em um ambiente totalmente separado, eu vou dar um PSAOX, e você vai perceber uma coisa aqui. Olha só que interessante.

**[00:48]** Eu tenho os processos principais aqui para o meu Docker poder funcionar. Deixa eu só ver um negócio. É que ele não tem o client aqui, né? Mas eu tenho o meu processo que o Docker acaba funcionando. Então, eu posso entrar aqui e ver esses processos que vão nos ajudar a fazer todo o processo aqui do nosso build, tá? Então, esse aqui é um ponto que eu queria mostrar para vocês. Legal? Agora, como que eu consigo fazer essa parada funcionar no dia a dia? Galera, é bem simples mesmo o que a gente acabou de ver, tá? Principalmente quando a gente dá um docker build x, ls, a gente vê que o MyBuilder está funcionando. Então, a partir de agora, os comandos são muito parecidos com o docker build normal.

**[01:38]** Então, como é que funciona aqui? Eu vou dar um docker build x, beleza menos menos platform, por exemplo e agora eu vou fazer o seguinte eu vou colocar assim, ó, linux barra amd64 beleza, vírgula não preciso nem dar espaço, né linux barra arm 64 menos t e aqui vai ser o meu Linux barra ARM64, menos T, e aqui vai ser a minha imagem, que eu quero trabalhar. Então, eu vou colocar aqui, Wesley Williams barra... Como que era o nome das imagens que a gente estava criando?

**[02:25]** Docker Golang. barra como que era o nome das imagens que a gente estava criando? docker golang eu estou na pasta do node, né? vou colocar docker node example dois pontos, latest latest aqui e eu acho que eu preciso ter também o ponto o ponto o ponto aqui ele vai nos ajudar a buildar a imagem então vamos lá, vamos ver se eu digitei alguma coisa errada ah, galera, pelo amor de Deus eu só esqueci de um comando básico, é docker build, é x build, tá? então isso é um ponto importante. Você tem que falar que você quer dar o build. E eu vou dar um enter aqui. E agora ele vai fazer o build da minha imagem aqui para mim.

**[03:12]** Agora, olha só que interessante, pessoal. Enquanto ele está fazendo o build, olha aqui. Ele está fazendo o build da versão ARM64. E ele está fazendo o build também da versão AMD64. Esse cara aqui, provavelmente, ele foi mais rápido, porque o Node 21.1 aqui, que era o que a gente estava testando, já tinha, provavelmente, no cache local da minha máquina, a versão ARM. Mas a versão AMD64 não tinha, porque a minha máquina, ela não é AMD 64, mas nesse caso eu preciso do AMD 64 pra eu fazer o build dessa imagem então por isso que eu tô nessa parte aqui, aguardando ele baixar aquele pacote inteiro do Node gigante, eu poderia bem ter colocado o Alpine ali, o Slim, alguma coisa desse tipo, mas vai que vai a gente já começou, vamos aguardar esse cara aqui baixar todos os layers, aí rodar o npm, provavelmente, né? Então, vamos aguardar um pouquinho ele fazer toda essa parada aqui dele.

**[04:19]** Building context, etc. Tá no passo 1. Acho que só falta esse layer aqui pra ele baixar lá. E tem os outros pedaços aqui que ele tá baixando aqui em cima do RM64 também, olha só. Agora, uma coisa que é interessante é que quando você trabalha com esse cara, você começa também a poder trabalhar com o cache. E quando você cacheia todos esses builds, você vai tendo o histórico de todos os builds, você tem o cache desses caras, e com o cache desses caras você reaproveita para fazer builds futuros. Então isso aí é extremamente importante. A primeira vez, obviamente, que ele está baixando, ele está precisando pegar tudo, ele demora porque eu estou baixando arquivos aqui, realmente, do meu computador.

**[05:12]** Então, ele tem que jogar isso dentro de um ambiente e tudo mais. Mas uma vez que você tem cache ou qualquer coisa desse tipo, esses processos são muito rápidos. E por isso que, se um dia você já trabalhou com GitHub Actions, por exemplo, Azure DevOps, existem sempre Actions ali que você pode dar um Docker Build normal, mas você vai ver que tem Action que é chamado de BuildX. E esse cara ajuda pra caramba nisso, porque você consegue, inclusive, usar esses tipos de cache pelos futuros builds que você vai acabar fazendo, tá? Então, isso aí faz uma diferença danada ali pra você. Mas, óbvio, primeira vez ele tem que baixar tudo, tem que extrair tudo pra guardar essas paradas todas ali no cache na hora que ele vai trabalhar.

**[06:00]** Eu prefiro jogar real aqui do que pausar o vídeo, instalar tudo e etc pelo menos vocês conseguem entender e alinhar a expectativa nos primeiros downloads, uma outra coisa que não ajudou muito né, é que cada imagem dessa do Node tem 1.7 giga, então tô baixando arquivo pra caramba aqui do meu computador, e agora ele tá, começou a execução aqui pra gente das coisas. Perceba que ele tá rodando aqui o apt-get update, e aqui ele tá fazendo referente ao build da versão AMD 64, tá? E agora já tá rodando aqui o npm install, mas nessa parte aqui, ó, da ARM 64 agora aqui. Então você vai começar a perceber que na maioria das vezes ele começa a rodar essas coisas, olha, enquanto ele tava fazendo lá, aqui já é do AMD64, então você começa a perceber que, né, cada vez você vai gerando imagens para diversos plataformas.

**[07:02]** E isso, pessoal, faz uma diferença danada, tanto que quando você publica uma imagem no Docker Hub ou qualquer coisa desse tipo, você vai perceber que aquelas imagens, elas têm plataformas, arquiteturas diferentes, que quando você dá um pull, ele vê que você é MD64, ele vai baixar, e ARM, ARM é a mesma coisa, tá? Então, aqui está o nosso primeiro passo que a gente conseguiu gerar o build dessas imagens. Se você dá um docker images agora aqui pra gente, cadê a nossa node example? Tá aqui, ó, essa nossa imagenzinha que a gente acabou de trabalhar. E a gente tem a imagem do build kit, que é o container que a gente tá rodando no nosso ambiente isolado aqui para a gente. E, obviamente, se a gente quiser, como qualquer outra imagem, eu posso dar um docker inspect e olhar as minhas imagens e tudo mais.

**[07:59]** Aqui, provavelmente, ele vai trazer a minha arquitetura RM64. Agora, tem uma coisa interessante que você tem que se ligar é que todas as vezes que você rodar esse buildex dessa forma como a gente fez você em seguida antes de você colocar o ponto, né, pra ele pegar o seu docker file, você pode dar um menos menos push e esse menos menos push, o que antes de você colocar o ponto, né, pra ele pegar o seu Dockerfile, você pode dar um "-push", e esse "-push", o que que ele vai fazer? Ele vai subir essa imagem no seu container registry ali pra você, ó. Ó, ele pegou tudo de cache já agora, né, obviamente, como a gente tinha colocado, e ele vai fazer o push, né, no seu registry principal.

**[08:46]** Eu tenho, no meu caso, o Docker Hub como registry principal. Então, quando eu estou dando um push, ele vai subir essa minha imagem criada lá no nosso Docker Hub. Então, esse aí é um ponto importante. Inclusive, no próximo vídeo, a gente vai falar sobre push de imagens ali no Docker Hub. Então, esse aí é um ponto importante. Obviamente, que na hora que ele vai fazer o pushing de imagens e coisas desse tipo, ele pode demorar um pouco mais, ele vai ter que fazer o upload disso. Obviamente, muita coisa também já vai ter que fazer o upload disso obviamente muita coisa também já vai ter em cache mas você percebeu aqui, eu não sei se você se ligou o quão rápido aqui foi feito porque isso aqui obviamente já tinha cache inclusive na minha máquina e tudo mais então nunca esqueça você já quer fazer isso e já publicar a sua imagem, você já pode botar sempre ali um menos menos push na frente, ele gera imagem e já sobe ali para o registry que você está querendo.

**[09:52]** Então, olha só, pushing imagem, Docker example, latest aqui para a gente, e depois, quando a gente for falar um pouquinho mais de Docker Hub para subir imagens, etc., a gente vai poder olhar pouquinho mais de Docker Hub para subir imagens, etc., a gente vai poder olhar essa imagem aí, tá? Uma coisa interessante é que ele sempre, tá? Vai gerar o histórico de todos os builds que aconteceu. Inclusive, no próprio Docker Desktop, depois a gente fala disso, você tem uma forma muito fácil de visualizar. Inclusive, você pode ver builder externos tá, por que que eu tô dizendo isso? porque esse builder que a gente tá trabalhando vamos lá, docker build x ls, né quando você olha esse cara, por padrão ele é local mas isso não significa que você pode realizar esse build em outra máquina, na nuvem por exemplo, e isso é muito louco, por exemplo pelo menos até agora a Docker a Docker Inc ela tem um serviço chamado Build Cloud, que serve exatamente para isso, para você conseguir fazer o build muito mais rápido na infraestrutura deles, e a infraestrutura deles nem roda Docker em Docker, é uma infraestrutura pronta mesmo para os seus builds rodar sem emulação.

**[11:18]** Então, realmente é fantástico, então sempre tem essa opção. Você não precisa necessariamente buildar usando a infraestrutura local que você tem aí no seu computador. Você pode fazer isso na nuvem, tá? Então, isso aí é importante para você se ligar. Próximo vídeo, a gente continua. Vou falar um pouquinho com você, inclusive, sobre cache. Beleza? Vamos nessa.

---

← [Criando e inicializando novo Builder](../m07-builds-avancados-com-buildx/f402-m07-a02-criando-e-inicializando-novo-builder.md) · [Trabalhando com cache de forma explicita](../m07-builds-avancados-com-buildx/f402-m07-a04-trabalhando-com-cache-de-forma-explicita.md) →
