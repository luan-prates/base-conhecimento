---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 6
titulo: "Docker Restart - Docker Compose"
duracao: "03:14"
status: transcrita
conteudo_id: 581
video_id: "cac2efc2-707a-4b91-8a03-3a8579641b79"
temas: []
---

# Docker Restart - Docker Compose

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Docker Restart - always](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a05-docker-restart-always.md) · [Healthcheck - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a07-healthcheck-introducao.md) →

## Transcrição

**[00:00]** Bom, você agora deve estar pensando assim, pô, legal Fabrício, você executou aí, criou o container, botou o restart, mas como é que eu faço isso no compose? No docker compose, lá no meu arquivo em emon, onde eu declaro lá todos os containers e crio com um comando só. Vamos fazer isso aqui. Eu vou abrir aqui o vs code e você vai ver que é molezinha, molezinha. você vai ver que é molezinha, molezinha. Vou criar aqui, ó, o arquivo compose, compose.yaml e vou fazer aqui toda aquela estrutura, services, botando aqui a imagem, botando aqui image, colocando aqui, no caso, kubedev. Não, pontuário não, barra, simulador, simionão.simulador do caos.

**[00:51]** Do caos? É isso mesmo. Do caos. Aqui, no caso, vou utilizar a V1. Aqui, no caso, vou botar o ports como 8080 aqui no caso 3000 quase que eu ia fazer errado aqui esqueci de colocar aqui o nome do service, já fui direto aqui no image e tal mas adiciono aqui vou colocar aqui embaixo a minha porta e se eu executar agora dessa forma, aqui, docker, no caso aqui eu deletei tudo já. Aqui, docker container ls, não tem mais nada aqui. Deixa eu ver aqui o ls, menos a, não tem nada.

**[01:38]** Eu vou executar aqui, docker compose up menos d. Aí vai rodar aqui pra mim deixa ele abrir aqui ele vai baixar aqui a imagem rodar aqui beleza, criou se eu vir aqui, tá lá já tô aqui com o meu container rodando vou rodar aqui encerrando a aplicação se eu vir aqui agora, a minha aplicação foi encerrada e para colocar o restart, eu simplesmente venho aqui e coloco aqui, restart, e aí eu coloco a política que eu quero, se eu quero o always, se eu quero o unless stopped ou se eu quero o unfailed. No caso aqui vou botar always, vou atualizar aqui, opa, vou atualizar aqui ó, ele vai recriar, agora se eu executar aqui ó, encerrar a aplicação com sucesso, olha lá, ele já encerrou, se eu executar de novo ele encerrara e aí ele encerra, por quê? porque agora ele vai restartar aqui sempre, olha lá, tem 5 segundos que eu criei aqui, que ele restartou o container, se eu rodar aqui de novo olha lá, 12 e por aí vai então, simples assim, só colocar aqui no compose é claro que tem que estar aqui em cada serviço que você declarar cada container vai ter a sua própria configuração mas coloca aqui dá um up e vai dar tudo certo

---

← [Docker Restart - always](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a05-docker-restart-always.md) · [Healthcheck - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a07-healthcheck-introducao.md) →
