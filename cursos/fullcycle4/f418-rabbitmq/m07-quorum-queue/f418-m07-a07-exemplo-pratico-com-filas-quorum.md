---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Quorum Queue"
aula: 7
titulo: "Exemplo prático com filas quorum"
duracao: "13:57"
status: transcrita
conteudo_id: 16081
video_id: "60b6eb4b-a787-41ff-9e17-d983f7d28f7f"
temas: []
---

# Exemplo prático com filas quorum

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Quorum Queue](f418-m07-quorum-queue.md)

← [Rodando um cluster com RabbitMQ](../m07-quorum-queue/f418-m07-a06-rodando-um-cluster-com-rabbitmq.md) · [Testando disponibilidade das filas quorum](../m07-quorum-queue/f418-m07-a08-testando-disponibilidade-das-filas-quorum.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver as filas quórum em funcionamento. Com o ambiente da última aula rodando e também com o ReptimiQ Management em aberto, podemos criar uma nova fila. E agora, como nós temos vários nós, podemos escolher o nó em que será líder da fila em questão. Então, cuidado, se a gente colocar teste aqui, ele está criando uma fila clássica e a versão que nós estamos usando do ReptMQ não permite mais espelhamento, a gente nem quer trabalhar com a fila clássica. Então, tem que se escolher quorum, e a gente pode ver aqui que até as opções mudam.

**[00:46]** Vou colocar esse teste. Pode deixar o nó 1. E vou adicionar a fila. Então ela é fila quorum. E aqui tem uma informação que não tinha antes. Ele mostra que mais 2 significa que tem mais 2 nós que estão abrigando essa fila. Já esse nó 1, ele é o líder, essa informação que está sendo mostrada aqui. Dentro da própria fila, nós podemos ver que o XType, o XKeyType da fila é quorum, ela é durable, igual a true, e isso aqui não tem nem como mexer. Se eu preciso de uma fila e vai ficar totalmente na memória, ela precisa ser Classic. Eu acredito até que a fila Classic não vai morrer totalmente, vai ter a opção de você usar essas filas transientes.

**[01:38]** Você não tem como ter uma fila Quorum com durabilidade igual a FALSE, porque ele precisa fazer essa replicação através de armazenamento no disco. E aqui nós podemos ver também o líder, os nós que estão online e os membros, considerando também o líder. Vamos publicar uma mensagem. Vou publicar a mensagem a mesma coisa, o mesmo comportamento, e vou pegar a mensagem. Está vendo que o deliveryMode é igual a 2? Então significa que a mensagem não é transiente, ela é persistente também. Então nós não podemos nem ter fillableColon com durable igual a false e nem o deliveryMode igual a 1.

**[02:25]** o durable-corum com o durable igual a false e nem o delivery-mode igual a 1. Elas precisam ser armazenadas no disco de qualquer forma. Vamos ver o armazenamento agora do arquivo do wall. Então aqui em files você pode fazer qualquer que seja o ls, também para poder avaliar, var lib-rept-mq tem a pasta do Nija, aí tem a pasta quorum com o nome do nó, e está aqui o arquivo. Tanto é que ele tem 142 MB, é porque eu já brinquei com esse nó para que ele armazene as mensagens. E não interessa se você vai excluindo a fila, nó para que ele armazene as mensagens. E não interessa se você vai excluindo a fila, ele continua armazenando isso aqui de forma append.

**[03:17]** Depois ele vai passar por um processo de compactação. Mas se não fizer isso, a gente não tem a performance de I.O. Nós podemos até fazer aqui, ó, docker-compose-exec node-umbash, aí vamos lá, ls, baravar, lib, reptmq, aí tem a pasta do ninja, depois a pasta do nó, depois a pasta do nó, quórum. Aí, se eu quiser então fazer um catch no all, olha só. Tudo que eu já tinha feito antes, ele armazena aqui. Está só feito uma escrita no final do arquivo sem leitura nem nada.

**[04:13]** 142 MB, não é grande, mas é bastante texto que tem dentro desse arquivo. Deixa eu fazer um CTRL S para poder terminar. Pronto. Vamos ver como isso funciona agora dentro do código. Eu criei esse exemplo aqui de 17-corum-queue com o arquivo de producer e consumer. A manipulação das filas corum é idêntica às filas clássicas. Então, a conexão não muda nada, a criação de canal, a acerção da fila, inclusive, é a mesma coisa, com exceção que tem que ser passado o x-type corum para que seja a fila quorum. Mas é apenas a questão de argumentos. Em outras stacks vai ser a mesma coisa, talvez seja mastigado, você coloca quorum, guatru, mas no final das contas vai ter que ter isso lá na fila.

**[04:59]** Esse exemplo é o que nós tínhamos usado no prefetch, que ele publica 10 mil mensagens nas duas filas, então nós teremos duas filas quorum com mensagem. Vamos sair aqui desse wrapped.mq e eu vou entrar no container do Node.js. Então, npx node.mon, pasta source 17, publisher.test. A gente vai ver que é muito rápido. A gente publicou 20 mil mensagens. Vamos dar uma olhada agora como que isso ficou. Então eu tenho, ó, que o itest1, que o nó1 é o líder, a mesma coisa para a fila 2, 10 mil mensagens em cada uma. As mesmas informações ali da fila teste, enfim.

**[06:07]** Vamos fazer agora o consumo. Então eu tenho aqui o arquivo de consumo, não muda nada, a não ser a se seção mas o arquivo de consumo é a mesma coisa. Aqui eu coloquei um console.log da mensagem e depois um eq para que ele saia lá da fila e aqui é um prefet de 500, a gente vai ver que isso é muito rápido deixa eu tirar o produtor da jogada aqui e jogar o consumer ele está fazendo o console.log, vai ser muito rápido, né? Aí já está em zero. Então, em relação a isso, não muda nada. Então, essas configurações que a gente já viu aqui no curso de dead letter, como a gente já tinha falado, de publish e confirm, aquele código que nós fizemos lá, tudo é a mesma coisa. Eu não quero a questão que quando eu receber a resposta, a confirmação do ReptMQ, por causa da fila quorum, vai ter aquela certeza de fato que não houve falha.

**[06:59]** Porque se houve a escrita da mensagem no disco foi porque ela foi escrita pelo quórum. E até é importante falar sobre a questão de conexão, que ambos os dois estão conectados aqui no nó 1. Eu sou obrigado a conectar sempre no nó líder? Não. O produtor pode conectar no nó 1, 2 ou 3. O nó 1 sendo o líder se eu conectar no nó 3, então ele vai despachar a mensagem para o líder. É sempre o líder que coordena. E para aquela operação ser confirmada, de fato acontecer, o quórum tem que entrar no consenso.

**[07:51]** Então é o líder mais o número de nós que formam o quórum. Então, no caso, é o líder mais um nesse cluster de três nós. É importante entender isso. Sempre passa pelo líder ali e ele faz a comunicação com os outros nós e os outros nós tem que confirmar para ele. Então, o core é o líder mais os outros. Mas eu não sou obrigado a conectar no líder necessariamente. A questão é que se você conecta no follower, ele sempre despacha, mas quando você está publicando, se você puder conectar no líder vai ser mais eficiente, porque você já está despachando a operação para ele, então é muito mais rápido. Isso depende também da sua infraestrutura. Agora se você está consumindo das réplicas, é até interessante para poder fazer um balanceamento melhor entre elas, enfim, é feito justamente para que a gente dilua essa carga.

**[08:57]** Então, se tem essa recomendação que você não é obrigado a seguir, tente publicar, tente publicar nos leaders e consuma dos followers. Agora, em questão de configurações aqui da sessão, da fila, nós podemos ver ali que é possível criar a fila com um nó específico sendo um líder e no código, como que isso é feito? Existe uma opção chamada de... Inclusive, peraí, deixa eu fazer algo aqui que se eu estou rodando com o consumidor, depois, como ele está fazendo a sessão, ele vai dar zica. Vou chegar aqui na... Na fila 1, vou excluir ela, a gente vai mudar aqui a configuração.

**[09:45]** Existe o XQLeaderLocator que determina quem vai ser o líder. Por padrão, é essa opção ClientLocal que vai usar o próprio nó que você está se comunicando. Então, se é o nó 1, ele vai ser o líder da fila em questão. Então, se você omitir essa opção. Mas tem a opção balança, justamente para poder fazer o balanceamento. Então, eu coloquei essa explicação, ela não é difícil de entender, mas ela vai analisar se tem nós com menos filas no total, considerando menos que mil filas considerando clássicas a quorum e string são os três tipos não se existe um nó com menos de mil filas ele vai escolher o nó com o menor número para ser um líder então se eu tenho aos três nós um com 800 um com 600 outros com 100 então vai ser esse com 100 que vai ser o líder dessa fila.

**[10:49]** Agora, se eu não encontrar ninguém com menos de mil, se houver mais de mil filas, então ele vai fazer um sorteio aleatório. Como eu diria, a gente aportou, guesa, a palavra randômica, que na verdade não existe, é aleatório. Então, vamos colocar aqui exatamente dessa forma. Se eu rodar o producer, a gente tem aqui a chance de 1 em 3. Vamos ver como ele vai criar. Ele colocou o nó 3 agora como líder. Podemos ver essa informação aqui também. Então, isso aqui ajuda a fazer esse balanceamento. Os três têm menos de mil. Outra configuração importante é o número de réplicas em que essa fila vai ser espelhada.

**[11:36]** Por padrão, vamos sempre ter um número de réplicas igual a 3, para que nós tenhamos ali aquele quórum de 2 no mínimo, como nós vimos na aula da anatomia. Então esse é o padrão, mas nós podemos fazer a configuração específica passando o x quorum, initial, group, size. Então eu posso passar aqui 2. Obviamente é uma configuração incorreta, porque aqui eu não vou obter quorum, mas eu posso fazer dessa forma. Aí aqui ele vai fazer aquele precondition fail, porque as filas quorum também tem aquela questão de ser imutável.

**[12:22]** Se ela já foi configurada com 3 por padrão, então eu não posso passar dessa forma aqui. Na verdade, nem 3 ele vai aceitar, porque eu estou passando de forma manual. E aí pode vir uma pergunta assim, poxa, mas daqui a pouco eu posso ter mais nós? Sim, você pode acrescentar mais nós, se você precisar, e pedir para o ReptMQ adicionar mais réplicas das filas, existem comandos que é feito ali no terminal que você faz essa atualização no seu cluster, mas no momento vamos fazer a exclusão aqui da fila e aí eu vou colocar o valor de 2. Então nós vamos ver agora que vai ter apenas mais uma réplica.

**[13:18]** Então o nó 3 é o líder, só tem o nó 1 como adicional. Obviamente aqui nós não temos essa alta disponibilidade. Então agora fica fácil de entender, não tem questão de manipulação, é mais o entendimento em relação às configurações e os fundamentos que estão por trás dessa fila que são necessários de entender. O restante, toda a questão de exchanges, tudo que nós já vimos, exceto aquela parte de memória que não tem como fazer com as filas quorum, é a mesma coisa.

---

← [Rodando um cluster com RabbitMQ](../m07-quorum-queue/f418-m07-a06-rodando-um-cluster-com-rabbitmq.md) · [Testando disponibilidade das filas quorum](../m07-quorum-queue/f418-m07-a08-testando-disponibilidade-das-filas-quorum.md) →
