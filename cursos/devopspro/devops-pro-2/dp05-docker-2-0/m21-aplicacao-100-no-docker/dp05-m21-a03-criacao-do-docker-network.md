---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Aplicação 100% no Docker"
aula: 3
titulo: "Criação do Docker Network"
duracao: "02:41"
status: transcrita
conteudo_id: 547
video_id: "88ea9d50-ed87-4a50-9c60-4e338945e108"
temas: []
---

# Criação do Docker Network

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Aplicação 100% no Docker](dp05-m21-aplicacao-100-no-docker.md)

← [Criação da Imagem e Envio para o Docker Hub](../m21-aplicacao-100-no-docker/dp05-m21-a02-criacao-da-imagem-e-envio-para-o-docker-hub.md) · [Container do PostgreSQL](../m21-aplicacao-100-no-docker/dp05-m21-a04-container-do-postgresql.md) →

## Transcrição

**[00:00]** Bom, o processo aqui de envio da imagem já foi feito. Agora, vamos criar a nossa network, a rede que vai conectar esses containers. Se eu executar aqui docker network ls, eu vou ter aqui, ó. Eu tenho até aqui uma network test default que está aqui de bobeira. Depois eu removo, mas eu vou criar agora a minha network kubenewsnet vou botar esse nome aqui, então eu vou utilizar o comando docker network create no caso aqui vai ser kubi, underscore news, underscore net. Esse vai ser o nome.

**[00:46]** No caso, essa rede, ela vai ter o driver, vai ter o tipo bridge. Porque eu vou conectar meus containers com resolução de nomes, vai ter o DNS. Eu vou criar lá um adaptador de rede virtual na minha máquina. E eu vou criar os containers e conectar esses caras. Então, é exatamente esse que eu vou criar os containers e conectar esses caras então é exatamente esse que eu vou utilizar como eu disse não o driver bridge o tipo bridge ele é utilizado aí por 95 porcento das vezes você vai utilizar esse cara eu falei sobre isso lá em docnetwork então aqui não vai eu vou executar aqui e se eu listar, está lá, o kubenewsnet aqui criado. Se eu vir aqui, botar aqui docker network inspect, verificar, está aqui criado, 172.20.16 e se eu vir aqui na sua nível de curiosidade ip address eu tenho aqui ó o adaptador de rede cadê cadê cadê cadê tem aqui ó o meu adaptador de rede bem aqui ó que vai ser o meu a minha rede minha network no caso é a a kubinil de net vamos fazer o seguinte eu vou até ver aqui o doc network rs vou deletar aqui a teste de fogo do doc network rm queva esse carinha aqui, beleza. Já matei esse cara, certo?

**[02:27]** Então, agora que eu criei a minha rede, né? Deixa eu ver aqui no gráfico, ó. Eu criei a imagem da aplicação, criei aqui a rede, agora eu vou criar aqui os meus containers, começando pelo postgreSQL, certo?

---

← [Criação da Imagem e Envio para o Docker Hub](../m21-aplicacao-100-no-docker/dp05-m21-a02-criacao-da-imagem-e-envio-para-o-docker-hub.md) · [Container do PostgreSQL](../m21-aplicacao-100-no-docker/dp05-m21-a04-container-do-postgresql.md) →
