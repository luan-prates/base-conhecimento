---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 2
titulo: "Buildkit"
duracao: "13:00"
status: transcrita
conteudo_id: 16300
video_id: "a28ad3c4-7460-46a3-a00c-b34777c0cddf"
temas: []
---

# Buildkit

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Legacy builder](../m03-sistema-de-build-do-docker/f405-m03-a01-legacy-builder.md) · [Habilitando Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a03-habilitando-buildkit.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o Build Kit, que é esse componente que foi gerado quando o Docker Monolith foi quebrado e foi gerado esse componente com o Mobi Project, que é o que é recomendado agora se você quiser ter uma melhor experiência para fazer o build das imagens. E não uma melhor experiência, se você quiser de fato ter uma ferramenta bacana para poder fazer os seus builds em qualquer ambiente que você esteja. Olhando aqui logo de cara nós vemos que toda essa arquitetura aqui é bem diferente do Legacy Builder. Vamos pegar aqui para cima que é basicamente containers temporários com commits aqui nós já temos muito mais camadas, vamos entender como que isso funciona.

**[00:51]** O Docker tem esse componente ali por debaixo dos panos e tem uma forma de fazer a ativação dele. Quando você roda docker build x, se remete ao build kit, porque o build x vai ser o client para poder acessar o build kit. Quando rodamos docker build x build mais alguns outros parâmetros, então ele vai realizar o build. Acontece que na verdade como hoje ele vem como o builder padrão do docker se você rodar apenas um docker build é igual ao docker build x build. Mas se você quiser fazer alguma coisa diferente com o build kit, você tem que fazer um docker build x. Então imaginando que nós tenhamos aqui o mesmo docker file, que é um docker build x. Então, imaginando que nós tenhamos aqui o mesmo docker file, que é um docker file voltado para o Node.js, ao fazer esse comando, ele será interpretado antes por um front-end.

**[01:56]** Front-end é o conceito dessa arquitetura, que vai ser alguém responsável por traduzir as instruções da imagem e converter para o LLB, que é justamente esse carinha que está aqui, que é uma abreviação de Low Level Build, que vai ser um grafo acíclico. Nós vamos falar disso daqui a pouco que vai ter todas as instruções necessárias ali no baixo nível para que o build kit back-end gere a imagem no final das contas mas vamos voltar aqui para esse front-end o que é essa questão de tradução da imagem?

**[02:48]** Significa que agora nós podemos ter, vamos dizer assim, um idioma mais humanista. A ideia é justamente permitir que eu não tenha apenas o que, inclusive está escrito aqui, dockerfile, eu não tenha apenas o dockerfile provido pela própria docker para ser como base para montar as minhas instruções da imagem. A ideia é deixar isso livre. Se eu quiser fazer isso com o YAML, se eu quiser fazer com o JSON, com o próprio Dockerfile ou com qualquer outro formato, está livre. Então, quem faz essa conversão para esse formato aqui é esse front-end.

**[03:39]** Então, isso permitiu que várias pessoas criassem os seus front-ends para permitir outros dialetos. Temos opções de terceiros, mas o que acontece é que tem um frontend chamado de Dockerfile que cuida de converter um Dockerfile convencional para esse LLB. Vamos pegar o buildkit que está lá na conta do MobiPro Project no GitHub. Aqui nós temos uma documentação sobre essa ferramenta do Build Kit e tem a parte do Exploring LLB. Aqui nós temos vários, todos aqui são front-ends de terceiros e proveu uma linguagem diferente do dockerfile para que a gente possa fazer essa conversão.

**[04:31]** Pegando esse build pex, inclusive é um projeto que já foi abandonado, esse é o risco de você escolher alguma coisa que você não tem manutenção nenhuma. Mas nós podemos criar um arquivo YAML para poder descrever as mesmas coisas que um Dockerfile. Aí tem esse comando aqui para poder fazer, é um pouco maior, para poder usar um outro front-end que não é o próprio Dockerfile da Docker. Inc inclusive tem até um que é python aqui, esse moppy aqui esse até que quando estou gravando tem um mês só então ele está sendo mantido então também está utilizando oAML, e aí a questão é que ele vai disponibilizar de uma maneira diferente, vai facilitar algumas coisas, às vezes, que a gente tem que ficar fazendo muitos runs para poder configurar alguma coisa. Então, é uma abordagem totalmente diferente.

**[05:49]** Aí aqui embaixo também provavelmente ele deve disponibilizar o comando para poder fazer a... Existem algumas formas de a gente, vamos dizer assim, setar, atribuir esse build. Está vendo aqui essa parte que tem esse build, que isso aqui é uma outra forma de fazer, mas esse build com o "-frontchange", olha essas duas opções. Eu tenho o "-frontchange gateway.v0", e o "-opt", apontando para esse cd julian barra mop alguma coisa. O que acontece aqui é que quando você usa o front-end dockerfile, não precisa fazer nada, ele já sabe que você está jogando, ou pelo menos ele espera um dockerfile. Mas aí quando você está usando um front-end de terceiros, é necessário passar esse front-end gateway.v0, que é um front-end que vai ser responsável por carregar um outro front-end de terceiros.

**[06:49]** Então, nós estamos, na verdade, utilizando dois. E aí, esse front-end que está aqui, isso aqui é uma imagem Docker também, que está registrada no Docker Hub. Então, aqui nós temos o docker barra docker file. O front-end da própria Docker acaba sendo uma imagem que vem junto ali com o Docker. Então, ela é ativada quando se faz um build com o build x. E a questão é que esse front-end permite que você tenha versionamento. Então, nós podemos ter essa linguagem para poder descrever o que nós queremos na imagem, sendo melhorada ao longo do tempo. Então a gente vê aqui um controle totalmente diferente. Você vai encontrar, por exemplo, essa outra essa imagenzinha aqui, se eu jogar ela aqui no DocUp, ela está aqui.

**[07:47]** No caso não tem documentação e etc, enfim. Questão que às vezes eu posso pensar, poxa, mas vou ter vários projetos, isso pode ser abandonado, mas pense que isso pode ser construído por várias empresas, ambiente mais restrito e você pode já construir um dialeto que facilite mais porque você já tem uma forma de montar as suas imagens enfim, então é muito melhor ter esse padrão aberto no final das contas, mas o que vai acontecer é que independente do front-end todos eles vão ter que gerar esse LLB. O que seria esse LLB? Aqui dentro do build kit, na parte de solver, pb, que é o protobuf, ops, ponto proto, aqui nós temos, imagine isso aqui como se fosse um contrato, isso aqui é chamado de protobuf, que é um formato que foi criado para poder trabalhar com o gRPC, que é um protocolo de comunicação que foi criado pela Google.

**[08:58]** Então, esse protobuf é o formato que é usado para saber, tanto o cliente quanto o servidor, como que eles vão se comunicar, não é igual a HTTP que é enviado o texto. E esse protobuf acaba gerando um contrato mais formal, porque em um HTTP você pode tentar enviar coisas erradas para o servidor, aí fica a cargo dele te devolver a resposta. Aqui nós já temos um contrato muito bem definido e podemos depois trabalhar com o formato de dados binário, enfim, algo que acaba acelerando ao invés de trabalhar com JSON, que tem texto, tem que fazer serialização, deserialização de texto, enfim, acaba sendo muito mais burocrático.

**[09:46]** Então, esse arquivo aqui define como o grafo tem que ser montado. Então, quando vai ser usada a plataforma no build, tem aqui as opções, os dados de entrada. A gente vai ver, por exemplo, o source operation, que é um tipo de dado. A imagem que está entrando, então aquele from acaba sendo transformado nisso aqui. O ponto é que nós vamos ter algo assim gerado com aquele protobuf. Vou tentar pegar essa imagem aqui e jogar lá para que vocês entendam. Cada operação dessa aqui é uma instrução que está naquele arquivo. Então, como eu tenho esses dois source op, então significa que essa imagem tem multistaging.

**[10:40]** Então, esse primeiro aqui, que é o que está começando o grafo, depois ele já vai para o run, que é esse exec op, ele vai fazer uma instalação ali com golang, aí depois ele vai fazer o copy, enfim. Aqui nós temos o grafo acíclico, porque ele não volta novamente no começo, ele sempre vai chegar lá no final e vai ter o comando final que vai ser o início do container. Um grafo cíclico pode voltar em algum nó. A gente não tem esse comportamento aqui, mas uma visão mais de cima, mais panorâmica, nós vemos esse protobuf sendo gerado dessa forma. E o que acontece então?

**[11:33]** Isso é o low-level build, que vai ser interpretado pelo build kit back-end, que é, no final das contas, um servidor. Como nós temos o docker-demo como um servidor que é acessado ali pelo docker-cli, que é o que a gente faz no terminal, quero criar uma imagem, na verdade quero criar um container, quero criar um volume, tudo vai para o servidor do docker. Então nós temos o build-ex como cli e o build-kit--end, que é o nome mais formal, como o servidor. Podemos chamar também de build kit da T-Mobile. Então, a partir desse Docker build X, nós vamos fazendo todas as chamadas.

**[12:21]** Aqui há uma arquitetura cliente-servidor. E no final das contas, depois de ser interpretado tudo, aí vai para o Docker Image. Mas além disso, essa questão de trabalhar com o versionamento desses front-ends, nós vamos ter vários benefícios, cache de várias formas, esses builds paralelos e novas mudanças que vão acontecendo, toda a contribuição que nós temos da comunidade. Então aqui já fica bem claro que nós temos uma ferramenta que foi um marco para que a gente tenha um novo cenário para esses builds das imagens.

---

← [Legacy builder](../m03-sistema-de-build-do-docker/f405-m03-a01-legacy-builder.md) · [Habilitando Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a03-habilitando-buildkit.md) →
