---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 4
titulo: "Dependências e builds específicos"
duracao: "06:03"
status: transcrita
conteudo_id: 14647
video_id: "937fd6b5-46c1-479c-97bc-aefa2dea145c"
temas: []
---

# Dependências e builds específicos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Fazendo build de nossa aplicação](../m09-compose/f402-m09-a03-fazendo-build-de-nossa-aplicacao.md) · [Trabalhando com healthcheck](../m09-compose/f402-m09-a05-trabalhando-com-healthcheck.md) →

## Transcrição revisada pela plataforma

Agora está cada vez mais claro o quanto o Docker Compose facilita nosso trabalho. Eu dei o exemplo do build para vocês. No build, ao apertar Enter e verificar, consigo passar duas informações importantes: o context, ou seja, a pasta onde está o nosso Dockerfile, que é ./node aqui; e o nome do nosso Dockerfile, que é, nesse caso, Dockerfile. Isso é importante, pois às vezes queremos fazer o build e o nosso Dockerfile não se chama Dockerfile; às vezes está nomeado como Dockerfile.base, como já fizemos em alguns casos. Assim, conseguimos ser mais específicos sobre como o build será feito.

Outra coisa importante é que, se desejado, é possível utilizar bind mount. Mesmo realizando o build com o Dockerfile, pode ser interessante usar o bind mount. Por exemplo, posso definir volumes e mapear a minha pasta ./node para /app, que é o workdir que configuramos. Dessa forma, ao subir a aplicação, qualquer alteração feita lá dentro refletirá na aplicação.

Dito isso, há ainda diversos pontos a considerar ao criar uma aplicação multi-container dessa forma. Primeiramente, dou um docker-compose down para demonstrar um comportamento interessante. Em seguida, executo o docker-compose up -d e verifico os logs da aplicação Node-App. A ideia principal é que essa aplicação depende do banco de dados para funcionar; se o Mongo não subir, a aplicação apresentará problemas.

Para resolver essa dependência, utilizamos a regra depends_on. Ou seja, a aplicação Node depende do Mongo, o que significa que, na criação dos containers, o Mongo é iniciado primeiro, e depois a aplicação Node. Observamos esse comportamento quando o docker-compose down para o NodeApp e o Nginx e, em seguida, para o Mongo, pois o NodeApp depende do Mongo. Assim, o NodeApp é interrompido primeiro e, depois, o Mongo.

Ao subir novamente os containers com docker-compose up -d, nota-se que o Mongo sobe antes do Node-App. Sempre que há dependências entre containers, o depends_on pode ser utilizado para garantir que um container inicie antes do outro. Contudo, vale ressaltar que o depends_on garante apenas a ordem de execução, não assegurando que o Mongo esteja pronto para receber requisições; é simplesmente a ordem de criação. Antigamente, e ainda hoje, existem diversas formas de garantir que um container só inicie após o serviço do Mongo estar completamente funcional. Embora haja controvérsias – pois, às vezes, o serviço pode demorar um minuto e o outro container não sobe imediatamente – o depends_on garante pelo menos a ordem de criação e destruição dos containers.

Uma outra coisa para garantir que tudo funcione direitinho é o seguinte: no nosso Depends_on, onde a gente coloca o Mongo, dá para fazer um pouquinho diferente. Se eu não me engano, posso colocar assim: "mongo:" e, em seguida, definir o "condition" como "service healthy". Ou seja, a gente precisa garantir que o serviço do Mongo esteja saudável, funcionando corretamente, para que rode sem problemas.

Agora, temos um problema aqui: eu tive um problema na inicialização do Mongo e, em seguida, o Node App acabou rodando. O que isso quer dizer? No próximo vídeo, vamos entender melhor esses tipos de problema de dependência. Dá para ver que o Mongo está falhando de subir porque ele depende de outra coisa, mas não tem um health check configurado para ele. Esse é um ponto bem importante que vamos abordar. Então, vamos nessa.

## Transcrição

**[00:00]** bom pessoal, eu acho que tá cada vez mais claro o nível de facilidade que a gente acaba tendo na hora de a gente trabalhar com o Docker Compose eu dei o exemplo do build aqui pra vocês tá, mas até mesmo o build se eu der um enter e for olhar aqui, eu consigo passar duas informações importantes qual é context que é qual é a pasta aonde está o nosso Dockerfile, que é .barra node aqui pra mim. E qual é o nome do nosso Dockerfile? Que é, nesse caso, o Dockerfile. Por que que isso é importante? Porque às vezes a gente quer fazer o build e a gente e o nosso Dockerfile, ele não chama Dockerfile. Às vezes está Dockerfile.base, como a gente fez algumas vezes.

