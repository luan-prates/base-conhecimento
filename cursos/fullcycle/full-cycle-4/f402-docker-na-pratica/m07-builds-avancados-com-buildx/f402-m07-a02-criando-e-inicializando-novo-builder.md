---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Builds avançados com Buildx"
aula: 2
titulo: "Criando e inicializando novo Builder"
duracao: "09:16"
status: transcrita
conteudo_id: 14632
video_id: "7f5af9d8-ab5f-49fb-8637-5037a8cc91f1"
temas: []
---

# Criando e inicializando novo Builder

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Builds avançados com Buildx](f402-m07-builds-avancados-com-buildx.md)

← [Introducao ao Buildx](../m07-builds-avancados-com-buildx/f402-m07-a01-introducao-ao-buildx.md) · [Realizando build em múltiplas arquiteturas e publicando imagem](../m07-builds-avancados-com-buildx/f402-m07-a03-realizando-build-em-multiplas-arquiteturas-e.md) →

## Transcrição revisada pela plataforma

Vamos falar sobre o Buildex. A primeira coisa que você tem que se atentar é que existe um comando chamado docker build e você coloca um X no final. Você vai perceber que existem diversos comandos. Vamos passar pelos principais que usamos no dia a dia. A minha ideia não é aprofundar nesses comandos, principalmente porque muitos deles serão usados mais em ambiente de produção, enquanto o foco deste curso é desenvolvimento, e não Docker para produção. Mas é importante entender que esse comando existe.

A primeira coisa que você deve saber é se há builders na sua máquina. Você terá, pelo menos, para conseguir gerar os builds atuais. Se eu executar um docker build xls, você verá, no meu caso, que há um builder na minha máquina, que é o padrão. Deixe-me diminuir um pouco a fonte e remover uma aba, pois assim fica mais fácil visualizar estes comandos. Ajustarei o zoom para deixá-lo em uma única linha; prometo que voltarei o zoom conforme necessário.

O que acontece é o seguinte: quando você analisa esse comando, a primeira coisa que precisa entender é que o Docker possui o que chamamos de contexto, ou Docker Context. O que é um Docker Context? Toda vez que você executa o Docker, ele utiliza uma interface de linha de comando, o Docker CLI, é sempre apontado para um daemon ou para um socket, para enviar os comandos ao processo do Docker que executa as tarefas. Essa é a arquitetura cliente-servidor do Docker. O importante é que posso ter um Docker instalado na minha máquina, em outra máquina, em outra VM ou em outro local, e posso criar diversos contextos para que, a cada execução do Docker CLI, ele aponte para o Docker desejado. Isso é fundamental de se entender.

Neste caso, ao utilizar o contexto default, você notará duas informações importantes. Ao executar “docker build dex ls”, a primeira informação é que estamos utilizando um contexto local, mas o principal ponto é o driver em uso nesse contexto default, chamado Docker. Esse driver é o mais simples que usamos no dia a dia ao trabalhar com imagens. Assim, o build é executado pelo daemon principal do Docker, ou seja, o Docker da nossa máquina, no meu caso, do meu Mac, que realiza o build. Quando utilizo outro driver, como o docker container, esse driver possui um outro Docker em seu interior, criando um ambiente isolado preparado para a geração. Mesmo trabalhando com o driver padrão do Docker, ele pode mostrar quais plataformas podem ser utilizadas para o build ou tentar construir as imagens. Contudo, se o QEMU (Quick Emulation), essa biblioteca e software que auxilia na emulação de diversas plataformas, não estiver configurado de forma adequada no Docker, esses builds podem apresentar problemas e não funcionar corretamente nessas plataformas.

Então, a forma mais garantida de trabalhar e gerar builds para outras plataformas é tendo um ambiente onde o QEMU esteja configurado. Vamos começar a trabalhar com esse recurso.

A primeira ação é criar o primeiro builder. Para isso, execute o comando:
docker buildx create
Em seguida, atribua um nome ao builder utilizando a opção "--name", por exemplo, "my builder". Além disso, utilize a opção "--driver" para definir o driver. Embora seja possível utilizar o driver "docker", que utiliza o Docker da sua máquina, neste caso opte pelo "docker container", que apresenta uma grande diferença.

Após criar o builder, você pode atribuí-lo como padrão com a opção "--use". Ao finalizar, execute o comando "docker buildx ls" para verificar que o builder está atribuído e que o socket associado ao Docker é exibido.

Note que o builder padrão já estava presente anteriormente. Se o builder recém-criado estiver inativo, é necessário ativá-lo utilizando o comando "docker buildx inspect --bootstrap". Este comando prepara o ambiente para funcionar corretamente.

Ao executar "docker buildx ls" novamente, você verificará que o builder está em execução, exibindo o build kit (neste exemplo, a versão .17) e as plataformas disponíveis para build.

