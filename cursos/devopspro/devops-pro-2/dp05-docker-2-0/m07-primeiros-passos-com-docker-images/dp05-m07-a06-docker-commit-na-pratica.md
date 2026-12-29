---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker Images"
aula: 6
titulo: "Docker Commit na Prática"
duracao: "14:13"
status: transcrita
conteudo_id: 479
video_id: "9e1524e0-e3d1-4ce7-b1c7-2cd88ad9ca10"
temas: []
---

# Docker Commit na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker Images](dp05-m07-primeiros-passos-com-docker-images.md)

← [Como funciona o Docker Commit](../m07-primeiros-passos-com-docker-images/dp05-m07-a05-como-funciona-o-docker-commit.md) · [Entendendo melhor a sua imagem](../m07-primeiros-passos-com-docker-images/dp05-m07-a07-entendendo-melhor-a-sua-imagem.md) →

## Conteúdo

**Instalação do NodeJS:**

[https://github.com/nodesource/distributions#debian-and-ubuntu-based-distributions](https://github.com/nodesource/distributions#debian-and-ubuntu-based-distributions)

**Repositório do projeto conversão de temperatura:**
[https://github.com/KubeDev/conversao-temperatura](https://github.com/KubeDev/conversao-temperatura)

## Transcrição

**[00:00]** Vamos lá, a gente vai criar aqui a imagem da nossa aplicação conversão temperatura. Revisando um pouquinho como é que é essa aplicação, como é que a gente fez antes a execução da nossa aplicação em um container. Essa aplicação é uma aplicação escrita em Node.js e eu utilizei como base um container com Ubuntu. Depois eu fiz toda a instalação do Node.js nesse container com Ubuntu depois eu fiz toda a instalação do Node.js nesse container com Ubuntu e depois eu coloquei lá a aplicação dentro do container com o docker container copy então a gente vai fazer da mesma forma aqui e a partir disso a partir desse container criar a nossa imagem da aplicação lembrando porque porque o docker commit utiliza o file system do container para criar a imagem. A junção da imagem mais o container aqui, o file system, ele vai criar a imagem final. Então, a gente vai fazer aqui a mesma coisa. Vamos fazer aqui o mesmo passo a passo. Então, eu vou vir aqui, Docker container run. Lembrando aqui eu tô com só mostrar aqui eu tô com aqui o meu ambiente limpo sem nada não tem container nenhum aqui em execução certo então eu vou vir aqui docker container run menos ip para entrar em modo interativo. Eu vou habilitar aqui o port bind, eu vou fazer aqui o publish de porta, utilizando a porta 8080 com a porta 8080 do container, que vai estar aí rodando a aplicação.

**[01:38]** Eu preciso fazer isso para criar a imagem com o docker commit? Não, não preciso do port bind, mas eu quero testar aqui se a aplicação está funcionando antes de executar o docker commit. Então, eu vou fazer isso aqui, certo? E aí, depois, eu vou utilizar aqui a imagem do Ubuntu, certo? E aqui, vou botar o barra bin barra bash, porque eu quero utilizar o bash. Executo. Como eu estou aqui com o meu Docker limpo, sem imagem, sem container, sem nada, é um outro momento aqui que eu estou gravando esse vídeo, ele vai novamente baixar aqui a imagem, salvar no Docker da Emo, e criar aqui o container e habilitar o terminal para mim. Beleza. Então, aqui eu tenho uma imagem zerada com a distribuição Ubuntu, mas eu não tenho ainda aqui o Node instalado. Eu preciso instalar o Node fazendo todo aquele passo a passo que a gente fez antes. Então eu vou pegar aqui o link, o link vai estar aí embaixo no vídeo para fazer todo o passo a passo de instalação.

**[02:48]** Beleza? Está aqui, desço aqui mais um pouquinho, deixa eu fechar aqui e eu vou executar esses comandos. Lembrando que eu tenho que tirar o sudo porque eu não tenho aqui o sudo instalado. Beleza, vamos lá. Vou fazer aqui todo o passo a passo novamente. Ele vai fazer aqui a atualização dos repositórios, vai instalar aqui as dependências necessárias para fazer ali todo o processo. Beleza. Ok, vai instalar aqui. Aí agora, eu vou pegar aqui o comando para criar o diretório, onde eu vou ter aqui as chaves para utilizar o repositório, onde eu tenho o Node.js. Beleza? Agora aqui eu vou baixar a chave.

**[03:36]** Vou ter que tirar aqui o sudo. Beleza? Não tem problema. Aqui. Ok? beleza não tem problema aqui ok aí agora eu vou colocar aqui na variável de ambiente qual versão do node que eu quero utilizar beleza nem variável de ambiente não é uma variável eu vou pegar e vou colocar aqui também, tirando o sudo aqui do comando. Ok, adicionei aqui a chave. Agora, ou melhor, adicionei aqui o repositório, a chave eu adicionei aqui, aqui é o repositório. E agora eu vou atualizar aqui os repositórios com esse repositório novo que eu adicionei beleza e agora eu faço aqui a instalação do Node.js lembrando que eu tô fazendo isso no container tô direto aqui no container não é na minha máquina tô fazendo aqui direto no container que eu criei com a distribuição Ubuntu. Beleza? Show de bola. Dou um CREAR aqui. Agora se eu vir aqui, Node V, beleza. Estou com o Node instalado. E agora que eu tenho o Node instalado, eu preciso pegar o conteúdo do projeto e colocar para dentro do container.

**[05:06]** E aí eu vou utilizar o Docker Container Copy. Para isso eu vou abrir aqui um outro terminal, e vou executar aqui primeiro o Docker Container RS, para pegar o ID do container. Poderia pegar aqui também, mas beleza, não tem problema. E eu vou entrar lá no diretório, onde eu tenho aqui o projeto. Tá aqui em aula conversão temperatura, você vai pegar aí onde você colocou. De qualquer forma, eu vou colocar o link aí também do projeto, aí embaixo, pra você baixar, caso precise. E aqui dentro do conversão temperatura eu tenho o SRC, que é onde eu tenho todo o código. Eu entro aqui, beleza. Está aqui todo o conteúdo do projeto.

**[05:52]** E agora eu vou pegar aqui esse conteúdo desse diretório aqui corrente, o SRC, e vou enviar lá para o container, utilizando o docker container cp. container utilizando o docker container CP lembrando que primeiro eu vou colocar o diretório é a origem para depois colocar o destino né então no caso aqui a origem é a minha máquina local o diretório corrente então eu posso botar aqui um ponto que é meu diretório corrente e o destino vai ser ali o meu container por isso que eu vou botar o id aqui do container. E vou colocar o diretório depois. Vou botar aqui o id do container. Dois pontos. E o diretório que eu quero enviar todo o conteúdo. Que no caso aqui vai ser o barra app.

**[06:38]** Igual eu fiz anteriormente. Então eu executo. Beleza. Aí fez a cópia. E para verificar agora, eu volto aqui para o terminal com container, ls, está aqui, barra app, eu venho aqui, cd, barra app, dou um ls, está aqui, todo o meu projeto. Certo? E agora eu vou executar aqui o projeto e verificar se está tudo funcionando. Executo aqui o comando npm install para baixar as dependências do projeto, certo? Ele vai baixar aqui tudo para mim, ok? Tem aqui esses problemas de vulnerabilidade, pedindo para atualizar o npm. Nesse momento, eu não estou preocupado aqui com boas práticas, então, beleza, eu vou deixar.

**[07:28]** Depois a gente vai refinar aqui mais a criação de imagem, a gente vai melhorar esse processo, você vai ver que isso tudo a gente vai resolver. Mas, por enquanto, beleza, a gente está num processo aqui aprendendo, está de boa. Executei aqui a atualização dos pacotes, ou melhor, eu baixei aqui os pacotes, as dependências para executar o projeto e agora eu utilizo aqui o Node Server.js. Executo, está lá o servidor rodando na porta 8080. Agora eu vou fazer um teste, vou abrir aqui o meu browser 8080 tá lá minha aplicação funcionando de boa então show de bola consegui resolver aqui rodar minha aplicação no container como eu tinha feito antes agora eu quero criar a imagem na da minha aplicação e aí pra isso eu vou sair aqui vou cancelar a execução e vou sair do container pô Fabrício você saiu do container e vai sair e vai entrar em modo exit é isso mesmo e vai parar o container é isso aí se eu vir aqui docker container-s a lá ó status exited saiu tá aí parado e agora eu vou criar a imagem utilizando o documento lembrando o seguinte como eu vou criar a imagem a partir da união da imagem que foi utilizada para executar o container mais essa camada de faz existem do container vou juntar essas camadas de file system, eu tenho que realmente parar o meu container, o ideal é que eu pare aqui ele. E aí eu vou então agora, com ele parado,

**[09:12]** vou pegar aqui o id de novo, eu vou utilizar aqui o comando docker commit, certo? Dessa forma, commit, certo? Dessa forma, passando o ID do meu container, o ID do container que eu vou utilizar, e colocando em seguida aqui o nome da imagem. Vou botar aqui conversão temperatura. Dessa forma aqui. Executo. Aí ele demora aqui um pouquinho, né? Porque ele vai fazer o processo de construção. E olha lá, beleza. Criou aqui a imagem pra mim, e agora como é que eu faço pra ver se a imagem foi criada? Vem aqui docker, opa, image ls, olha lá, ele lista pra mim as imagens que eu tenho disponíveis aqui na minha máquina, que eu tenho lá no meu docker então eu tenho agora a conversão temperatura e eu tenho também aqui a minha imagem do mundo foi a imagem que utilizei como base para criar o container agora vamos testar esse realmente está funcionando vamos ver aqui pra isso primeiro eu tenho que deletar aqui o meu container não poder estar aqui o o container, até porque eu vou utilizar a porta aqui que ele estava utilizando, apesar que ele já liberou aqui a porta, não tem problema, mas vamos remover ele assim mesmo. docker container rm, menos f, beleza? Deletei aqui.

**[10:42]** E agora eu vou executar aqui a minha aplicação. Eu tenho duas formas de fazer isso, tá? Eu posso utilizar aqui o docker container run novamente, colocando aqui o "-it". E ao invés de colocar a imagem do Ubuntu, eu vou utilizar a conversão temperatura certo e aí a ponto muito importante é que também tem que fazer botar aqui né o menos p 8080 quase que não ia dar certo né e coloca aqui no final barra bin barra bash porque eu vou entrar em modo interativo no meu container e utilizando o batch, então eu executo aqui, beleza, tá como root, utilizo aqui o l JS, tá lá, beleza, rodando.

**[11:48]** Se eu vir aqui, atualizar, beleza, a aplicação tá funcionando. Vamos só ver se tá batendo aqui com o ID. Cadê? Aqui, C1A, C9, tá aqui, beleza. Então, dessa forma, ok, consegui executar Agora eu vou sair aqui E eu posso executar de uma outra forma Que inclusive é muito mais eficiente Eu vou utilizar novamente o docker container run Vou passar aqui o "-d", que eu vou executar em background Dessa vez eu não vou ficar ali com o meu terminal habilitado. Vou passar aqui o "-p", de novo, 8080, 8080.

**[12:36]** E agora eu vou colocar aqui o conversão temperatura. E aí eu vou fazer o seguinte seguinte se eu executar dessa forma ele não vai inicializar a minha aplicação, depois a gente vai ver como fazer isso, mas eu tenho que passar aqui no docker container run o comando de inicialização pra que ele execute a minha aplicação e aí pra isso eu passo logo em seguida, depois do nome da imagem, o comando. Eu venho aqui e coloco, node, barra, app, barra, server.js. Se eu executar, olha lá, ele criou o container.

**[13:22]** Se eu olhar aqui, docker container.js, está aqui rodando de boa a aplicação, se eu atualizar aqui, olha lá, ele mudou aqui o host, né, porque agora ele tá executando com outro container. Então, toda vez que eu coloco aqui um comando, logo depois da imagem, ele vai vai utilizar esse comando e executar a instrução dentro do container. A gente vai ver mais sobre isso, a gente vai evoluir isso aqui mas o que importa é que agora a gente conseguiu criar a primeira imagem aqui de aplicação do absoluto zero utilizando o docker commit. Agora, antes da gente ir para o docker file, vamos entender melhor essa parte de criação de imagem.

**[14:09]** Vamos estudar um pouquinho a imagem que a gente criou.

---

← [Como funciona o Docker Commit](../m07-primeiros-passos-com-docker-images/dp05-m07-a05-como-funciona-o-docker-commit.md) · [Entendendo melhor a sua imagem](../m07-primeiros-passos-com-docker-images/dp05-m07-a07-entendendo-melhor-a-sua-imagem.md) →
