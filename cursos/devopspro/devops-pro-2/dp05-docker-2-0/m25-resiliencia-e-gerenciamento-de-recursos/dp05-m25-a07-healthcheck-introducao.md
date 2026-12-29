---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 7
titulo: "Healthcheck - Introdução"
duracao: "05:16"
status: transcrita
conteudo_id: 582
video_id: "59637b89-b201-4de8-bbcd-d140af3c2e96"
temas: []
---

# Healthcheck - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Docker Restart - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a06-docker-restart-docker-compose.md) · [Healthcheck - Linha de Comando](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a08-healthcheck-linha-de-comando.md) →

## Transcrição

**[00:00]** Bom, agora a gente vai falar sobre um outro recurso aqui do Docker que está relacionado à resiliência da aplicação, verificação da saúde da aplicação, que é o Health Check. O que acontece? Vou voltar aqui para a nossa aplicação. Eu tenho aqui o simulador do caos rodando no Docker Compose, utilizando aqui o Restart Always, beleza beleza tudo funcionando bonitinho mas que que acontece aqui tá eu nosso container ele tá rodando aqui da forma que deveria vir aqui ó docker container RS tá lá ó aplicação rodando de boa se eu rodar aqui a aplicação ela tá rodando tá funcionando claro que se eu encerrar aqui vai restartar se eu encerrar aqui com erro também vai restartar mas pode acontecer o seguinte a aplicação ela não é encerrada não acontece um erro específico que faça a aplicação ser encerrada mas ela não tá saudável ela não tá funcionando como deveria.

**[01:06]** E eu vou simular isso aqui agora. Eu tenho aqui, ó, quebrar a aplicação. Eu vou quebrar aqui a aplicação, ó, a aplicação agora está fora. Se eu der um refresh aqui, ó, ela começa a me retornar um status 500 e, putz, não está funcionando aqui. Mas o que acontece? Cara, a aplicação está rodando, ela não foi encerrada, então pro Docker tá tudo certo, mas na verdade a aplicação não tá funcionando. E aí o Health Check, ele entra justamente pra ajudar nisso, ele é um elemento de verificação onde você ensina o Docker a verificar a saúde da aplicação, verificar se a aplicação está rodando corretamente. E o que pode ser esse health check no Docker?

**[01:51]** Qualquer execução de comando. Então, você pode pingar numa porta TCP, você pode executar uma instrução específica, verificar se tem um arquivo texto, tem algum diretório, enfim. Ou, como acontece em aplicações web normalmente no mercado, uma instrução específica verificar se tem um arquivo texto em algum diretório enfim ou como acontece em aplicações web normalmente no mercado a gente tem um endpoint normalmente na aplicação que na maioria dos casos na deixa até duplicar aqui é o barra health na onde a gente verifica e a saúde onde retorna aqui nesse endpoint um status 200 ou 400 e brau e ou 500 caso a aplicação esteja saudável ou não. Claro que 200 é quando está saudável, 400 ou 500 é quando não está. E normalmente nessa verificação de saúde nesse endpoint ou no comando que você vai executar, o retorno tem que ser esse status de saúde.

**[02:47]** E aí você pode colocar alguns processos, como verificar dependências de microserviços, verificar conexão no banco, coisas que fazem sentido para garantir que a aplicação está funcionando corretamente. Então, aqui no nosso caso, como é uma aplicação web deixa até subir ela aqui novamente na aplicação aqui tá subindo de novo né aqui no caso como é uma aplicação web web não voltou não vamos ver aqui tá rodando a gente vamos lá ué que que houve aqui minha filha? o que que você não tá rodando? opa, deixa eu detonar aqui, docker ah, porque eu não tenho health check, né, docker compose é destroy, ou melhor down, né down deixa ele subir aqui deixa ele detonar aqui vamos lá deixa ele subir aqui, deixa ele detonar aqui, vamos lá, está aqui, mas voltou, beleza.

**[03:56]** Então, aqui no nosso caso, eu tenho um endpoint aqui, barra health, que no caso vai retornar aqui 200, aqui no caso eu não vou verificar nenhuma dependência, não vou verificar banco, nada disso, porque é uma aplicação simples, e sempre que eu simular a quebra da aplicação, aqui vai começar a dar erro 500 e como eu fiz aqui, fui garoto, executei aqui o up e ele já estava rodando, porque a aplicação não tinha sido comprometida, porque eu não tenho aqui o health check, então pra voltar a funcionar, eu tenho que dar um down aqui e depois eu tenho que executar o up, para ele recriar aqui o meu container. Mas, eu vou agora implementar o health check. E eu tenho três formas diferentes de implementar o health check no Docker. Eu posso colocar direto aqui no compose, eu posso colocar via linha de comando, se eu estiver criando ali o container em linha de comando, ou eu posso também declarar direto no Dockerfile, colocar no Dockerfile qual é o health check.

**[04:58]** E aí, cara, não importa se você está executando com linha de comando ou com o Docker compose, esse cara sempre vai aparecer porque ele está atrelado direto à imagem. Então eu vou mostrar para você agora como utilizar o Health Check no Docker utilizando essas três abordagens.

---

← [Docker Restart - Docker Compose](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a06-docker-restart-docker-compose.md) · [Healthcheck - Linha de Comando](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a08-healthcheck-linha-de-comando.md) →
