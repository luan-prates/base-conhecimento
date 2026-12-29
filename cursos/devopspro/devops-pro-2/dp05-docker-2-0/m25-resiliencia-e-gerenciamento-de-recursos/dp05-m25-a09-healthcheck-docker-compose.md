---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 9
titulo: "Healthcheck - Docker Compose"
duracao: "05:09"
status: transcrita
conteudo_id: 584
video_id: "8d490864-f0c2-4fd7-a241-05e772b9c5cf"
temas: []
---

# Healthcheck - Docker Compose

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Healthcheck - Linha de Comando](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a08-healthcheck-linha-de-comando.md) · [Healthcheck - Direto na Imagem](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a10-healthcheck-direto-na-imagem.md) →

## Transcrição

**[00:00]** Bom, então agora vamos ver como rodar aqui, ou melhor, como definir o health check utilizando o Docker Compose. Eu aqui no caso, eu já tirei aqui o container que eu tinha executando, e eu vou abrir aqui o VS Code e utilizar aqui o mesmo Compose que eu utilizei antes na aula de restart, no tópico de restart do container. restart, no tópico de restart do container. Então, aqui embaixo eu vou declarar o health check. Tão simples quanto isso. E se você verificar aqui, eu posso colocar aqui direto, se você estiver utilizando a extensão do Docker, ele faz um autocomplete aqui para você, para facilitar o processo. E aí ele dá os parâmetros que você tem que colocar.

**[00:47]** O teste vai ser o comando de verificação, o intervalo vai ser o intervalo de tempo entre a execução de um comando e outro, o timeout, o retry e o start period, certo? Que é o período ali de início do container, onde vai ter aquela tolerância inicial. É importante o seguinte, aqui também vai ser um health check para cada serviço, para cada container que você vai declarar aqui no compose. Então, vamos acertar esse carinha aqui. No caso aqui, como eu vou executar um comando, eu vou utilizar o cmd na frente para declarar aqui o uso de um comando, vou colocar aqui o comando curl e passando aqui os parâmetros, menos f e aqui em seguida, coloca aqui em seguida http://localhost 3000 barra health, 3000 barra health.

**[01:45]** Opa, health. Certo? Dessa forma aqui. O intervalo eu vou botar 30 segundos. Timeout, eu tinha colocado quanto? Não lembro. Vou botar aqui 5 segundos. O retry eu vou botar aqui 2. Eu tinha colocado 3, mas deixa 2 aqui. E o start period vai ser 30 que tá beleza não tem problema, ele vai iniciar antes mesmo então tá ok dou um clear aqui, docker compose up menos d opa, menos d executo aqui e aqui ó, ele vai criar pra mim, se eu vir aqui docker contain ls. Está aqui com health e starting. Deixa eu vir aqui agora com watch.

**[02:33]** Executar o docker container ls menos a. Certo? Dessa forma, ele vai estar aqui com health e starting. E vamos ver agora lá a aplicação, deixa eu maximizar aqui, deixa desse jeito aqui mesmo, fica até legal para verificar aqui, está em health, legal, e aqui eu vou quebrar a aplicação, quebrei, vamos atualizar, não está funcionando mais, em algum momento ele vai vir aqui e vai entrar em um real vamos esperar um pouquinho não vai ser 20 segundos né mais ou menos que eu coloquei aqui então ele vai ficar aqui no processo vai verificar vai dar que ele errou no primeiro retry depois ele vai tentar de novo até o momento que vai lá não, ainda não, tá aqui ainda com health, daqui a pouquinho ele vai entrar em unhealth vai meu filho, vai de dois em dois segundos ele vai atualizando aqui, vamos ver opa vai meu filho tá verificando aqui ainda já deu ruim aqui no caso caso cadê vamos ver a real certo ele já mostrou que não tá funcionando mas como eu disse eu não tô utilizando aqui é o doc suormi não tô utilizando orquestração, eu estou utilizando o Compose aqui puro, ele não vai tentar restartar, não vai tentar fazer nada ele vai simplesmente sinalizar que não está

**[04:15]** funcionando, aí eu teria que derrubar e criar esse cara novamente restartar ele novamente certo? Um outro ponto também, que é legal aqui, que você pode fazer, deixa eu comentar aqui, é fazer o seguinte. Você pode cancelar um health check. Digamos que você já criou ali o health check na imagem, mas você não quer utilizar aqui no Compose, você pode colocar aqui, Disable igual a True. Aí você cancela o uso do Help Check, você anula o Help Check que vem junto na imagem. A gente vai ver dessa forma aqui, essa declaração rodando exatamente no próximo vídeo que eu vou te mostrar como criar o Help Check na imagem direto.

---

← [Healthcheck - Linha de Comando](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a08-healthcheck-linha-de-comando.md) · [Healthcheck - Direto na Imagem](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a10-healthcheck-direto-na-imagem.md) →
