---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Docker Desktop"
aula: 4
titulo: "Builds"
duracao: "07:20"
status: transcrita
conteudo_id: 14825
video_id: "46b841a7-c96b-483c-8633-cb16f8a32307"
temas: []
---

# Builds

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Docker Desktop](f402-m10-docker-desktop.md)

← [Volumes](../m10-docker-desktop/f402-m10-a03-volumes.md) · [Docker Scout](../m10-docker-desktop/f402-m10-a05-docker-scout.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, falamos sobre volumes e agora vamos falar sobre builds. A parte de build é absolutamente fantástica, e admiro o que a Docker está fazendo nesse caso. Permita-me dar um contexto.

Tudo que fazemos no Docker, quando executamos um Docker build, esse comando executa uma tarefa baseada em um builder. Discutimos isso, inclusive, como criar um novo builder. Assim, é possível utilizar os recursos do BuildX e realizar diversas operações. Temos o driver do Build – ou melhor, do Builder –, o driver container – isto é, docker e docker container –, e o docker container é o mais moderno, permitindo realizar builds para diversas arquiteturas de forma paralela, entre outros recursos. O mais impressionante é que, independentemente disso, todo build realizado fica registrado e é separado por builder, ou seja, você passa a ter todo o histórico desses builds.

Outra funcionalidade interessante é o Docker Build Cloud. O que o Build Cloud faz? Ele gera o build das suas imagens na nuvem, utilizando uma estrutura da Docker que não emprega Docker em Docker. Eles utilizam, se não me engano, máquinas bare metal, sem virtualização, para que os builds sejam executados na velocidade máxima, evitando emulação e outras complicações. Isso é muito útil quando se deseja realizar o build de forma mais rápida, sem sobrecarregar os recursos da máquina, principalmente na esteira de CI/CD.

Ao dar um push no seu repositório, por exemplo, no GitHub Actions, onde todo o processo de build é executado, em vez de rodar um comando docker build diretamente no GitHub Actions, você pode utilizar uma action do Docker Build Cloud. Nesse caso, a infraestrutura da Docker executa o build simultaneamente e gera imagens para várias arquiteturas. Isso é importante e o mais interessante é que o processo é muito mais rápido. Claro, trata-se de um serviço pago, mas vale a pena considerar. Ferramentas como GitHub Actions e Azure DevOps também são pagas, normalmente com base no tempo de execução. No GitHub Actions, por exemplo, você contrata horas de esteira de CI/CD, e cada build contabiliza o tempo utilizado. O Docker Build Cloud funciona de forma similar; às vezes, pode ser mais vantajoso pagar pelo Docker Build Cloud para economizar tempo na execução dos builds.

Perceba que existem essas opções e você pode acompanhar o histórico dos builds. Ao clicar no histórico do build, é possível ver detalhes de como ele foi realizado em tempo real, como o cache utilizado para otimizar o processo. Se você começar a realizar vários builds no mesmo sistema, perceberá que o cache é cada vez mais utilizado, inclusive em execuções paralelas.

Além disso, é possível visualizar quais dependências foram utilizadas e quais artefatos foram gerados. O Source mostra como o Dockerfile foi utilizado para esse build e traz os logs de tudo o que ocorreu durante o processo, exibindo todo o histórico.

Ele mostra aqui a duração que vai caindo e essa linha é baseada na quantidade de passos deste build. Agora, uma coisa interessante: deixa-me ver uma coisa aqui. A gente teve esse build que levou 9.9 segundos, outro build que levou 9.9 segundos e mais um build que também utilizou 9.9 segundos. Toda vez que você começar a rodar builds grandes, você pode começar a entender o tempo que eles estão gastando, os logs e tudo mais, para que você mesmo otimize esses builds antes mesmo de enviá-los para a nuvem.

As responsabilidades dos desenvolvedores estão mudando cada vez mais. Cada vez mais a gente tem mais funções. Uma das nossas funções hoje é conseguir gerar o melhor ambiente possível para quando a aplicação for para produção, de modo que ela seja mais performática. O ponto principal é que, muitas vezes, a gente não dispõe de ferramentas para perceber isso. Com o Docker Desktop, você consegue analisar suas imagens, a performance dos seus containers, o tempo de build, as camadas, como você pode melhorar, como pode fazer testes e tudo mais. Então, isso é bacana.

Active Builds são os builds que estão acontecendo neste exato momento. Aqui, ele chega a fornecer um comando do docker buildx build para que, caso eu vá para uma pasta no meu computador, eu cole esse comando e o build seja exibido em tempo real. Agora, uma coisa interessante: se você perceber, a gente tem aqui o Builder Settings. Eu vou clicar aqui, mas vamos abordar esse recurso quando acessarmos as configurações do Docker Desktop. Basicamente, ao acessar o Builder Settings, você consegue ver quais builders estão ativos no seu computador. Nesse caso, eu tenho um default e o Docker Linux, que é o que estou utilizando por padrão. Mas eu posso criar um novo builder usando o buildx, posso definir que o driver dele é docker container em vez de docker, por exemplo, e ativar esse builder para que, nos builds que eu realizar, seja utilizado o builder que acabei de configurar.

Portanto, isso para a gente é realmente importante. Está demonstrada aqui a parte de builds, que é super interessante. Dêem uma olhada e, obviamente, você pode apagar o histórico, se necessário. Vamos nessa.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou sobre volumes e agora a gente vai falar sobre builds, tá? A parte de build, galera, é uma parte, assim, absurdamente fantástica, porque eu tiro o chapéu pelo que a Docker está fazendo aqui nesse caso, tá? Então deixa eu dar um contexto para você. Tudo que a gente faz no Docker, quando a gente dá um Docker build, né? Esse Docker build, ele executa uma tarefa. Essa tarefa é baseada num builder. A gente falou sobre isso, inclusive como criar um novo builder. Então, você pode utilizar recursos lá do BuildX, a gente pode fazer bastante coisa. E a gente tem o driver do Build. A gente tem, do Builder, a gente tem o driver container quer dizer docker e docker container o docker container é o cara mais moderno e a gente consegue fazer builds com diversas arquiteturas de forma mais paralela com outros recursos e tudo mais mas o mais bacana é que independente disso todo build que você realizar ele fica registrado aqui.

**[01:06]** E ainda disso, ele faz essa separação por builder que fez esse build, né? Basicamente é isso aí. Então você começa a ter todo o histórico desses builds. E uma coisa bacana também é que o Docker, ele tem um cara chamado Docker Build Cloud. O que o Build Cloud faz? Ele faz a geração do build das suas imagens na nuvem, numa estrutura da Docker. Essa estrutura da Docker não usa Docker em Docker, ou seja, eles usam, se eu não me engano, inclusive máquinas bare metal, sem virtualização, para que os builds saiam na velocidade mais rápida possível, para evitar emulação e um monte de coisa. Então, isso ajuda muito.

**[01:52]** Quando você quer fazer o build e não quer usar essas coisas na sua máquina e quer fazer isso mais rápido, mas principalmente na sua esteira de CI e CD. Na hora que você dá um push do seu repositório, sei lá, num GitHub Actions da vida, onde ele faz todo o processo de build e tudo mais, ao invés de você usar e rodar um comando docker build dentro do GitHub Actions, você passa uma action lá do docker build cloud, por exemplo, e aí nesse caso, o que vai acontecer? Vai ser a infraestrutura da docker que vai fazer o build, ele faz isso simultâneo e você gera isso já para as várias arquiteturas. Então, isso aí é importante e o mais legal é que é muito mais rápido, né? E também é pago, mas olha só que interessante.

**[02:38]** O GitHub Actions, por exemplo, Azure DevOps, essas ferramentas, elas também são pagas. E normalmente elas são pagas a partir de tempo de execução. Por exemplo, o GitHub Actions, pelo menos até o momento, você contrata horas de esteiras de CICD, ou seja, há 10 horas de esteira. Então, toda vez que eu vou fazer um build, ele fica computando quanto tempo ele gastou para fazer aquele build. Deu aquelas horas, você tem que pagar mais. O Docker Build Cloud também tem algo similar. Então, às vezes, é melhor você usar o Docker Build Cloud pagando para o Docker Build Cloud, mas o Docker Build Cloud vai rodar o build mais rápido. Então, você economiza tempo para que você não gaste esse tempo a mais no GitHub Actions.

**[03:25]** Mas isso aí, galera, você veja por você mesmo, tá? É somente para você saber que existem essas opções e você consegue ver o histórico dos builds. Se você clicar aqui no histórico do build, é bem interessante porque você tem detalhes de como que isso aconteceu. Ou seja, em tempo real, como que isso foi acumulado e agora fica a parada bacana. O cache. O quanto cache, para esse build específico, ele foi utilizado para otimizar o processo de build. E é legal que, se você começar a pegar exemplos que a gente fez e que a gente foi utilizando processos de cache, toda vez que você começa a fazer várias vezes o build no mesmo sistema, você começa a perceber que o cache começa a ser mais utilizado.

**[04:11]** E também se você teve execuções em paralelas para fazer esse build. Então, galera, e quais são as dependências que foram utilizadas e quais os artefatos que foram gerados aqui para ele. Então, pessoal, assim, é bem bacana. Source, ele vai trazer aqui para a gente o quê? Como que foi o Dockerfile que foi feito esse build. E aqui tem os logs de tudo que aconteceu no build para gerar. Então, ele traz aqui todo o histórico desse cara. Então, ele mostra aqui a duração que vai caindo e aqui essa linha baseada na quantidade de passos desse build. Agora, uma coisa que é interessante, deixa eu ver uma coisa aqui.

**[04:59]** A gente teve esse cara aqui que realizou o build, 9.9 segundos. Tenho esse outro cara aqui que realizou o build, ó, 9.9 segundos. Tenho esse outro cara aqui que utilizou o build aqui também. Toda vez que você começar a rodar, tiver builds grandes, você pode começar a entender o tempo que ele está gastando, os logs e tudo mais, para você mesmo otimizar esses builds antes mesmo de mandar isso para a nuvem. Galera, novamente, tá? As responsabilidades dos desenvolvedores estão mudando cada vez mais. Cada vez mais a gente tem mais funções. Uma das nossas funções nos dias de hoje é conseguir gerar o melhor ambiente possível pra quando a aplicação for em produção, ela ser mais performática. O grande ponto é que muitas vezes a gente não tem ferramenta para conseguir perceber.

**[05:47]** Com o Docker Desktop, você consegue perceber isso, porque você consegue analisar suas imagens, você consegue analisar a performance dos seus containers, você consegue verificar o seu tempo de build, as camadas, como que você pode melhorar, como que você pode fazer testes e tudo mais. Então isso é bacana. Active Builds são os builds que estão acontecendo nesse momento, né? Então aqui ele dá até um comando, né, do docker buildx build. Para que caso eu vá numa pasta aqui do meu computador, eu colo esse comando e aí a gente vai ver esse build em tempo real acontecendo aqui. Agora, uma coisa interessante se você perceber, a gente tem aqui Builder Settings. Eu vou clicar aqui, mas a gente vai passar por esse cara quando a gente for nas configurações do Docker Desktop, tá?

**[06:33]** Mas basicamente, quando você vai nos Builder Settings, você consegue ver quais os builders que você tem, tá? No seu computador ativo, nesse caso. Nesse caso, eu tenho um default aqui e tenho o Docker Linux que é o que eu estou utilizando por padrão. Mas eu posso criar um novo builder usando lá o buildex, posso falar que o driver dele é docker container ao invés de docker, por exemplo e ativar esse cara aqui pra que os builds que eu coloque, ele seja utilizado o builder que eu acabei de trabalhar, tá? Então isso aqui pra gente é realmente importante, beleza? Então tá visto aqui parte de builds é super interessante dêem uma olhada e obviamente você pode apagar o histórico caso você precise, fechou? Então vamos nessa galera

---

← [Volumes](../m10-docker-desktop/f402-m10-a03-volumes.md) · [Docker Scout](../m10-docker-desktop/f402-m10-a05-docker-scout.md) →
