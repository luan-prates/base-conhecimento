---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker Images"
aula: 4
titulo: "Formas de criar uma Imagem Docker"
duracao: "01:11"
status: transcrita
conteudo_id: 477
video_id: "2ba0281c-2b75-4f7a-a445-509da30f8482"
temas: []
---

# Formas de criar uma Imagem Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker Images](dp05-m07-primeiros-passos-com-docker-images.md)

← [Copy-on-Write](../m07-primeiros-passos-com-docker-images/dp05-m07-a03-copy-on-write.md) · [Como funciona o Docker Commit](../m07-primeiros-passos-com-docker-images/dp05-m07-a05-como-funciona-o-docker-commit.md) →

## Transcrição

**[00:00]** Show de bola, então você até agora já entendeu o que é imagens de container, imagem doc, porque ele é a base para se criar containers, já entendeu o conceito das camadas de file system, overlay file system que é utilizado para construir as imagens, viu comigo aqui na prática fazendo o uso do overlay file system, aqui na prática fazendo o uso do overlay file system mas você deve estar se perguntando agora como é que eu faço para criar as minhas imagens de container então vamos agora começar a fazer esse processo e criar imagem de container da aplicação que a gente está utilizando existem duas formas de fazer a criação de imagens de containers e imagens docker eu posso utilizar o docker commit e o docker file eu já vou adiantar aqui pra você que o docker commit não é a melhor forma de criar imagens de containers mas eu vou mostrar aqui pra você pra você entender porque que não é a melhor forma como ele funciona para depois a gente ir para o Dockerfile.

**[01:05]** Então agora a gente vai se dedicar a criar a imagem utilizando o Docker commit e depois o Dockerfile.

---

← [Copy-on-Write](../m07-primeiros-passos-com-docker-images/dp05-m07-a03-copy-on-write.md) · [Como funciona o Docker Commit](../m07-primeiros-passos-com-docker-images/dp05-m07-a05-como-funciona-o-docker-commit.md) →
