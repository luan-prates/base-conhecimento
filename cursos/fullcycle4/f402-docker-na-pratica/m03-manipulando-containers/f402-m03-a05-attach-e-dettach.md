---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Manipulando containers"
aula: 5
titulo: "Attach e dettach"
duracao: "06:44"
status: transcrita
conteudo_id: 14600
video_id: "90142ae0-06be-48a9-a2a9-a60e90f94563"
temas: []
---

# Attach e dettach

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Manipulando containers](f402-m03-manipulando-containers.md)

← [Parando, Iniciando e removendo containers de forma forcada](../m03-manipulando-containers/f402-m03-a04-parando-iniciando-e-removendo-containers-de-forma.md) · [Executando comandos e removendo containers automaticamente](../m03-manipulando-containers/f402-m03-a06-executando-comandos-e-removendo-containers.md) →

## Transcrição revisada pela plataforma

No vídeo anterior aprendemos os nossos primeiros comandos. Agora, quero apresentar algumas novas opções relacionadas a esses mesmos comandos. Um ponto importante: quando executamos o comando docker run nginx, o processo foi mantido em execução. Se observarmos, ao executar o comando docker ps, o container está rodando.

No entanto, note que o terminal ficou bloqueado. Se eu pressionar Ctrl + C, recebo uma mensagem indicando que o processo foi encerrado. Esse encerramento ocorre porque o container recebeu um sinal para parar sua execução, como podemos observar nas mensagens exibidas. Quando utilizei o Ctrl + C, o container parou e saiu. Isso aconteceu porque interrompi sua execução. Se eu criar outro container, ele será executado novamente.

Agora, concorda que é inconveniente deixar o terminal bloqueado enquanto o container roda? Imagine ter 50 containers em execução — precisaríamos de 50 abas no Visual Studio Code, o que não faz sentido. Em algumas situações, pode ser útil manter o terminal assim, pois conseguimos visualizar em tempo real tudo o que ocorre no container, como se fosse um log. Mas, na maioria das vezes, queremos liberar o terminal e deixar o container rodando em segundo plano.

Para isso, usamos o comando -d no docker run. Esse comando permite executar o container sem que o terminal fique bloqueado. O -d não significa *daemon* (processo que roda em segundo plano), mas sim *detached*, ou seja, ele "desatachar" o terminal do processo de execução. Assim, o container é executado sem prender o terminal.

Por exemplo, ao usar docker run -d nginx, o container é criado, o terminal é liberado, e o container continua em execução. Se observarmos, o container está rodando e foi gerado um hash, que é o ID do container. Esse hash pode ser utilizado para gerenciar o container, mas não é necessário usar o ID completo. É possível usar apenas o início do ID.

Por exemplo, ao executar docker rm -f 10f, o Docker identifica o container cujo ID começa com "10f" e o remove. Caso nenhum ID corresponda, ele retornará uma mensagem informando isso. Dessa forma, conseguimos trabalhar com containers de maneira prática e eficiente.

Para reforçar, vamos executar novamente: docker run -d nginx. Com isso, o container será criado, estará em execução, e o terminal permanecerá liberado. Esse uso do *detached* é extremamente útil para o gerenciamento de containers no dia a dia.

Agora, observe o seguinte: da mesma forma que executei um container de forma *detached*, será que posso "reatachar" o terminal a ele? Por exemplo, se eu usar o comando docker attach seguido pelo ID ou nome do meu container, o que acontece? Inicialmente, pode parecer que nada acontece, mas isso ocorre por um detalhe.

Se eu usar docker run attach, ele tenta criar um container chamado "attach", pois o comando docker run sempre cria um novo container. Isso está errado. O comando correto é docker attach. Ao executá-lo, meu terminal volta a ser vinculado ao container. Assim, tudo o que acontece no container e é exibido no *stdout* (saída padrão) aparece no meu terminal como log.

Com isso, podemos alternar entre *attach* e *detach* de um container. Se, por exemplo, pressiono Ctrl + C após usar docker attach, o container será encerrado, pois o sinal enviado para o terminal faz com que o processo seja finalizado. Entretanto, se o container foi executado com -d (modo *detached*), ele será iniciado sem prender o terminal. Já se não especificarmos o -d, o container será executado no modo *attach* por padrão.

Resumindo, aprendemos a *attachar* e *desattachar* nossos containers de maneira prática. Assim, conseguimos gerenciar as conexões do terminal de acordo com nossas necessidades. Isso conclui o aprendizado dessa funcionalidade.

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente aprendeu os nossos primeiros comandos e tudo mais Agora eu quero passar algumas novas opções ainda em cima desses comandos, tá? Ponto importante, tá? Primeira coisa é que, eu não sei se você percebeu Mas quando nós executamos docker run nginx Ele manteve o nosso processo rodando, tá? E se você for olhar para cá, deixa eu dar um docker ps, você vai ver esse container rodando. Agora, eu não sei se você está vendo, o meu terminal aqui está bloqueado. Se eu der um ctrl c aqui, você vai ver que eu recebi uma mensagem que saiu. Ou seja, esse meu processo recebeu lembra que eu falei do sinal, né?

