---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 4
titulo: "Configurando app node com docker-compose"
duracao: "05:50"
status: transcrita
conteudo_id: 6745
video_id: "9ce446a1-f68c-4d8c-9b64-a88ab6015672"
temas: []
---

# Configurando app node com docker-compose

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a03-criando-banco-de-dados-mysql.md) · [Errata - Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a05-errata-criando-banco-de-dados-mysql.md) →

## Transcrição

**[00:00]** Bom, galera, agora que a gente tem o nosso MySQL no ar, o que nós vamos fazer? A gente vai fazer uma parada muito louca. Nós vamos subir essa nossa aplicação Node, aqui que a gente está trabalhando, toda bonitona, e eu tenho o Node 15 aqui, né? Então o que eu vou fazer aqui nesse nosso caso? Nós vamos fazer o seguinte. Eu vou tirar esse cara aqui por enquanto, e eu vou configurar o nosso Node aqui pra gente. Então eu vou colocar aqui o chamado nosso Node de app, legal?

**[00:46]** E aqui eu vou colocar o nosso build, eu vou colocar o context aqui na nossa pasta Node, e eu vou colocar a imagem, ah, somente o build está bom, não preciso falar o dockerfile, porque ele vai pegar o dockerfile por padrão aqui pra gente, e o que mais que nós precisamos, a gente precisa passar aqui Network, e eu vou colocar Node Network aqui pra gente. Outra coisa que a gente precisa trabalhar são com os volumes, então eu vou colocar os volumes aqui, que basicamente ele vai na pasta Node, e ele vai configurar lá no nosso barra user source app, né?

**[01:39]** Então basicamente aqui que ele vai trabalhar, depois os volumes, eu também vou configurar o TTY igual a true, vou colocar também o container name, container name eu vou chamar ele de app, o nome do meu container, e ok, vamos ver se a gente consegue subir esse camarada agora, somente pra ver o que que acontece. Então vamos lá, eu vou dar um docker com post app menos D, e tem coisa errada, toda hora ele repreende errado essa parada galera, vamos lá, eita lá, vamos lá, ele tá subindo o nosso app, eu vou dar um docker ps, tá de pé, mas eu não sei se você percebeu que ele deu uma mensagem aqui falando que seria interessante a gente rodar o menos menos build nesse cara, deixa eu rodar aqui somente pra garantir, menos menos build, somente pra garantir que não vai ter nada de errado aqui na nossa app.

**[02:54]** Maravilha assim então, docker ps, e eu tô com o meu Node.js aqui funcionando. Agora a grande sacada aqui pra gente em relação ao nosso Node.js é que nós queremos no final das contas subir a nossa aplicação, então o que que eu vou fazer, eu quero entrar nesse meu container chamado app, então vou dar um docker exec-it app bash, e estou aqui na minha pastinha aqui do meu Node.js, legal? E uma outra coisa que a gente não fez e eu esqueci, vamos voltar, sabia que eu tava esquecendo de alguma coisa, é a parte de port, na parte de port eu tenho que falar que na porta 3000 do meu computador vai apontar pra porta 3000 do meu container, então vamos sair do meu container e eu vou dar um docker compose app-d novamente pra ele ajustar esse detalhezinho aqui pra gente, deixa ele recriar, na realidade eu nem precisava esperar ele recriar né, porque eu não mudei nada no container.

**[04:20]** Agora vamos dar um docker exec, entrar nesse camarada aqui, legal? E agora eu vou dar um node index.js, ele subiu, eu vou entrar aqui, vou dar um local host na porta 3000, beleza, funcionou aqui o full cycle, mas agora o que eu quero é um pouco mais ousado, eu quero trabalhar nessa minha aplicação Node pra eu conseguir inserir um dado no meu banco de dados MySQL, legal? Então pra isso, o que que eu preciso fazer, eu preciso mudar esse meu programa e tudo mais aqui pra gente, então vamos lá, como é que a gente faz? Lembrando que o nosso volume tá compartilhado, então tudo que eu mudar aqui eu consigo tá sendo mudado no meu container.

**[05:11]** Então perceba galera, eu tô trabalhando com Node dentro do container, mas sem precisar ter o Node instalado na minha máquina, então isso aí que é um ponto importante pra você se ligar, legal? Então eu vou fazer o seguinte meu povo, só pro meu vídeo não ficar muito grande, porque eu vou ter que codificar um pouco, eu vou parar esse vídeo aqui e a gente continua no próximo, o importante agora é que a gente conseguiu já setar o Node.js rodando aqui no nosso Docker composto, beleza? Até o nosso próximo vídeo então.

---

← [Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a03-criando-banco-de-dados-mysql.md) · [Errata - Criando banco de dados MySQL](../m08-docker-compose/f302-m08-a05-errata-criando-banco-de-dados-mysql.md) →
