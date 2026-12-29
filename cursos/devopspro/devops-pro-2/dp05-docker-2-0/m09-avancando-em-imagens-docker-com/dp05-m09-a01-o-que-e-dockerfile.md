---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 1
titulo: "O que é Dockerfile"
duracao: "02:48"
status: transcrita
conteudo_id: 484
video_id: "19bbddd7-5b7e-42b8-8d34-bd608b53586a"
temas: []
---

# O que é Dockerfile

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [Quiz 03](../m08-quiz-03/dp05-m08-a01-quiz-03.md) · [Primeira imagem com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a02-primeira-imagem-com-dockerfile.md) →

## Transcrição

**[00:00]** Show de bola. Então, nós aprendemos como trabalhar com imagens de containers, como construir as nossas imagens utilizando o Docker Commit. Você agora sabe o conceito de imagem, que ela, na verdade, é criada com empilhamento de camadas de File System. Eu vou pegando o File System e vou empilhando. A gente utilizou o overlay aqui no Linux nativo para trabalhar com uma imagem de container, só que eu mostrei para você que usar o Docker commit não é eficiente, utilizar ele no dia a dia vai te dar dor de cabeça, porque o Docker commit, como o trabalho é baseado na criação de um container, onde você instala tudo que é necessário nesse container, e baseado nele depois você cria a imagem, ele é muito difícil de reproduzir o passo de criação.

**[00:51]** Você criar várias vezes essa imagem, você não consegue de forma eficiente com o Docker commit. Automatizar esse cara também é difícil. Você distribuir a criação dessa imagem de container para a sua equipe também não é eficiente utilizando o docker commit então agora eu vou te mostrar a forma correta a forma profissional a forma que você vai utilizar no dia a dia para criar imagens de container o docker commit ele foi só uma referência para você ver como é que funciona para você entender o que ele faz e caso você veja sendo utilizado o Docker commit no dia a dia, cara, instrui a equipe, troca isso para abordar isso que eu vou falar agora com você, que é o Dockerfile. O Dockerfile é a forma utilizada para se criar imagens de containers, por quê? Porque é mais fácil de automatizar, é mais fácil de reproduzir, é mais fácil de distribuir, de inversionar, porque ele utiliza arquivo texto.

**[01:51]** O Dockerfile nada mais é do que um arquivo texto com todas as instruções de criação de uma imagem. Lembra que eu peguei lá a imagem base do Ubuntu, instalei no JS, peguei ali os meus arquivos de projeto e joguei lá, copiei para dentro do container, eu vou fazer a mesma coisa com dockerfiles só que eu vou montar uma receita para isso, com todo o passo a passo na ordem correta, eu com uma linha de comando, um comandinho ai vai lá e cria tudo pra mim. Então essa é a forma que você vai utilizar e essa é a forma que eu vou te mostrar agora. Como exemplo, a gente vai voltar um pouquinho na nossa aula, aqui no nosso curso, e a gente vai falar sobre um dos primeiros containers que eu executei aqui com você.

**[02:38]** Eu vou falar sobre o modo interativo do Ubuntu e a instalação do CURL que a gente fez lá atrás. Mas isso, vamos ver no próximo vídeo.

---

← [Quiz 03](../m08-quiz-03/dp05-m08-a01-quiz-03.md) · [Primeira imagem com Dockerfile](../m09-avancando-em-imagens-docker-com/dp05-m09-a02-primeira-imagem-com-dockerfile.md) →
