---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Explorando imagens Docker"
aula: 1
titulo: "Imagens e dicas fundamentais"
duracao: "10:03"
status: transcrita
conteudo_id: 14613
video_id: "61715cc2-1e6a-4269-b2fb-ee171de12af8"
temas: []
---

# Imagens e dicas fundamentais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Explorando imagens Docker](f402-m05-explorando-imagens-docker.md)

← [Resumo do capitulo](../m04-volumes-e-bind-mounts/f402-m04-a08-resumo-do-capitulo.md) · [Gerenciando e imagens com profundidade](../m05-explorando-imagens-docker/f402-m05-a02-gerenciando-e-imagens-com-profundidade.md) →

## Transcrição revisada pela plataforma

Neste capítulo, faremos diversos exemplos para que possamos entender um pouco mais sobre as imagens Docker. Venho falando sobre imagens desde a execução de um novo container e, para dar exemplos de execução, era necessário falar de imagens. Mas agora chegou a hora de falar especificamente sobre elas. O que considero muito importante é que você se sinta confortável ao lidar com esse assunto e entenda as nuances das imagens. Lembrando que, posteriormente, também criaremos nossas próprias imagens personalizadas para, por exemplo, colocar um sistema em produção ou preparar uma imagem para nos ajudar em ambiente de desenvolvimento.

Nesta tela, você vê as imagens que foram baixadas na minha máquina. Se reparar, executei um comando chamado Docker Images – vou rodá-lo novamente para que você veja: Docker Images traz todas as imagens criadas no meu computador.

Agora, há alguns pontos importantes para entender. Toda imagem possui um ID, que é um hexadecimal, normalmente grande, mas que exibe apenas o início. Assim, podemos identificar basicamente o ID daquela imagem, que é único. Outro ponto importante é o nome da imagem. Até agora, trabalhamos com o Nginx, o BusyBox – que usamos para extrair, compactar e fazer backup de volume – e o RabbitMQ, que já estava na minha máquina. E aqui temos o nosso “Hello World”. Portanto, neste momento, são quatro imagens instaladas no meu computador.

O mais interessante é que as imagens funcionam por camadas. Por exemplo, se o BusyBox possui uma camada igual ou semelhante à do Nginx, não é necessário baixar todos os arquivos do BusyBox e do Nginx separadamente. Eles são montados por esses layers e você entenderá, inclusive, como esses layers são gerados quando criamos nossa própria imagem.

Um ponto importante: toda vez que você observar o repositório e ver o nome das imagens, isso indica que essas imagens vieram de algum lugar e, agora, estão na minha máquina. A grande nuance é a coluna chamada de tag. Para que serve a tag? Se alguém pedisse para substituí-la por outro nome, eu usaria "version" (versão). Basicamente, a tag é utilizada para versionar a imagem. Você deve ter percebido que algumas tags estão escritas como latest, ou seja, última versão.

O que isso significa? Vamos imaginar que eu crie uma imagem e gere a tag 1.0. Concorda-se que, nesse momento, essa tag 1.0 é a última versão da imagem? Creio que sim. Então, ao criar a imagem, simplesmente atribuirei a tag 1.0 e também a tag latest, que na prática será a mesma que 1.0. Agora, suponha que haja uma atualização nessa imagem; então, gerarei a versão 1.1 e atualizarei a tag latest, que passará a apontar sempre para 1.1. Assim, toda vez que você baixar a imagem com a tag latest, saberá que está obtendo a última versão gerada.

Agora, cuidado, muito cuidado nesse momento.

Por que estou dizendo isso? Vamos imaginar que você tem um software rodando e que você o baixou na versão 1.1. Suponha que esse software seja atualizado para a versão 2.0. Normalmente, quando há uma mudança de versão – de 1 para 2 –, há breaking changes, ou seja, uma mudança drástica, ou mesmo em versões 1.1, 2, 3, podem ser adicionadas novas funcionalidades. Nesse caso, a tag latest apontará para 2.0.

Agora, imagine que você execute um docker run na nossa imagem, por exemplo, utilizando "*docker run myimage:lates*t". Assim, ao baixar, você sempre obterá a última versão. Mas se você colocar um software em produção usando sempre a tag latest, pode acontecer que a versão que você subiu não seja mais compatível com sua aplicação, causando falhas. Por isso, minha recomendação é: sempre utilize imagens com versões forçadas. Se precisar atualizar, baixe a última versão, realize os testes necessários e, se tudo funcionar, mude para ela. Nunca utilize a tag latest em produção. Em ambientes de desenvolvimento é comum usá-la, mas para colocar uma aplicação no ar ou similar, opte por versões específicas, pois essas não mudam, enquanto a latest é atualizada constantemente conforme novas imagens são publicadas.

