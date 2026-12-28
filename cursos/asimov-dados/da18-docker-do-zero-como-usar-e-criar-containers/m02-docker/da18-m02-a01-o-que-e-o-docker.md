---
tipo: aula
curso: "Analista de Dados"
disciplina: "Docker do Zero: como usar e criar containers rodando Python"
modulo: "Docker"
aula: 1
titulo: "O que é o Docker"
duracao: "07:19"
status: transcrita
conteudo_id: 66038
video_id: "c7b2f117-53dc-4fcf-a36c-c0b7cbe54fed"
temas: []
---

# O que é o Docker

[Analista de Dados](../../00-analista-de-dados.md) › [Docker do Zero: como usar e criar containers rodando Python](../da18-docker-do-zero-como-usar-e-criar-containers.md) › [Docker](da18-m02-docker.md)

← [Quiz 1 – Docker do Zero: como usar e criar containers rodando Python](../m01-maquinas-virtuais-e-containers/da18-m01-a07-quiz-1-docker-do-zero-como-usar-e-criar.md) · [Desmistificando o Isolamento do Docker](../m02-docker/da18-m02-a02-desmistificando-o-isolamento-do-docker.md) →

Material: <https://drive.google.com/file/d/1nhYUu4uW5O0axmXXjOQ6Rg3A0m42Ikt5/view>

## Transcrição

**[00:00]** Olá, muito bem-vindos novamente a nossa aula e agora vamos falar do docker. Então, o que é esse tal de docker? Basicamente, o docker é uma tecnologia de containers atualizada. Você já viu em aulas anteriores a evolução dos containers e tal e você viu que o docker é um container moderno. Esse container moderno, ele tanto conta com a questão de isolamento do aplicativo que você está tentando colocar dentro de um container, como também ele disponibiliza toda uma infraestrutura para que você disponibilize os seus containers em forma de imagem, que é a forma que o container está antes de executar, para todo mundo ou para a sua empresa. Então, como é que funciona essa tecnologia de docker? Como é que você pode utilizá-la? Você tem duas possibilidades, ou você utiliza o docker engine ou o docker desktop.

**[00:50]** Até agora, você utilizou o docker engine, que é aquela de linha de comando, que teve aqueles comandos docker start, docker stop e por aí vai. Só que tem outra tecnologia chamada docker desktop. Eu estou mostrando aqui no site da Microsoft, docker desktop. E ele é uma tecnologia de interface gráfica, então você pode criar containers utilizando o docker desktop. Eu não vou abordar nesse curso o docker desktop. Por quê? Porque a promessa do curso é você vai tentar fazer a coisa o mais próximo possível do que você vai ver em produção. Porque em produção a gente não utiliza o docker desktop normalmente. Por quê? Porque o docker desktop foi inventado para usuários Windows e Mac, e não para sistemas Linux.

**[01:39]** O objetivo dele é esse. Não que ele não possa ter uma versão para Linux e tal. Ele tem, se não me engano ele tem. Está aqui, versão download para Linux. O problema é que quando você vai colocar em produção, o que vai é o docker engine, que é o motor básico do funcionamento do docker. E o docker engine funciona no Linux. Por que o docker desktop consegue funcionar no Mac e consegue funcionar no Windows? Porque na verdade ele não está rodando direto no Windows, o docker. Ele está rodando em cima de uma máquina virtual que tem um sistema Linux mínimo. Então o que o docker desktop faz é ele cria uma máquina virtual e aí coloca um sistema Linux básico e dentro desse sistema Linux básico ele instala o docker engine. Então não é o que você vai ver em produção.

**[02:26]** Pode ser que em um futuro projeto de alguma trilha, como uma trilha de dados, a gente coloque o docker desktop para facilitar, agilizar o desenvolvimento. Mas não é a proposta desse curso. A proposta desse curso é ficar mais parecido com o que você vai fazer em produção. E como é que se dá o empacotamento de um aplicativo docker? Você começa com algo chamado docker file, que o docker file é uma receita de como criar uma imagem para seu aplicativo. Então normalmente você começa com uma imagem que já existe, mas existe também a possibilidade de começar do zero, como a gente vai ver nesse curso. Mas normalmente você começa com uma imagem que já existe. Então esse comando from é um comando que diz que eu vou começar com a imagem que tem um Python 3.12 instalado.

