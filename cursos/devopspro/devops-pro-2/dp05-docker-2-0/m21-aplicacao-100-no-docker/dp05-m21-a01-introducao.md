---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Aplicação 100% no Docker"
aula: 1
titulo: "Introdução"
duracao: "03:19"
status: transcrita
conteudo_id: 545
video_id: "3ad8952c-f322-4699-bc1d-27b76bb02af1"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Aplicação 100% no Docker](dp05-m21-aplicacao-100-no-docker.md)

← [Quiz 09](../m20-quiz-09/dp05-m20-a01-quiz-09.md) · [Criação da Imagem e Envio para o Docker Hub](../m21-aplicacao-100-no-docker/dp05-m21-a02-criacao-da-imagem-e-envio-para-o-docker-hub.md) →

## Conteúdo

Repositório do Kube-News
 https://github.com/KubeDev/kube-news

## Transcrição

**[00:00]** Show de bola! Então agora você sabe como trabalhar com os principais recursos do Docker. Sabe criar uma imagem de uma aplicação, sabe executar containers para rodar um banco de dados persistindo as informações utilizando volume, sabe conectar containers utilizando o Docker Network. Agora vamos botar todo esse conhecimento em prática, colocando no ar uma aplicação 100% em containers doc. Eu vou utilizar aqui como exemplo a aplicação Kubnews que a gente já estava utilizando aqui em desenvolvimento local utilizando só o banco de dados rodando em container. Nossa aplicação escrita em Node.js que simula ali um micro blog onde nós conseguimos ali inserir notícias e persistir no post-grid, certo?

**[00:48]** Mas agora a gente vai rodar essa aplicação 100% em containers. E como é que a gente vai fazer isso? Eu vou botar aqui no diagrama eu vou ter aqui a nossa máquina host a nossa máquina local, aí no caso, seu notebook seu desktop, o servidor que você esteja utilizando na nuvem. Eu, no caso, estou rodando no meu desktop. Então, a gente vai ter aqui a nossa máquina. Eu vou criar aqui um banco de dados PostgreSQL, que vai ser onde eu vou persistir as informações em containers. Vou colocar aqui tudo rodando em containers doc. Esse cara, ele vai ter o quê? Ele vai ter aqui um volume. Eu vou persistir as informações fora do banco de dados.

**[01:37]** Aqui eu vou ter um diretório que vai ser aqui onde eu vou mapear as informações do banco de dados. Vou colocar até aqui diferente. Vou botar aqui um verdinho para ficar legal e tal. Então, esse cara aqui vai ter um volume, que eu vou persistir as informações para não perder. E eu vou ter também aqui, deixa eu arrumar aqui melhor, eu vou ter aqui também um outro container que vai ser a minha interface web, onde eu vou ter a minha aplicação realmente, onde eu vou imputar e visualizar as informações. E esse cara vai estar conectado ao banco de dados PostGui, que vai estar rodando em container, utilizando aqui uma network. Nós vamos criar uma network do tipo bridge, uma network nós vamos criar uma network do tipo bridge porque nós vamos colocar esse cara na mesma rede os dois na mesma rede resolvendo ali o nome desses dois containers para poder funcionar aí a nossa aplicação 100% rodando em containers. Mas é claro, a gente vai fazer também o processo de criação da imagem, da aplicação, tudo isso aqui do absoluto zero.

**[02:50]** Eu vou utilizar aqui o repositório do projeto, que está lá no Kubedev, Kubenews. Você vai fazer um fork aí do projeto, caso você ainda não tenha feito. O link do projeto vai estar aí embaixo. Faz um fork e a gente vai fazer agora todo o passo a passo da criação da imagem, publicação no DotQ Hub, criação da rede Bridge, criação do container com Postgre e depois da aplicação web. Certo? Então, vamos lá.

---

← [Quiz 09](../m20-quiz-09/dp05-m20-a01-quiz-09.md) · [Criação da Imagem e Envio para o Docker Hub](../m21-aplicacao-100-no-docker/dp05-m21-a02-criacao-da-imagem-e-envio-para-o-docker-hub.md) →