Outro ponto importante é o tamanho da imagem. Porque quanto maior a imagem, mais espaço ela ocupa em disco, mais tempo leva para ser baixada e, eventualmente, para ser enviada. Mas o ponto principal diz respeito à segurança. Uma imagem de 1 GB, por exemplo, provavelmente contém muitos componentes instalados, o que aumenta a chance de vulnerabilidades. Portanto, ao criar uma imagem, tente mantê-la o menor possível, utilizando apenas os recursos e softwares essenciais para evitar problemas de segurança. Imagine que você baixou um pacote para compilar algo em C e encontrou uma vulnerabilidade nele, mas se estiver rodando um binário estático, não há necessidade de incluir o kit de desenvolvimento. Ou, se o Vim estiver instalado numa imagem que rodará em produção, esse componente desnecessário pode representar um risco. Enfim, a dica principal deste vídeo é: sempre crie imagens o mais enxutas possível para reduzir riscos de vulnerabilidades.

Quando você instala um Ubuntu inteiro, a chance de ter muitas bibliotecas com vulnerabilidades é muito maior do que ter uma imagem que não possui nada instalado, executando apenas a sua aplicação. Assim, começamos com essa questão das imagens. 

Em seguida, aprenderemos a baixar imagens, entender melhor as versões e dar continuidade ao assunto. Grande abraço e até o próximo vídeo.

## Transcrição

**[00:00]** Bom, pessoal, nesse capítulo faremos diversos exemplos para que nós possamos entender um pouco mais sobre as imagens Docker. O tempo todo eu venho falando sobre imagens aqui para vocês, desde a execução de um novo container, e é óbvio, para que eu conseguisse dar exemplos para a execução de container, eu tinha que falar de imagens. Mas agora chegou a hora de a gente falar especificamente aqui sobre as imagens. E o que eu acho muito importante é você conseguir se sentir confortável a lidar com isso e entender como que funcionam as nuances das imagens. Lembrando que tá, que posteriormente nós também faremos a criação das nossas próprias imagens personalizadas para que a gente possa, por exemplo, colocar um sistema em produção ou preparar uma imagem mesmo para nos ajudar em ambiente de desenvolvimento, beleza?

**[01:03]** Nessa tela aqui que você está vendo, você está percebendo aqui que eu tenho as imagens que foram baixadas na minha máquina, tá? Então, se você perceber aqui, eu rodei um comando chamado Docker Images, tá? Vou rodar novamente aqui somente para você ver. Docker Images, ele traz todas as imagens que estão criadas aqui no meu computador. Legal? Agora, tem alguns pontos bem importantes que eu quero que você entenda. Toda a imagem, ela tem um ID. Esse ID, novamente, é um hexadecimal, normalmente grandão, mas ele traz aqui esse início. Então, dá para a gente saber, basicamente, qual é o ID daquela imagem e ele é único aí de forma geral.

**[01:50]** Um outro ponto importante que você tem que levar em conta é o próprio nome da imagem. Então, até agora, a gente tinha trabalhado com o Nginx, com o BusyBox, né, que a gente utilizou pra extrair, compactar e fazer backup de volume. RabbitMQ, eu já tinha esse cara na minha máquina, tá? E aqui, tá? A gente tem o nosso Hello World, tá? Então, a gente tem nesse momento aqui quatro imagens instaladas no meu computador. O mais interessante de tudo, como eu falei pra vocês em relação a imagens, é que elas funcionam por camadas. Então, por exemplo, se o BusyBox tem uma camada parecida com o do Nginx ou igual ao do Nginx, eu não preciso baixar todos os arquivos do BusyBox e todos os do Nginx.

**[02:39]** Eles são montados por esses layers e você vai entender, inclusive, como que esses layers são gerados quando nós vamos criar a nossa própria imagem, tá? Agora, um ponto importante aqui que eu quero que você se ligue é o seguinte, toda vez que você olhar aqui repositório e ver o nome das imagens, é porque essas imagens normalmente elas vieram de um lugar e nesse momento elas estão aqui na minha máquina, tá? Agora, a grande nuance de tudo é essa coluna aqui chamada de tag. O que que essa tag funciona, né? Pra que que ela serve? Eu diria, tá? Se alguma vez alguém falasse, substitua essa tag por um outro nome, eu substituiria por version, tá?

**[03:26]** Basicamente, a tag, normalmente, ela é utilizada para a gente versionar a nossa imagem. Você deve estar percebendo aqui também que nós temos algumas tags que estão escritas aqui como latest, tá? Ou seja, última versão, tá? E o que isso significa? Significa o seguinte, pessoal, vamos imaginar que eu vou criar uma imagem e eu vou, nessa imagem que eu vou criar, eu vou gerar uma tag de 1.0, legal? Você concorda comigo que essa tag 1.0 nesse momento é a última versão dessa imagem? Credito que sim. Então, na hora de eu criar a minha imagem, o que eu vou fazer?

**[04:11]** Eu vou simplesmente criar essa tag 1.0 e também vou criar uma tag chamada latest, que na realidade vai ser a mesma que a 1.0. Agora, vamos imaginar que a gente teve uma atualização nessa imagem. Então, eu precisei gerar uma outra versão. Então, eu gero aqui a 1.1 e faço a geração, né? Ou a regeneração, sei lá como você queira chamar, da nossa tag latest. Mas a tag latest aqui, adivinha o que vai acontecer? Ela vai estar apontada agora sempre para 1.1. Então, toda vez que você baixar a tag, qualquer imagem com a tag latest, você saiba que você está falando da última versão que essa imagem foi gerada.

