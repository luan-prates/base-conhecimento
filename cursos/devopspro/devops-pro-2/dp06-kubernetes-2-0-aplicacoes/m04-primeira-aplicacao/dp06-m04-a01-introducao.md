---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Primeira aplicação"
aula: 1
titulo: "Introdução"
duracao: "03:47"
status: transcrita
conteudo_id: 656
video_id: "89d4dc39-da93-448c-af6a-47ce1b68f100"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Primeira aplicação](dp06-m04-primeira-aplicacao.md)

← [Comandos importantes](../m03-primeiros-passos/dp06-m03-a18-comandos-importantes.md) · [Imagem Docker](../m04-primeira-aplicacao/dp06-m04-a02-imagem-docker.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Nesse capítulo nós vamos agora botar um pouco mais em prática os nossos conhecimentos aqui de deploy no Kubernetes. O objetivo vai ser fazer o deploy de uma aplicação no Cluster Kubernetes. Uma aplicação simples, por enquanto, mas que já vai ajudar a gente a exercitar mais o conhecimento de Kubernetes. Nós vamos utilizar aqui a aplicação conversão temperatura se você já assistiu às aulas de docker ou me acompanha no youtube já deve ter visto essa aplicação é uma aplicação escrita em node.js que converte fahrenheit para celcius e celcius para fahrenheit o link do projeto original vai estar aí embaixo na plataforma agora é muito importante que você não utilize aqui o projeto original vai estar aí embaixo na plataforma agora é muito importante que você não utilize aqui o projeto original é importante que você faça um forte aqui do projeto na ou seja faça uma cópia desse projeto para sua conta no caso aqui eu já tenho né eu já tenho esse foco e criado mas é importante que você faça eu Talvez eu tenha sido aqui muito rápido.

**[01:06]** Deixa eu voltar aqui para fazer o fork. É só vir aqui. Fork e criar aqui colocando a sua conta pessoal. No caso aqui eu vou voltar. Porque eu já tenho e eu vou utilizar aqui o projeto original. Mas é importante que você faça aí esse fork. Então no caso eu vou pegar aqui o link. E eu vou fazer o seguinte. Eu vou entrar aqui no meu diretório aula. No caso eu vou pegar aqui o link e eu vou fazer o seguinte eu vou entrar aqui no meu diretório aula no caso já estou no meu diretório está vazio eu vou executar aqui o git clone para pegar aqui o projeto não deixa eu colocar aqui beleza agora eu vou entrar aqui no meu diretório certo e vou abrir aqui o projeto só para gente dar uma olhada dá uma olhada aqui no que que a gente tem na seu vir aqui na e abrir você vai ver que cara o projeto ele como eu disse é um projeto escrito em Node JS não tem nada que eu não tenho Dockerfile, eu não tenho aqui nenhum elemento de deploy com containers.

**[02:06]** A gente vai fazer aqui do absoluto zero. Então, as etapas aqui para fazer esse deploy vão ser criar o Dockerfile aqui para essa aplicação, subir lá para o nosso Docker Regist, para o nosso Docker Hub. E depois fazer aqui a criação do manifesto do kubernetes para ver essa aplicação rodando no caso eu aqui também não tenho o cluster kubernetes criado eu vou criar ele aqui do zero com o k3d e aí para isso eu vou utilizar né o k3d cluster create vou botar aqui o nome de meu cluster vou definir aqui a quantidade de servers no caso vou botar três aqui a quantidade de clientes que eu também vou colocar três e é importante também fazer o port bind lá com a porta do meu container de um dos meus containers aqui para a gente poder acessar a aplicação eu vou fazer igual fiz no capítulo anterior utilizar a porta 30 mil da minha máquina e do container então vamos lá aqui no caso vou botar 30 mil 30 mil e a gente vai vincular isso no load balance certo então opai que eu fiz aqui é a botei cliente no caso é e gente tô tô tô maluco viajei aqui opa e gente agora sim então agora vai fazer aqui o processo de criação do nosso cluster kubernetes e vai fazer aqui todo o passo a passo e quando terminar a gente vai começar aqui a criar o depoio da nossa aplicação

---

← [Comandos importantes](../m03-primeiros-passos/dp06-m03-a18-comandos-importantes.md) · [Imagem Docker](../m04-primeira-aplicacao/dp06-m04-a02-imagem-docker.md) →
