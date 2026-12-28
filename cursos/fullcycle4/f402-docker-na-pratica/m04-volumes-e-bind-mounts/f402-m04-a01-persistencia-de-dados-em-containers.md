---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Volumes e Bind-Mounts"
aula: 1
titulo: "Persistência de dados em containers"
duracao: "04:12"
status: transcrita
conteudo_id: 14605
video_id: "a70dbe2b-5cc8-4a39-a579-3d164ed77527"
temas: []
---

# Persistência de dados em containers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Volumes e Bind-Mounts](f402-m04-volumes-e-bind-mounts.md)

← [Resumo do capítulo](../m03-manipulando-containers/f402-m03-a09-resumo-do-capitulo.md) · [Bind mounts vs Volumes](../m04-volumes-e-bind-mounts/f402-m04-a02-bind-mounts-vs-volumes.md) →

## Transcrição revisada pela plataforma

Chegou a hora de falarmos sobre um assunto muito, mas esse assunto é muito importante mesmo. Eu deixei uma brecha sobre isso no último vídeo que eu falei, mas agora é o ponto de eu reforçar o assunto, porque esse capítulo é especialmente sobre armazenamento de arquivos em containers. 

Somente para a gente lembrar: toda vez que a gente cria um novo container, acontecem algumas coisas. A gente baixa uma imagem, essa imagem foi baixada, feita em diversas camadas, por isso que a gente chama isso de Overlay File System, porque é um file system que ele consegue se complementar através de camadas. E na hora que o seu container entra em execução, é criado basicamente duas separações dentro dele. Uma separação, como a gente pode chamar isso… é uma separação meio que camada de imagem. Como assim camada de imagem? Essa separação de camada de imagem é imutável. O que significa? O container foi gerado, usou tudo que tem naquela imagem para ser criado, mas essa parada é imutável, porque a imagem nossa não muda.

Porém, além disso, ele cria uma outra camada chamada de camada de container. Quando eu estou falando de camada aqui, eu não estou falando das camadas do overlay file system, eu estou falando de camadas na hora da execução do container. Essa camada que a gente chama de mundo do container. A camada de container é uma camada que a gente tem permissão de leitura e permissão de escrita. Então, por isso que quando a gente entra no container, a gente consegue listar, ver os arquivos, editar arquivos, tudo isso. Porque a gente está no mundo, nesse caso, no lado da camada do container. Mas a gente sabe que ele foi gerado por essa camada básica através da nossa imagem.

E o porquê que isso, de forma geral, é super importante nesse caso? Porque simplesmente com isso a gente acaba caindo na aquela pegadinha de utilizar um container como uma máquina virtual, porque tudo que a gente escreve na camada de container é perdido no momento que o container é removido. Então, isso é um dos pontos, assim, que você tem que tomar muito, mas muito cuidado mesmo para você não cair na cilada de perder dados na hora que você está trabalhando. Principalmente quando a gente está falando de Docker, muito mais para ambiente de desenvolvimento.

Assim, eu gostaria de começar esse primeiro vídeo, vamos dizer, desse capítulo, focando exatamente nesse ponto: toda vez que a gente mexe dentro de um container, quando a gente remover esse container, simplesmente a gente vai perder essas alterações.

Agora, existe uma luz no fim do túnel, principalmente para desenvolvedores. Porque a gente sabe que se a gente tiver que desenvolver dentro de um container e ter risco de perder esse container rodando e perder os nossos arquivos, simplesmente isso ia ser praticamente inútil. Ninguém teria coragem de trabalhar dessa forma. Mas é por causa disso que quando a gente está trabalhando, nesse caso com o Docker, a gente tem alguns conceitos. A gente tem um conceito sobre volumes e conceitos de algo que a gente chama de bind mounts.

Então, durante esse capítulo todo, a gente vai falar sobre persistência de dados e como isso é importante na hora que a gente está executando os nossos containers. Eu vou falar para vocês e você vai ver na prática a gente trabalhando com bind mounts, com volumes, e você vai entender a diferença quando usar um cara e quando usar outro.

Vamos para a prática no nosso próximo vídeo.