**[00:54]** Pra ele parar o meu processo? Olha aqui, ó. Um monte de sinal falando pros meus workers saírem. Olha só. Olha só. Eu mandei um comando no processo de parar o meu container. Agora, olha que coisa interessante, pessoal. Quando eu dei um Ctrl C, o meu container, ele parou, tá? Olha só que interessante, o meu container tá aqui, mas ele saiu. Por que que ele saiu? Porque eu parei a execução desse cara, tá? Vou criar outro, está executando. Agora, você concorda comigo que é um pouco estranho, né? A gente ter que ficar com o terminal bloqueado enquanto um container roda?

**[01:42]** O que eu estou querendo dizer é, se eu tivesse 50 containers aqui rodando, eu teria que ter 50 abas aqui do meu Visual Studio Code, não faz muito sentido. Às vezes, a gente quer deixar dessa forma, porque tudo que vai acontecendo dentro desse container, eu vou vendo aqui no terminal, é como se fosse um log, ok? Mas na maioria das vezes, eu não vou querer deixar meu terminal travado para um container ficar em execução. E aí nesse caso, como que eu faço para executar um container e mesmo em sua execução eu não perca o meu terminal, o meu terminal não fique bloqueado? E é por isso que a gente tem um comando que faz isso, tá? Esse comando aqui nesse nosso caso, no Docker Run, a gente chama de "-d", tá?

**[02:29]** E aqui é um ponto importante. O "-d", diferente do que muitas pessoas pensam, eles pensam que "-d", significa a daemon, né? Daemon é o processo que fica em execução em background, tá? Mas o "-d", ele não significa Demon, ele significa Detached, Detached é desatachar, isso significa que ele vai executar o container, mas ele vai desatachar esse meu terminal do processo de execução do container, ou seja, o meu container vai rodar, mas não vai prender aqui o meu terminal. Então, se eu coloco aqui o "-d", olha só o que ele fez. Ele criou aqui o meu container, desatachou o meu terminal, mas se você olhar agora aqui, o meu container está em execução.

**[03:20]** Wesley, o que é esse hash gigante? Esse hash é o ID do meu container Olha só que interessante É o ID do meu container Mas aqui o ID não é esse apenas Ele é apenas esse Mas olha o início desse cara É a mesma coisa O ponto é que aqui ele coloca de uma forma abreviada E aqui ele coloca o ID inteiro desse container. Uma curiosidade interessante é que muitas vezes se você quiser remover o container e o ID desse cara ser muito grande ou eu não quiser chegar, dar um PS e olhar o ID, eu posso dar por exemplo um docker rm-f pra forçar e eu posso passar só o começo desse ID. Por exemplo 10f Olha só, ele se para forçar, e eu posso passar só o começo desse ID. Por exemplo, 10F.

**[04:11]** Olha só, ele se tocou que não existe nenhum nome de container chamado 10F, ele voltou aqui para mim e falou assim, olha, quais são os IDs que começam com 10F? Ele falou, esse cara aqui. Beleza, então deixa eu remover esse container. Então, se eu der um docker ps, esse cara não está aqui, docker ps menos a, pode ver que aquele container não existe mais. Então, isso aqui é algo bem interessante para você conseguir se ligar. Fechou? Então, mais uma dicasinha aqui para você conseguir trabalhar com essa remoção dos containers e, se você perceber, eu consegui trabalhar de forma detachada, detached. Vamos executar novamente aqui, só para a gente não perder o foco. Então vamos lá, docker run menos d, engine x, docker ps, container está rodando aqui para mim na boas, de forma detachada. Então essa parte do detached, ele é interessante aqui para mim.

**[05:01]** Agora, olha só uma coisa, da mesma forma que eu desatachei, será que se eu colocar assim, ó, docker run attach e daí eu vou colocar aqui o nome do id do meu container, o que vai acontecer? Ainda nada. Por que que isso pode acontecer aqui? Opa, docker, perdão, tá? Só pra você entender o que aconteceu aqui. Eu dei um docker run attach, ou seja, ele tentou rodar um container chamado attach com esse comando, que não existiu, porque o docker run, ele sempre cria um cara. Perdão. É docker attach, tá? Quando eu rodo esse cara aqui, o que que simplesmente perdão, é docker attach tá? quando eu rodo esse cara aqui o que que simplesmente aconteceu?

**[05:49]** o meu terminal voltou a estar travado nesse meu container, tudo que aconteceu nesse container e saiu no stdout agora como log, novamente eu vou começar a ver aqui, então existe uma forma de eu atachar um container e des atachar um container e desatachar um container né, obviamente se eu chegar e dar um ctrl c agora aqui ó eu matei de novo o container porque eu fiz o processo sair legal, mas quando eu dou um attach eu volto a aprender o meu terminal se eu rodo um menos d ele roda por padrão desatachado. Se eu não passo nada, nem o "-d", ele vai rodar por padrão atachado. Basicamente é isso, tá? Então aprendemos a atachar, a dar um attach e um detach nos nossos containers, beleza?

**[06:42]** Então é isso aí, galera.

---

← [Parando, Iniciando e removendo containers de forma forcada](../m03-manipulando-containers/f402-m03-a04-parando-iniciando-e-removendo-containers-de-forma.md) · [Executando comandos e removendo containers automaticamente](../m03-manipulando-containers/f402-m03-a06-executando-comandos-e-removendo-containers.md) →
