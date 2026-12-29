---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker"
aula: 1
titulo: "Criação e listagem básica de um container"
duracao: "09:23"
status: transcrita
conteudo_id: 466
video_id: "04a41c79-fe08-418d-b094-7b8f0c9eaf01"
temas: []
---

# Criação e listagem básica de um container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker](dp05-m04-primeiros-passos-com-docker.md)

← [Quiz 01](../m03-quiz-01/dp05-m03-a01-quiz-01.md) · [Interagindo com o container](../m04-primeiros-passos-com-docker/dp05-m04-a02-interagindo-com-o-container.md) →

## Transcrição

**[00:00]** Bom, então vamos lá. Agora que você já tem todo o ambiente Docker preparado aí na sua máquina, vamos começar a dar os primeiros passos com Docker, começando com a criação do primeiro container. Então vamos lá. Eu vou entrar aqui no meu terminal, eu já estou com o Docker aqui rodando, e para criar um container eu vou executar o comando docker container run. E faz todo sentido, né? Eu estou utilizando o docker vou manipular containers eu quero executar e eu quero rodar um container e lembra que eu falei que todo container ele tem como base uma imagem então quando eu vou executar um container eu tenho que sempre especificar aqui qual imagem eu vou utilizar. E aqui no caso eu vou utilizar a imagem Hello World, né?

**[00:49]** Sugestivo, né? Então eu executo e vamos ver o processo de execução do container. Olha lá, beleza. Ele executou aqui um container e liberou o terminal para mim. Então aqui, tudo isso aqui que foi executado, esse output aqui que foi gerado, quem fez foi o container. É um container simples, ele bota aqui esse output na tela, depois libera o terminal, ele é eliminado, ele entra em modo exited. Mas vamos dar uma olhada aqui em cima primeiro. Quando eu coloquei aqui para ele executar o container, o que aconteceu? Ele primeiro foi verificar se tinha essa imagem lá local. E aí, como não tinha, ele foi lá e fez o pulling da imagem, baixou a imagem, quando terminou, foi lá e executou o container.

**[01:42]** Então, todo o processo de execução de container seguiu aquele fluxo que eu mostrei pra você eu executei o docker container run no docker client ele se comunicou com o docker daemon que no caso aqui está no mesmo host no mesmo ambiente que é a minha máquina aqui local ele verificou se tinha imagem de container necessária para criar o container no caso aqui é o hello world não tinha foi lá no docker registry pegou essa imagem armazenou local e executou o container então se eu executar aqui novamente o mesmo comando docker container run hello world criando um outro container vamos ver aqui o que acontece. Olha lá, o processo é muito mais rápido. Por quê? Porque ele já vê que a imagem está localmente aqui no docker daemon.

**[02:32]** Então, não tem que pegar ali a imagem de novo. Ele simplesmente vai lá e executa o container. Pô, legal. Então, executei aqui o primeiro container com você. Certo? E para verificar esses containers, eu também tenho um comando, que é o docker container ls. Ele lista ali os containers, mas quando você olha ali o terminal, putz, não tem nada. Não está mostrando ali nenhuma informação. Por que isso acontece? Quando eu executo o Docker Container LS, ele lista os containers ativos, os que estão em execução. No caso, os dois que eu executei, eles não estão mais em execução, porque eu executei, ele executou lá a instrução, printou ali, gerou o output na tela, e depois eu entrei em modo exited, eleiu ali da execução tanto que ele liberou o terminal para mim nos dois momentos então para verificar esses containers eu vou executar novamente o docker container-als mas passando aqui o "-a", para ver também os inativos e aqui ó ele mostra para mim exatamente aqui ó todas as informações referentes aos meus containers.

**[03:47]** No caso aqui, deixa eu diminuir aqui um pouquinho. Ele mostra aqui o container ID, o ID do meu container, a imagem que foi utilizada para criar esse container, o comando de inicialização, há quanto tempo ele foi criado e o status. No caso aqui, o status dele está como exited há mais ou menos 1 minuto atrás. Esse aqui, esse aqui, 2 minutos atrás. E faz sentido, né? Putz, foi criado há 2 minutos e tem ali mais ou menos 2 minutos que saiu, porque a execução dele é muito instantânea. Ele executa, printa ali na tela, gera o output e depois sai direto. Então, é quase que instantâneo o tempo de vida dele. É muito pequeno o tempo de vida do container.

