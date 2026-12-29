---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Como reaproveitar Workflows na Prática"
aula: 1
titulo: "Introdução"
duracao: "03:23"
status: transcrita
conteudo_id: 931
video_id: "81627852-fc09-4695-934d-4285e1502372"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Como reaproveitar Workflows na Prática](dp07-m10-como-reaproveitar-workflows-na-pratica.md)

← [Como usar o repository_dispatch](../m09-reaproveitamento-de-workflows/dp07-m09-a06-como-usar-o-repository-dispatch.md) · [Refatorando o Workflow](../m10-como-reaproveitar-workflows-na-pratica/dp07-m10-a02-refatorando-o-workflow.md) →

## Conteúdo

Repositório Base:

https://github.com/KubeDev/primeira-pipeline-cicd

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda ao capítulo de mão na massa aqui agora do nosso curso de Git e GitHub Actions. Onde a gente vai pegar aqui a primeira pipeline que a gente fez lá atrás, onde nós montamos ali o fluxo de CI e CD no mesmo workflow, criando lá a imagem da aplicação e depois fazendo o deploy no Kubernetes, só que agora a gente vai dar uma refatorada aqui e vamos fazer com que o processo de CD seja reaproveitável, porque a gente vai evoluir depois esse cara para trabalhar com diversos ambientes e vai fazer muito sentido a gente criar esse reaproveitamento. Então agora a gente vai botar na prática aqui o nosso conhecimento até agora que tivemos aqui para refatorar a nossa pipeline.

**[00:48]** Lembrando, é sempre importante você rever as suas pipelines, assim como você rever o seu código quando você vai adquirindo mais conhecimento, é importante você fazer isso nas pipelines, nos manifestos de Kubernetes, nos projetos Terraform e por aí vai. Então, agora a gente vai evoluir aqui o projeto. E como base, a gente vai usar aqui o projeto que a gente utilizou nos primeiros capítulos aqui do nosso curso, que é a primeira pipeline CICD, onde eu tenho um projeto aqui escrito em Go, com o manifesto Kubernetes, e aqui o nosso workflow. Esse projeto, ele está no GitHub do projeto aqui, Kubedev, do perfil Kubedev. Eu vou colocar aqui embaixo o link para você pegar.

**[01:38]** E é importante ou você utilizar o que você já tinha nos primeiros capítulos, ou fazer um fork aqui desse projeto, que é o que eu vou fazer aqui agora. Vou pegar aqui, ó, primeira pipeline CISD, vou fazer aqui um fork e agora eu vou ter ele aqui na minha conta bonitinho. Então, vou abrir aqui o editor, a gente vê aqui a estrutura, vamos rever aqui como é que ele está estruturado, e como eu disse, o nosso projeto em Go que a gente viu no início, com simples aplicação exemplo aqui, um Hello World bem simples, com um manifesto aqui do Kubernetes, onde eu vou fazer aqui o deploy da aplicação, e eu tenho aqui a minha pipeline onde eu tenho o processo de CI sendo feito aqui no primeiro job, fazendo aqui a criação da imagem, e eu tenho o processo de CD sendo feito aqui também.

**[02:36]** Agora, o objetivo é pegar esse processo de CD e colocar separado em um outro workflow de forma reaproveitável. colocar separado em um outro workflow de forma reaproveitável. Aqui no caso, eu vou colocar no mesmo repositório, porque eu não quero criar aqui um outro repositório e tal, porque a gente depois vai voltar de novo nesse projeto para poder fazer algumas alterações. Então, eu não quero mudar muito aqui não, para colocar outro repositório e tudo mais. Mas, é legal você fazer isso aí também para você se desafiar, evoluir ainda mais o projeto. Beleza? Então, aqui o objetivo vai ser separar a pipeline de CD desse workflow principal, para a gente depois conseguir fazer deploy em diversos ambientes.

**[03:22]** Então, bora lá!

---

← [Como usar o repository_dispatch](../m09-reaproveitamento-de-workflows/dp07-m09-a06-como-usar-o-repository-dispatch.md) · [Refatorando o Workflow](../m10-como-reaproveitar-workflows-na-pratica/dp07-m10-a02-refatorando-o-workflow.md) →