**[00:47]** Então, nesse caso, a gente consegue ser um pouco mais específico de como que ele vai fazer o build. Uma outra coisa importante aqui também é que, nesse caso, a gente também, se quiser, nós podemos fazer o bind mount. Legal? Nem sempre, não é porque eu estou fazendo o build no meu Dockerfile que eu preciso não fazer o bind mount. Então, o que eu posso fazer aqui? Eu posso colocar volumes, né? E eu posso colocar aqui, ó, a minha pasta ponto barra node, dois pontos, e provavelmente ele vai apontar para barra app, que a gente colocou no nosso workdir aqui, né? Barra app. Então, quando isso acontece, a gente subir a nossa aplicação, em tese, tudo que a gente alterar, vai estar alterando lá dentro da nossa aplicação de qualquer forma. Bacana?

**[01:33]** Bom, dito isso, pessoal, tem mais uma pancada de coisa que a gente tem que pensar na hora que a gente cria uma aplicação multi-container dessa forma. Qual é a primeira coisa? Eu vou dar um docker-compose-down e eu quero mostrar uma coisa interessante que é um comportamento muito louco que a gente pode ter. Eu vou, tá? Eu vou rodar o docker-compose-app-d e em seguida eu já vou olhar aqui pra mim o log da minha aplicação Node-App. Então vamos lá. Docker compose app-d. E aqui eu vou dar um logs Node-App.

**[02:20]** É que eu não consegui ser rápido o suficiente, tá? Mas a ideia principal, e a minha máquina é muito rápida também, mas a minha ideia, o que eu queria dizer aqui para vocês, era o seguinte, você concorda que essa aplicação, para ela rodar, ela precisa do banco de dados? Se o meu Mongo não subir, essa aplicação minha aqui vai dar problema? Eu acho que é meio claro isso. Então, eu posso falar aqui, tá, que eu tenho uma regra que a gente chama de Depends On. Então eu posso chegar aqui e falar o seguinte, olha, eu tenho essa minha aplicação em Node, mas ela depende de um outro serviço, tá, que é o Depends On Mongo. Então o que que significa? Que na hora que a gente for fazer a criação desse negócio, o Mongo vai entrar antes, pra depois esse cara subir.

**[03:09]** Vamos ver isso aqui acontecendo aqui. Opa. Docker Compose Down. Então ele está parando a minha aplicação NodeApp, já removeu o meu Nginx, e depois que ele parou essa aplicação, aí ele removeu o Mongo, porque o Mongo tem que rodar por último, porque o meu NodeApp depende dele. Então primeiro eu paro o NodeApp, e depois eu paro o Mongo. Agora eu vou dar um docker-compose-app-d, o que vai acontecer aqui para mim? É que eles acabam criando muito rapidamente, mas se você olhar, o Mongo subiu antes do meu Node-App.

**[03:55]** Então, sempre quando você tem dependências entre containers, você pode usar depend-zone, tá? Para que você garanta que aquele container sobe primeiro e depois o seu outro sobe primeiro. Mas tem uma coisa bem importante aí, tá, galera? Que é o seguinte, não é porque existe o dependzone aqui, que necessariamente o Mongo vai estar pronto pra receber requisição. Aqui é simplesmente a ordem de execução. Há muito tempo atrás, existem diversas, existiam, né, e existem ainda diversas formas de fazer o seguinte, olha, aquele container só sobe depois que o serviço do Mongo já esteja funcionando. Legal? Mas, assim, existem diversas controvérsias, porque às vezes tem serviço que pode demorar um minuto, daí o outro não sobe e coisas desse tipo. Mas saiba que o DependZone garante pelo menos essa ordem de criação e destruição aí do seu container, tá?

**[04:51]** Uma outra coisa pra garantir que isso possa funcionar bem é o seguinte, no nosso DependZone, onde a gente coloca Mongo, eu posso fazer um pouquinho diferente. Se eu não me engano, eu posso colocar assim, mongo, dois pontos, e o condition é service healthy. Ou seja, eu tenho que garantir que o serviço do mongo esteja healthy, ou seja, ele esteja funcionando para conseguir trabalhar. Agora, nós temos um problema aqui, olha só. Eu tive um problema na inicialização aqui do Mongo e aí, em seguida, o meu Node App ele está rodando.

**[05:37]** O que isso quer dizer? No próximo vídeo, a gente vai entender quais são esses tipos de problema na área de dependência. Aqui ele já dá uma dica, né? Eu tô falhando de subir porque o Mongo, ele tem uma, como se diz, uma dependência, né? Em cima dele, mas não existe health check configurado pra ele. Então esse aí é um ponto importante que a gente vai falar disso, fechou? Então vamos nessa.

---

← [Fazendo build de nossa aplicação](../m09-compose/f402-m09-a03-fazendo-build-de-nossa-aplicacao.md) · [Trabalhando com healthcheck](../m09-compose/f402-m09-a05-trabalhando-com-healthcheck.md) →
