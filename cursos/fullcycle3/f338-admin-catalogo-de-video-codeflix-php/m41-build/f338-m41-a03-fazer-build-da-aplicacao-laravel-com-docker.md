---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Build"
aula: 3
titulo: "Fazer build da aplicação laravel com docker"
duracao: "05:10"
status: transcrita
conteudo_id: 10462
video_id: "4e70de90-36b0-4deb-ba56-d468c8832509"
temas: []
---

# Fazer build da aplicação laravel com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Build](f338-m41-build.md)

← [Criar setup docker para produção com supervisor e swoole](../m41-build/f338-m41-a02-criar-setup-docker-para-producao-com-supervisor-e.md) · [Criar conta na dockerhub e criar access token](../m41-build/f338-m41-a04-criar-conta-na-dockerhub-e-criar-access-token.md) →

## Transcrição

**[00:00]** Então agora o que a gente vai fazer? Nós vamos criar a imagem da nossa aplicação e vamos testar para ver se ela realmente vai funcionar. Assim eu espero que ela funcione. Então eu não posso criar esse build diretamente aqui no nosso VSCode, por quê? Porque aqui eu estou trabalhando com Remote Container, então se eu abro o terminal ele já abre dentro do container logo lá não tem um docker instalado, não faz sentido ter. Então eu vou abrir aqui o meu próprio terminal, já dentro do meu WSR, deixa eu aumentar aqui o zoom, vou acessar o nosso projeto, identifico o cycle, identifico o cycle, identifico o cd, microservice, admin, catálogo, admin, vídeos, claro, perfeito. Então estou aqui dentro, só para conferir, create branch, tem bastante branches aqui, ok, vou na nossa branch deployment.

**[00:57]** Então o que eu vou fazer agora no nosso branch, nesse nosso projeto? Vamos fazer o nosso build. Então vou dar um docker build, build, "-t", vou chamar essa imagem de, por exemplo, teste octânico, porque no caso aqui a gente só quer simplesmente testar, verificar como vai funcionar o nosso processo. Então, teste octânico, e aí falta expressar o nosso docker file, ponto. Ele vai criar esse build aqui, vai baixar as imagens que eu ainda não tenho, no caso aqui eu usarei meu docker para ter o mínimo de imagens possível, inclusive eu recomendo que você faça isso, porque se você olhar lá a quantidade de imagens acumulando no teu projeto, isso vai deixar na máquina bem pesada. Esses dias para trás eu tive até problema com o meu WSR, porque como eu utilizei o meu docker no meu HD, acabou no fim que eu tive problemas. Esse processo aqui realmente é demorado, eu vou pausar aqui agora, e assim que concluir eu volto para a gente validar essa imagem que a gente acabou de criar, se ela está ok, se ela realmente está funcionando. Pronto, depois de um bom tempo eu criei a nossa imagem aqui, e agora, se eu rodar aqui o comando docker images para ver as imagens, eu tenho essa imagem que acabou de criar. Vamos lá, docker, me ajuda aí, bem lento, todo esse processo pesado também.

**[02:23]** Está aí, listou a nossa imagem, está aqui o nosso teste Octane, é uma imagem relativamente pesada, mas depois que fizer um build otimizado isso aqui está ok. Então, teste Octane, agora vamos rodar essa imagem. Então, docker run, vamos expor aqui a porta 880, vou passar uma porta diferente, vou botar na porta 9000, que é a porta que o Octane está expondo lá, e a nossa imagem teste Octane. Vamos ver, o docker vai me ajudar aqui, eles vão guardar. Rodando aqui, veja que está acontecendo os eventos, queixando as coisas, assim como tem que ser, para criar algo bem otimizado.

**[03:13]** Aqui simplesmente alguns alerts, com relação a isso, mas veja que já expus aqui, e teoricamente está ok. Agora, como a gente faz para verificar? Eu posso testar agora o meu container, dessa imagem aqui, só para me ver, porque aí eu consigo ver se o Octane está rodando, para ver se está rodando realmente um Octane Start com o nosso Supervisor. Vamos acessar aqui só para ver agora, docker run 8080, se não me engano faz o que eu coloquei, 8080, demora um tempinho mesmo, às vezes acessa aqui agora, pode não funcionar, olha só que já está funcionando, nossa aplicação já está ok, então acessa agora aqui barra API, ela já responde, e está funcionando, porém agora essa aplicação funciona em memória, legal que dos logs, que conforme a gente está acessando, veja que a primeira vez demorou alguns milissegundos, porém agora foi menos ainda, e cada vez que eu acesso aqui, como é em memória, então veja, você saque várias vezes, não tem nem graça para a gente conseguir ver, você pode mandar um teste benchmark, utilizar o Vedita, um WRK, enfim, veja aqui, o time, ele é extremamente baixo, o tempo de resposta é muito baixo, e a quantidade de memória utilizada é menor ainda, porque ele vai questionando os dados, enfim, tem muita inteligência por trás agora, e o que a gente fez basicamente, simplesmente, virou um setup, onde a gente tem a nossa aplicação rodando com o Octane, que agora a gente tem um desempenho, uma performance realmente inimaginável, agora realmente a nossa aplicação, ela realmente aguenta a porrada mesmo, e isso que a gente precisa para fazer o build final, então agora a gente vai criar o nosso processo de CD, não exatamente de CD, porque o CD seria realmente entregar no servidor e ver ele rodando,

**[04:56]** então o caso é que a gente vai simplesmente agora fazer esse build no GitHub, e hospedar essa imagem que a gente vai criar agora, que essa a gente fez manualmente só para testar, a gente vai hospedar essa imagem diretamente no Docker Hub, então é isso que a gente vai fazer a partir das próximas aulas.

---

← [Criar setup docker para produção com supervisor e swoole](../m41-build/f338-m41-a02-criar-setup-docker-para-producao-com-supervisor-e.md) · [Criar conta na dockerhub e criar access token](../m41-build/f338-m41-a04-criar-conta-na-dockerhub-e-criar-access-token.md) →
