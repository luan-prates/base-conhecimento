---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Registry"
aula: 4
titulo: "Renomear imagens com Docker Tag"
duracao: "05:54"
status: transcrita
conteudo_id: 504
video_id: "edd70c57-0787-4047-9ecd-008e1dd698c1"
temas: []
---

# Renomear imagens com Docker Tag

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Registry](dp05-m11-docker-registry.md)

← [Sua imagem com o nome certo](../m11-docker-registry/dp05-m11-a03-sua-imagem-com-o-nome-certo.md) · [Enviando a sua primeira imagem para o Docker Hub](../m11-docker-registry/dp05-m11-a05-enviando-a-sua-primeira-imagem-para-o-docker-hub.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos criar aqui a imagem, ou melhor, vamos renomear a nossa imagem seguindo aqui o padrão correto para subir lá para o Docker Hub. Se eu executar aqui Docker container, não, Docker image ls, eu tenho aqui a minha imagem com versão temperatura Dockerfile, utilizando a tag latest, que eu vou falar daqui a pouquinho sobre ela, mas eu tenho aqui já a minha imagem, ela só não está com o padrão correto, onde eu tenho que ter lá o namespace, o repositório e a tag. Eu só vou mudar aqui o nome da imagem. Eu poderia pegar aqui e executar docker build, passando aqui o "-t", colocando o nome correto com namespace, repositório e tudo certo. Ele criaria aqui pra mim?

**[00:46]** Criaria. Mas, putz, eu não vou fazer esse processo de build novamente se eu já tenho a imagem aqui, né? Então, pra fazer essa troca de nome, ou melhor, pra colocar um nome adicional na imagem, eu tenho aqui um cara chamado docker tag. docker tag. Adicional na imagem, eu tenho aqui um cara chamado Docker Tag. Docker Tag. E aí, como é que ele funciona? Eu pego aqui o nome da imagem atual, né? E coloco aqui a imagem que eu quero. O nome da imagem que eu quero. Fabrício Veronese barra conversão temperatura V1. Que vai ser a tag aqui, no caso, vai ser a versão 1, e executa aqui o comando.

**[01:32]** Ele aparentemente não fez nada, mas se eu listar aqui de novo, docker image rs, eu tenho agora a imagem como conversão temperatura dockerfile e o Fabrício Veronese conversão temperatura V1. Você vê que aqui a tag está como V1. E por que eu falei que eu adiciono um nome na imagem? Porque se você reparar aqui, eu tenho o image ID. O ID da imagem é o mesmo. É a mesma imagem. Eu só tenho a mesma imagem com dois nomes diferentes. E se eu pegar aqui esse image ID e colocar doc inspect com o ID da imagem, eu tenho aqui todas as informações, todas as layers que ele utiliza.

**[02:21]** Eu tenho aqui a parte do overlay, eu tenho aqui as labels e aqui em cima, cadê, ó, eu tenho o repo tags, eu tenho aqui, ó, os nomes de repositório dessa imagem, lógico, esse aqui tá fora do padrão, não funcionaria, e aqui, ó, Fabrício Veronese conversão temperatura. Então é a mesma imagem com nomes diferentes. Com dois nomes podendo ser referenciado. Certo? Então é por isso que o Docker Tag adiciona um nome à imagem. Ele não faz uma cópia, nada disso. Certo? Então dessa forma eu tenho aqui o nome padronizado agora tem um ponto muito importante uma boa prática que é feita quando se vai criar uma nova imagem de uma aplicação no repositório quando a gente lista aqui as nossas imagens eu tenho aqui aqui, opa, docker tag, docker image.js, eu tenho essa tag latest aqui no conversão temperatura docker file.

**[03:31]** O que é esse latest? Toda vez que eu vou criar uma imagem nova da minha imagem e vou subir para um repositório, eu subo a tag, a versão mais atual, que eu vou marcar com uma tag,ório eu subo a tag na versão mais atual eu vou marcar com uma tag e eu subo a latest porque a latest ela é sempre a última versão da imagem então toda vez que eu vou utilizar uma imagem e eu não especifico a tag como a gente fez até agora eu tô sempre pegando a leite a última versão da imagem então aqui ó no doc file eu coloquei o mundo pegando a última versão do mundo quando eu executei ao doc container um com o indy net executou mais que ele executou tudo até agora passando o nome de imagem estava sempre pegando a leitura então é uma boa prática fazer isso pra justamente ter esse comportamento quando se não especifica uma tag se você não coloca uma tag e não existe a leitura lá no repositório não funciona porque não existe a tag latest então toda vez que sobe uma nova versão você sobe também com tag latest. Então, o que eu vou fazer aqui?

**[04:46]** Eu vou novamente pegar aqui a minha imagem e vou executar o docker tag, passando aqui, no caso, a v1. Poderia colocar aqui conversão temperatura docker file também, sem problema, mas já vou trabalhar com o novo nome. E aí eu coloco aqui Latest também e aí eu executo aqui ó docker inspect cadê aqui vou pegar aqui o teu nome né para fazer aqui a inspeção ele vai mostrar as mesmas informações e agora aqui ó com três repo tags com três nomes diferentes para a mesma imagem então beleza nomeei aqui a minha imagem na colocando a tag v1 com conversão temperatura seguindo lá o padrão com namespace repositório e a tag botei o v1 botei latest agora a gente já pode subir as duas imagens, que na verdade vai ser uma só, mas a gente consegue subir as duas versões aqui da imagem lá para o nosso Docker Hub.

**[05:52]** Vamos fazer isso no próximo vídeo.

---

← [Sua imagem com o nome certo](../m11-docker-registry/dp05-m11-a03-sua-imagem-com-o-nome-certo.md) · [Enviando a sua primeira imagem para o Docker Hub](../m11-docker-registry/dp05-m11-a05-enviando-a-sua-primeira-imagem-para-o-docker-hub.md) →
