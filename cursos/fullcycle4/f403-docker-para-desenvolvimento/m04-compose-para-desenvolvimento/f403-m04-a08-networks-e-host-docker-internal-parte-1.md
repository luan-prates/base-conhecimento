---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 8
titulo: "Networks e host.docker.internal - parte 1"
duracao: "09:49"
status: transcrita
conteudo_id: 14692
video_id: "53156f9a-ee91-498b-88ec-4b88b7f65726"
temas: []
---

# Networks e host.docker.internal - parte 1

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Healthcheck e depends_on](../m04-compose-para-desenvolvimento/f403-m04-a07-healthcheck-e-depends-on.md) · [Networks e host.docker.internal - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a09-networks-e-host-docker-internal-parte-2.md) →

## Transcrição revisada pela plataforma

Continua aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos ver como organizar a comunicação do nosso container node ou da nossa aplicação que está rodando com o Docker com aplicações que estão em outras redes. Isso não importa se é em um container necessariamente que está rodando em outra rede, mas pode ser em alguma aplicação que está rodando na sua máquina host.

Vamos pegar aqui um exemplo desse outro Docker Compose que eu já trouxe aqui, que é uma aplicação Node muito simples, que vai apenas rodar uma API na porta 9000. E, obviamente, quando eu rodar essa aplicação, esse external API estará em uma rede diferente da minha aplicação Node, pois estão em dockers com posts diferentes, ou seja, são containers que vão rodar em redes totalmente distintas.

