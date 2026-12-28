---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração Contínua"
aula: 4
titulo: "Criando imagem para produção"
duracao: "16:20"
status: transcrita
conteudo_id: 12222
video_id: "5c8c0177-67fe-4ebb-8e3c-ee7ef78511b7"
temas: []
---

# Criando imagem para produção

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração Contínua](f344-m29-integracao-continua.md)

← [Como vamos usar o multistage build para otimizar a produção da imagem](../m29-integracao-continua/f344-m29-a03-como-vamos-usar-o-multistage-build-para-otimizar.md) · [Criando docker compose para o CI](../m29-integracao-continua/f344-m29-a05-criando-docker-compose-para-o-ci.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos a nossa saga aqui no nosso CodeFlix, nosso time do catálogo. Então, vamos montar o nosso Dockerfile de produção. O nosso objetivo é justamente atender aqueles três estágios que nós falamos na última aula. A gente vai ter ali o desenvolvimento, que vai satisfazer a necessidade para a gente poder rodar os testes e tudo mais. Depois, vai ter o intermediário, que vai criar o dist e o nodemodules. E em production, vai ter, de fato, a menor parte possível. Vai ter somente a dist e o nodemodule, sem source, sem nada. E a gente vai tentar conseguir obter a menor imagem que for possível.

**[00:45]** Então, vamos aqui para o browser. Então, nós temos as nossas três etapas que nós vamos trabalhar. E eu acabei acrescentando algumas linhas aqui no meu dockerignore. Eu percebi que, lembrei, na verdade, no meu projeto, que eu tenho uma pasta .history, que ela nem vai ser usada, mas acrescentar coisas a mais no dockerignore aqui não vai ser ruim. E também os arquivos de Docker precisam ser ignorados, porque se a gente não colocar aqui, você mudou o Dockerfile, não mudou o projeto, o cache é desfeito, porque você está copiando, ele está considerando que o Dockerfile é um arquivo que vai estar presente, nem precisa estar lá na imagem.

**[01:33]** Então, eu vou até fazer o seguinte aqui. Eu vou colocar esses dois arquivos. Esse aqui eu estava fazendo um teste antes da aula. Deixa eu tirar esse imagem. Aqui, e aí fica esses dois. Aí eu faço, em git commit --"amend". Aí... Pronto. Show de bola. Então, vamos montar aqui o nosso Dockerfile. Dockerfile de produção. Se eu quiser pegar o outro... Na verdade, eu já estou com o arquivo que eu estava testando aqui.

**[02:20]** Deixa eu excluir ele. Se eu quiser mudar o padrão ali para dev, tudo bem. Então, a primeira coisa que a gente vai fazer é pegar a imagem de desenvolvimento. A gente vai usar a mesma. É a imagem pequena, derivada do Debian, fácil de mexer. E que só para a gente poder ter uma noção aqui, essa imagem, apesar dela estar em modo compressão lá no Docker Hub, mostrando 60, 70 MB, na verdade, ela vai ter mais ou menos ali de 240 MB. Mais ou menos nessa faixa. Então, a gente já sabe que a nossa aplicação vai ter 240 MB usando essa imagem. Aqui, o nosso princípio é trabalhar com o princípio do mínimo privilégio.

**[03:08]** A gente vai trabalhar com o usuário não root, igual a gente fez em desenvolvimento, e delimitar aqui um diretório de trabalho que vai ser aquele mesmo. Mas aqui, para propósito de produção, isso aqui é um risco, porque mesmo colocando o userNode antes e o orcd depois, a pasta app não fica com a permissão do usuário Node. Então, é interessante que a gente faça o mkdir barra home, barra Node, barra app. Cria a pasta, que ele vai criar de fato com o usuário Node, e a gente delimita o local de trabalho. Aqui, nós vamos fazer o copying. Nós vamos copiar. E aqui é importante sem fazer o copy com o shall, porque o shall muda quem é o dono do arquivo.

**[03:56]** Então, eu falo assim, vou fazer o copy Node, Node, então, vai ser o usuário Node, que é o dono. Eu quero pegar qualquer coisa que tenha um package JSON, e quero copiar para a minha pasta de trabalho. Então, a primeira coisa que a gente vai fazer é instalar as dependências. Logo em seguida, nós vamos rodar o npm CI com run. Por que eu estou rodando o CI e não o install? Porque o CI vai ser mais otimizado. Ele foi criado justamente para esses propósitos em que eu não quero ficar fazendo muitas verificações para poder fazer o install. O install faz várias verificações iniciais. O CI, por exemplo, se eu não tiver o lock, ele já vai dar um erro, porque o lock tem que existir, tem que estar no controle de versão para a gente poder instalar as dependências mais rapidamente.

**[04:47]** Então, vai ser muito mais veloz. Uma vez que eu tenho essa duplinha aqui, eu já tenho uma estratégia de cache, porque se eu não tiver nenhuma mudança nas minhas dependências no momento que eu regerei a imagem, ele ultrapassa o npm CI, ele nem executa, ele pega o layer da camada anterior. Então, copy run é uma estratégia de cache. A principal estratégia de cache que a gente tem é com as imagens. Logo em seguida, eu quero copiar todo o meu conteúdo. Então, copiando todo o meu conteúdo, ele vai descartar tudo que a gente colocou aqui em docker ignore. Então, uma vez que eu tenho isso aqui feito, o meu propósito é desenvolvimento.

**[05:38]** Vamos colocar aqui desenvolvimento. E aqui eu posso querer rodar a minha aplicação parando apenas nessa etapa. Então, eu coloco aqui docker start dev. Ou melhor, start sh, que a gente colocou só. Podia colocar start dev. Então, essa aqui é uma versão de desenvolvimento que não se preocupa com o volume, etc., que já vai rodar de cara a nossa aplicação. E ao fazer aqui isso, inclusive, ela já está rodando com o npm. Aqui a gente pode fazer uma mudança, na verdade. Porque eu já tenho... Não preciso desse start, não.

**[06:25]** Eu já posso rodar o meu projeto diretamente. Poderia, no mínimo, colocar aqui um tail menos f, barra dev, barra null. A gente já tem tudo o que é necessário que tinha que ser feito aqui. Então, ficou de bola. Então, nós vamos usar essa parte para poder rodar os nossos testes. Como ele não está rodando a aplicação logo de cara, eu posso substituir esse comand pelos testes, posso fazer qualquer outra coisa. Por isso que a gente está colocando justamente esse cara aqui. Aí, eu vou fazer o seguinte. Vou criar aqui a minha próxima etapa, que vai ser a etapa intermediária que vai produzir a dist.

**[07:19]** Tudo certinho. Então, vai ser a builder. E na builder, a gente vai ter essa mesma parte aqui, usuário node, diretório de trabalho, a workdir bem definida. E como eu já tenho coisas geradas aqui na minha etapa anterior, eu vou aproveitar. Então, eu vou pegar... Vou fazer um copy, shall node, node novamente. Eu quero pegar tudo o que eu tenho de development. Ou seja, eu quero pegar tudo o que eu tenho em //home, //node, //app e fazer a cópia para o ponto barra.

**[08:04]** Então, ele vai copiar a app do development com tudo, com o nodemods, para a parte do builder. Então, vou ter tudo lá. Vou ter package.json e tudo mais. Aí, o que eu vou fazer logo em seguida? run npm run build. Então, aqui também a gente tem outra estratégia de cache. Se eu não tiver nenhuma mudança nesse copy, e aqui, às vezes, isso aqui vai ser muito difícil não acontecer. Na verdade, vai ser difícil acontecer de não ter nenhuma mudança. Se a gente está fazendo aqui uma cópia, a não ser que está forçando um CI sem mudança nenhuma, a gente vai acabar tendo uma cópia, mas aí ele vai fazer o build ali.

**[08:54]** Mas aqui também a gente teria uma estratégia de cache. Aí, depois que ele fez o build, eu quero gerar aqui uma nodemods versão produção. Então, nós vamos rodar um npm CI fazendo um only igual a production. Então, roda o CI novamente dessa forma. Ele vai pegar a nodemods que eu copiei da etapa anterior, vai descartar ela, ele exclui e gera novamente. Vai gerar muito mais rápido, porque ele vai instalar somente o que a gente tem em dependence. E vai ser descartado o que tem em devdependence. E aí é bom aqui que a gente delimite um node.env.production, porque aí nós temos benefícios ao fazer isso aqui.

**[09:46]** Beleza. Então, aqui eu fiz a produção da dist, tenho a minha nodemods de produção. Então, agora vem a etapa final. Então, aqui vai ter o production. Vou rodar com o usuário node, a mesma estratégia, estou copiando, então algumas linhas são repetidas. Uma vez que eu fiz isso aqui, agora vem o copy. Então, eu quero copiar a dist, a nodemods e o package.json. O package.json não precisa nem ser o lock que eu posso descartar. É somente isso que eu preciso.

**[10:32]** Então, eu não vou ter na parte de produção, env já estava descartado, não vou ter a pastinha de teste, não vou ter source. Não vou ter nada disso, vou ter apenas dist e nodemods já é suficiente para a gente poder rodar. Beleza. Então, eu vou colocar um expose para poder documentar a porta que vai ser exposta aqui a 3.000 e no final das contas eu rodo aqui o npm run start prod. Aqui vai acabar rodando o node dist main. Ok. Então, está aqui o nosso dockerfile com 45 linhas.

**[11:25]** Vamos brincar aqui com rodar o docker build. Então, vamos fazer um docker build menos test node, porque a gente está fazendo um teste. Eu tenho que apontar o dockerfile de produção menos f. Seria esse o comando. Bom, eu já tinha rodado aqui antes, ele vai fazer o cache aqui de algumas coisas, veja que ele fez o cache até o build. Se eu rodar novamente ele faz o cache completo. Na verdade, dá para a gente até rodar aqui totalmente sem cache. Tem a opção no cache. Aqui.

**[12:16]** Vamos rodar com a opção no cache. Ele vai rodar lá o CI, o CI é bem rápido. Claro que isso depende da internet, de outros fatores, mas ele é muito mais rápido que o install. E aqui também tem algumas pessoas que gostam de às vezes utilizar o p, npm ou yarn para produção também, você pode. Tem outras estratégias aí, mas o npm hoje também é muito rápido. Então, pronto. Gerou aqui a minha aplicação, agora vamos fazer aqui um docker image. E aí nós podemos pegar aqui as imagens de Node, só para a gente poder ter noção da imagem 20 slim, é que eu vou pegar como referência 20 slim, 25 slim, não vai fazer muita diferença assim.

**[13:09]** A imagem, ela tem 240, a gente está vendo aqui a versão que não está em compressão. 245 megas, só a imagem, sem nenhum projeto nem nada. Agora, com o testNode, tem 300 megas. Então, a gente tem aí a nossa aplicação basicamente com 60, 70 megas de tamanho e está um tamanho muito bom. Uma vez que eu tenho NodeMods aqui, e a NodeMods normalmente ela é grande, mas como a gente está instalando somente as dependências de produção, não sei se tem alguma, talvez tenha até alguma que eu tenha colocado aqui como dependência de estarem em produção e nem era necessário.

**[14:07]** Acredito que não, pelo que eu vi aqui não tem nenhuma. Mas está um tamanho interessante. Então, é esse tamanho que a gente consegue, aqui é o mais otimizado possível. Se eu quiser otimizar mais ainda, aí você pode dar uma olhadinha nas imagens da Google. Na verdade, é até um conceito, mas eu estou falando imagens da Google, porque normalmente a Google já produz essas imagens, que são as imagens distralas. Então, tem aqui, por exemplo, do Node, você pode pegar, tem versão 20, Debian, versão 18, Debian. Dá uma olhadinha na documentação, tem para outras linguagens também. O que são essas imagens aqui? Ela vai ter apenas o binário.

**[14:56]** Então, ela descarta o resto. Essas imagens são bem pequenas. Pelos usos que eu já fiz desse distral, a gente conseguiria reduzir 50%. Já seria muito interessante. Então, dá uma olhadinha nisso. E aí, seria mais uma otimização aqui. Beleza, pessoal. Com isso aqui feito, com isso aqui feito, a gente pode testar essa imagem antes de subir para o CI, mas eu vou fazer isso na próxima aula, que a gente vai criar aqui um Docker Compose, mas está aqui a nossa imagem de produção. A gente vê que a necessidade de produção é muito mais específica do que de desenvolvimento. A gente usa multistage build, faz cópias.

**[15:46]** Aqui não teve, com o Node, nesse projeto, não teve muita instalação de pacotes adicionais que a gente precisa para poder trabalhar ou algo do tipo, mas se a gente tivesse aqui, teria que fazer a instalação desses pacotes na imagem final e teria que fazer limpeza ali do APT, limpeza de cache, para poder diminuir ao máximo, mas enfim. Então, vamos continuar nossa saga. É isso aí e até a próxima.

---

← [Como vamos usar o multistage build para otimizar a produção da imagem](../m29-integracao-continua/f344-m29-a03-como-vamos-usar-o-multistage-build-para-otimizar.md) · [Criando docker compose para o CI](../m29-integracao-continua/f344-m29-a05-criando-docker-compose-para-o-ci.md) →
