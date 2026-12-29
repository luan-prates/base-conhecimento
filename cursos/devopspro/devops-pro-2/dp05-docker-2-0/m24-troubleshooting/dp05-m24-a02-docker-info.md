---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Troubleshooting"
aula: 2
titulo: "Docker Info"
duracao: "03:03"
status: transcrita
conteudo_id: 569
video_id: "396638cc-d62c-4529-afda-f958415b77a3"
temas: []
---

# Docker Info

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Troubleshooting](dp05-m24-troubleshooting.md)

← [Introdução](../m24-troubleshooting/dp05-m24-a01-introducao.md) · [Docker events](../m24-troubleshooting/dp05-m24-a03-docker-events.md) →

## Transcrição

**[00:00]** O primeiro comando que eu quero te mostrar aqui é o docker info. Esse cara, ele vai me dar informações referentes ao docker engine, né, em relação ao docker e algumas informações também em relação ao meu sistema operacional. Então, por exemplo, aqui ó, ele já me mostra qual é a versão do docker que eu tô utilizando. Eu tô utilizando o docker community edition. Eu também tenho o docker enterprise edition, que é o que tem ali suporte de empresas do docker. É a versão paga do docker. Eu tenho aqui a versão 24.0.6, é que eu estou utilizando. Eu estou utilizando o docker build x para a construção de imagens docker. São os plugins que eu estou utilizando aqui do docker. Eu estou utilizando o docker build x para a construção de imagens doc, são os plugins que eu estou utilizando aqui do docker, estou utilizando também o docker compose versão 2.21, ele me mostra também informações em relação aqui, ao servidor e aos containers que eu estou rodando, no caso aqui, eu não tenho nenhum container criado, não tenho nenhuma imagem aqui agora no meu servidor porque o meu docker está zerado mas se eu vir aqui agora e executar o docker container run hello hello load aqui eu vou executar um container e aí ele vai baixar aqui a imagem e executar o container se eu vir aqui também, docker container run é menos d e executar o container se eu vir aqui também ó docker container run é menos de e rodar aqui o enginex mesma coisa ele vai executar aqui o container vai baixar a imagem aqui no caso um foi encerrado por hello world e aqui ele tá rodando em background você sabe como é que funciona aqui

**[01:41]** essa execução então se eu vir aqui agora e executar o docker info, ele já vai me mostrar informações diferentes. Aqui, eu tenho dois containers, eu tenho um em execução, eu tenho um parado, não tenho nenhum pausado, eu tenho duas imagens. Ele me mostra aqui o driver que eu estou utilizando de storage. No caso, eu estou utilizando o overlay 2, então essas informações são muito importantes para você verificar ali se a configuração do Docker está correta, para você investigar ali caso aconteça algum problema. Então é importante você investigar aqui informações do seu ambiente também. Aqui ele fala informações também do meu kernel, do meu sistema operacional, como eu estou utilizando o WSL2, eu estou utilizando o kernel Microsoft Standard da WSL2.

**[02:48]** O meu sistema operacional é o Ubuntu 22.4.2, a distribuição que eu estou utilizando aqui no WSL, sistema operacional, arquitetura, CPU, memória, aqui ele vai me dar o nome da máquina. Então, diversas informações do Docker e do sistema operacional eu posso capturar aqui. Então, você vai começar a investigar algum problema em relação ao Docker, o Docker Info vai te ajudar bastante.

---

← [Introdução](../m24-troubleshooting/dp05-m24-a01-introducao.md) · [Docker events](../m24-troubleshooting/dp05-m24-a03-docker-events.md) →