Outra informação interessante é que o comando "docker ps" pode revelar a criação de um container adicional, o "BuildKit Buildx", que funciona como um ambiente isolado para a realização do build das imagens. Esse container permite o cache e possibilita a construção para outras arquiteturas, pois já possui o Docker e o QEMU instalados. Assim, é possível emular builds para plataformas diferentes da sua arquitetura atual, como a ARM.

Com o builder ativo e funcionando, se em algum momento for necessário trocar de builder, basta utilizar o comando "docker buildx" e escolher o builder desejado.

Nesse caso aqui é o meu MyBuilder para mim. Docker Build X é use mesmo. Por que ele não está rolando? Use MyBuilder. E aqui, quando eu seleciono o builder que eu vou trabalhar, se eu mudar aqui, eu acho que para default ele deve voltar. Default, ele voltou para o default. Docker Build X LS. O meu default está com um asterisco agora aqui. Se eu voltar para o meu MyBuilder e der um ls, o MyBuilder agora está como default para eu trabalhar.

Esse aqui é o nosso primeiro passo para a gente conseguir trabalhar com o Docker em Docker. Vamos fazer o seguinte: no próximo vídeo, para este aqui não ficar muito grande, vamos analisar esse container do nosso ambiente isolado que a gente criou.

## Transcrição

**[00:00]** Bom pessoal, então vamos nessa aqui pra gente falar sobre o Buildex, tá? Então a primeira coisa que você tem que se ligar é que existe um comando chamado docker build e você coloca um X no final, né? Então você vai perceber aqui que você tem diversos comandos aqui. A gente vai passar pelos principais que a gente acaba usando mais no dia a dia. A minha ideia também aqui não é ficar aprofundando nesses caras, principalmente porque muitos deles você vai usar mais em ambiente de produção e o foco desse curso tem um foco muito mais em desenvolvimento, não é um foco de Docker para produção. Mas é importante você entender que esse cara existe. A primeira coisa que você tem que saber é se você tem builders na sua máquina. E você vai ter, pelo menos, pra você conseguir gerar os builds atuais.

**[00:51]** Então, se eu der um docker build xls, você vai ver aqui, nesse meu caso, que eu tenho um builder na minha máquina, que é o padrão. Tá? Então, deixa eu tentar diminuir um pouco a minha fonte, deixa eu remover uma aba aqui também, porque daí fica mais fácil de a gente conseguir visualizar esses caras aqui, ó. Então deixa eu diminuir mais um zoom, talvez fique até ruim ainda pra você ver, mas eu tô tentando deixar ele numa linha só, eu volto o zoom aqui, eu prometo para você. Então aqui, o que acontece? Quando você olha esse tipo de cara, a primeira coisa que você tem que entender é que o Docker tem algo que a gente chama de contexto. Docker Context.

**[01:38]** O que é um Docker Context? Toda vez que você roda o Docker, ele é um Command Line Interface, é o Docker CLI aqui. E esse Docker CLI, ele sempre vai ser apontado para um daemon, ou para um socket, para que ele mande os comandos para o processo do Docker executar as coisas. É assim que funciona a arquitetura do Docker, client-server. O lance é que eu posso ter um Docker instalado na minha máquina, eu posso ter um Docker instalado numa outra máquina, eu posso ter um Docker instalado numa outra VM, eu posso ter um Docker instalado não sei na onde, e eu posso criar diversos contextos para que cada vez que eu rode o Docker CLI, ele aponte para o Docker que eu queira. Então, isso é importante você entender. Então, aqui nesse meu caso, quando eu estou colocando aqui default, você vai perceber duas coisas importantes que eu quero que você olhe.

**[02:30]** É docker build dex ls. Primeira coisa é que você vai ver aqui que a gente está dentro de um contexto local, mas o principal ponto aqui está o driver que ele está trabalhando aqui nesse default. Como é que ele chama? Docker. E esse drive Docker, ele é o drive mais simples que a gente tem e que no dia a dia a gente vai utilizar nas nossas imagens, quando a gente trabalha. Então, o build é executado pelo daemon principal do docker, tá? O nosso docker de da nossa máquina, do meu mac, tá? Nesse caso aqui, é o cara que vai realizar o build.

**[03:16]** Fechou? Quando eu tenho um outro driver aqui, que é o docker container, né? Esse outro drive de Docker Container, ele tem um outro Docker de dentro dele. E daí, esse ambiente isolado é o cara preparado pra conseguir gerar. Se mesmo assim você perceber, mesmo trabalhando com o driver normal aqui do Docker, em relação a plataformas, ele consegue me mostrar quais são as plataformas, por exemplo, que eu poderia fazer o build, ou tentar buildar as minhas imagens. Mas, se o QEMU, o Quick Emulation, essa library, esse software, que nos ajuda a emular diversas plataformas, não estiver configurado no Docker, não estiver configurado de uma forma adequada, esses builds aqui podem dar ruim, chegar lá na frente e nem funcionar direito nessas plataformas, tá? Então, a forma mais garantida de você garantir, óbvio, né, pra trabalhar e gerar builds pra outras plataformas é tendo um ambiente onde o QEMU, ele esteja configurado, tá?