**[05:01]** Agora, cuidado, tá? Muito cuidado nesse momento. Eu quero que você fique ligado agora. Por que que eu tô dizendo isso? Vamos imaginar, pessoal, que você tem um software que você tá rodando, tá? E esse software você baixou na versão 1.1. Vamos imaginar agora que esse software foi mudado pra versão 2.0. E normalmente, quando é mudado para a versão 2, de 1 para 2, a gente tem normalmente breaking changes, ou seja, esse software teve uma mudança muito drástica aqui nesse ponto. Ou até mesmo no versão 1.1, 2, 3, que provavelmente entraram funcionalidades novas ou coisas do tipo. Nesse caso aqui, eu vou ter também a latest apontando para 2.0. Agora, imagina você dando um docker run na nossa imagem, tá?

**[05:56]** Então, eu vou imaginar que eu chego aqui e coloco assim, ó, docker run né, my image e depois eu coloco aqui latest. E toda vez que eu vou baixar ele pega a última agora vamos imaginar, você vai colocar um software em produção, você utiliza sempre essa tag latest e o que vai acontecer na prática? pode acontecer que a versão que você subiu da imagem ela não seja mais compatível com a sua aplicação e a sua aplicação vai quebrar. Então, recomendação ultra super master boost para você, tá? Sempre, tá? Sempre mesmo, utilize as suas imagens com as versões sempre forçadas, tá?

**[06:43]** Se um dia que você precisar fazer uma atualização, você baixa a última versão, faz os seus testes, rodou os seus testes, está tudo funcionando, legal, aí você muda. Mas nunca use a tag latest. Normalmente, em ambiente de desenvolvimento, é bem comum a gente colocar, mas principalmente quando você está baixando um teste ou alguma coisa desse tipo. Mas na hora que você for trabalhar pra real, pra que aquela aplicação ela vá pro ar ou qualquer coisa desse tipo, nunca vai usar Latest. Sempre você tem que usar a versão específica, porque essa versão ela não vai mudar. A Latest, ela muda o tempo inteiro de acordo como sobem, né, conforme cada vez que uma nova imagem ela é publicada, tá? Então, eu acho que essa aqui é a minha principal dica nesse momento aqui pra você, nesse vídeo inclusive. Um outro ponto que você vai perceber e que a gente vai valorizar muito, tá?

**[07:42]** É o tamanho da imagem. Por quê? Porque o tamanho da imagem. Por quê? Porque quanto maior a imagem, mais espaço em disco toma, mais tempo demora para você baixar essa imagem, mais tempo, eventualmente, pode até demorar para subir, mas eu acho que o ponto principal aí é referente à parte de segurança. Seguinte, se você tem uma imagem de 1 giga, significa que tem coisa pra caramba instalado nessa imagem, se bem concordar. Quanto mais coisas, né, estiverem instaladas nessa imagem, mais chance você tem do quê? Vulnerabilidade de segurança. Ou seja, toda vez que você vai criar uma imagem, tente criar essa imagem no menor tamanho possível, utilizando a quantidade mínima de recursos e de softwares instalados nessa imagem exatamente para evitar problema de segurança.

**[08:39]** Vamos imaginar que você baixou um pacote lá para compilar alguma coisa em C, da libc, e achar uma vulnerabilidade naquele pacote. Mas, poxa, você está rodando um binário estático, você não vai precisar fazer compilação nenhuma de programa. Por que você vai ter todo esse kit de desenvolvimento, compilação ou qualquer coisa ali do C? Você simplesmente não precisa. Por que você vai ter, às vezes, o Vim instalado na sua imagem, sendo que essa imagem, sei lá, vai rodar em produção, você não vai precisar usar esse cara. Então, toda vez que você vai criar uma imagem, sempre tente criar a imagem menor possível, porque, consequentemente, provavelmente, você tem menos riscos de vulnerabilidades e, obviamente, quantovelmente, você tem menos riscos de vulnerabilidades e, obviamente, quanto menor, melhor em todos os aspectos, tá?

**[09:29]** Mas essa parte de vulnerabilidade acaba sendo muito óbvia, né? Quando você instala, sei lá, um Ubuntu inteiro, a chance de ter um monte de lib ali do Ubuntu com vulnerabilidade e segurança é muito maior do que você ter uma imagem que não tem nada instalado rodando apenas a sua aplicação. Fechou? Então, começamos aí, galera, com essa história de imagens. Próximo vídeo a gente vai aprender a baixar imagens, a gente vai entender melhor essas versões e a gente vai seguindo daí. Fechou? Grande abraço e é isso aí.

---

← [Resumo do capitulo](../m04-volumes-e-bind-mounts/f402-m04-a08-resumo-do-capitulo.md) · [Gerenciando e imagens com profundidade](../m05-explorando-imagens-docker/f402-m05-a02-gerenciando-e-imagens-com-profundidade.md) →
