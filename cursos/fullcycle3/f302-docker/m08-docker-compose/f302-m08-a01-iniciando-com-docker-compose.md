---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 1
titulo: "Iniciando com Docker-compose"
duracao: "07:45"
status: transcrita
conteudo_id: 6742
video_id: "a40fcefe-c795-44a0-8717-e06648e56b27"
temas: []
---

# Iniciando com Docker-compose

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Nginx como proxy reverso](../m07-otimizando-imagens/f302-m07-a02-nginx-como-proxy-reverso.md) · [Buildando images com Docker-compose](../m08-docker-compose/f302-m08-a02-buildando-images-com-docker-compose.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai chegar numa parte bem interessante aqui do nosso módulo de Docker, tá? E qual é essa parte? A gente vai começar a falar sobre Docker Compose. Eu não sei se você já tinha ouvido falar no Docker Compose antes, talvez sim, talvez não, mas o Docker Compose ele vem para nos empoderar, para facilitar a nossa vida para trabalhar com Docker. Eu não sei se você percebeu, mas todas as vezes que a gente tem trabalhado com Docker aqui, a gente tem que digitar diversos comandos. Eu espero que esses comandos para vocês já tenha sido internalizado, não esteja sendo, vamos dizer assim, comandos muito difíceis, mas obviamente que dá um certo tipo de trabalho pra gente trabalhar assim. E por conta disso a gente pode automatizar todo esse processo trabalhando com o famoso Docker Compose. E o que o Docker Compose é? O Docker Compose é uma ferramenta complementar ao Docker, que baseado num arquivo de manifesto, um arquivo YAML, ele consegue pegar todos os containers que você quer subir e ele sobe de uma vez para você de forma automática.

**[01:16]** Então com apenas um único comando você já tem o Docker com seus containers funcionando. Então facilita muito a vida e normalmente todos os projetos que você pegar um Docker por aí, provavelmente você vai ver um arquivinho do Docker Compose e como esse arquivo ele vai conseguir te ajudar. Então vamos começar aqui com o básico do Docker Compose e depois a gente vai chegando nos pontos um pouco mais avançados que vão te ajudar durante essa jornada. Então vamos lá. Bom, nós sabemos aqui que nós temos a nossa imagem laravel, nós sabemos também aqui que nós temos aqui a parte do indinex, deixa eu até deletar aqui esse nosso link simbólico, vou deletar essa pasta html aqui também, para não ficar nos pentelhando aqui.

**[02:06]** Então o que eu vou fazer aqui nesse nosso caso? Eu vou criar aqui na nossa raiz um arquivo chamado de docker-compose.yml. O que esse arquivo vai fazer? Ele vai determinar, ele vai especificar quais são os serviços que a gente quer subir utilizando o Docker Compose. Como assim Wesley? Eu acho que quando eu digitar aqui vai ficar mais fácil de você entender. Eu vou colocar assim, primeira coisa, a versão que a gente vai trabalhar, que é a versão 3. O momento que a gente está gravando é a versão 3. E agora eu vou definir quais são os serviços que eu quero subir. Cada serviço basicamente vai representar em um container que a gente vai trabalhar. Então por exemplo, vamos imaginar que eu quero colocar um serviço chamado laravel, e aqui no serviço laravel o que eu tenho que colocar? Eu posso passar algo chamado de image, e aqui eu vou passar minha famosa imagem laravel, dois pontos prod, por exemplo, legal?

**[03:09]** Outra coisa que eu posso colocar aqui também é um container name, que eu vou chamar de laravel também aqui, por exemplo. Uma outra coisa que eu posso colocar aqui também são as minhas networks, que eu faço parte, legal? E nesse caso aqui, tá? Eu vou colocar que eu participo da laranet, que a gente acabou de colocar, legal? Então perceba que tudo isso que a gente fez até agora, simplesmente veio para facilitar a nossa vida em relação a determinar quais são os pontos principais que a gente vai utilizar aqui com o docker compose, legal? E depois eu posso fazer a mesma coisa aqui com o indinex, tá? Lembrando que o nome do serviço é o nome que a gente quiser, tá? A gente escolhe o nome, não precisa ser indinex, poderia ser pedrinho, servidor web, o nome que você quiser. E aqui então eu vou colocar a imagem, tá? Onde eu vou colocar o Wesley Williams barra indinex, dois pontos prod, aqui também. Vou colocar aqui o meu container name como indinex, legal? Vou colocar aqui também a parte de networks, com uma network chamada laranet, para garantir que ambos estão na mesma rede, legal? No caso do indinex, a gente tem uma outra parada aqui, que é a parte de portas, tá?

**[04:37]** Quais são as portas que a gente quer liberar? E aqui eu vou colocar 8080, dois pontos 80. Basicamente, se você perceber, é exatamente tudo que a gente tem aprendido, tudo que a gente tem feito, tá? Manualmente lá no docker, legal? Tem mais alguma coisinha aqui em relação a isso por hora? Por enquanto não, tá? Vamos ver se a gente consegue botar esses caras para rodar. Vamos lá, eu vou primeiramente eu vou dar um docker rm aqui em todas as nossas, os nossos containers. E agora, como que eu subo utilizando o docker compose? A gente vai usar um comando muito simples, que é docker traço compose app. O app vai fazer eu subir todos os meus containers e o down vai fazer eu remover esses meus containers aqui pra gente, legal? Então, eu vou dar um app aqui, então vou dar um enter, e service laravel use undefinet, era laranet que a gente... Ah! Novamente galera, eu poderia estar editando o vídeo, mas eu não vou editar, tá? Eu vou colocar a rede que eu participo aqui. Então, eu vou colocar networks que estão disponíveis, tá? E eu vou colocar minha network chamado de laranet, e eu vou falar que essa minha laranet vai usar um driver, que é um

**[06:17]** tipo de bridge aqui pra gente, tá? Vamos ver, não sei se ele vai dar erro porque a rede já existe ou não, mas vamos testar. Vamos subir agora aqui, vou dar um docker compose app, e prontinho, ele está subindo agora aqui pra mim, legal? Então, se você olhar aqui, você vai perceber que a minha aplicação laravel está retornando essa mensagem aqui pra mim. Eu vou abrir aqui uma outra abinha, eu vou dar um docker ps aqui pra gente, e se você ver agora aqui, eu tô tanto com o nginx, quanto com o laravel rodando, e agora eu vou chegar aqui, vou dar um atualizar, e tá tudo funcionando normal. Então, se você perceber, eu acredito que é melhor no dia a dia a gente utilizar alguma coisa desse tipo, ao invés de ficar digitando tudo na mão. Acredito que você concorde aí comigo, né? Porque realmente é muito mais fácil, é muito mais tranquilo você trabalhar, legal? Mas mesmo trabalhando com o docker compose, a gente tem algumas, não digo pegadinha, mas alguns detalhes que eu queria passar aqui pra você. A gente vai ver no nosso próximo vídeo, beleza?

---

← [Nginx como proxy reverso](../m07-otimizando-imagens/f302-m07-a02-nginx-como-proxy-reverso.md) · [Buildando images com Docker-compose](../m08-docker-compose/f302-m08-a02-buildando-images-com-docker-compose.md) →
