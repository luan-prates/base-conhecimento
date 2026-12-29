---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 8
titulo: "Healthcheck - Linha de Comando"
duracao: "09:36"
status: transcrita
conteudo_id: 583
video_id: "823ca8b6-c7e8-45c1-ba80-ab89d2b7971e"
temas: []
---

# Healthcheck - Linha de Comando

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Healthcheck - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a07-healthcheck-introducao.md) · [Healthcheck - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a09-healthcheck-docker-compose.md) →

## Transcrição

**[00:00]** Bom, primeira forma aqui via linha de comando, eu vou fazer o seguinte. Primeiro, deixa eu verificar aqui, docker container is-a, beleza, não tem nada rodando. E para criar aqui via linha de comando, eu vou fazer aqui a criação normal de um container. docker container run, menos d, menos p. Vou colocar aqui a porta 8080, a porta 3.000 aqui que é a porta do container e em seguida eu vou adicionar os parâmetros do health check o primeiro é o comando que eu vou utilizar para verificar a saúde no caso como eu vou verificar pelo endpoint barra health eu vou verificar pelo endpoint, o barra health, eu vou fazer uma requisição HTTP.

**[00:46]** Então, para isso, eu vou utilizar o comando curl. Então, eu vou passar aqui o primeiro parâmetro, que é o health cmd. E aí, eu coloco o parâmetro, que vai ser curl, certo? Menos F, beleza? certo é menos f beleza e aqui eu vou colocar é http dois pontos barra barra local host porta 3000 barra health certo e aí você deve tá pensando por favor mas eu vou colocar localhost 3000. Eu não estou utilizando a porta 8080 na minha máquina local? Então, você está. Mas 8080 é a porta da sua máquina local.

**[01:32]** Você tem que lembrar que esse comando aqui, o cmd, que vai fazer a requisição no endpoint, ele vai rodar no container. Então, é localhost, vai estar dentro do container e utilizando a porta 3000. Então, você tem que ficar ligado, tem que ficar ligada em relação a isso, certo? E aí junto com o health cmd, você tem que passar outros parâmetros, como por exemplo, o health timeout. O que é o health timeout? O health timeout, ele vai dizer qual vai ser o tempo que essa requisição aqui que eu estou fazendo, esse comando aqui, ele tem para me devolver uma resposta antes de eu considerar um erro. Vai ser o timeout. No caso aqui, eu vou botar 5 segundos.

**[02:19]** Você pode botar 10 segundos, 1 segundo, mas não faz sentido botar algo que demore tanto. 10 segundos é um segundo mas não faz sentido botar algo tão que demora tanto 10 segundos é um tempo é muito grande então cara usa um meio termo e bota 5 segundos tá legal vai e junto com isso eu também vou colocar o health retries retries o que, ah, peraí, tem que botar um traço aqui, retries, né, o que que é o retries? O retries, ele vai fazer o seguinte, é, quantas vezes esse comando aqui, ele precisa retornar uma falha consecutivamente pra eu considerar um erro, porque muitas vezes pode acontecer de eu chamar ali o health e ele me dá um falso negativo.

**[03:06]** Ele me dá um erro no endpoint, mas a minha aplicação ainda está saudável. Posso querer colocar uma tolerância. Então, eu posso colocar o Health Retries, onde eu vou fazer um teste. Se ele retornar negativo, eu testo de novo e eu vou testando aqui até o número de retries, até o número de retentativas que eu vou tolerar. No caso aqui eu vou botar 3, mas você pode colocar 1, você pode colocar que tentou uma vez e não foi, já vai dar ruim. Então você coloca aqui o health retória e eu também vou colocar aqui mais dois parâmetros que é o o health o health é intervalo na que é o intervalo entre o intervalo intervalo mas é aqui o período da um intervalo entre uma execução de comando ou outra. Porque eu não vou ficar em loop executando o curl direto no meu container. Eu vou ter um intervalo entre a execução e outra. Então aqui no caso eu especifico no health interval. No caso aqui vai ser de 10 segundos.