**[03:15]** Aí eu coloco outros comandos, por exemplo, o workd para dizer qual o diretório de trabalho. Eu copio o diretório atual para o diretório de trabalho app, instalo alguns aplicativos do Python e depois eu coloco o comando padrão que é o Python rodando o meu aplicativo que é o app.py. E cada comando desses gera uma espécie de camada na imagem final do container, a imagem final do seu aplicativo. Essa imagem sendo dividida em camadas significa que se eu modificar a camada mais embaixo, que aqui na figura significa uma camada mais acima, no arquivo é embaixo e na figura é acima, as camadas que estão abaixo não são modificadas. Então eu posso utilizar uma espécie de cache toda vez que eu tentar empacotar essa aplicação em uma imagem.

**[04:07]** Então o Dockerfile é a receita e a imagem é o empacotamento desses layers, dessas camadas e é o teu aplicativo estático. Então a imagem basicamente é o teu aplicativo estático, então eu tenho lá toda a receita e todos os metadados dessa imagem que são permissão de arquivo e várias outras coisas, o usuário que vai executar isso ou aquilo e por aí vai. As camadas da imagem são imutáveis, quer dizer, você não modifica as camadas da imagem, você só pode acrescentar novas para criar outra imagem. Normalmente essa imagem ou está no sistema de arquivo seu ou ela está no repositório público. Então vamos observar aqui o tal do repositório público. Então o repositório público mais conhecido é o Docker Hub. Então o Docker Hub ele tem várias imagens, por exemplo a imagem aqui do Python, que eu falei agora há pouco, várias imagens disponíveis e você pode ter as suas próprias imagens aqui disponíveis também.

**[05:07]** Tanto tem imagens públicas como imagens privadas, que pode ser por exemplo imagens privadas somente da sua empresa e seus projetos. Então quando você cria uma imagem, você pode deixar simplesmente no seu HD ou fazer upload para o Docker Hub ou outro local onde tem registro de imagens, é o que a gente chama de registry, o registro e aí sim você pode distribuir para outras pessoas. A imagem ela garante uma portabilidade na execução. Então onde existir uma Docker Engine instalada, ou seja, o Docker instalado, você vai poder transformar a imagem em um container, que é a versão, digamos assim, dinâmica da imagem, a imagem não está em execução e o container é sua aplicação em execução.

**[05:52]** E a aplicação em execução ela acaba criando uma outra camada, que é a camada de escrita. O container ele é a imagem em execução e a imagem ela é a sua aplicação congelada no tempo, não tem camadas de escrita. Já o container tem uma camada de escrita e essa camada de escrita ela é efêmera, ela acaba. Então se o container parar de executar, essa camada é apagada. Então é por isso que há necessidade, por exemplo, de volumes no Docker, que são a maneira de você salvar os dados do container quando ele termina ou dar acesso a dados de um container para outros containers, outras aplicações. Então basicamente o fluxo que você tem que fazer para criar um aplicativo docker é escrever um docker file, que é o desenho das instruções para criar uma imagem a partir de uma série de camadas, cada comando empilhado, formando uma camada. E aí quando você tem essa imagem, você pode utilizar essa imagem para executar o seu aplicativo que é o docker container.

**[06:58]** Então agora que a gente tem uma visão geral do como o docker funciona, as principais jargões utilizados aqui, a gente vai seguir com a parte prática de como funciona o docker fazendo vários experimentos, várias situações práticas. Então até as próximas aulas, tchau tchau.

---

← [Quiz 1 – Docker do Zero: como usar e criar containers rodando Python](../m01-maquinas-virtuais-e-containers/da18-m01-a07-quiz-1-docker-do-zero-como-usar-e-criar.md) · [Desmistificando o Isolamento do Docker](../m02-docker/da18-m02-a02-desmistificando-o-isolamento-do-docker.md) →
