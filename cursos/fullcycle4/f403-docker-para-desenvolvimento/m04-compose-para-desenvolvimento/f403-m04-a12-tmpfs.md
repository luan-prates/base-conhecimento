---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 12
titulo: "tmpfs"
duracao: "05:17"
status: transcrita
conteudo_id: 14696
video_id: "03c0d3ba-7681-44f0-a8da-0b964d841f0b"
temas: []
---

# tmpfs

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Extends](../m04-compose-para-desenvolvimento/f403-m04-a11-extends.md) · [Profiles](../m04-compose-para-desenvolvimento/f403-m04-a13-profiles.md) →

## Transcrição revisada pela plataforma

Continuando essa saga aqui do nosso Docker para desenvolvimento, nós vamos ver um recurso chamado de **tmpfs**, que é muito importante para acelerar, às vezes, a execução dos seus containers. Esse recurso tem grande valia para você poder lidar com testes de integração, para o seu processo de CI.

Justamente, a gente pega um diretório ali do container e ele fica totalmente na memória RAM. Esse recurso de tmpfs é um conceito de sistemas operacionais que está sendo implementado por containers.

Então, nós vamos fazer aqui a simulação de um ambiente. Eu gosto de fazer uma separação nas minhas aplicações do Docker Compose de testes. Então, lembra que eu falei lá? Eu poderia criar vários Docker Composes e agora, com esse recurso de include e common, fica interessante. Em testes, a gente acaba tendo necessidades diferentes. Às vezes é configuração do próprio Node e configuração do banco de dados.

No momento em que eu quero trabalhar com testes, eu não quero ter esse web2 nem Nginx. Eu vou manter esse web1 puxando lá do common. Então, olha só, a gente está puxando de um lugar centralizado. Mas agora, o banco de dados em si, nós não vamos deixar ele dessa forma aqui.

Nessa altura do campeonato aqui na Full Cycle, você já sabe trabalhar com volumes. Você sabe que cria aqui um diretório apontando lá para /var/lib/mysql. Isso eu não vou mostrar, inclusive, porque a questão de volume tem gente que usa e tem gente que não usa. Você já aprendeu isso nesse estágio aqui do curso.

Então, aqui nós vamos fazer uma mudança. Eu vou colocar o tmpfs aqui. A gente coloca dessa forma. E aí eu coloco /var/lib/mysql. Beleza.

Então, vamos até conversar sobre a questão do common aqui. No common, no momento, só está o web. Eu poderia colocar o MySQL também. Se eu estou usando ele nesses dois cenários aqui, ele poderia vir para cá, desde que não viesse com o tmpfs. Eu não posso forçar a pessoa a usar tmpfs. Ela teria que usar tmpfs ou volume onde ela quiser. Essa é a questão.

Então, fica ponderado aqui que a gente poderia jogar ele para cá também. Vou até colocar aqui. O MySQL poderia vir para o common. Quando você bate o olho aqui, é uma outra questão de organização. Mas o ponto é que, com o diretório temporário, o que vai acontecer?

Vamos parar aqui os nossos containers. Um tanto de terminal aberto aqui. Então, vamos rodar aqui o Docker Compose de teste. Ele vai subir aqui. Então agora o diretório de armazenamento do MySQL está em memória.

E, obviamente, isso acelera o I/O, porque agora eu estou fazendo o I/O na própria memória RAM. Então, falando em cenário de testes, quando você rodar os seus testes da sua aplicação, e normalmente testes vão precisar reconstruir o banco, popular as tabelas a cada teste, isso tem um custo, tanto de tempo quanto de hardware. Então, isso aqui ajuda também.

E aí, é importante ter essa separação. A não ser que você e sua equipe vão trabalhar sempre com **tmpfs**, aí é uma decisão da equipe, de como vai ser o contexto do trabalho. Mas é por isso que eu gosto de separar o ambiente de testes, justamente porque agora eu posso, inclusive, às vezes, nem precisar do include.

Eu não precisaria subir tudo para poder testar. Às vezes, essa aplicação aqui eu estou fazendo mock, eu não estou nem acessando ela diretamente. Então, eu poderia remover. Assim, eu tenho outro ambiente aqui, com as suas devidas necessidades distintas do outro, apesar de terem semelhanças.

Então, está aqui a questão do **tmpfs** como dica. Não é só para banco de dados. Qualquer outra ferramenta que precise fazer muito I/O, inclusive em CI, você pode usar. Você pode colocar isso no seu Docker Compose de CI e vai ver uma diferença enorme na hora de rodar os seus testes.

Isso vale para muitas coisas. Você pode usar com outras ferramentas também que acabam fazendo armazenamento. Isso aqui é muito mais rápido do que ficar armazenando em disco.