**[04:33]** E aqui ele gera o nome dos containers. São dois nomes aqui aleatórios, certo? Bom, legal. Então, eu consegui executar e instalar o container mas um ponto aqui muito importante vamos entender um pouquinho mais sobre essa execução dos containers aqui ele gerou dois nomes aqui aleatórios dois nomes que ele gerou randomicamente mas eu posso especificar o nome também de um container, fazendo o seguinte, eu posso colocar aqui, docker container run, certo? Passando aqui o parâmetro name, e aí eu boto, meu container, né? E aí eu utilizo aqui também de novo o hello world, da mesma forma.

**[05:21]** Só que agora eu executo a mesma coisa, mesmo resultado, só que agora se eu vir aqui, docker container ls ls-a, né Fabrício, faz certo, dá certo ele vai mostrar aqui o nome do container meu container, há 8 segundos atrás, aqui ó, 9 segundos 8 segundos, você vê que fica mais preciso aqui no caso eu estou medindo segundos, ele praticamente que fica mais preciso. Aqui, no caso, eu estou medindo segundos. Ele praticamente executou em um segundo o container. Então, aqui ele me mostra o nome. Aqui, um outro detalhe importante. Ele mostra aqui também as portas. Que, no caso aqui, eu não estou utilizando porta nenhuma. A gente vai ver depois como utilizar. E agora, eu vou ficar com esses três containers aqui. E eu preciso eliminar esses containers porque eu não vou mais utilizar, ele foi lá, saiu, beleza, não vou mais utilizar então aqui eu já posso deletar esses caras e para deletar um container você vai utilizar o comando ó doc container rm de remove certo e aí você pode passar aqui o id do container na o id aqui do meu container executa aqui ele vai remover né eu posso passar também o nome né do container certo então aqui ó doc r, passando aqui o nome do container, ou eu posso passar aqui, ó, os quatro primeiros algoritmos, algoritmos não, né?

**[06:52]** Mas os algarismos aqui do meu container, né? Passando aqui os números e as letras, os quatro primeiros, né? Então, você consegue deletar também ó quer ver eu viro aqui ó docker container ls tá aqui opa ls-a aqui ó só ficou esse último aqui e eu posso passar aqui ó o fef4 docker container rm passando aqui ó ele vai lá e remove seu listar aqui. Está agora vazio. Então, essas são as primeiras operações que você vai aprender com um container. O docker container run para executar um container, o docker container ls para listar e passando também o parâmetro "-a", para listar todos os containers, e o docker container rm, que remove os containers.

**[07:49]** Ah, um ponto muito importante também é o seguinte, você vai ver em alguns lugares o comando docker container run também sendo utilizados como, deixa eu botar aqui, docker run, certo? Você pode utilizar aqui, docker run hello world, certo? Aí vai fazer a mesma coisa. Você vai ver também o docker container ls como dockercker rm também, passando o id, funciona também. O que acontece? Essas formas de executar esses comandos são execuções antigas, no modelo antigo do docker.

**[08:43]** Então, qual é o correto? Você pode utilizar qualquer um dos dois. Eu gosto de utilizar mais o Docker Container Run, Docker Container LS, porque por mais que, beleza, você vai escrever mais ali, mas você deixa muito claro o que você está fazendo. Pô, beleza, Docker Run, você está executando o quê? Ah, RM, você está removendo o que o ps beleza mas novamente o que então eu gosto de utilizar o docker container você vai ver utilizando muito mais ali o docker container mas você pode decidir qual que você vai utilizar uma boa não vai fazer diferença

---

← [Quiz 01](../m03-quiz-01/dp05-m03-a01-quiz-01.md) · [Interagindo com o container](../m04-primeiros-passos-com-docker/dp05-m04-a02-interagindo-com-o-container.md) →
