---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 10
titulo: "Criando manifesto multi-plataforma personalizados"
duracao: "11:25"
status: transcrita
conteudo_id: 16425
video_id: "3305b544-6b38-44cc-9b28-9367ddc95ac0"
temas: []
---

# Criando manifesto multi-plataforma personalizados

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Inspecionando manifestos de imagens](../m03-sistema-de-build-do-docker/f405-m03-a09-inspecionando-manifestos-de-imagens.md) · [Modelos de distribuições de imagens multi-plataforma](../m03-sistema-de-build-do-docker/f405-m03-a11-modelos-de-distribuicoes-de-imagens-multi.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos aprender a criar um manifesto personalizado condensando, na verdade, não só imagens multiOS, mas condensando imagens conforme a nossa necessidade, conforme a gente queira. É possível criar um manifesto totalmente personalizado, não somente resultado de um build. Pegando, por exemplo, o caso aqui da imagem Eclipse Temurinho lá do Java, que ela tem aqui o Windows AMD e Linux AMD. Nós conseguimos fazer isso apenas com o comando docker buildx build ou docker build? Não. Por quê? Quando eu fizer o meu comando aqui, eu estou no Linux. Então, eu consigo até consolidar múltiplas plataformas, mas sempre vai ser com Linux. Eu não consigo passar um Windows aqui.

**[01:02]** Da mesma forma, lá no Windows, eu só vou conseguir fazer o Windows AMD 64 e o Windows qualquer coisa. E a questão é se eu estiver querendo consolidar uma versão qualquer, 1.0 da minha imagem, que eu quero fazer essa distribuição, se eu tentar fazer aqui no Linux um docker push depois de fazer a minha construção, ele vai lá e vai colocar os múltiplos Linux. Mas aí se eu for no Windows, fizer o build, fizer o docker push pra uma versão 1.0, ele vai acabar sobrescrevendo o que eu tenho Então, pelo build em si, por conta dessa questão da separação de sistemas operacionais, nós não conseguimos fazer essa consolidação. E essa consolidação é interessante, porque facilita muito o uso das imagens, porque eu tenho o taggeamento e aí as pessoas podem escolher quais versões. Eu posso ter umas variações ali, como nós temos aqui. Então nós vamos ter exatamente esse cenário aqui.

**[02:14]** para criar o build personalizado eu tenho que ter um index que vai apontar para vários manifestos Então, eu teria um manifesto com Linux AMD64, com AMD64 e com Windows AMD64. Aí cada manifesto, conforme a gente aprendeu, tem as suas configurações e suas layers. Então, o processo para poder fazer esse manifesto personalizado como tem dois builders e assim que seria no processo de produção você pode até fazer isso de forma paralela você tem uma VM, uma máquina Windows, uma VM, uma máquina Linux, roda ali o build e depois você vai fazer a consolidação. A etapa eu coloquei aqui o que a gente vai fazer na aula Então a primeira coisa é fazer o build no Linux e o build no Windows. Depois nós vamos fazer o push de todas as imagens. Feito isso, aí vai ser criado esse manifesto personalizado e depois ser feito o push desse manifesto para o registro em questão, né? Tanto faz o... Aqui é só... eu vou colocar um asterisco porque hoje esses principais registros, eles suportam essa... essa tarefa que nós vamos fazer aqui. Mas podem ter registros mais antigos que não suportam, tá? Porque isso relativamente é algo... não é novo, mas também não é tão antigo assim como BuildX.

**[03:59]** Beleza, então vou chegar aqui primeiro no meu VSCode do Linux e aí vamos pôr que a gente vai fazer lá o nosso build multiplataforma então build ex build aí eu quero fazer para md64 para arm64. E aí nós vamos criar uma tag 1.0 linux. É interessante criar uma tag como essa porque às vezes alguém só quer baixar ali direto no linux. Seria interessante colocar aqui. Dessa forma. Você vai encontrar isso muito nos repositórios com uma certa flexibilidade, formas, tags diferentes para você poder chegar no mesmo lugar.

**[04:50]** Aqui com "--push", eu não preciso fazer o push separado, ele já faz o push pra mim. E obviamente a imagem do alpine aqui é muito simples, eu já tinha feito antes apenas pra poder ser bem rápido. Então ele já vai fazer ali o push, já tem aqui o digest da imagem. Ok. Agora, o próximo passo é no Windows. Então, vou abrir meu terminal, buildx build Vou passar aqui o "--platform", que eu acho que ele fica dando zika, que não identifica que eu quero usar o Windows. Eu já estou utilizando o Windows, na verdade. Então aqui eu vou ter argentinaluisteste2.1.0-windows E aqui eu coloco o ponto, exatamente esse comando aqui. Ok.

**[05:44]** feito isso, na verdade eu até esqueci de passar o push ali eu tinha feito o build também para poder ser um pouco mais rápido deixa ele subir também eu tinha executado antes porque aqui a imagem é um pouquinho maior Ótimo. Aí nós podemos até fazer aqui o docker buildx com o imagetools que nós aprendemos na aula anterior, inspect em argentina-luiz, teste 2.1.0, traço o Windows. Aí é single manifest, ele não vai mostrar aquele... Manifesta daquela forma. Ótimo, então agora aqui também nós podemos fazer build.x imageTools inspect 1.0-windows Não, ele aponta lá para o repositório, na verdade ele quer fazer do Linux.

**[06:58]** Ótimo. Aí ele vai mostrar aqui várias coisas, porque tem as duas plataformas, mas também tem os attestations. Ótimo, então nós fizemos aqui essas duas primeiras etapas e agora nós vamos criar o manifesto com todas as versões. A questão é que a criação desse manifesto pode ser feita tanto na máquina Windows quanto na máquina Linux. No processo de build eles podem criar uma nova máquina, enfim, como você quiser, mas deixe que o push tenha acontecido. Vou usar o próprio Linux aqui como referência. Então nós vamos rodar o comando docker buildx imagetools create-t passando argentina-luiz-test2.1.0 E agora, o que eu quero juntar nessa tag aqui? Eu quero juntar argentina-luiz-test1.0 traço linux barra argentina luis barra teste 1.0 traço windows pronto então a minha imagem vai condensar esses dois vamos lá agora vamos olhar aqui o resultado disso vou aqui no myhub Tem aqui o teste. Aqui nós temos, olha a mistura, olha que legal. OS, tem Linux e Windows, arquitetura, MDMA4 e ARM. Vamos dar uma olhada. É o que eu posso escolher entre as três. Aqui ele mostra o Alpine, o outro também vai ser Alpine, o mesmo comando na verdade.

**[09:04]** pronto, então eu posso fazer aqui ele já fez o push, ele faz o push já de forma automática vou fazer aqui o imagetools novamente com o inspect nessa versão 1.0 que ele vai mostrar um manifesto bem grandinho aqui em manifestos md64, r64, aí tem o attestation do um ou do outro e do Windows não tem. Então ele consolidou aqui certinho. Então assim nós podemos fazer as nossas distribuições. Então imaginando um processo de produção, nós teríamos o build, o push de todas as imagens, criar o manifesto e fazer o push. Na verdade essas duas tarefas com aquele comando acabam sendo unificadas. Mas seria assim. Nós podemos até rodar aqui o comando do create com "-help". Nós temos várias opções com esse create, na verdade. Nós podemos passar, por exemplo, annotations que vão ser informações que vão ser adicionadas para a imagem.

**[10:33]** Eu posso adicionar labels e outras coisas. Eu posso fazer uma criação que vai adicionar algo para o manifesto já existente. Ele não cria um novo, tem parte de debug, enfim. comando que organiza toda essa parte. A tendência que a gente veja cada vez mais é porque isso aqui, como eu falei, não é algo novo, mas não é velho. A tendência é que a gente veja cada vez mais imagens nesse modelo aqui. Nós vamos encontrar muito imagens que vão ficar separando as tags somente dessa forma. 1.0 Windows, 1.0 Linux. Porque antes a gente não tinha Uma forma fácil, na verdade, de fazer essa junção.

---

← [Inspecionando manifestos de imagens](../m03-sistema-de-build-do-docker/f405-m03-a09-inspecionando-manifestos-de-imagens.md) · [Modelos de distribuições de imagens multi-plataforma](../m03-sistema-de-build-do-docker/f405-m03-a11-modelos-de-distribuicoes-de-imagens-multi.md) →