Então, vamos seguir a nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuando essa saga aqui do nosso Docker para desenvolvimento, nós vamos ver um recurso chamado de TempFS que é muito importante para acelerar, às vezes, a execução dos seus containers. Esse recurso tem grande valia para você poder lidar com teste de integração, para o seu processo de CI. Justamente a gente pega um diretório ali do container e ele fica totalmente na memória RAM. Esse recurso de tempo FS é um conceito de sistemas operacionais que está sendo implementado por container. Então, nós vamos fazer aqui a simulação de um ambiente. Eu gosto de fazer uma separação nas minhas aplicações do Docker Compose de testes. Então, lembra que eu falei lá? Eu poderia criar vários Docker Composes e agora com esse recurso de include e common fica interessante.

**[00:54]** Quem testes, a gente acaba tendo necessidades diferentes. Às vezes é configuração do próprio Node e configuração do banco de dados. No momento que eu quero trabalhar com testes, eu não quero ter esse Web2 nem enginex, eu vou manter esse web1 puxando lá do common, então, olha só, a gente está puxando de um lugar centralizado, mas agora o banco de dados em si nós não vamos deixar ele dessa forma aqui. Nessa altura do campeonato aqui na Full Cycle, você já sabe trabalhar com volumes, né? Você sabe que, ah, cria aqui um DBdeira, apontando lá pra VAR, LIB, MySQL. Isso eu não vou mostrar, inclusive, pro próprio...

**[01:45]** Porque a questão de volume tem gente que usa, tem gente que não usa. Você já aprendeu isso nesse estágio aqui desse curso. Então aqui nós vamos fazer uma mudança. Eu vou colocar o tempfs aqui, a gente coloca dessa forma. E aí eu coloco varlib mais se quer ele. Eu vou colocar o tempfs aqui, a gente coloca dessa forma. E aí eu coloco varlib maisql, né? Beleza. Então, vamos até conversar sobre a questão do common aqui. No common, no momento, só está web. Eu poderia colocar o maisql também, se eu estou usando ele nesses dois aqui, ele poderia vir para cá, desde que não viesse com o tempo fs, né? não posso forçar a pessoa a usar o tempo fs ela teria que usar o tempo fs ou o volume aonde ela quiser essa é a questão, tá?

**[02:38]** então fica ponderado aqui que a gente poderia jogar ele pra cá também vou até colocar aqui o mais sequer a gente poderia jogar ele pra cá também. Vou até colocar aqui. O MySQL poderia vir para o common. Quando chegar a bater o olho aqui, é uma outra questão de organização aqui. Mas o ponto é que com o diretório temporário, o que vai acontecer? Vamos parar aqui os nossos containers. Um tanto terminal aberto aqui, né? Então, vamos rodar aqui.

**[03:24]** Docker Compose, teste, e a mão. Ele vaiar aqui. docker-compose-test-yaml. Ele vai subir aqui. Então agora o diretório de armazenamento do MySQL está em memória. E obviamente isso acelera o I.O. Porque agora eu estou fazendo o I.O. na própria memória RAM. Então se falando em cenário de testes, quando você rodar os seus testes da sua aplicação, e normalmente testes, eles vão precisar reconstruir o banco, popular as tabelas a cada teste, isso tem um custo, tanto de tempo quanto de hardware. Então, isso aqui ajuda também. E aí, é importante ter essa separação. A não ser que você e sua equipe a gente vai trabalhar sempre com o TempoFS aí é a questão de decisão da sua equipe, de como que vai ser o contexto do seu trabalho, mas é por isso que eu gosto de separar de teste justamente porque agora eu posso fazer inclusive às vezes eu não precisaria nem do Include, né?

**[04:25]** Eu não precisaria subir para poder testar. Às vezes, essa aplicação aqui, eu estou fazendo o Mox, eu não estou nem acessando ela diretamente também, então eu poderia remover. Então, eu tenho outro ambiente aqui com as suas devidas necessidades distintas do outro, apesar delas terem semelhanças, né? Então, está aqui a questão do TempFS fica como dica, né? Não é só pra banco de dados, qualquer outra ferramenta aí que vai precisar fazer muito I.O., inclusive em CI, né? Você pode colocar o seu Docker Compose de CI, com isso aqui, você vai ver uma diferença enorme na hora de rodar os seus testes aí. Isso pra muitas coisas, né? Você pode colocar pra outras ferramentas também que vão acabar fazendo armazenamento ali. Isso aqui é muito mais rápido que ficar armazenando no disco.

**[05:12]** Show de bola, pessoal. Então, vamos seguir a nossa saga. É isso aí. E até a próxima.

---

← [Extends](../m04-compose-para-desenvolvimento/f403-m04-a11-extends.md) · [Profiles](../m04-compose-para-desenvolvimento/f403-m04-a13-profiles.md) →