**[04:27]** Então, vamos começar a brincar com esse cara. Primeira coisa que eu vou fazer, eu vou até aumentar a fonte aqui, eu vou criar o meu primeiro builder, tá? Então, eu vou criar assim, ó, docker build x, ok? Create, e agora eu vou dar um nome aqui pra ele, então eu vou falar assim, menos menos name e eu vou chamar esse builder de my builder, tá? só pra gente saber que eu acabei de criar esse cara, e agora olha só que interessante, eu vou também colocar menos menos driver, e aqui eu poderia colocar docker, que é aquele driver mais simples, que utiliza inclusive o que? O próprio docker da minha máquina, mas nesse caso eu vou utilizar docker container.

**[05:16]** Então, está aqui uma grande diferença. E depois, se eu quiser, já em seguida, eu posso dar um "-use", para ele já atribuir esse cara como padrão. Então, eu posso dar um menos menos use pra ele já atribuir esse cara como padrão, então eu vou dar um enter aqui e ele vai criar, acabou de criar o meu builder aqui, agora o que que eu vou fazer? Eu vou dar um docker build x ls e você vai ver agora aqui que o meu builder tá ele tá atribuído aqui, né? Ele mostra até o socket que ele tá atrás no docker. Aqui, esse meu builder padrão ele já estava aqui, tá? Até então sem problema. Mas se você perceber aqui, esse cara que eu acabei de criar ele está inativo.

**[06:04]** Isso significa que eu não vou conseguir botar esse cara pra funcionar, como que eu consigo colocar esse cara ativo eu vou dar um docker build x inspect bootstrap, esse cara vai botar esse ambiente pra rodar legal? então ó, acabou de botar aqui colocou pra rodar, então está ativo. Vou dar um build.xls novamente e agora você vai perceber aqui que ele está running, mostra o build kit dele, nesse caso aqui está .17, esse cara aqui está um pouco mais antigo e aqui fala as plataformas que eu consigo trabalhar para utilizar esse meu builder aqui. Uma outra coisa interessante, deixa eu só fazer o seguinte, quer ver?

**[06:51]** Eita, Docker PS aqui. Se você olhar aqui, galera, olha só que interessante. Ele criou um outro container aqui para mim. Olha só que legal. Deixa eu remover esses caras aqui. Eu vou diminuir a fonte, vai ficar melhor para você ver, tá? Olha aqui. Se você perceber agora, eu tenho um outro container chamado aqui BuildKit BuildX e esse container aqui é o tal do ambiente isolado para a gente realizar o build das nossas imagens e permite a gente ter cache e permite a gente fazer o build para outras arquiteturas porque esse cara aqui já tem um Docker instalado dentro dele, ou seja, ele tem um da mão própria e esse cara aqui também, ele tem o QEMU também Docker instalado dentro dele, ou seja, ele tem um da mão própria. E esse cara aqui também, ele tem o QEMU também já instalado, ou seja, eu consigo emular a geração de builds para outras plataformas sem ser a minha atual, que é a ARM.

**[07:59]** Então, isso aqui é o ponto importante. Fique vendo que quando eu tenho esse builder, ele vai criar um container aqui para mim. Fechou? Então, estou com o meu builder rolando. E agora, caso você um dia queira trocar de builder, você pode dar um docker build x e depois disso você pode escolher o seu builder. Nesse caso aqui é o meu my builder aqui para mim. pode escolher o seu builder, né? Nesse caso aqui é o meu MyBuilder, aqui para mim, tá? Docker Build X é Use mesmo, né? Por que que ele não está rolando? Ah, Use MyBuilder. E aqui quando eu seleciono o builder que eu vou trabalhar, tá? Se eu mudar aqui, eu acho que para default ele deve voltar. Default, ele voltou para o default. Docker Build X LS. Então, ó ele deve voltar, default ele voltou pro default docker build x ls então ó, o meu default tá com um asterisco agora aqui, se eu voltar aqui pro meu mybuilder e der um ls, o mybuilder agora aqui tá como default pra eu trabalhar, fechou? Então esse aqui é o nosso primeiro passo pra gente conseguir trabalhar aqui com o docker em docker. Vamos fazer o seguinte, próximo vídeo pra isso aqui não ficar primeiro passo pra gente conseguir trabalhar aqui com o Docker em Docker.

**[09:08]** Vamos fazer algo seguinte, próximo vídeo, pra isso aqui não ficar muito grande, vamos analisar esse container aí do nosso, desse ambiente isolado que a gente criou. Vamos nessa.

---

← [Introducao ao Buildx](../m07-builds-avancados-com-buildx/f402-m07-a01-introducao-ao-buildx.md) · [Realizando build em múltiplas arquiteturas e publicando imagem](../m07-builds-avancados-com-buildx/f402-m07-a03-realizando-build-em-multiplas-arquiteturas-e.md) →