## Transcrição

**[00:00]** Bom, pessoal, chegou agora da gente falar sobre um assunto muito, mas esse assunto é muito importante mesmo. Eu deixei uma brecha nisso no último vídeo que eu falei, mas agora é o ponto de eu reforçar isso, porque esse capítulo é especialmente sobre armazenamento de arquivos em containers. Então, somente para a gente lembrar, tá? Toda vez que a gente cria um novo container, acontecem algumas coisas. A gente baixa uma imagem, essa imagem foi baixada, feita em diversas camadas, por isso que a gente chama isso de Overlay File System, porque é um file system que ele consegue se complementar através de camadas, né?

**[00:46]** E o que que acontece? Na hora que o seu container entra em execução, é criado basicamente, tá? Há duas separações dentro dele, tá? Uma separação, como que a gente pode chamar isso, é uma separação meio que camada de imagem. Como assim camada de imagem? Essa separação de camada de imagem. Como assim camada de imagem? Essa separação de camada de imagem, ela é imutável. O que que significa? O container, ele foi gerado, tá? Ele usou tudo que tem naquela imagem pra ele ser criado, mas o que que acontece? Essa parada é imutável, porque a imagem nossa não muda. Porém, além disso, ele cria uma outra camada chamada de camada de container. Quando eu estou falando de camada aqui, tá, pessoal? Eu não estou falando das camadas do overlay file system, tá?

**[01:34]** Eu estou falando de camadas na hora da execução do container. Essa camada que a gente chama de mundo do container, né? A camada de container, ela é uma camada que a gente tem permissão de leitura e permissão de escrita. Então, por isso que quando a gente entra no container, a gente consegue listar, a gente consegue ver os arquivos, a gente consegue editar arquivos, tudo isso. Porque a gente está no mundo, nesse caso, no lado da camada do container. Mas a gente sabe que ele foi gerado por essa camada básica através da nossa imagem. E o porquê que isso aí, de forma geral, é super importante nesse caso? Porque simplesmente com isso a gente acaba caindo na aquela pegadinha de utilizar um container como uma máquina virtual, porque tudo que a gente escreve na camada de container é perdido no momento que o container é removido, tá?

**[02:31]** Então, isso aí é um dos pontos, assim, que você tem que tomar muito, mas muito cuidado mesmo para você não cair na cilada de perder dados na hora que você está trabalhando. Principalmente quando a gente está falando de Docker, muito mais para ambiente de desenvolvimento, tá? Então, eu acho que eu gostaria de começar esse primeiro vídeo aqui, vamos dizer, desse capítulo, focando exatamente nesse ponto, tá? A gente, toda vez que a gente mexe dentro de um container, quando a gente remover esse container, simplesmente a gente vai perder essas alterações. Agora, existe uma luz no fim do túnel, principalmente para desenvolvedores. Por quê? Porque a gente sabe que se a gente tiver que desenvolver dentro de um container e ter risco de perder esse container rodando e perder os nossos arquivos, simplesmente isso ia ser praticamente inútil.

**[03:28]** Ninguém teria coragem de trabalhar dessa forma. Mas é por conta disso que quando a gente está trabalhando aí, nesse caso com o Docker, a gente tem alguns conceitos. A gente tem um conceito sobre volumes e conceitos de algo que a gente chama de bind mounts. Ok? volumes e conceitos de algo que a gente chama de bind mounts, ok? Então, durante esse capítulo todo, a gente vai falar sobre persistência de dados e como que isso é importante, tá? Na hora que a gente está executando os nossos containers, tá? Eu vou falar para vocês aqui e você vai ver na prática a gente trabalhando com bind mounts, com volumes, e você vai entender a diferença quando usar um cara e quando usar outro. Fechou? Então, é isso aí, galera. Vamos para a prática no nosso próximo vídeo.

---

← [Resumo do capítulo](../m03-manipulando-containers/f402-m03-a09-resumo-do-capitulo.md) · [Bind mounts vs Volumes](../m04-volumes-e-bind-mounts/f402-m04-a02-bind-mounts-vs-volumes.md) →
