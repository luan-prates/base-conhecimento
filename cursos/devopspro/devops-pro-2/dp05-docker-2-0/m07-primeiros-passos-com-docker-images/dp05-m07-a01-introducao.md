---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker Images"
aula: 1
titulo: "Introdução"
duracao: "08:26"
status: transcrita
conteudo_id: 474
video_id: "e9eaac75-b1a0-4665-9766-c6d003b1fe03"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker Images](dp05-m07-primeiros-passos-com-docker-images.md)

← [Executando a aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a03-executando-a-aplicacao.md) · [OverlayFS na Prática](../m07-primeiros-passos-com-docker-images/dp05-m07-a02-overlayfs-na-pratica.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre um outro conceito muito importante quando a gente trabalha com containers e com doc, que é o conceito de imagem. Lá atrás eu falei que a imagem é o template, é o blueprint para se criar containers. A partir do blueprint de um projeto, eu consigo criar várias instâncias daquele projeto. A partir do blueprint de um carro, eu consigo criar vários carros, porque eu tenho ali toda a estrutura necessária, todo o conhecimento necessário para se criar um outro carro. E aqui a ideia é a mesma, a partir de uma imagem eu consigo criar um ou mais contêineres. E o que tem ali dentro de uma imagem a imagem ela nada mais é do que todo o sistema de arquivo todo o arquivo tudo que é necessário para executar um container lembra quando eu utilizei lá atrás a criação de containers de forma tradicional de forma manual com o linux e eu utilizei o chroot para isolar o file system, utilizei o debbootstrap para criar todo o file system necessário para criar o meu processo isolando com o namespace e limitando os recursos com o cgroup.

**[01:24]** Então, aqui a ideia é exatamente essa. A imagem ela nada mais é do que o dev bootstrap. Não é bem exatamente o dev bootstrap, mas ela vai ter ali todo o sistema de arquivo necessário para executar o meu container. Então o que vai ter dentro da imagem todo o File System necessário para executar o meu processo? Então, dentro da minha imagem eu vou ter que ter o Node.js, se eu quiser rodar uma aplicação em Node.js, como a gente fez antes, mas eu posso ter ali a tecnologia que eu preciso, .NET, o Java, PHP, enfim, todos os arquivos necessários para executar os meus projetos na minha aplicação e também, é claro, todas as bibliotecas necessárias mínimas do sistema operacional, que faz parte do sistema operacional para ser executado.

**[02:16]** E como é que eu faço para criar imagens de containers? de imagens de containers. A criação de imagens de container utiliza uma tecnologia do Linux chamada overlayFS, overlay file system. E o que é essa tecnologia, o que é esse lance de overlay file system? Como overlay file system eu consigo montar um sistema de arquivos baseados em outros sistemas de arquivos. Ele pega diversos sistemas de arquivo e empilha um no outro, criando ali um sistema de arquivos próprio. Então a imagem nada mais é do que o empilhamento de diversos filesystems, diversas camadas de filesystems para criar um sistema de arquivos único. Então quando eu pego aqui uma imagem, quando eu pego a imagem de uma aplicação, na verdade dentro dela eu tenho aqui várias subcamadas de filesystems. Então eu tenho mais ou menos isso aqui. Eu tenho, deixa eu botar aqui, File System 1, certo?

**[03:31]** Eu tenho aqui, deixa eu botar aqui também, eu tenho File System 1, eu tenho File System 2, eu tenho aqui o File System 3 e por aí vai, certo? Utilizando essa tecnologia de overlay. E o interessante é o seguinte. Digamos que eu tenha aqui, essa aqui é a imagem 1. Imagem 1, certo? Ela tem aqui essas camadas de File System, certo? E aí, digamos que eu tenho que criar uma outra imagem. Essa imagem aqui vai ser a minha imagem 2, certo? E aí, o que acontece?

**[04:16]** Eu posso utilizar camadas que fazem parte de uma imagem colocadas aqui em outra. parte de uma imagem colocadas aqui em outra então eu posso ter aqui é faz camadas do file system da minha imagem aqui um sendo referenciadas na minha imagem dois mais ou menos dessa forma aqui por Fabrício cita um exemplo aí do que que pode ser isso cara aplicações que utilizam, por exemplo, o Node.js, como foi aí que a gente fez anteriormente. Putz, eu preciso ter várias imagens com o Node.js. Eu posso utilizar as camadas de instalação do Node.js de uma imagem e outra. Na verdade, a gente vai ver mais na frente que eu posso reaproveitar, inclusive, imagens. E o legal disso é que quando eu reaproveito essas camadas, elas não são simplesmente copiadas.

**[05:10]** Eu pego ali e faço uma cópia. Não, elas são referenciadas. Então, por exemplo, aqui, digamos que eu vou criar uma imagem 2 que ela tem como base a imagem 1. Então, aqui, eu vou ter como referência a imagem 1 então aqui ó eu vou ter como aqui como referência a imagem 1 como base vou empilhar aqui camadas de file system e aí eu tenho um aproveitamento muito mais eficiente na construção de imagens e o interessante aqui é o seguinte ponto muito importante todas essas camadas e a imagem de containers, a imagem docker, tudo isso tem aí o acesso de somente leitura. Então, eu nunca vou escrever diretamente numa imagem. Se eu quiser escrever algo a mais numa imagem, adicionar mais arquivos numa imagem, eu vou criar mais uma camada de file system e vou empilhar em cima dessa imagem, criando uma imagem nova, certo? Isso tem que ficar muito claro. Eu nunca escrevo diretamente numa imagem. Eu sempre acumulo camadas de file system. E aí que entra um ponto muito interessante.

**[06:20]** Eu falei que a imagem é o template de execução de um container. Eu falei que a imagem é um conjunto de file systems de somente leitura. E eu falei também que toda imagem pode criar um container. O que é o container quando a gente trabalha com imagens e containers? O container, quando eu vou criar um container, ele nada mais faz do que pegar aqui uma imagem, ele pega aqui uma imagem, certo? E cria o quê? Uma finíssima camada aqui de leitura e escrita. Então, o container, ele é essa camada de leitura e escrita em cima de uma imagem e aí sim no container aqui ó no container eu consigo fazer alterações no file system mas a gente sabe que toda vez que eu deleto ali um container, eu perco tudo que está ali dentro dele.

**[07:25]** A gente vai ver como não perder essas informações mais na frente, mas agora, nesse momento, isso sempre vai acontecer. Então, essa é a relação entre imagem e container. E eu não falei que aqui eu tenho esse reaproveitamento de camadas, que eu tenho essa referência entre as camadas, o reaproveitamento de espaço, aqui é a mesma coisa. Eu disse que a partir de uma imagem, eu consigo criar vários containers. Eu não vou fazer uma cópia da imagem para cada container, não. Eu vou referenciar essa imagem, que é a camada de somente leitura e no meu container eu vou ter a referência da minha imagem com essa camada de leitura e de escrita.

**[08:14]** Dessa forma aqui. Aí eu vou ter a criação da minha imagem e do meu container.

---

← [Executando a aplicação](../m06-executando-a-sua-primeira-aplicacao-em/dp05-m06-a03-executando-a-aplicacao.md) · [OverlayFS na Prática](../m07-primeiros-passos-com-docker-images/dp05-m07-a02-overlayfs-na-pratica.md) →
