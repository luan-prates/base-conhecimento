---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Aplicação 100% no Docker"
aula: 6
titulo: "Atualização da aplicação"
duracao: "05:30"
status: transcrita
conteudo_id: 550
video_id: "53218368-3dbf-4d5c-a526-554459754031"
temas: []
---

# Atualização da aplicação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Aplicação 100% no Docker](dp05-m21-aplicacao-100-no-docker.md)

← [Container da Aplicação Web](../m21-aplicacao-100-no-docker/dp05-m21-a05-container-da-aplicacao-web.md) · [Introdução](../m22-docker-compose/dp05-m22-a01-introducao.md) →

## Transcrição

**[00:00]** Cara, muito bom. Mas você deve estar se perguntando agora assim, pô Fabrício, legal, estou rodando aqui a aplicação e tal, 100% em container, mas e se eu estiver desenvolvendo aqui, criar uma nova versão da minha aplicação, codifiquei, fiz uma atualização e agora eu quero executar essa atualização no meu ambiente. Como é que eu faço? Vamos fazer isso agora. Deixa eu abrir aqui de novo o meu VSCode. E eu vou fazer o seguinte, seguinte vou fazer uma alteração aqui pequena na aplicação deixou abrir aqui o primeiro compartilhar aqui não é pra você mas deixa eu ver aqui na aplicação vira que enviou na e eu vou vir aqui ó no rédea na no rédea aqui da aplicação, e eu vou fazer o seguinte, eu vou botar aqui no botão novo post, eu vou colocar aqui, sei lá, um V2.

**[00:54]** Eu vou mudar aqui a versão da aplicação. Se eu pegar aqui nesse momento, eu estou rodando a V1 aqui, está novo post, sem nada, aqui vai ter um V2 agora, aqui no cabeçalho. Eu vou pegar agora, depois que eu fiz essa alteração, e vou fazer novamente a construção dessa imagem. Vou executar o Docker Build para criar uma nova versão dessa aplicação. Então, vamos lá. Docker Build, menos T. Deixa eu entrar aqui na pasta src, né? Para facilitar o processo. Vou utilizar aqui, ó. Docker build, menos t. Fabrício Veronei. Ah, não. No caso aqui é kubedev.io, né? kubedev.io barra kubenews.

**[01:43]** Vou botar aqui v2, né? Porque eu tô criando uma nova versão criando aqui uma tag nova o menos é se eu não vou precisar passar porque eu tô aqui dentro do src vai ser o docker file e o contexto vai ser o diretório corrente eu executo a ele fez todo o processo, utilizou o cache. Eu não atualizei aqui nada de pacote, eu só mudei código. Então, ele só vai alterar aqui a parte do copy do código, aqui no meu Dockerfile, daqui para baixo, desse ponto aqui para baixo. E agora que eu criei aqui, o que eu vou fazer? Primeiro, eu vou adicionar também a tag latest, porque eu estou alterando aqui também a latest, porque eu vou criar uma versão nova.

**[02:31]** Então, a latest agora vai ser a V2. Então, docker tag, bota aqui V2, e aí eu vou alterar aqui para latest também. Vou adicionar a tag latest. E agora eu vou fazer o seguinte. Docker Push pra enviar a imagem lá pro repositório. Menos T. Que menos T? Menos T é pro build. Mas eu coloco aqui, ó, o V2. Beleza. Eu vou até juntar aqui também o comando, ó. Vou botar aqui também o Docker Push pra subir aqui. Docker Push. faz certo que dá certo, né? Aqui, ó, docker push, coloco aqui, boto a latest e executo. Ele vai subir tanto a v2 aqui e a latest depois. E aqui, ó, olha que legal, ele só subiu uma camada, que foi só a alteração a que eu fiz no arquivo e adicionou aqui mais uma camada e ele subiu aqui no caso ele só fez aí a marcação nem subiu nenhuma lei certo então se eu vir aqui agora docker container ls eu tenho o melhor docker image ls para listar as imagens, o docker-image-ls, eu tenho aqui a versão 1 e versão 2, e eu tenho a latest, que é essa última versão aqui, que é a v2, certo?

**[03:53]** Bom, legal, alterei, atualizei, agora o que eu vou fazer? Eu vou listar o meu container, docker-container-ls, deixa eu limpar aqui o terminal, docker-container-ls limpar aqui o terminal docker container ls e agora o que eu vou fazer? eu vou matar esse container certo? com docker container rm-f porque eu vou trocar esse container vou botar agora o mesmo comando de criação só que com a v2 e a gente vai ver esse cara funcionando aqui no caso, a imagem tá fora porque eu matei o container mas eu vou agora executar o mesmo comando de criação de novo docker container run menos é de eu vou pegar aqui no history tá mais fácil history e aí eu pego aqui o comando de criação. No caso foi... Cadê? Cadê?

**[04:48]** No caso aqui, foi esse comando aqui. Esse comando aqui. Eu copio ele, vou dar um clear, vou colar. Aqui, docker container run, menos d, menos p, 8080, 8080, menos e com todos os parâmetros que eu usei antes. menos D, menos P, 8080, 8080, menos E com todos os parâmetros que eu usei antes. Isso é importante, tá? Por isso que eu até peguei o history. Adicionei aqui a network. E agora a imagem, ao invés de ser V1, vai ser V2. Executo. Tá lá. Agora, se eu executar aqui, ó. Olha lá. Novo post V2. Então, o processo de atualização da aplicação, você vai fazer dessa forma.

---

← [Container da Aplicação Web](../m21-aplicacao-100-no-docker/dp05-m21-a05-container-da-aplicacao-web.md) · [Introdução](../m22-docker-compose/dp05-m22-a01-introducao.md) →
