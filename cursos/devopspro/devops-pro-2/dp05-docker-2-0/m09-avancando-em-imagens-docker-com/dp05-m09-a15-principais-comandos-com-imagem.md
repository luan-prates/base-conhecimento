---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 15
titulo: "Principais comandos com imagem"
duracao: "05:41"
status: transcrita
conteudo_id: 498
video_id: "b2b61e84-17aa-4c4f-aec0-2c0cb96baf53"
temas: []
---

# Principais comandos com imagem

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [ENTRYPOINT VS CMD](../m09-avancando-em-imagens-docker-com/dp05-m09-a14-entrypoint-vs-cmd.md) · [Imagem da aplicação com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a16-imagem-da-aplicacao-com-dockerfile.md) →

## Transcrição

**[00:00]** Bom, você aprendeu aí os principais comandos do Dockerfile, mas faltou também entender um pouquinho como trabalhar manipulando e visualizando as suas imagens aqui no seu ambiente Docker. Então, vamos fazer o seguinte. Deixa eu mostrar para você os principais comandos. O primeiro, que a gente utilizou aqui só revisando, docker commit, que é para criar a imagem a partir de um container. A gente já viu isso no capítulo anterior, mas só revisando docker commit né que é para criar imagem a partir de um container a gente já viu isso no capítulo anterior mas só revisando o docker build vai fazer aqui a construção da imagem como a gente já fez aqui algumas vezes e eu tenho o docker image ls para listar as minhas imagens de containers. A gente já até executou ele antes, mas agora eu quero mostrar para você em detalhe. E quando eu executo o DocImageLS, ele me mostra aqui o nome da minha imagem, a tag, que a gente vai ver daqui a pouquinho, mais para frente, a guard. Aqui eu tenho o ImageID, o ID da imagem. eu tenho aqui o momento em que ele foi criado eu tenho aqui o tamanho tem diversas informações em relação à imagem pode ser que o seu esteja aí diferente né porque o processo de construção das imagens que a gente fez até agora pode ter uma outra ordem aí no seu caso é o mais você vai ver algo bem parecido com isso. Então, o Docker Limas GLS vai listar as imagens que você tem agora, nesse momento, aqui no seu ambiente Docker.

**[01:33]** Quando essa imagem aparece assim, como nome, quer dizer que a imagem não está sendo mais utilizada, ou melhor, ela não está mais nomeada, e isso acontece muito no processo de construção e reconstrução da imagem, quando você muda muito o Dockerfile, que foi o que aconteceu aqui com a gente, a gente fez várias alterações no Dockerfile, construiu várias vezes, então isso acontece, fica aí várias imagens como lixo mesmo no seu ambiente é bom você limpar, a gente vai ver como fazer isso daqui a pouquinho eu posso fazer a exclusão aqui de cada um deles individualmente posso vir aqui por exemplo, vou pegar aqui o Ubuntu Co. e vou utilizar o Docker ImageRM pra fazer aqui a exclusão ele vai lá, deleta se eu der um Imageão. Ele vai lá, deleta. Se eu der um image ls, ele vai lá e você vê que não tem mais a imagem.

**[02:30]** Eu posso deletar pelo image id ou pelo nome da imagem, passando aqui o Ubuntu Core como eu poderia fazer também. Aqui, no caso, eu passei só.gd, mas funciona também dessa forma. E um outro comando muito importante, além do docker image.ls e o docker image.rm, é o docker prune. O docker prune ele remove essas imagens que não estão sendo utilizadas. Só é importante você verificar uma coisa antes. Se você não tem nenhum container sendo executado com essas imagens, porque isso também pode acontecer. Você executar ali a construção da imagem, construir várias vezes, criar containers utilizando essa imagem, quando executar o prune, ele não funcionar, ele não conseguir remover porque está sendo utilizado.

**[03:27]** Para limpar os containers do seu ambiente aqui, para você limpar todo o ambiente, você pode fazer o seguinte, você pode verificar aqui se tem algum container em execução, utilizando o docker container ls e deletando cada um, ou vou te dar aqui um pulo do gato, irado de produtividade, que é você combinar comandos aqui com o docker. Você pode utilizar aqui o docker container rm, que é o comando para excluir, passando aqui o "-f", para forçar logo a exclusão, e combinar com outro comando aqui, colocando o comando entre parênteses com o $ na frente, que é o docker-container-ls-qa.

**[04:15]** O que esse comando aqui vai fazer? O docker-container-ls-qa vai listar todos os containers que você tem no seu ambiente, só passando o id, e combinado aqui com o docker container rm-f, ele vai excluir tudo. Se eu executar, aqui no meu caso, eu não tenho nenhum container em execução, porque eu já excluí. Mas no seu caso, ele vai limpar aí tudo para você. E aí, você pode, né com o estando aqui as imagens novamente vendo todo esse lixão que ficou aqui você pode executar o doc image prune que vai limpar tudo isso aqui para você vai tirar todo lixo para você executa ele vai remover aqui as imagens da um iess e limpo aqui se você dá um imagens a lá beleza já não tem mais nada então o docker imagens vai estar as imagens para você o docker imagens rm vai excluir a imagem você você pode passar o nome ou o ID, e o DocLimans de Prune vai tirar toda a imagem lixo, residual, que não está sendo mais utilizada do seu ambiente.

**[05:33]** É bom você utilizar o DocLimans de Prune de vez em quando para limpar o seu espaço em disco.

---

← [ENTRYPOINT VS CMD](../m09-avancando-em-imagens-docker-com/dp05-m09-a14-entrypoint-vs-cmd.md) · [Imagem da aplicação com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a16-imagem-da-aplicacao-com-dockerfile.md) →