É importante notar que não se pode utilizar no código o endereço[ http://localhost](http://localhost/) na porta 9000, pois isso não sairá do container. O container funciona como um servidor, uma máquina. Portanto, no index.js há um apontamento, que já contém o nome do container, mas como estabelecer a comunicação entre esses dois containers que estão em redes diferentes?

A primeira opção é criar uma rede em que ambos os containers estarão. O conhecimento acerca do Docker Compose é essencial para compreender como funciona essa questão de redes. Por exemplo, eu subi a aplicação, que já foi apresentada nas últimas aulas. Se eu executar um comando Docker PS, é possível observar um comportamento comum, em que o Docker Compose utiliza o nome do serviço, prefixando-o com o nome da pasta do projeto e adicionando um traço, que serve como nome do container.

Também é possível verificar, através do comando networks.ls, que existe uma rede denominada “docker para desenvolvimento default”, que é a rede que os containers compartilham no Docker Compose. Anteriormente, era necessário criar a rede manualmente, mas agora, quando se tem 10 containers ou mais em um Docker Compose, já existe uma rede comum entre eles. Tanto esse Docker Compose quanto o atual possuem redes.

Suponha que a minha aplicação se conecte com esse outro container. Eu não quero alterar esse arquivo; desejo alterar a comunicação, ou seja, o que se comunica. Assim, posso definir a seção networks e indicar que o nome da rede será “external API default”, com o underscore, declarando que essa rede é externa.

Em seguida, modifiquei o Dockerfile. Por padrão, é necessário parar os containers. É preferível que o container do external API permaneça rodando. Como o terminal estava aberto, fechei o container que estava rodando do external API, renomeando-o para external API, e o reiniciei.

Por fim, executei novamente o docker-compose-dev. O funcionamento foi confirmado, pois, se essa rede não existisse, o docker-compose-up apontaria uma falha.

Esses containers estarão na mesma rede, desde que eu configure o parâmetro networks e aponte corretamente a rede para cada container. Caso contrário, se o banco de dados não estiver na mesma rede, não conseguirei comunicar com ele. Essa configuração exigirá que eu reinicie os containers. Em seguida, farei um teste para verificar se está tudo correto. A primeira etapa, antes de rodar, é abrir um novo terminal e executar o comando npm start para levantar a aplicação. Verifico que ela está funcionando corretamente.

Dispõe-se do teste DB, e agora disponho de um endpoint, que acredito ser /external API, o qual apontará para outra aplicação e capturará a resposta proveniente dela. O procedimento é simples: realiza-se uma requisição para o endereço, obtém-se a resposta e ela é retornada. Assim, consegui acessar o container pelo nome external API, pois, estando na mesma rede, os containers podem ser identificados pelo mesmo nome.

Observe-se que foi necessário apontar essa rede para todos os containers relacionados, pois, se houvesse outros, seria preciso configurá-los igualmente. Outra opção seria criar uma rede externa aos dois; por exemplo, posso criar uma rede denominada My External Network, configurada em modo Bridge, e ativá-la, apontando-a também no outro Docker Compose. Essa abordagem seria funcional para testes.

No entanto, embora essa alternativa seja por vezes utilizada, prefiro outra abordagem, pois acabo tendo que modificar os arquivos Docker Compose, e essa rede, em alguns casos, pode não existir se eu limpar o Docker, o que implica em diversas modificações. Existe, portanto, uma alternativa que consiste na criação de um endereço que os containers reconhecerão, independentemente de estarem em redes conjuntas ou separadas, ou ainda para as aplicações que não estão rodando em container.

Considere também o cenário em que a aplicação externa não esteja rodando em um container; ela pode estar executando no sistema operacional, na porta 9000, não necessariamente dentro do WSL2, podendo ser uma aplicação nativa do Windows, com a qual preciso me comunicar. Nesse caso, utilizar localhost não funcionará. É possível usar o IP da máquina, mas isso pode gerar outros problemas, pois o IP pode mudar, especialmente em redes que renovam esse valor periodicamente.

Por essa razão, optei por essa alternativa, que muitas pessoas também utilizam. Na próxima aula, abordarei o recurso HostDocker interno, que permitirá a comunicação de forma simples e se consolidará como um padrão adotado pela comunidade Docker.

## Transcrição

**[00:00]** Salve, beleza? Conte a nossa, saia aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos ver como organizar a comunicação do nosso container node ou da nossa aplicação que está rodando com o Docker com aplicações que estão em outras redes. Isso não importa se é em um container necessariamente que está rodando em outra rede, mas pode ser em alguma aplicação que está rodando na sua máquina host. Então, vamos pegar aqui um exemplo desse outro Docker Compose que eu já trouxe aqui, que é uma aplicação Node muito simples, que vai apenas rodar uma API aqui na porta 9000. E, obviamente, quando eu rodar essa aplicação aqui, esse external API, Quando eu rodar essa aplicação aqui, esse external API, ela vai estar em uma rede diferente da minha aplicação Node, porque estão em dockers com posts diferentes, então são containers que vão rodar em redes totalmente distintas.

**[01:00]** A gente sempre precisa ficar ligado que eu não posso colocar ali no meu código http://localhost na porta 9000, porque não vai sair do meu container. Meu container é como se fosse um servidor uma máquina. Então aqui dentro do meu index.js eu tenho um apontamento, que obviamente já está com o nome inclusive aqui do container, mas como que eu faço para me comunicar entre esses dois containers que estão em redes diferentes? A primeira opção seria justamente criar uma rede em que ambos os containers vão estar. E o conhecimento em torno do Docker Compose é importante para a gente entender como funciona essa questão de redes. Por exemplo, eu subi aqui a minha aplicação, que a gente já tem subido nas últimas aulas.

**[01:50]** Se eu chegar aqui e fazer um Docker PS, a gente vai ver aqui um comportamento comum, que o Docker Compose vai acabar pegando o nome do serviço prefixando com o nome da pasta do projeto e colocando um tracinho ali que acaba servindo como nome do container. E eu consigo ver aqui também em networks.ls que eu vou ter uma rede chamada de docker para desenvolvimento default, que é a rede que os containers vão compartilhar antes no Docker Compose. Padrão, você tinha que ficar criando a rede manualmente, agora quando eu tenho 10 containers ou o que for dentro de um Docker Compose, já tem uma rede comum entre eles.

**[02:45]** Então, já tem essa rede aqui. Então, tanto esse Docker Compose quanto esse aqui, já vão ter redes. Vamos supor que a minha aplicação vai se conectar com esse outro aqui. Eu não quero mudar esse arquivo, eu quero mais mudar o que vai se comunicar, é o que eu quero comunicar, então eu posso chegar aqui e colocar assim, networks, e aí eu sei que essa... tá certinho aqui...

**[03:37]** Coloquei external API na verdade, o nome do arquivo tá... Pronto. Então vai ser external API default o nome da minha rede. Então eu posso pegar aqui esse nomezinho. E aí eu coloco aqui external API default, que ele coloca o underscore. E falo que essa rede é externa. Ok. Então, mudei o meu Dockerfile aqui. Padrão, tem que parar os meus containers. Espero que ele demore um pouquinho, né? Melhor, esse aqui eu tenho que deixar rodando.

**[04:22]** melhor, esse aqui eu tenho que deixar rodando peraí, eu estou com o terminal aberto esse aqui, deixa eu fechar esse, esse aqui é o que eu estou rodando do external API deixa eu colocar ele como external API, aí eu vou jogar esse aqui para cima e aqui Vou jogar esse aqui para cima. E aqui, vou rodar de novo o meu docker-compose-dev. Inclusive, a gente já tem a certeza que funcionou, porque se essa rede aqui não existisse, o docker-compose-up ia apontar uma falha. Então, agora, esses containers vão estar na mesma rede desde que eu chegue aqui e coloque networks, aí eu vou ter que apontar a rede aqui, vou ter que apontar essa rede aqui também.

**[05:24]** Porque se não, o banco de dados também não estiver na mesma rede, se eu não colocar, se eu colocar esse container aqui nessa rede, o banco de dados não vai estar, não vou conseguir comunicar com o banco de dados também. Então isso aqui vai fazer com que eu tenha que fazer o up novamente. E aí vamos fazer um teste para ver se está tudo ok. A primeira coisa, antes de rodar, eu vou ter que criar mais um terminal e fazer um npm start para poder levantar aqui a minha aplicação. Vamos ver se ela está funcionando bonitinha. Está aí. Então eu tenho o teste DB, e agora eu tenho, acho que é barra external API.

**[06:17]** Então é um endpoint que vai apontar para lá, e nós vamos pegar a resposta que está vindo de lá. É muito simples. Faz ali apenas um fat para o endereço, pega aqui a resposta e devolve. Então, eu consegui fazer esse acesso através do nome external API, porque eles estando na mesma rede, eu consigo pegar o container pelo mesmo nome. Mas, olha só o que a gente teve que fazer. Eu tive que apontar essa rede aqui, apontar para todos os containers também relacionados, porque se eu tivesse outros também, eu precisaria apontar. Outra opção seria criar uma rede externa aos dois, eu posso chegar aqui e criar inclusive até o nome que eu coloquei aqui esse nome né My External Network criaria essa rede que ele cria em modo Bridge e aí eu ativaria ela aqui teria que colocar essa rede aqui e apontar lá também no outro Docker Compose.

**[07:39]** Isso aqui está ótimo, já daria para a gente poder testar. Mas eu particularmente, apesar de às vezes utilizar isso aqui, eu prefiro uma outra alternativa. Porque, veja, você acaba tendo que modificar os seus Docker Composes, e essa rede, às vezes você pode limpar o seu Docker, essa rede não existe, enfim, acaba se fazendo várias modificações. Então, já tem algum tempo que tem essa alternativa, que é a criação de um endereço que sempre os containers vão entender, independente que se eles estejam em redes conjuntas ou separadas, ou também para as aplicações que não estão rodando em container também.

**[08:29]** Porque aqui a gente vai ter um outro caso, isso aqui resolveu o problema entre containers de redes diferentes, mas e se essa minha aplicação externa não estivesse rodando em um container? Isso pode acontecer, ela está aqui no meu sistema operacional, ela está rodando na porta 9000, ela pode ser, não necessariamente aqui dentro do WSL2, mas poderia ser no próprio Windows, é uma aplicação que está rodando lá e eu preciso me comunicar com ela. E aí? Às vezes não vale a pena doquerizar ela, ou nem pode doquerizar, enfim, acontece esses cenários. E como que eu vou fazer essa comunicação aqui, se eu colocar localhost não vai funcionar? Dá para colocar o IP da máquina, mas aí isso vai gerar outros problemas, porque o IP pode mudar, você está em uma rede aí que renova isso de vez em quando, então, isso é um problema, né? Então, eu coloquei essa alternativa aqui, que é uma alternativa que inclusive muitas pessoas até gostam de utilizar, mas nós vamos trabalhar com o HostDocker interno que eu vou acabar mostrando pra vocês na próxima aula.

**[09:34]** E preste muita atenção nessa próxima aula, porque esse recurso aqui ele vai fazer com que você consiga se comunicar de uma forma simples e vai ser um padrão que é utilizado pela comunidade Docker, né? Então vamos

---

← [Healthcheck e depends_on](../m04-compose-para-desenvolvimento/f403-m04-a07-healthcheck-e-depends-on.md) · [Networks e host.docker.internal - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a09-networks-e-host-docker-internal-parte-2.md) →