**[04:20]** E por último aqui, mas não menos importante, eu vou colocar aqui o health start period. O que é esse cara? É o tempo que eu vou dar aqui de tolerância inicial para executar aqui o meu health check. É o tempo em que a partir do momento que eu inicio o comando, ele vai tolerar que a aplicação ou que o endpoint retorne erro. Por que isso? Porque muitas vezes quando eu executo o container, beleza, o container por si só, por definição, ele deve ter um start rápido mas cara tem um tempo entre o start do container para realmente a aplicação está funcionando está saudável então pode ser que se você coloca aqui um tempo muito pequeno por exemplo dois segundos cara nesse período de dois segundos a sua aplicação ainda não começou ainda não está iniciada então é interessante você colocar aqui um período que faz sentido para a sua aplicação. No caso aqui, eu vou botar 30 segundos. Então, assim que eu inicio o container, a minha aplicação tem 30 segundos para ficar aí saudável e executar corretamente antes de começar a dar erro e alertar isso para mim aqui no Docker.

**[05:42]** Certo? Então, defini isso aqui tudo vou colocar aqui é a minha imagem rubi devio barra é simulador do caos na v1 executo a deixa deixa eu ver aqui, no flag health cmd, ah, putz, está escrito aqui errado, né, faz certo que dá certo, está faltando um L ali, né, no meu health, opa, faz certo que dá certo, health cmd. Executo. Agora sim. Faz certo e dá certo. Se eu executar aqui agora, ó.

**[06:27]** Docker container ls. Olha lá, ó. Aqui, já muda, ó. Ele me mostra, ó. Up 7 segundos, né? 7 seconds. E ele me mostra aqui, ó. Health starting, tá? Inicializando, ó. E já me mostra, ó. Tá saudável na aplicação já está saudável o Fabrício mas tu não colocou aí 30 segundos de start period sim eu dei ali 30 segundos mas ele já começa a fazer o teste de saúde e aí o que que acontece se nos primeiros 30 segundos ele retornar erro que a aplicação não está saudável, não tem problema, porque está ali no período do Start Period. Mas se ele já retorna aqui o OK que está saudável, beleza, ele ignora o Start Period, ele já entende que a aplicação está saudável e manda ver.

**[07:17]** Ele continua ali testando. Então, se a aplicação levar 5 segundos para começar aqui, já retornando o OK, cai, ignora o Start Period, ele iniciou antes da hora e vamos começar aqui o jogo. Segue o By, sacou? Então, é assim que funciona. Então, agora eu vou até fazer o seguinte. Eu vou executar aqui o Watch e executar aqui docker container ls menos a. nem precisava do menos a, mas tudo bem vou colocar aqui, e agora eu vou fazer o seguinte novamente vou botar aqui do lado, vou colocar aqui e a gente vai ver esse carinha funcionando, beleza aqui está retornando ok, ele está verificando aqui a saúde da minha aplicação.

**[08:06]** Vou diminuir aqui um pouquinho. E agora vou quebrar a aplicação. Executo aqui. Beleza? Está fora. Ele vai agora verificar a saúde da aplicação. Ele verificou aqui. Provavelmente ele está verificando aqui a cada 10 segundos. Como eu tenho aqui 3 retries, ele vai levar aí por volta de uns 30 segundos para mostrar para mim que a aplicação não está saudável. Então é importante fazer esse equilíbrio entre o comando, o intervalo de tentativas e a quantidade de retries. Inclusive agora ele me mostrou aqui, ó. A aplicação está unhealthy. Ela não está saudável, certo?

**[08:52]** Então aqui eu já tenho um alerta de que a minha aplicação não está funcionando da maneira adequada. E aí você deve estar perguntando, pô Fabrício, beleza. Não está funcionando, né? Não está restartando, né? E aí? Então, como eu estou executando aqui com o Docker Engine, o Docker D, eu não estou aqui com o Docker Swarm, eu não estou com o orquestrador habilitado, ele simplesmente vai mostrar para mim, mas ele não vai restartar, ele não vai tentar recuperar nada disso Ele só vai me alertar Quando a gente trabalhar com o Swarm Com orquestração, aí o comportamento é diferente Mas para habilitar via linha de comando Você vai fazer dessa forma

---

← [Healthcheck - Introdução](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a07-healthcheck-introducao.md) · [Healthcheck - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a09-healthcheck-docker-compose.md) →
