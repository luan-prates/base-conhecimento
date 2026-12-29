---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 1
titulo: "Introdução"
duracao: "09:02"
status: transcrita
conteudo_id: 523
video_id: "62e121d8-0a0c-4514-8fdc-d77d67432881"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Quiz 07](../m16-quiz-07/dp05-m16-a01-quiz-07.md) · [Bind Mount](../m17-docker-volume/dp05-m17-a02-bind-mount.md) →

## Transcrição

**[00:00]** Agora, nesse capítulo aqui, nós vamos falar sobre volumes. E é muito comum, quando você está começando no mundo de containers, ouvir falar, ou você mesmo fazer, a persistência de alguma informação no container e, de repente, perder tudo. E aí, começa a se ouvir que, ah, putz, não dá para trabalhar com dados em containers, porque perde tudo, eu já perdi banco de dados, já perdi arquivo, já perdi, enfim, você provavelmente já ouviu esse tipo de coisa. E eu estou aqui para te falar que sim, dá para a gente trabalhar com containers tranquilamente, persistindo informações, dá para ter banco de dados em container, dá para fazer servidor de arquivo em container, não tem problema nenhum. Container é um processo sendo executado de forma isolada.

**[00:47]** Então você fazendo isso da maneira correta, utilizando a estratégia correta, você vai fazer isso e não vai perder nenhuma informação. Então esse capítulo é justamente para você aprender como fazer isso utilizando volumes. Mas antes, vamos entender o seguinte. A diferença que eu tenho entre as aplicações. Quando eu desenvolvo uma aplicação, quando eu estou trabalhando ali com um software, esse software, essa aplicação, ele pode trabalhar de forma stateless ou de forma stateful. A maneira stateless, as aplicações stateless, elas não persistem informações, elas executam o processo e não armazenam nenhum dado, nenhuma informação, nenhum arquivo nesse processo. Normalmente aplicações web, como API, uma página web, trabalham dessa forma.

**[01:38]** Um worker que vai trabalhar ali processando um serviço de mensageiria trabalham dessa forma eles pegam a informação o input do usuário ou uma mensagem da fila processam e beleza termina de processar já era esses dados são persistidos em outro lugar são persistidos em aplicações ou soluções stateful, que persistem em dados. Um exemplo de aplicação, solução stateful, banco de dados. Banco de dados, você persiste em informação dentro do banco de dados. Um servidor de arquivo, um FTP, um S3 da vida, um Minio que simula um S3 em ambiente Cloud Native, ele é uma solução stateful, porque você está persistindo o dado ali no banco de dados, você persiste ali as informações que são imputadas nas tabelas, que nada mais são do que arquivos que são inseridos em um diretório, o Minio que trabalha simulando, trabalha com protocolo S3 de forma Cloud Native, ele é um servidor de arquivo, assim como o S3 da AWS.

**[02:48]** Lá, você persiste arquivo, você persiste arquivo versionado. Então, você trabalha de uma forma stateful. E, normalmente, se ouve falar muito que containers não servem para trabalhar com aplicações e processos statefuls. E isso não é verdade. Acontece que você precisa entender as características do container e o ciclo de vida de um container. O que eu falei para você já há bastante tempo? Que quando eu trabalho com containers, eu estou utilizando uma imagem como base, eu tenho aqui uma imagem, certo? Aqui eu vou ter uma, deixa eu selecionar aqui corretamente, opa, fiz errado, pô, faz certo, dá certo, né? Estou com um zoom aqui gigante, mas quando eu crio aqui uma imagem, o que eu estou fazendo aqui criando a imagem? Eu estou utilizando um file system de somente leitura, esse cara aqui é somente leitura, e quando eu executo um container, eu coloco, opa, fiz besteira novamente, mas quando eu crio aqui o container o que que eu tô fazendo aqui eu tô criando uma camada de leitura e escrita certo esse carinha aqui na o meu container ele vai ter leitura escrita e a imagem é somente leitura. Isso aqui é o meu container. E o que acontece? O container é efêmero, ele nasce e morre a qualquer momento, ele não é feito para

**[04:33]** executar de forma contínua, ele é tratado como um gado, não é tratado como um pet, você não vai ficar aí tratando o container como se fosse uma máquina virtual e o que que acontece quando esse container é eliminado essa camada aqui de leitura e escrita ela vai embora esse cara aqui some e aí fica só a imagem e aí quando eu vou executar um novo container uma nova camada aqui de leitura escrita é criada e eu tenho aqui o meu container. E é por isso que quando eu trabalho com containers e aplicações stateful, muitas vezes a informação vai embora. Porque quando você trabalha com uma aplicação, um banco de dados, um servidor de arquivos, você está pegando uma informação e está persistindo em algum diretório, em alguma pasta dentro dessa camada de leitura escrita que é efêmera, que vai chegar aqui em algum momento, vai embora junto com o container.

**[05:40]** Então, quando eu vou trabalhar com dados que precisam ser persistidos, que eu preciso manter eles depois que o meu container é eliminado, eu preciso trabalhar com volume. O que é o volume? do meu container fora aqui do meu container fora da minha imagem onde eu vou pegar esse cara aqui eu vou pegar o diretório aqui externo na do meu container e vou mapear esse diretório que eu vou persistir os dados do meu container nesse diretório nesse volume nesse diretório externo ao meu container eu pego uma pasta que está lá no meu sistema operacional, no meu próprio sistema de arquivos, ou num volume que eu crio no Docker e mapeio esse diretório que eu vou armazenar os dados no container, nesse diretório.

**[06:38]** E aí é que está a sacada. Quando o container for eliminado, beleza. Foi eliminado ali a minha camada de leitura escrita, foi eliminado o meu container, mas o diretório onde eu mapeei os arquivos que deveriam ser persistidos, eles vão ser mantidos por quê? Porque estão em um volume, estão em uma pasta, em um diretório externo ao meu container sendo ali feito o mapeamento no próximo container que eu vou criar aqui e vou trabalhar e aí dessa forma quando eu crio um novo processo novo container ele vai ter aí esse volume mapeado também, né?

**[07:28]** Vai ter aqui o meu diretório mapeado e eu vou conseguir trabalhar da mesma forma que eu estava antes, sem perder nenhuma informação. Então, você trabalhar corretamente com as estratégias de volume no Docker vai fazer você não perder as suas informações então dá pra você trabalhar com volume no docker sem problema nenhum é só saber utilizar a estratégia correta certo então dá sim pra você ter aplicações stateful em containers e aí é importante o que você entender os tipos de uso do volume quais são os tipos de uso do volume. Quais são os tipos de volume que eu posso ter aqui com o Docker? Eu tenho basicamente três tipos de volumes no Docker. Eu tenho o primeiro que é o volume do tipo bind, volume do tipo bind.

**[08:19]** Eu tenho o volume do tipo volume, que vai ser gerenciado pelo dock. Eu tenho o temp file system, certo? Deixa eu ver aqui, deixa eu botar aqui bonitinho, temp file system. E eu tenho também drivers externos que eu posso utilizar ali no dock. Então, aqui eu vou ensinar para você os três primeiros tipos de volumes e a gente mais na frente, quando falar sobre doxasform, nós vamos ver também volumes utilizando drivers externos. Mas vamos aprender nesse momento agora o bind, o volume e aqui o temp file system. Então, vamos lá.

---

← [Quiz 07](../m16-quiz-07/dp05-m16-a01-quiz-07.md) · [Bind Mount](../m17-docker-volume/dp05-m17-a02-bind-mount.md) →
