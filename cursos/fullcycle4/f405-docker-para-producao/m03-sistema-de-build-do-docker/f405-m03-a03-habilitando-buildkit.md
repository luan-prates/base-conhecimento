---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 3
titulo: "Habilitando Buildkit"
duracao: "04:26"
status: transcrita
conteudo_id: 16301
video_id: "119d00db-14e8-4aea-a2b2-6a560d28ee50"
temas: []
---

# Habilitando Buildkit

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a02-buildkit.md) · [O que são Builders](../m03-sistema-de-build-do-docker/f405-m03-a04-o-que-sao-builders.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos aprender a utilizar o Build Kit. Na verdade, dependendo da versão do Docker que você estiver utilizando, isso nem é necessário. Se você estiver utilizando a versão do Docker maior que 23, no meu caso aqui eu estou com 28, como o Docker Desktop... Na verdade essa versão aqui não é a versão dele em si, é só do server, a versão da ferramenta é outra versão. Se você estiver utilizando 23 ou maior, ele já é habilitado por padrão. Essa versão 23, se eu não me engano, ela é de 2023. Então, ainda tem muita gente utilizando, às vezes, versões mais antigas. Então, é interessante verificar isso. Se você atualiza, não precisa fazer nada. Agora, se você não tem essa versão e quer habilitar o build kit, nós podemos fazer primeiramente com variável de ambiente, eu posso fazer um export docker underscore build kit igual a 1.

**[01:06]** igual a 1. Você pode colocar esse comando aqui no seu arquivo do bash do terminal, ZShell, FISH, qualquer coisa, para não ter que fazer isso toda hora, porque senão você vai ter que ficar fazendo docker build com essa variável na frente. Então quando carrega o terminal isso já está devidamente habilitado. E a gente pode ver que nós temos aqui o build kit, justamente ao rodar um docker build apenas, ele vai apontar para o comando formal, utilizando o build x, que é o client que acessa lá o build kit daemon. que é usado ali pelo docker-demon, que nós podemos mudar as configurações dele, habilitar servidor TCP, enfim. É o arquivo barra etc, barra docker-demon.json.

**[02:00]** Eu vou fazer aqui um catch porque eu não tenho esse arquivo. Isso é importante de entender, porque como eu estou rodando o docker-desktop, então ele não cria esse arquivo, isso é importante de entender porque como eu estou rodando o docker desktop então ele não cria esse arquivo, primeiro mesmo que eu esteja aqui no windows com o wsl, ele não vai criar aqui e nem lá dentro da vm do docker desktop porque a docker muda algumas configurações para deixar com que essa configuração aqui fique lá na interface gráfica e a gente seja incentivado a fazer por lá. Mas esse aqui é um arquivo JSON, e aí nós poderíamos colocar exatamente esse código aqui. Se o arquivo não existir, você pode simplesmente fazer com vim e etc.

**[02:48]** Coloca ali features, coloca build kit igual a true, juntamente com outras coisas. Para o caso do docker desktop a título de curiosidade, ao vir aqui nos settings em docker engine, aqui nós temos o daemon.json. Aqui ele já está configurado aqui, tem a configuração de build e etc. Tem sentido colocar isso aqui aqui, porque já está habilitado, mas se você quer fazer qualquer mudança no daemon.json, seria exatamente aqui. Então é uma oportunidade às, para você poder fazer essa checagem na sua máquina, no seu servidor de produção, se você está utilizando o Docker, porque eu conheço muitas pessoas que, às vezes, não se tocam, que estão utilizando o Legacy Builder e podem começar a utilizar o Build Kit, tendo vários benefícios com isso, principalmente a performance do build.

**[03:48]** E aqui já vai um aviso, porque eu sei que muita gente acaba utilizando GitHub Actions. Cuidado com a Action que você está utilizando se você não está utilizando o Legacy Builder, porque tem uma Action lá chamada de BuildKit ou buildX, alguma coisa assim. Depois nós vamos ver isso na prática, mas verifique para ver se você não está utilizando o Legacy Builder e perdendo essa performance, porque uma coisa que a gente quer é justamente sempre utilizar as nossas... criar as nossas imagens com a melhor performance possível.

---

← [Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a02-buildkit.md) · [O que são Builders](../m03-sistema-de-build-do-docker/f405-m03-a04-o-que-sao-builders.md) →
