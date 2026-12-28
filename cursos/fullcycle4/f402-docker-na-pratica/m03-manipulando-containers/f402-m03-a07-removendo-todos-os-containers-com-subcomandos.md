---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Manipulando containers"
aula: 7
titulo: "Removendo todos os containers com subcomandos"
duracao: "04:31"
status: transcrita
conteudo_id: 14602
video_id: "435d1964-6575-4d8c-b656-faef16f1ab7e"
temas: []
---

# Removendo todos os containers com subcomandos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Manipulando containers](f402-m03-manipulando-containers.md)

← [Executando comandos e removendo containers automaticamente](../m03-manipulando-containers/f402-m03-a06-executando-comandos-e-removendo-containers.md) · [Publicando portas](../m03-manipulando-containers/f402-m03-a08-publicando-portas.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, eu mostrei a execução de um container e a gente mostrou também um comando –rm para a gente poder remover esse container e depois disso também eu acabei de propósito mostrando o quão difícil é, quanto trabalhoso é remover containers baseado simplesmente em ir colocando todos os IDs.

Agora, o grande ponto que eu quero que você entenda é que existe uma manha, por isso que eu digo, são “malícias” que a gente vai pegando ao longo do tempo. Olha só o que eu vou fazer: Eu vou executar várias vezes aqui: docker run hello world. Vou executar várias vezes esses caras aqui.

O que isso vai fazer na prática? Quando eu executar aqui o docker ps, a gente vai ter os nossos containers parados que saíram porque a gente deu um monte de docker run. E se eu quiser remover todos esses caras, eu vou dando um docker rm em cada um desses caras aqui com esses id's. Agora, imagina se eu tiver 50 desses caras. Como eu removo todos esses containers ao mesmo tempo?

Então, a gente pode começar a trabalhar com combinações de comandos. Por exemplo, olha só que interessante. Se eu der um docker ps-a e usar um parâmetro chamado "-q", ele vai listar para mim todos os containers que existem. E nesse caso aqui para mim, trazendo os IDs. Então, o -q nos ajuda a trazer aqui os IDs dos containers que estão criados na minha máquina. Se eu tenho os IDs desses containers. E se quando eu der um docker rm e eu passar os IDs eu vou remover esses containers.

Então, se eu quiser, eu posso compor comandos. Eu posso fazer algo desse tipo aqui: docker rm -f e rodar esse cara aqui. (Deixa eu tirar aqui). docker rm -f, que é para remover todos os containers, e eu posso fazer, que ele gere pra mim um subcomando na frente do "-f". Esse subcomando é docker ps "-a", "-q".

Então, eu estou dando um docker rm "-f", para remover forçadamente todos os meus containers, e em tese, eu tenho que passar os IDs dos containers que eu quero remover. Esse comando aqui me retorna os IDs. Então se esse comando me retorna os IDs, esses IDs aqui são passados para esse meu comando de remoção. E isso significa que eu executando esse comando, mesmo ele sendo um comando grande, ele vai me permitir remover todos os containers. Nesse caso, em execução, porque eu estou dando o "-a", mas se eu quiser só os em… quer dizer, corrigindo todos, o "-a" é todos, mas se eu quiser só em execução eu tiro o -a, e se eu quiser todos eu coloco o -a. Ele vai executar esse comando para todos os IDs de container fazendo a remoção de todos esses caras.

Então se eu dou um docker ps-a eu não vou ver mais nenhum container porque ele vai me ajudar a remover todos os containers aqui. E você pode utilizar essa composição aqui nesse caso, para um monte de coisa. É simplesmente você entender que você pode usar um comando dentro de um comando dentro de um comando, e assim vai. Então aqui está uma dica, “malícia” do dia a dia para você conseguir utilizar o Docker de uma forma mais prática.

Fechou? Grande abraço pra vocês e até o nosso próximo vídeo.

## Transcrição

**[00:00]** bom pessoal, o seguinte no vídeo anterior eu mostrei a execução de um container e a gente mostrou também um comando .rm pra gente poder remover esse container e depois disso também eu acabei de propósito mostrando o quão difícil é quanto trabalhoso é remover containers baseado no quê? Simplesmente ir colocando todos os IDs. Agora, o grande ponto aqui que eu quero que você entenda é que existe uma manha, por isso que eu digo, são malícias que a gente vai pegando ao longo do tempo. Olha só o que eu vou fazer. Eu voucias que a gente vai pegando ao longo do tempo, tá?

**[00:46]** Olha só o que eu vou fazer. Eu vou executar várias vezes aqui, ó, docker run hello world, tá? Vou executar várias vezes esses caras aqui, ó. O que que isso vai fazer na prática? Que quando eu executar aqui, né, o docker ps, a gente vai ter os nossos containers parados que saíram porque a gente deu um monte de docker run, legal? E se eu quiser remover todos esses caras, eu vou dando um docker rm em cada um desses caras aqui com esses id's. Legal? Agora, imagina se eu tiver 50 desses caras. Como é que eu removo todos esses containers ao mesmo tempo? Então, a gente pode começar a trabalhar com combinações de comandos, tá? Por exemplo, olha só que interessante. Se eu der um docker ps-a e usar um parâmetro chamado "-q", olha só o que ele vai fazer.

**[01:39]** Ele vai listar para mim todos os containers que existem, tá? E nesse caso aqui para mim, trazendo os IDs. Então, o menos que ele nos ajuda a trazer aqui para mim os IDs dos containers que estão criados na minha máquina, tá? Se eu tenho os IDs desses containers, tá? E se quando eu dou um docker rm e eu passar os IDs, o que que vai acontecer? Eu vou remover esses containers. Então, se eu quiser, eu posso compor comandos. Tá? O que que isso significa? Eu posso fazer algo desse tipo aqui, ó. docker rm menos f opa e rodar esse cara aqui, ó.

**[02:33]** Deixa eu tirar aqui, ó. docker rm menos f, que é pra remover todos os containers, e eu posso fazer, tá, que ele gere pra mim um subcomando na frente do "-f". Qual que é esse subcomando, vamos dizer assim? docker ps "-a", "-q". Então o que que vai acontecer? Eu tô dando um docker rm "-f", pra remover forçadamente todos os meus containers, e aí em tese, eu tenho que passar os IDs dos containers que eu quero remover, concorda comigo? Esse comando aqui me retorna os IDs. Então se esse comando me retorna os IDs, esses IDs aqui são passados para esse meu comando de remoção.

**[03:21]** E isso significa que eu executando esse comando, mesmo ele sendo um comando grande, ele vai me permitir remover todos os containers. Nesse caso, em execução, porque eu estou dando o "-a", mas se eu quiser só os em, quer dizer, todos, o "-a", todos, mas se eu quiser só em execução, quer dizer, todos, o menos A é todos, mas se eu quiser só em execução eu tiro o menos A, se eu quiser todos eu coloco o menos A, e o que vai acontecer? Ele vai executar esse comando pra todos os IDs de container fazendo a remoção de todos esses caras. Então se eu dou um docker ps-a eu não vou ver mais nenhum container aqui porque ele vai me ajudar a remover todos os containers aqui, tá? E você pode utilizar essa composição aqui nesse caso, pra um monte de coisa. É simplesmente você entender que você pode usar um comando dentro de um comando dentro de um comando, e assim vai, tá? Então aqui tá uma dica malícia de dia a dia pra você conseguir utilizar o Docker de uma forma mais prática.

**[04:28]** Fechou? Grande abraço pra vocês e até o nosso próximo vídeo.

---

← [Executando comandos e removendo containers automaticamente](../m03-manipulando-containers/f402-m03-a06-executando-comandos-e-removendo-containers.md) · [Publicando portas](../m03-manipulando-containers/f402-m03-a08-publicando-portas.md) →
