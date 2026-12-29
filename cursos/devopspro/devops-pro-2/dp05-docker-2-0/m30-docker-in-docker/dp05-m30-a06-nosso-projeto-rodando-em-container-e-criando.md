---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker in Docker"
aula: 6
titulo: "Nosso projeto rodando em container e criando containers"
duracao: "07:12"
status: transcrita
conteudo_id: 622
video_id: "06e86b9b-6e1e-4a0d-b1a5-410d3e2bd995"
temas: []
---

# Nosso projeto rodando em container e criando containers

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker in Docker](dp05-m30-docker-in-docker.md)

← [Docker in Docker com DinD na prática](../m30-docker-in-docker/dp05-m30-a05-docker-in-docker-com-dind-na-pratica.md) · [Quiz 13](../m31-quiz-13/dp05-m31-a01-quiz-13.md) →

## Conteúdo

Arquivos do Projeto:
 https://drive.google.com/drive/folders/1vY7Ngc_CQf15i90m4xcihu3yQBxySy41?usp=drive_link

## Transcrição

**[00:00]** Legal, então agora que você entendeu o conceito do Docker em Docker, que você consegue utilizar tanto com o acesso ao Docker SOC, quanto realmente criando um ambiente 100% isolado dentro de um container para criar o Docker Demon e executar containers também, vamos mostrar aqui, vou rodar aqui na prática, a nossa aplicação foi construída, que eu mostrei para você na aula passada, ou melhor, no capítulo passado, onde eu interajo com o Docker Demon utilizando o código Python. A gente vai rodar esse cara isolado em container e interagir com o Docker Demon. Aqui, no caso, eu vou utilizar a primeira opção do docker em docker, que é simplesmente compartilhando ali, mapeando como um volume dentro do container o docker, só que criando a comunicação com o docker daemon e programando, trabalhando ali com o código tranquilamente, como se estivesse rodando no próprio host.

**[00:59]** Então, para isso, eu primeiro vou te mostrar aqui o projeto, o projeto que eu nomeei como DB2Dev, que tem como objetivo criar vários bancos de dados MySQL. Se você evoluiu esse projeto, se você escreveu na sua linguagem favorita, você pode tentar utilizar aqui como exemplo também. Vai ser um ótimo exercício para você. De qualquer forma, se você não tiver feito vai estar aí embaixo o tanto o código da aplicação quanto o dockerfile para você construir a imagem caso você queira também eu vou pegar aqui vou zipar e colocar aí disponível para você certo é no caso aqui tem um dockerfile mas eu já construí essa imagem, está lá disponível no Docker Hub do Kubedev, aqui no inhub.docker.com.

**[01:52]** Na conta aqui do Kubedev tem o db2dev versão 1 e versão latest para você utilizar, certo? Então, como é que eu vou fazer para rodar aqui, no caso, a aplicação dentro do container e ir criando aqui os bancos de dados? Eu vou fazer o seguinte, eu vou vir aqui, vou habilitar o meu terminal e para executar esse cara, como ele simplesmente executa a instrução e é eliminado, é encerrado, eu só executo a instrução e saio do processo, esse cara eu vou executar toda vez que eu quiser executar uma instrução. Se eu for criar, eu vou executar o container, ele vai executar a instrução, depois vai entrar em modo exit para listar a mesma coisa e por aí vai. Então, como é que funciona nesse caso? Eu vou vir aqui, deixa eu só mostrar aqui o Dockerfile, porque é importante. A execução eu botei no Entry Point, então eu vou passar o parâmetro via o CMD, na hora de executar aqui o container.

**[02:54]** Eu vou fazer o seguinte, docker container run, menos v, porque eu vou utilizar o volume vou mapear lá em var barra run barra docker.soc certo bota aqui dois pontos pego aqui o mesmo diretório vou até copiar aqui no caso e depois que vai ser o kubedev, opa, kubedev io barra db2dev versão 1. Como aqui no dockerfile o comando de inicialização do script aqui do index já está no entry point, eu preciso passar aqui os parâmetros, que é a operação que eu vou fazer e aqui os parâmetros de configuração.

**[03:47]** Então eu posso vir aqui e simplesmente fazer assim, criar, executo, ele vai fazer o processo de criação do banco de dados, vai mostrar aqui o output para mim e depois o container vai entrar em modo exit. Mas o que aconteceu aqui? Eu estou executando o processo de maneira isolada, e mesmo assim eu estou interagindo com o Docker Dimon. Ele criou o banco de dados, listou aqui para mim o banco de dados, mas eu ainda estou interagindo com o Docker Dimon da minha máquina. Se eu vir aqui, Docker Container RS, eu tenho o container do MySQL aqui. Certo? Eu posso, inclusive, se eu vir aqui agora, docker container ls menos a, está aqui o container que eu utilizei para criar.

**[04:37]** Está aqui nesse caso. Inclusive, eu posso deletar docker container rm, passando aqui o id, ele vai remover, deixa eu executar de novo, só tem agora o mysql, novamente, eu posso criar aqui um outro container, docker container run, menos d, enginex, aqui, para listar, aqui, outro container, criar um outro container aqui, ele vai listar aqui para mim, ele está baixando aqui, aqui, ele vai listar aqui pra mim, né? Ele tá baixando aqui, ls-a tá aqui, ó, tenho dois containers, mas eu posso executar de novo aqui o container interagindo aqui com o daemon, eu posso inclusive fazer o seguinte, passar aqui, ó, um rm pra ele executar, excluir depois e fazer a operação aqui ao invés de criar, eu posso, sei lá, listar.

**[05:28]** Ele vai listar aqui o banco para mim. Eu posso, inclusive, vir aqui, debiver. Opa, debiver. Cadê? Deixa ele abrir aqui, está abrindo aqui na outra janela. Deixa ele inicializar. Beleza. está abrindo aqui na outra janela, deixa eu inicializar, beleza, eu posso vir aqui e colocar para conectar aqui no banco de dados, cadê, a 69, aqui a senha do root, certo, testar aqui a conexão, conectou Então, eu consigo manipular o Docker via código e executar esse código, essa aplicação, de maneira isolada dentro de um container. De novo, você pode pegar esse código aqui ou o código que você fez na linguagem que você desenvolve e criar, ao invés de criar uma estrutura de linha de comando com as chamadas via CLI, via linha de comando, cria uma API, ou cria uma interface web, coloca para executar no container, utiliza o Docker em Docker e faz aqui a manipulação.

**[06:39]** Trabalha utilizando aqui o Docker para criar as suas soluções de aplicações e de containers utilizando aqui o código. Exercita isso porque com toda certeza esse conhecimento vai te diferenciar no mercado. Poucos profissionais sabem tanto o conceito de Docker em Docker, quanto o de programação utilizando o SDK e a API do Docker. Então, agora que você conhece esses conceitos, sabe fazer, está na hora de exercitar.

---

← [Docker in Docker com DinD na prática](../m30-docker-in-docker/dp05-m30-a05-docker-in-docker-com-dind-na-pratica.md) · [Quiz 13](../m31-quiz-13/dp05-m31-a01-quiz-13.md) →
